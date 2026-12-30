# Checker Library Reference

Checkers are defect signals, not a rubric: each one names a mechanic that can break, and a finding is a defect to investigate rather than a score. There is no pass rate. The scorecard (`ev.py scorecard`, see `COMMANDS.md`) is how a run is read: it shows the deterministic checkers per run as counts of failed turns, alongside the design criteria measures.

## Overview

Each checker is an individual mechanical invariant registered with
`@register_checker`. Deterministic checkers run without an LLM.
LLM checkers use the configured checker model.

**Checkers are bellwethers, not verdicts.** A passed checker means something *might* be healthy. A failed checker means something *might* be unhealthy. Neither is proof. Always pair checker results with subjective examination — pull live data from runs and examine it directly. Use checkers as input, not as the basis for conclusions.

Checkers are organized by domain:

- **Beats**: `gm_beat_lifecycle`
- **Inventory & conditions**: `location_change`, `inventory_integrity`, `conditions_lifecycle`
- **Threads & arcs**: `thread_lifecycle`, `arc_goal_updates`
- **NPCs**: `npc_presence`
- **Pacing**: `pacing_directives`, `phase_transition`, `climax_turn_counting`, `breather_enforcement`, `roll_band_consistency`, `beat_phase_validity`
- **Threads & arcs**: `thread_lifecycle`, `arc_goal_updates`, `thread_resolution_validity`, `new_thread_validity`, `arc_resolution_validity`, `goal_update_validity`
- **NPCs**: `npc_presence`, `compendium_lifecycle`
- **Sanitizer**: `sanitizer_lifecycle`
- **Ruling**: `ruling_reason_quality`, `ruling_band_distribution`, `ruling_intent_match`
- **Convergence**: `convergence_ema`, `convergence_recompute`, `convergence_threshold_context`
- **State**: `location_description_consistency`, `world_state_facts`
- **LLM-based**: `directive_tone_match`, `beat_narrative_chain`, `state_fidelity`
- **Scenario assertions**: `turn_assert` (called programmatically by eval runner, not in default registry)

## Defect signals

The deterministic checkers are listed, one line each, under "Defect signals" in [RUBRIC.md](RUBRIC.md). When inspecting a game, check one area at a time rather than running all checkers at once.

## Checkers

### gm_beat_lifecycle

- **Type:** deterministic
- **Fields:** `last_turn_state`, `ruling`, `narrate_prompt`
- **What it checks:** Pending GM beat is consumed across turns, beat lifecycle is respected, binding block present on rolled turns
- **CLI:** `ev.py check TURN gm_beat_lifecycle`
- **Caveats:** Checks that `pending_gm_beat` from one turn is consumed or updated in the next. Verifies that when the record extractor emits a GM beat, the state's `pending_gm_beat` matches its type. Rolled turns must include the BINDING block in narrate user prompt.

### location_change

- **Type:** deterministic
- **Fields:** `applied.location_change`, `last_turn_state.location` (or `extraction.record.rendered_user` for pre-delta location)
- **What it checks:** When a location change is emitted, the post-turn location ID differs from the previous turn's location ID
- **CLI:** `ev.py check TURN location_change`
- **Caveats:** Only checks turns where `applied.location_change` is present. First turn is skipped (no previous location to compare). Note: `extraction_context` is NOT stored in events; checkers must use `last_turn_state` or parse the record prompt.

### inventory_integrity

- **Type:** deterministic
- **Fields:** `applied.inventory_add`, `applied.inventory_remove`, `last_turn_state.inventory` (or `extraction.record.rendered_user` for pre-delta inventory)
- **What it checks:** No negative inventory amounts, no overdraw (removing from zero-quantity items), no removal of non-existent items
- **CLI:** `ev.py check TURN inventory_integrity`
- **Caveats:** Checks last_turn_state inventory for negative amounts. Compares previous turn's inventory against current turn's removals to detect overdraw and removal of items that didn't exist. Note: `extraction_context` is NOT stored in events.

### conditions_lifecycle

- **Type:** deterministic
- **Fields:** `applied.pc_condition_add`, `applied.pc_condition_remove`, `last_turn_state.pc.conditions` (or `extraction.record.rendered_user` for pre-delta conditions)
- **What it checks:** Conditions present in ruling reason, no duplicate condition IDs
- **CLI:** `ev.py check TURN conditions_lifecycle`
- **Caveats:** Checks that condition IDs appear in the ruling's reason text (lowercase comparison). Dedup check is case-insensitive. Note: `extraction_context` is NOT stored in events.

### thread_lifecycle

- **Type:** deterministic
- **Fields:** `extraction.record`, `last_turn_state`
- **What it checks:** thread_add entries appear in state after the turn, thread_update IDs reference existing threads
- **CLI:** `ev.py check TURN thread_lifecycle`
- **Caveats:** Checks the next turn's last_turn_state to verify thread_add was applied. thread_update IDs are validated against the current turn's state.long_term_objective.threads.

### arc_goal_updates

- **Type:** deterministic
- **Fields:** `extraction.record`, `last_turn_state`
- **What it checks:** When record extractor emits a goal_update string, it matches arc.visible_goal in state
- **CLI:** `ev.py check TURN arc_goal_updates`
- **Caveats:** Only checks turns where record emitted a non-empty string goal_update. Skips null or non-string goal_update values.

### npc_presence

- **Type:** deterministic
- **Fields:** `last_turn_state.compendium.npcs`, `applied.compendium_npc_update`
- **What it checks:** All NPC presence values in compendium are valid (`present`, `nearby`, `known`, `departed`). Departed NPCs have required `departed_reason` field.
- **CLI:** `ev.py check TURN npc_presence`
- **Caveats:** Only checks last_turn_state compendium entries, not extraction output. Note: `extraction_context` is NOT stored in events.

### pacing_directives

- **Type:** deterministic
- **Fields:** `ruling`, `narrate_prompt`, `extraction.record.rendered_user`
- **What it checks:** outcome_hint rendered in narrator prompt, directive rendered in record prompt, removed directives not present
- **CLI:** `ev.py check TURN pacing_directives`
- **Caveats:** Removed directives: "Overwhelm", "Pressure", "location pressure", "location imperative", "combat fatigue". Uses regex word boundaries to avoid false positives from word variants (e.g., "overwhelmed" matching "Overwhelm").

### phase_transition

- **Type:** deterministic
- **Fields:** `pacing_context`
- **What it checks:** Phase engine transitions follow the state machine (SETUP→RISING, RISING→CLIMAX, CLIMAX→RESOLUTION, RESOLUTION→BREATHER, BREATHER→RISING, any→SETUP on location_change), climax_turn_count monotonicity, outcome_hint consistency during climax limit
- **CLI:** `ev.py check TURN phase_transition`
- **Caveats:** Any→SETUP is always valid (location_change). CLIMAX turn count must increment by 1 within CLIMAX phase. When climax_turn_count >= 4 (default limit), outcome_hint must be "transition".

### climax_turn_counting

- **Type:** deterministic
- **Fields:** `pacing_context`
- **What it checks:** climax_turn_count increments by 1 within CLIMAX phase, resets to 0 on phase exit, starts at 1 when entering CLIMAX
- **CLI:** `ev.py check TURN climax_turn_counting`
- **Caveats:** climax_turn_count should be 0 when not in CLIMAX phase. Entering CLIMAX should set it to 1.

### breather_enforcement

- **Type:** deterministic
- **Fields:** `pacing_context`
- **What it checks:** breather auto-transitions to RISING after breather_max_turns (default 3), breather_turn_count increments correctly
- **CLI:** `ev.py check TURN breather_enforcement`
- **Caveats:** breather_turn_count should be 0 when not in BREATHER phase. Entering BREATHER should set it to 1. When breather_turn_count >= 3, next phase should be RISING.

### roll_band_consistency

- **Type:** deterministic
- **Fields:** `ruling`
- **What it checks:** band matches dice roll using rules engine, skill/difficulty are valid
- **CLI:** `ev.py check TURN roll_band_consistency`
- **Caveats:** Recomputes band from raw_total + stat_mod + diff_mod using `rules.compute_band()`. Validates skill is in VALID_SKILLS and difficulty is in DIFFICULTY_MOD.

### thread_resolution_validity

- **Type:** deterministic
- **Fields:** `extraction.record`, `last_turn_state`
- **What it checks:** thread_resolve entries have valid id/resolution_state/outcome, referenced threads exist in state
- **CLI:** `ev.py check TURN thread_resolution_validity`
- **Caveats:** resolution_state must be one of "resolved", "failed", "abandoned". Thread IDs must exist in arc.threads or arc.completed_threads.

### new_thread_validity

- **Type:** deterministic
- **Fields:** `extraction.record`, `last_turn_state`
- **What it checks:** thread_add entries have id/description/visible_goal, no duplicate thread ids
- **CLI:** `ev.py check TURN new_thread_validity`
- **Caveats:** id must be non-empty string. description and visible_goal must be non-empty strings. No duplicate thread ids in state after add.

### compendium_lifecycle

- **Type:** deterministic
- **Fields:** `applied.compendium_npc_update`, `last_turn_state`
- **What it checks:** NPCs added via compendium_npc_update appear in state.compendium.npcs after the turn
- **CLI:** `ev.py check TURN compendium_lifecycle`
- **Caveats:** Validates that every NPC id in applied.compendium_npc_update exists in state.compendium.npcs. Catches state application bugs.

### beat_phase_validity

- **Type:** deterministic
- **Fields:** `extraction.record`, `pacing_context`
- **What it checks:** selected beat type (from beat_candidates) is allowed for the current phase
- **CLI:** `ev.py check TURN beat_phase_validity`
- **Caveats:** Validates beat types against BEAT_PHASE_MAP. SETUP allows [pressure, complication, revelation]. RISING allows [pressure, complication, escalation, twist]. CLIMAX allows [pressure, complication, escalation, setback]. RESOLUTION allows [callback, breathing_room]. BREATHER allows [breathing_room, callback].

### arc_resolution_validity

- **Type:** deterministic
- **Fields:** `extraction.record`, `last_turn_state`
- **What it checks:** arc_resolve has resolution + visible_goal + goal_context, drop_threads reference existing threads
- **CLI:** `ev.py check TURN arc_resolution_validity`
- **Caveats:** resolution, visible_goal, and goal_context must be non-empty strings. drop_threads IDs must exist in arc.threads.

### goal_update_validity

- **Type:** deterministic
- **Fields:** `extraction.record`, `last_turn_state`
- **What it checks:** goal_update is non-empty string, must differ from previous visible_goal
- **CLI:** `ev.py check TURN goal_update_validity`
- **Caveats:** Skips turns where arc_resolve is also emitted (arc_resolve.visible_goal supersedes goal_update). Validates goal_update differs from next turn's arc.visible_goal.

### sanitizer_lifecycle

- **Type:** deterministic
- **Fields:** `threads_updated`, `threads_removed`, `threads_resolved`, `threads_added`, `goal_changed`, `changes_detail`
- **What it checks:** Sanitizer thread operations reference valid state threads, no goal_changed noops, orphan thread detection
- **CLI:** `ev.py check TURN sanitizer_lifecycle`
- **Caveats:** Requires non-turn events (`kind: "sanitizer"`) and state access (`--save-dir`). Returns inconclusive if no sanitizer events found. Checks that threads_updated/removed/resolved IDs exist in state.long_term_objective.threads, and threads_added IDs don't conflict. Orphan detection finds threads in state never referenced by any sanitizer event.

### directive_tone_match

- **Type:** llm
- **Fields:** `ruling.band`, `ruling.intent`, `narrate`
- **What it checks:** Narration tone aligns with ruling band (success→positive, fail→tense, crit_fail→severe)
- **CLI:** `ev.py check TURN directive_tone_match --llm`
- **Caveats:** Uses the configured checker model. Evaluates the first event only. Returns JSON with passed/score/reasoning/finding.

### beat_narrative_chain

- **Type:** llm
- **Fields:** `last_turn_state.meta.pending_gm_beat`, `narrate`
- **What it checks:** GM beat produces observable narrative consequence in current and next turn narration
- **CLI:** `ev.py check TURN beat_narrative_chain --llm`
- **Caveats:** Uses the configured checker model. Evaluates first event's pending beat type against its narration and next turn's narration if available. A "pressure" beat should create urgency, "complication" should introduce an obstacle, "escalation" should raise stakes.

### state_fidelity

- **Type:** llm
- **Fields:** `narrate`, `last_turn_state`, `applied.inventory_add`, `applied.inventory_remove`, `applied.pc_condition_add`, `applied.pc_condition_remove`
- **What it checks:** State extraction matches what narration describes — no missing or unsupported changes
- **CLI:** `ev.py check TURN state_fidelity --llm`
- **Caveats:** Uses the configured checker model. Evaluates first event only. Narration must explicitly mention or strongly imply each state change. Missing changes described in narration are failures. Extra changes not supported by narration are also failures. Note: `extraction_context` is NOT stored in events; the LLM checker receives last_turn_state as context instead.

### ruling_reason_quality

- **Type:** deterministic
- **Fields:** `ruling.reason`
- **What it checks:** Reason is non-empty, substantive (not single word), contains causal keywords
- **CLI:** `ev.py check TURN ruling_reason_quality`
- **Caveats:** Reads `ruling.reason` from events. Checks non-empty, word count (default 5-7), and presence of causal keywords (because, since, due to, as) for rolled turns. No-roll rulings (impossibility, no-check) are skipped. Thresholds configurable via `EngineConfig.checkers.min_reason_words` and `max_reason_words`.

### ruling_band_distribution

- **Type:** deterministic
- **Fields:** `ruling.band`
- **What it checks:** Dice band distribution is not extremely skewed over a session
- **CLI:** `ev.py check TURN ruling_band_distribution`
- **Caveats:** Computes band distribution across all turns. Fails if any single band exceeds `band_skew_ratio` (default 0.8) of total rolls. Threshold configurable via `EngineConfig.checkers.band_skew_ratio`.

### ruling_intent_match

- **Type:** llm
- **Fields:** `ruling.intent`, `ruling.impossible`, player input text
- **What it checks:** Ruling's `impossible` flag matches player input semantics
- **CLI:** `ev.py check TURN ruling_intent_match --llm`
- **Caveats:** Uses the configured checker model. Evaluates whether the `impossible` flag on a ruling aligns with the player's stated intent. Only runs when `--llm-checkers` flag is passed (not mid-eval).

### convergence_components

- **Type:** deterministic
- **Fields:** `pacing_context.convergence_components`, `pacing_context.convergence_score`, `last_turn_state.long_term_objective.threads`, `last_turn_state.meta.recent_beats`, `last_turn_state.scene.scene_phase`, `ruling.band`, `ruling.rolled`
- **What it checks:** 5-component convergence score matches formula, phase transitions respect threshold
- **CLI:** `ev.py check TURN convergence_components --save-dir saves/my-game`
- **Caveats:** Remaps old component names (`thread_weight`, `urgency_depth`) to new names. Validates each component (urgent_thread, threat_thread, scene_age, beat_streak, dice_weight) is correctly computed. Checks `convergence_score` matches sum of components. Checks RISING→CLIMAX only happens when score >= threshold. Requires `--save-dir` for state access.

### location_description_consistency

- **Type:** deterministic
- **Fields:** `last_turn_state.location.description`
- **What it checks:** Location description is non-empty and substantive
- **CLI:** `ev.py check TURN location_description_consistency --save-dir saves/my-game`
- **Caveats:** Reads post-turn state (location_description stripped from event blobs via `_SKIP_FIELDS`). Checks non-empty, minimum sentences (default 2) and minimum words (default 30). Requires `--save-dir` for state access.
- **Known bug:** Uses AND logic — fails only if `words < 15 AND sentences < 1`. This means descriptions with 12-19 words pass even though they're clearly too short. Fix: change to OR logic — fail if `words < 15 OR sentences < 1`.

### world_state_facts

- **Type:** deterministic
- **Fields:** `last_turn_state.scene.world_state`
- **What it checks:** World state facts are non-empty strings with content
- **CLI:** `ev.py check TURN world_state_facts --save-dir saves/my-game`
- **Caveats:** Reads post-turn state. Validates string format (non-empty) or dict format (non-empty `text` field). World state supports both formats — string for legacy, dict with `text`+`tier` for structured facts. Requires `--save-dir` for state access.

### turn_assert

- **Type:** deterministic
- **Fields:** None (takes assertions as parameter)
- **What it checks:** Validates per-turn structured assertions from YAML scenarios (stream/field/expected/min_amount)
- **CLI:** Called programmatically by `ev.py eval run`, not in default registry
- **Caveats:** Supports streams: `ruling`, `extract.state`, `last_turn_state`. Assertions specify a field dotpath, expected value, and optional min_amount threshold. Score is ratio of passed assertions to total. Note: `extraction_context` stream is NOT available (field never stored in events).

## Running Checkers

### Single turn, specific checkers

```bash
ev.py check 5 gm_beat_lifecycle
```

### Single turn, all checkers

```bash
ev.py check 5 --all
```

### All turns, all checkers

```bash
ev.py check --all
```

### Include LLM checkers

```bash
ev.py check 5 --all --llm
```

### Override checker model

```bash
ev.py check 5 --all --checker-model "some-model"
```

### Specify save directory (needed for sanitizer_lifecycle)

```bash
ev.py check 5 --all --save-dir saves/another-game
```

## Checker Registry

The checker registry is maintained in `fablethread/ev/checkers/__init__.py`. Each checker module is imported at the bottom of that file to register its checkers. To add a new checker:

1. Create a new module in `fablethread/ev/checkers/`
2. Decorate the checker function with `@register_checker(id, type, requires_fields, description, ...)`
3. Import the module in `fablethread/ev/checkers/__init__.py`
