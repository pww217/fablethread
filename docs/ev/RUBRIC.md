# Defect Signals

The checkers below are defect signals, not a rubric: each one names a mechanic that can break, and a finding is a defect to investigate, never a score. `ev.py scorecard` shows them per run as counts of failed turns, largest first; there is no pass rate. Run them individually with `ev.py check <turn> <checker_id> --save-dir DIR`, or all at once with `ev.py check --all --save-dir DIR`.

## Deterministic checkers

- `arc_goal_updates` — goal_update overwrites long_term_objective
- `arc_resolution_validity` — arc_resolve has resolution + long_term_objective
- `arc_resolve_lifecycle` — arc_resolve creates new arc with successor goal, copies threads, stores old arc in resolved_arcs
- `beat_candidates_present` — beat candidates are non-empty on turns where World should have run
- `beat_diversity` — beat candidates don't all match the most recent beat type
- `beat_phase_validity` — selected beat type is allowed for the current phase
- `breather_enforcement` — breather auto-transitions to RISING after breather_max_turns (default 3)
- `climax_turn_counting` — climax_turn_count increments in CLIMAX, resets on phase exit
- `compendium_lifecycle` — NPCs added/updated via compendium_npc_add and compendium_npc_update appear in state.compendium.npcs
- `condition_ttl` — condition TTL: decremented turns_remaining, no 0-value, permanent stays permanent
- `conditions_lifecycle` — dedup check for PC conditions
- `convergence_ema` — convergence score EMA smoothing is consistent across turns
- `convergence_recompute` — convergence score independently recomputed from raw state and compared to stored value
- `convergence_threshold_context` — gate thresholds use config values: RISING→CLIMAX uses enter_threshold, resolution uses exit_threshold
- `directive_beat_alignment` — selected beat aligns with directive and phase constraints
- `extraction_retry_rates` — retry rates across all extraction steps (scene, state, record)
- `gm_beat_lifecycle` — pending_gm_beat is consumed and binding present on roll
- `goal_update_validity` — goal_update is non-empty string, differs from previous long_term_objective
- `inventory_integrity` — no overdraw, no negative amounts, remove existence
- `location_change` — location changes are applied correctly
- `location_description_consistency` — extracted location description is non-empty and substantive
- `new_thread_validity` — thread_add entries have id/summary, no duplicates
- `npc_presence` — NPC presence validity, departed field compliance, scene cap
- `npc_presence_decay` — NPC presence decay: location-change auto-demotion for non-party NPCs
- `pacing_directives` — directive rendering, known values
- `phase_transition` — phase engine transitions follow the state machine
- `phase_transition_signals` — phase transition triggers match engine logic, not just state machine edges
- `progress_dedup` — consecutive progress entries on same thread differ by <70% overlap
- `roll_band_consistency` — band matches dice roll using rules engine
- `ruling_band_distribution` — skewed dice band distribution over a session
- `ruling_reason_quality` — ruling.reason is non-empty and substantive
- `sanitizer_lifecycle` — sanitizer thread operations are valid against state at each sanitizer turn
- `thread_cap_eviction` — thread cap enforcement: oldest active thread dormant when cap exceeded
- `thread_completion` — threads with >=3 progress entries appear in completed_threads
- `thread_cooldown` — thread creation cooldown: thread_add only fires when cooldown elapsed
- `thread_culling` — dormant thread culling: oldest dormant threads abandoned when count >= 3
- `thread_lifecycle` — thread_add applied, thread_update IDs valid
- `thread_resolution_validity` — thread_resolve entries have valid id/resolution_state/outcome
- `thread_urgency_decay` — thread urgency decay: dormant after 4 turns, stepwise demotion after 8 turns
- `turns_in_phase_counter` — turns_in_phase starts at 1, increments by 1, resets on phase exit
- `world_state_facts` — world_state facts are non-empty strings or dicts with text
- `world_state_ttl` — world state TTL: expired facts removed, permanent facts persist

## LLM checkers

LLM checkers judge narration against engine output and are run with `--llm`; they are not part of the scorecard's defect-signal section:

- `directive_tone_match` — does narration tone match the rules directive?
- `beat_narrative_chain` — does the GM beat produce observable narrative consequence?
- `state_fidelity` — does extraction match what narration describes?
- `ruling_intent_match` — does the 'impossible' flag match player intent semantics?

For how a run is read as a whole, see the scorecard (`ev.py scorecard`, docs in `COMMANDS.md`). For checker internals, see [CHECKERS.md](CHECKERS.md).
