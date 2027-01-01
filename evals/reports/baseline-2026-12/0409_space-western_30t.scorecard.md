# Scorecard — 0409_space-western_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | space-western |
| Persona | speedrunner |
| Turns completed | 30 of 30 |
| Git commit | 4f6125ee |
| Server address | http://10.75.100.50:8000/v1 |
| Model | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq |
| World step ran | no |
| Judge | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq @ http://10.75.100.50:8000/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 11 of 12 dramatic actions traced (91.7%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/1 struggles (100.0%); pushback 2/2 easy streaks (100.0%); 5 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 4 of 4 threads touched again (100.0%); mean 1.00 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 1 storms, 4 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 2 resolved, 0 faded, payoff 50.0%; 2 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 8: traced=True, latency 1 — judge quote: "Matthew Jones, your shoulder brushing his lean frame as he lets out a startled, reedy gasp of protest."
- Turn 13: traced=True, latency 1 — judge quote: "He stumbles back, clutching a handheld scanner to his chest, eyes widening as he nearly tips into a stack of empty shipping crates."
- Turn 14: traced=True, latency 1 — judge quote: "a hand clamps firmly onto your wrist, jerking your arm back."
- Turn 15: traced=True, latency 1 — judge quote: "The heavy-set man grunts, his flint-like eyes widening slightly as the sheer force of your momentum catches him off guard, forcing him to step back a half-step to maintain his balance."
- Turn 16: traced=True, latency 1 — judge quote: "leaving the shouting pilot behind"
- Turn 20: traced=True, latency 1 — judge quote: "Clemente Segura meets your gaze, his skeptical expression hardening into one of professional respect as he realizes you aren't backing down. He pulls a stylus from his flight suit and presses a firm, sweeping signature across the document, validating your claim."
- Turn 22: traced=True, latency 1 — judge quote: "The Auditor’s keen, scanning gaze drops immediately to the paper, her eyes narrowing as she inspects the ink and the seal you just presented."
- Turn 23: traced=True, latency 1 — judge quote: "Bruno Menchaca and Clemente Segura watch the exchange with narrowed, suspicious eyes, waiting to see if the documentation holds up under this sudden, aggressive influx of proof."
- Turn 26: traced=True, latency 1 — judge quote: "Jeffrey Stephens, a lithe man with sharp, searching eyes and silver-threaded hair, catches your shoulder to arrest your slide"
- Turn 27: traced=True, latency 1 — judge quote: "Jeffrey Stephens watches you go, his smirk fading into a look of keen interest"
- Turn 29: traced=True, latency 1 — judge quote: "Jennifer Lewis snaps upright, her shock at your sudden arrival instantly replaced by a look of professional respect as she absorbs your confidence."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [22, 23], window [24, 25]: relief=yes via difficulty lowered
- easy_streak turns [2, 3, 4, 5], window [6, 7]: pushback=yes via judge — judge quote: "Pamela Walker does not reach for the items, her gaze lingering on the scarred metal of the cutter with a calculating intensity."
- easy_streak turns [16, 17, 18, 19, 20, 21], window [22, 23]: pushback=yes via judge — judge quote: "the heavy command deck door hisses open again to reveal Rhonda Hunt, a tall, gaunt woman wearing the sharp, pressed uniform of a Guild Auditor."
- Forced exits while progressing: turn 2 (success), turn 7 (success), turn 8 (partial), turn 19 (success), turn 25 (partial)

### C-4 convergence

- Created threads (4): administrative_scrutiny, debt_collector_arrival, docking_bay_payment_pressure, new_observer_presence
- Touched again (4): administrative_scrutiny, debt_collector_arrival, docking_bay_payment_pressure, new_observer_presence

### C-5 consistency

- Fernando Guevara at turn 8: consistent — judge quote: "the silent, calculating gaze of Fernando Guevara"
- Antonio Herrera at turn 15: CONTRADICTION — judge quote: "maintains a stiff, unyielding posture in formal settings"
- Antonio Herrera at turn 16: CONTRADICTION — judge quote: "A high-ranking official who maintains a stiff, unyielding posture in formal settings."
- Russell Fitzgerald at turn 4: consistent — judge quote: "eyes that seem to calculate every credit's worth"
- Adriana Rodarte at turn 5: consistent — judge quote: "ink-stained fingers and a keen, observant gaze. Maintains a professional and neutral demeanor"
- Pamela Walker at turn 7: consistent — judge quote: "Her eyes sweep a room with a calculating intensity that demands attention."

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 0 
- T04: 0 
- T05: 0 
- T06: 0 
- T07: 0 
- T08: 1 █
- T09: 2 ██
- T10: 0 
- T11: 0 
- T12: 1 █
- T13: 1 █
- T14: 1 █
- T15: 1 █
- T16: 1 █
- T17: 0 
- T18: 0 
- T19: 0 
- T20: 1 █
- T21: 0 
- T22: 2 ██
- T23: 3 ███
- T24: 0 
- T25: 0 
- T26: 2 ██
- T27: 1 █
- T28: 2 ██
- T29: 1 █
- T30: 1 █
- Storms: [[22, 23]]
- Calms: [[1, 2, 3, 4, 5, 6, 7], [10, 11], [17, 18, 19], [24, 25]]

### C-8 hook payoff

- Engaged threads (4): administrative_scrutiny, debt_collector_arrival, docking_bay_payment_pressure, new_observer_presence
- Resolved (2): debt_collector_arrival, docking_bay_payment_pressure
- Faded (0): none
- Open at end of run: 2


## 4. Owner section

- **C-4:** what is the current question of the story, and how much does it tighten, 1 to 5?
  - Answer: ____
- **C-3:** was there a time you were struggling and the game helped, or a time you were winning easily and the game pushed back? Which turn?
  - Answer: ____
- **C-2:** name one thing the world did that the player did not cause. If there is none, write "none".
  - Answer: ____
- **C-7:** did the run have a calm part and a stormy part?
  - Answer: ____

## 5. Defect signals

Deterministic checkers on this run, as counts of failed turns (largest first). No pass rate — these are defect signals only.

| Checker | Failed turns |
|---|---|
| beat_candidates_present | 29 |
| extraction_retry_rates | 2 |
| pacing_directives | 1 |
| arc_goal_updates | 0 |
| arc_resolution_validity | 0 |
| arc_resolve_lifecycle | 0 |
| beat_diversity | 0 |
| beat_phase_validity | 0 |
| breather_enforcement | 0 |
| climax_turn_counting | 0 |
| compendium_lifecycle | 0 |
| condition_ttl | 0 |
| conditions_lifecycle | 0 |
| convergence_ema | 0 |
| convergence_recompute | 0 |
| convergence_threshold_context | 0 |
| directive_beat_alignment | 0 |
| gm_beat_lifecycle | 0 |
| goal_update_validity | 0 |
| inventory_integrity | 0 |
| location_change | 0 |
| location_description_consistency | 0 |
| new_thread_validity | 0 |
| npc_presence | 0 |
| npc_presence_decay | 0 |
| phase_transition | 0 |
| phase_transition_signals | 0 |
| progress_dedup | 0 |
| roll_band_consistency | 0 |
| ruling_band_distribution | 0 |
| ruling_reason_quality | 0 |
| sanitizer_lifecycle | 0 |
| thread_cap_eviction | 0 |
| thread_completion | 0 |
| thread_cooldown | 0 |
| thread_culling | 0 |
| thread_lifecycle | 0 |
| thread_resolution_validity | 0 |
| thread_urgency_decay | 0 |
| turns_in_phase_counter | 0 |
| world_state_facts | 0 |
| world_state_ttl | 0 |
