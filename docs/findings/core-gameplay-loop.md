# Core Gameplay Loop — Mission Briefing & Signpost

> **Audience:** a downstream critique agent. This document is your starting point, not your evidence base. It tells you what the game is, where the load-bearing mechanics live, what has already been verified about its flaws, and what you must not re-litigate. Everything else you derive yourself from source and (optionally) live play.
>
> **Date:** 2026-12-10 · **Branch:** `main` · All line numbers below are as of this date; re-derive before citing.
>
> **Status:** briefing complete; mission decisions recorded in §1.5; backend verified live 2026-12-10 (§6.4); §4.2 live-session supplement added 2026-12-10 (noir-1930s / driven / 20t). **PAUSED 2026-12-10** for the product pivot (`docs/PRD.md`). Follow-up evals: 3 of 4 complete but **unanalyzed** — aggressive/zombie-survival `0626_zombie-survival_20t`, explorer/golden-piracy `0638_golden-piracy_20t`, completionist/space-western `0647_space-western_20t` (all under `evals/runs/2026-12-10_d89ef61d_d89ef61d/`, logs `/tmp/opencode/evals/`); cautious/allied-ww2 **blocked** (seed JSON parse failure + hallucinated `pack_source: expanse`, then a transient oMLX 507 memory ceiling — server healthy again). Five-run REPORT.md not started. Resume when the PRD track pauses.

---

## 1. Mission

Fablethread is a local-LLM narrative RPG engine: the player types freeform actions, a local model narrates outcomes (~530–930 words/turn), and a deterministic Python layer resolves dice, validates every state change, and paces the story. Your mission is to produce a series of **criticisms and suggestions for improving the core gameplay loop** — its biggest failure points, its flaws, and where it can be made better.

### 1.1 The questions that matter most

1. **Where are the biggest failure points and the biggest flaws?** Not just bugs — mechanical flaws: places where the loop fails to deliver what it promises, or works against the player experience.
2. **What does Python handle that the LLM should handle?** The determinism boundary is deliberate, but some of its occupants may be in the wrong place (e.g., steering the narrator via turn-count directives vs. letting a focused LLM call decide).
3. **What does the LLM handle that Python should handle?** Places where the engine trusts prose to enforce something that wants to be a hard constraint (e.g., thread governance, beat engagement, urgency rules).
4. **Where can we make things more efficient?** Within the accepted design (§1.2) — work distribution between phases, prompt content, what each call actually needs to see, what can be computed vs. generated vs. cached.
5. **How can we tune this?** The engine is heavily parameterized (§5). Which parameters are mis-set, coupled in surprising ways, or guarding behavior that doesn't match intent?

### 1.2 Accepted tradeoffs — do NOT re-litigate

These are deliberate design decisions by the project owner. Critiquing them wastes your effort:

- **Six LLM calls per turn** (ruling, narrate, scene-extract, state-extract, record, world) **plus sanitize every 5th turn.** This is on purpose: a single call cannot handle the context load; focused calls end up "only a little bit more time than one call." Do not propose merging calls to reduce latency. Efficiency work should target what each call *does and sees*, not the call count.
- **Turn latency ≈ 1 minute**, with streaming narration, progress bars with `expected_ms`, cancel/retry UX built around it. Known and accepted.
- **Per-phase temperature ladder** (ruling 0.2 · extract 0.4 · world 0.55 · narrate 0.9 · seed 0.4→0.9 · sanitize 0.3). Purposeful tradeoffs.
- **The deterministic layer itself** — dice, phase machine, convergence scoring, delta validation in pure Python ("the dice don't lie"). The *architecture* is accepted; §1.1 questions 2–3 ask which *contents* of that layer are misplaced, not whether it should exist.
- **Single local model on consumer hardware** (Gemma 4 26B A4B designed-around; ~16k context). Model/quant choice is infra, accepted.

### 1.3 What is fair game

Everything else: the mechanics themselves, the LLM/Python boundary contents, pacing parameters, thread/arc governance, memory design, what the player can and cannot see or do, and — if you can make a strong case — new mechanics or features. Prefer **tuning-level and boundary-shifting improvements** over re-architecting; the owner is open to bigger swings but expects them to be argued, not assumed.

### 1.4 Method expectations

- Verify every claim against source before building on it. Doc-side drift was fixed 2026-12-10; code-internal divergences remain (F-11). Authority order: **source > docs**.
- Ground each criticism in a concrete mechanism and a file:line pointer; ground each suggestion in a verified flaw or a demonstrated tension.
- **Boundary questions (§1.1 Q2–3):** start from the seam catalog `docs/findings/integration-points.md` (72 LLM↔Python seams, INT-xxx). It is an inventory, not truth — verify each seam you rely on against source.
- Rank by leverage: what single change would most improve the loop?
- If anything in this briefing is ambiguous or you disagree with a premise, **ask** — the owner explicitly invited questions.

### 1.5 Mission decisions (owner, 2026-12-10)

- **Primary deliverable: one ranked critique document** — flaws + suggestions, each grounded in file:line. File roadmap tickets only for findings verified in source; suggestions stay in the document until promoted.
- **Proceed from source only.** Do not wait for a live play session; when the Gemma backend is ready (§6.4), live observations get appended as a supplement with turn references.
- **Code-level issues are deliberately left as-is** (dead de-escalation computation F-01, dead game-over modal F-02, default divergences F-11): triage them as part of the critique. Do not fix them preemptively.

---

## 2. The Loop at a Glance

**Session shape:** pick a world pack (5 shipped: WWII, piracy, noir, space-western, zombie-survival; or LLM-generated/custom) → create a PC (4 stats, 1–4 each, 8–12 points; hints optional) → two-step seed pipeline generates the full starting state + ~700-word opening + 4 action pills → repeated freeform turns. **There is no ending:** no HP, no death, no win state; resolved arcs spawn successor arcs carrying all threads forward (F-02). The game ends when the player closes the tab.

**One turn, end to end** (`run_turn()`, `fablethread/engine/turn.py` ~210-line orchestrator):

```
player input (freeform prose — the ONLY input channel)
  → Ruling (LLM 0.2): intent classify · impossibility · scene_motion · pick GM beat
  → Dice (Python, rules.py): 1d12 + stat_mod + diff_mod → band → binding directive
  → Phase engine (Python, _pacing.py): convergence score → scene phase → pacing directives
  → Narrate (LLM 0.9, STREAMED): prose from state + beat + directives + NPC roster
  → Extraction (3 LLM streams, 0.4): scene (NPCs) · state (inventory/conditions/location)
                                      · record (threads/arc/actions/outcome summary)
  → Validate + apply deltas (Python) → persist state.yaml/events.jsonl/chronicle.md
  → yield "complete"  ← player is now reading
  → async window: Sanitize (LLM 0.3, every 5th turn) · World (LLM 0.55): 0–3 beat
    candidates for NEXT turn's ruling  ← next turn's story seeds while player reads
```

The state is a typed, immutable `WorldState` (Pydantic; `models/state.py`); every mutation is a typed mutator. One save file is truth; `events.jsonl` is the audit log; `chronicle.md` is human-readable history.

---

## 3. Reading Map (Signpost)

Start with `AGENTS.md` → `docs/repomap.md` (module index) → `docs/architecture/OVERVIEW.md` (pipeline). Then go deep per system:

| System | Architecture doc | Source | What you'll learn |
|---|---|---|---|
| Pipeline orchestration | `docs/architecture/OVERVIEW.md` | `engine/turn.py` | Phase order, async window, streaming |
| Intent, dice, impossibility | `docs/architecture/step0-ruling.md` | `engine/ruling.py`, **`rules.py` (219 lines — read whole)** | The full deterministic resolution layer |
| Narration + pacing directives | `docs/architecture/step1-narrate.md` | `engine/narrate.py`, `engine/_pacing.py` | Phase engine, convergence, beats-as-guidance admission |
| NPC extraction | `docs/architecture/step2a-scene.md` | `engine/extraction/scene.py` | Compendium add/update channels |
| State extraction | `docs/architecture/step2b-state.md` | `engine/extraction/state.py` | Inventory/conditions/location deltas |
| Threads & arcs (Record) | `docs/architecture/step2c-record.md` | `engine/turn_state.py` (7 ordered ops), `engine/extraction/record.py` | Thread lifecycle governance, action pills, arc resolve |
| World / beat generation | `docs/architecture/step2d-world.md` | `engine/world.py` | Candidate beats, mechanism tags, NPC filtering |
| Sanitizer | `docs/architecture/pacing-systems.md` | `engine/thread_sanitizer.py` | Batch urgency adjustment, fact promotion |
| Pacing systems overview | `docs/architecture/pacing-systems.md` | `engine/_pacing.py` | Phase transitions, convergence components, beat buckets |
| State model | `docs/architecture/state-models.md` | `models/state.py`, `state/io.py` | Every field, TTL, mutator routing |
| Cross-module contracts | `docs/architecture/cross-module-contracts.md` | — | Template systems, data shapes at seams |
| Player UI | `docs/architecture/narration-ui.md` | `static/game.js`, `game-utils.js`, `templates/` | What the player sees/controls; extraction-row lifecycle |
| Onboarding & seed | `docs/architecture/out-of-band.md` | `engine/seed.py`, `engine/pack_gen.py`, `pack.py` | New-game flow, dynamic packs |
| Packs | `docs/findings/pack-archetypes-inspiration.md` | `packs/default/*/scenario.yaml`, `world.md` | Content pools, constraints, all 5 archetypes |
| Observability | `docs/ev/COMMANDS.md`, `EVAL-RUNS.md`, `CHECKERS.md` | `scripts/debug/ev.py`, `/turn_reviewer` | Inspecting runs, checkers, prompt eval |
| Integration seams | `docs/findings/integration-points.md` | — | 72 catalogued LLM↔Python seams |
| Tech-debt audit | `docs/findings.md` | — | Severe findings S1–S3 with line-level detail |
| Config surface | `docs/architecture/OVERVIEW.md` (config section) | `engine/config.py`, `config.yaml.example` | Every knob (§5 below) |
| Prompts | — | `fablethread/prompts/*.j2` + `prompts/sections/` | The actual instruction text steering each LLM role |

Caveats: tests are temporarily removed during refactor — ignore test mentions everywhere. Plans in `plans/completed/` may be stale — check each doc's status line before trusting it.

---

## 4. Verified Findings (facts only — no directions)

Each item was verified against source on 2026-12-10. Consequences are stated as fact; what to *do* about any of them is yours to determine.

**F-01 — Roll-success de-escalation is dead code.** `ruling.py:286-293` computes a de-escalation magnitude (0.6 on success, 1.0 on crit) when an urgent thread exists and `thread_deescalate_on_success` is true (default; `config.py:76`). The value is returned to `turn.py:124` and assigned to a local variable that is never read again — one occurrence in the file (grep-verified). It reaches no prompt and no mutator. The intended mechanic — succeeding at dice relieves thread pressure — has zero runtime effect, while the config flag is still exposed through the server API (`routes.py:923,946`).

**F-02 — No fail state, no win state; the death modal is dead frontend code.** `templates/index.html:488-492` and `static/game.js:1102-1103` implement a "You died ☠" game-over modal triggered by `result.game_over` — a field no Python code ever sets (grep across `fablethread/ --include=*.py`: zero hits). No HP/health/death mechanic exists in `models/state.py` or the engine. Arc resolution is explicitly endless: `_apply_arc_resolve()` (`turn_state.py:228-282`) stores the arc and creates a successor carrying **all threads forward**. Stakes are purely narrative: TTL-bound conditions, thread resolution states, world facts.

**F-03 — Stats are frozen at creation and double-dip.** Nothing in the engine mutates `pc.stats` after seeding (grep: only pre/post copies for change-line display, `changes.py:181-182`). `stat_mod = stat − 2` (`rules.py:3-5`), and `_adjust_difficulty()` (`rules.py:26-45`) *also* shifts the difficulty tier: stat 4 always drops it one step, stat 3 with 33% probability, stat 1 always raises it. A stat-4 PC permanently gets +2 on every check **and** faces every check one tier easier. No advancement mechanics exist (no XP, levels, or growth of any kind).

**F-04 — Thread governance: the cap exists, the cooldown doesn't, and the dominant creation path bypasses the cap.** The `thread_max_active` cap (5) with oldest-to-dormant eviction runs only inside the `thread_add` branch (`turn_state.py:607-615`). `step2c-record.md` documents implicit creation via `thread_update` as the dominant path in practice — it bypasses that gate. A creation-cooldown gate was documented across four docs (`step2c-record.md`, `cross-module-contracts.md`, `state-models.md`, `pacing-systems.md`) but never implemented — no `thread_creation_cooldown` config field, no gate logic, no `set_last_thread_creation_turn` mutator (all grep-verified absent); the eval checker is stubbed as removed (`ev/checkers/threads.py:323-326`). The arc field `last_thread_created_turn` (`state.py:114`) is written on thread_add and by the sanitizer but never read. Doc fiction fixed 2026-12-10; the code facts stand. Dormancy/decay are raw turn timers (8/8), and culling at ≥3 dormant threads moves the oldest to `completed_threads` as `abandoned` with outcome "Thread faded from relevance" (`turn_state.py:638-660`).

**F-05 — Rolls are rare, player-invisible, and quietly coupled to pacing.** `check.required=true` only when all three hold: major narrative pivot, irreversible failure consequence, genuine uncertainty (`step0-ruling.md`); an explicit no-roll list covers observation, unimpeded movement, inspection, conversation, commerce, passing time, repeated actions, cover, reloading, healing, intended item use. Target roll rate 35–45%. Impossible actions never roll (ruling flags `impossible=true`; Python synthesizes `band=fail, rolled=false`). Meanwhile convergence includes a **roll_starvation** component: ≥3 turns without a roll adds +1 toward the CLIMAX gate (`roll_starvation_threshold=3`, `config.py:97`) — roll-avoidant play mechanically accelerates scene escalation, and nothing player-visible surfaces this coupling.

**F-06 — Beats are advisory, and the docs admit they're often ignored.** `step1-narrate.md`, verbatim: *"Beats are creative guidance, not binding instructions. The LLM is not given explicit instructions on how to interpret beats — it relies on general behavioral guidance. This means beats often get ignored by the LLM because it doesn't understand how to interpret them. Beat engagement is tied to scene pressure: when pressure is high, beats are more likely to be honored."* Candidate effects carry mechanism tags only (`[highlight: fear]`, `[blend: motivation vs fear]`), never prose (`step2d-world.md`). The player never sees candidates or the selection — Ruling picks one by index. World generates only from `presence == "present"` NPCs and never environmental beats. The acknowledged weakness is worst exactly when pacing needs beats most (low-pressure stretches).

**F-07 — Anti-stagnation is turn-age-based and overrides the player.** Scene Pressure directive fires at effective scene age ≥3, Scene Imperative at ≥5 (`scene_pressure_threshold`/`scene_imperative_threshold`, `config.py:82-83`); the `combat` tag adds +2 effective age (`ruling.py`). Scene Imperative forces `outcome_hint="transition"` regardless of what ruling's `scene_motion` said. The docs' rationale (`step1-narrate.md`): *"heavy-handed but necessary because the LLM will naturally resist scene transitions."* A player's intent to linger in a scene is fought with a turn counter.

**F-08 — Save fragility (critical, previously verified).** `load_state()` silently returns a blank `default_world_state()` on **any** YAML/parse error, and the next save overwrites the file — one corrupted byte loses the entire game. No `.bak`, no refusal. Detail in `docs/findings.md` S1.

**F-09 — NPC identity normalization fragments the compendium.** Compendium IDs are written under three different normalization rules → duplicate entries, silently no-op'd updates, split presence flags (`docs/findings.md` S2). Case-insensitive name matching silently redirects IDs on collision (`integration-points.md` INT-031).

**F-10 — The turn lock never serializes anything.** `_start_turn()` creates a fresh lock on every call, so concurrent turns can interleave (`docs/findings.md` S3).

**F-11 — Code-internal default divergences (doc-side drift fixed 2026-12-10).** The `EngineConfig` dataclass defaults and `build_engine_config()` yaml fallbacks disagree: `convergence_enter_threshold` 2 (`config.py:90`) vs **3** (`config.py:225`); `recent_beats_max` 8 (`config.py:74`) vs **5** (`config.py:217`); `context_window` 32768 (`config.py:69`) vs 16384 (`config.py:194`, and `num_ctx`=16384). Server (`app.py:132`) and `ev.py play` (`play.py:425`) both use `build_engine_config`, so **effective** defaults are the yaml fallbacks; direct `EngineConfig()` construction occurs only in ev checkers. Architecture docs now state the effective values with the divergences noted. Earlier doc-side drift — convergence range 0–5, beat-streak "60%", enter threshold 2, the cooldown fiction — was fixed in the 2026-12-10 commit. `config.yaml.example` pins consistent values (num_ctx/context_window 16384, recent_beats_max 5).

**F-12 — Action pills (the game's only menu) have documented defects.** Record-generated suggestions can reference items/NPCs not in the scene and can expose dormant-thread content (`step2c-record.md`). Rolling window of 10 on the PC.

**F-13 — Memory beyond ~10 turns is condensate only.** Narrate sees the previous turn's full prose + up to 10 `prior_history` bullets; Record sees the last 10 turns' actions + outcome summaries. Long-range continuity rides entirely on LLM-maintained condensations: thread progress entries, world-state facts, compendium bios, history bullets. No retrieval over `chronicle.md`/`events.jsonl` at prompt time (`state-models.md`, step docs).

**F-14 — The verb→directive map is 11 verbs; near-miss softening is a prose nudge.** `rules.py` maps combat/social/exploration/movement verbs to per-band directive variants; everything else falls to "default" text. Near-miss softening (default on, `config.py:102`): a fail landing on exactly 5 gets a directive to produce "a complication or setback that still allows the story to move forward, rather than a full dead-end punishment." Band consequences (conditions on crit_fail, costs on partial) are directive text the narrator may or may not honor — unlike state deltas, nothing validates that prose obeyed the band.

**F-15 — Revelations don't converge, and the cast rotates instead of deepening.** *(live-play finding, 2026-12-10; evidence §4.2)* NPCs function as entry events, not characters. (a) **Confession economy:** every pressed arrival yields a plot fragment on first engagement (Monroe t4, Stanley t15 → "Commissioner Vane", Bentley t17 → oversight committee, Reid t18), and with the driven persona rolling 20/20 turns, roll-gating is gating-by-nothing. The named culprit never becomes the scene's focus: after Vane is named (t15), turns 16–20 are four more anonymous arrivals. (b) **Cast duality:** the run produced 15 arrivals across two locations and still read as a rotating cast; the owner's historical sessions felt like too *few* characters. Both are true because arrivals never become characters — no recurrence when locations overlap, no relationship accumulation, no pre-history independent of the player. Pack dossiers give each NPC a fragment to surrender; nothing in the loop makes fragments compound.

**F-16 — The world does not react; consequence has nowhere to live.** *(live-play finding, 2026-12-10; evidence §4.2, owner goal below)* Dramatic actions leave no world trace: the t11 warning shot is tracked in inventory (rounds 6→5) and a thread progress entry, then never referenced in narration again — no police, no witnesses, no world fact, no institutional response; the only memory of it (the thread) is culled 9 turns later as "faded from relevance." Seed hooks evaporate the same way (brass casing t1; audit clock t0 — I-19 addendum). The world step is advisory-only by design (writes `beat_candidates`, never state — F-35 ticket), so "the world reacts" currently means "beats the narrator may ignore" (F-06). **Owner goal (2026-12-10):** the world reacts — to the player, to NPCs, and to itself. Gunshot in a crowd → police arrive or something happens; a beaten/injured NPC passes someone → they notice, ask if they're okay, or call it in themselves. Today everything revolves around the player like a carousel.

### 4.1 Known-defects fence — do not spend critique budget here

Tracked plumbing/render defects, verified but outside loop critique. Listed so they are not re-discovered or mistaken for mechanics:

- **Every completed turn renders twice in the chronicle column** — the opening loader slices Turn 0 to end-of-file (`panels.py:_load_opening_from_chronicle`) and the history loop then re-renders the same turn. Ticket **B-50**. Render bug, not loop design.
- **Stylesheet cache-bust never fires** — `routes.py` stats `fablethread/server/static/app.css`, which does not exist (static is mounted from `fablethread/static/`); `css_v` is always 0. Ticket **B-51**. Plumbing.
- **UI ships unstyled until `make css` runs** — `app.css` is a gitignored Tailwind build output from `app.src.css`; a fresh clone without the build step 404s the stylesheet. Setup gotcha, not a defect.
- **`list_packs` logs four bogus pool-validation warnings per pack** — it validates manifest-only packs, so every pool reads empty (`pack.py:444`). Log noise; owner deferred; canonical `scripts/validate_packs.py` passes all five packs.
- Dead-code items **F-01, F-02, F-11** are deliberately left as-is (§1.5): triage them inside the critique, do not re-report as new findings.

### 4.2 Live-session observations — noir-1930s / driven / 20 turns (2026-12-10)

Save: `evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t/` · model: gemma-4-26B-A4B-it-oQ4e-mtp via oMLX · ~28 s/turn avg (t20: 33.2 s, 19.5k tokens in) — comfortably inside the 1-minute budget · checkers 31/31 PASS, but several passes are vacuous on this run (`beat_narrative_chain`: "No GM beat to evaluate"; `state_fidelity`: "No inventory or condition changes extracted"; `directive_tone_match` evaluated only the final turn) and `report.md` prints "Duration: 0 ms" — eval-harness notes, deferred per owner 2026-12-10, not loop critique.

Phase cycle ran mechanically correct: SETUP(0–2)→RISING(3–5)→CLIMAX(6–10, convergence-driven)→RESOLUTION(11)→BREATHER(12–13)→RISING(14–20), ending unresolved. The run ends because the anti-stagnation counter fired at scene age 8, not because the story concluded.

Mapped to findings (full evidence in the linked ticket addenda):

- **F-07** — both forced exits (t8, t20) fired `Scene Imperative` at scene age exactly 8; t8 expels a *winning* scene (partial band; player had said "ignore Spallanzani"). Harshness is deliberate (prevents 20-turn fistfight lock-in, especially when losing) but the age counter is blind to winning → **E-6 addendum**.
- **F-09** — mid-scene renames: Jackson→Monroe (t3/t4), Shaw→Martin (t10/t11, identical description), Nguyen→Glover (t19/t20); duplicate dossiers, three Matthews. No engine/prompt code changes since the Sept rename → model suspect (first gemma-4 run on this stack) → **F-10 addendum**.
- **F-05** — roll rate 20/20 = 100% vs the 35–45% target; bands 45/10/5/10/20/10 (success/crit-success/partial/setback/fail/crit-fail); roll_starvation coupling never engages.
- **F-14** — t19 crit_fail realizes as action-success + reinforcements arriving (engine's own outcome_summary says "slamming him against a desk"); 18/20 turns honor the band → **I-25 addendum**.
- **F-04 / F-13** — thread churn under the arrival rate (~1 thread/turn vs cap 5): reid thread auto-dormanted "untouched for 20 turns" at 1 turn of age; glover thread evicted on its creation turn; shaw confrontation culled 9 turns after the run's only gunshot; the gunshot itself never referenced in narration again → **B-33 addendum** (the `or 0` age-baseline bug class, source-verified at `turn_state.py:157/197/608`), **I-19 addendum**, **F-35 addendum**.
- **New** — F-15 (revelations don't converge; cast rotates), F-16 (world doesn't react).

What worked: prose quality consistently strong (t10's crit_fail escalation — trip, ledger into the muck, Shaw blocking the gap — is band-faithful noir at its best; t15's Stanley confession is a real payoff moment); state hygiene mostly solid (shot counted in inventory, condition TTL expired on schedule, dedup rejected a 0.85-overlap progress entry); pacing machine mechanically green throughout.

---

## 5. Tuning Surface

Everything below is a knob that exists today. **No knob is runtime-mutable** — `config.py:27-40` documents that fields are module constants / startup-only, and "runtime mutable: currently none." Every change requires a restart.

**Effective defaults** below are via `build_engine_config()` (the path the server and `ev.py` use); divergences from dataclass defaults are marked ⚠.

| Knob (config.yaml `game:` unless noted) | Effective default | Dataclass | Effect |
|---|---|---|---|
| `difficulty_curve` | balanced | " | Shifts DIFFICULTY_MOD table (forgiving: trivial→+3; demanding: extreme→−3) |
| `scene_pressure_threshold` / `scene_imperative_threshold` | 3 / 5 | same | Directive ages (combat +2 effective) |
| `RISING_min` / `CLIMAX_min` / `BREATHER_min` | 3 / 3 / 2 | same | Min turns per phase |
| `convergence_enter_threshold` | **3** | ⚠ 2 | Raw convergence gate into CLIMAX |
| `convergence_exit_threshold` | 1 | same | Early-exit gate from CLIMAX |
| `convergence_alpha` | 0.4 | same | EMA smoothing (BREATHER uses smoothed) |
| `climax_turn_limit` / `extension_max` | 4 / 2 | same | CLIMAX duration + pressure extension |
| `breather_max_turns` | 3 | same | Forced RISING after |
| `roll_starvation_threshold` | 3 | same | Turns roll-free before +1 convergence |
| `threat_density_threshold` | 3 | same | Active threats before +1 convergence |
| `near_miss_softening` | true | same | Fail-at-5 forward-moving directive |
| `recent_beats_max` | **5** | ⚠ 8 | Beat history passed to world step |
| `thread_max_active` | 5 | same | Cap; oldest evicted to dormant on `thread_add` |
| `thread_memory_ttl` | 3 | same | Completed threads/arcs pruned from prompts after N turns |
| `thread_urgency_max_age` | 8 | same | Stepwise urgency decay age |
| `thread_deescalate_on_success` | true | same | ⚠ Dead — computes, never consumed (F-01) |
| `sanitize_every` / `sanitize_temperature` (`llm.sanitize`) | 5 / 0.3 | same | Sanitizer cadence (0 = disabled) |
| `condition_default_ttl` | 10 | same | When LLM omits condition duration |
| `llm.num_ctx` / `context_window` | 16384 / 16384 | ⚠ 32768 | Context budget |
| `llm.temperatures` | ruling 0.2 · extract 0.4 · world 0.55 · narrate 0.9 · seed 0.4→0.9 | same | Per-phase creativity (accepted, §1.2) |
| `llm.max_llm_retries` | 1 | same | Per-call retry budget |

**Dataclass-only (no yaml fallback — not settable from config.yaml):** `thread_dormant_threshold` (8), `nearby_decay_ttl` (2), `departed_archive_ttl` (3).

**Code constants (not tunable without edits):** dice band thresholds (`rules.py:7-13`), DIFFICULTY_MOD values (`rules.py`), `BEAT_BUCKETS`/`BEAT_PHASE_MAP` (`_pacing.py:21-40`), the verb→category map and directive texts (`rules.py`), phase-transition hysteresis logic and the beat-streak 4-window/2-threshold constant (`_pacing.py`).

**Prompts are the largest tuning surface.** Every LLM role is steered by Jinja templates in `fablethread/prompts/` (+ shared `sections/`). Rendered prompts are logged per-turn to `prompts.jsonl`; `ev.py prompt-eval dump/call` renders or executes a single call without running a full turn. The owner's framing: much of the game's quality *is* how well these prompts work.

---

## 6. Ground Truth & Tooling

### 6.1 Save layout (per run dir)
`state.yaml` (canonical, atomic writes) · `events.jsonl` (structured per-turn audit + `last_turn_state` snapshot powering retry) · `chronicle.md` (markdown history) · `prompts.jsonl` (every rendered prompt).

### 6.2 Inspecting runs
`.venv/bin/python scripts/debug/ev.py` — `summary`, `turn`, `timing`, `eval`, `prompt-eval`. Docs: `docs/ev/COMMANDS.md`, `docs/ev/EVAL-RUNS.md`, `docs/ev/CHECKERS.md`. `/turn_reviewer` (game server) shows per-turn pipeline cards, stage inspector, diffs. Checkers signal *possible* health only — pull live data and examine it directly (AGENTS.md "Checkers").

### 6.3 Playing live
`ev.py play --llm --turns N [--persona X]` (9 eval personas in `ev/persona.py`); set bash timeout ≥ N×60000 ms. Pack validation: `.venv/bin/python scripts/validate_packs.py`.

### 6.4 Model backend (verified live 2026-12-10)
`config.yaml` (gitignored; created from `config.yaml.example`) points at oMLX `http://10.75.100.50:8000/v1` serving `mlx-works--gemma-4-26B-A4B-it-oQ4e-mtp` (oQ4e + MTP head, KV-cache quantized; oMLX serves only loaded/pinned models, so a finished download is not enough). `api_key` must be a non-empty placeholder (e.g. `local`) or every call logs a credentials warning and falls back. One-turn verification: 38.6 s wall (ruling 4.4 s, narrate 10.4 s, extract ~20 s across 3 streams, world 3.7 s; seed one-time ~60 s), warm decode ~98 tok/s, prefill ~337 tok/s. For LAN play set `server.bind_host: 0.0.0.0`. Per mission decision (§1.5) the critique does not wait on live play; observations get appended as a supplement with turn references.

---

## 7. Rules of Engagement

- **Source beats docs.** Doc-side drift was fixed 2026-12-10, but code-internal divergences remain (F-11) — re-derive every line number you cite.
- **New findings go to roadmap tickets, not this document** — verified-in-source findings only (§1.5); suggestions stay in the critique doc until promoted. `roadmap/` is the canonical tracker; load the `ticket` skill for creation rules (frontmatter, IDs, slugs). This file is a briefing, not a log.
- **Stay evidence-first.** Every criticism you publish needs a mechanism + file:line; every suggestion needs a verified flaw or demonstrated tension behind it.
- **Prefer tuning and boundary-shifting** (§1.3). Bigger swings are allowed when argued.
- **If you run a live session,** record observations with turn numbers and the save dir so they're re-checkable.
- **Ask questions** when the mission is unclear or a premise seems wrong — explicitly invited.

---

## Companion Documents

- `docs/findings/integration-points.md` — 72 catalogued LLM↔Python seams (INT-xxx)
- `docs/findings.md` — tech-debt audit with line-level detail (S1–S3 severe)
- `docs/findings/pack-archetypes-inspiration.md` — full inventory of all 5 packs' pools and world bibles
- `docs/repomap.md` — module index and entry points
- `docs/architecture/OVERVIEW.md` — pipeline overview, state lifecycle, config section