# Scorecard — 0355_golden-piracy_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | golden-piracy |
| Persona | completionist |
| Turns completed | 30 of 30 |
| Git commit | 4f6125ee |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | no |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 8 of 9 dramatic actions traced (88.9%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/5 struggles (20.0%); pushback 1/1 easy streaks (100.0%); 4 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 1 of 2 threads touched again (50.0%); mean 1.20 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 1 storms, 2 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 0 resolved, 0 faded, payoff 0.0%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 2: traced=True, latency 1 — judge quote: "Timothy Abbott nods slowly, his expression grim as he prepares to comply with your command."
- Turn 6: traced=True, latency 1 — judge quote: "The command sends Marcus Harmon scrambling toward the companionway, his heavy coat flapping against his legs."
- Turn 8: traced=True, latency 1 — judge quote: "Ryan's face drains of color, his mouth working soundlessly as he realizes the weight of your gaze has turned his theft into a public offense."
- Turn 10: traced=True, latency 1 — judge quote: "Benjamin Herrera straightens, a grim satisfaction settling over his features as he accepts the task."
- Turn 13: traced=True, latency 1 — judge quote: "The man recoils from your proximity"
- Turn 16: traced=True, latency 1 — judge quote: "Diogo Sales finally turns his head, his scarred jaw tightening as he meets your gaze"
- Turn 19: traced=True, latency 1 — judge quote: "the man recoils from your outburst, stumbling backward into the mainmast"
- Turn 20: traced=True, latency 1 — judge quote: "Jorge Long's flinty eyes flicker with a momentary, sharp hesitation before he grunts and reaches for the lid of the crate."
- Turn 22: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [5, 6], window [7, 8]: relief=no
- struggle turns [12, 13], window [14, 15]: relief=no
- struggle turns [15, 16], window [17, 18]: relief=no
- struggle turns [18, 19, 20], window [21, 22]: relief=no
- struggle turns [22, 23, 24, 25, 26], window [27, 28]: relief=yes via judge — judge quote: "The tension breaks when Carl Bean, a stout man with a scarred chin and grease-stained waistcoat, pushes past the threshold to deliver a message."
- easy_streak turns [9, 10, 11], window [12, 13]: pushback=yes via judge — judge quote: "the man stiffens and wrenches himself away"
- Forced exits while progressing: turn 7 (success), turn 14 (success), turn 28 (partial), turn 29 (success)

### C-4 convergence

- Created threads (2): navigation_uncertainty, unidentified_sail_approach
- Touched again (1): unidentified_sail_approach

### C-5 consistency

- Cristbal Hierro at turn 1: consistent — judge quote: "Cristóbal Hierro, a wiry man with sun-bleached hair and eyes like flint, stands watching the horizon."
- Crow's Nest Sailors at turn 7: consistent — judge quote: "Two silent figures perched high above the deck. They remain motionless against the howling wind."
- Crow's Nest Sailors at turn 17: CONTRADICTION
- Edu Carranza at turn 4: consistent — judge quote: "his jaw set as he eyes the empty space where supplies should be"
- Albert Davis at turn 5: consistent — judge quote: "Albert Davis merely hunches further into himself"
- Ryan Green at turn 10: consistent — judge quote: "Ryan Green collapses against the bulkhead, sobbing as the truth strips away his remaining dignity."
- Ryan Green at turn 15: CONTRADICTION — judge quote: "Ryan Green keeps his head bowed, his shoulders hunched as he approaches the mainmast, refusing to meet your gaze or acknowledge your command."

### C-7 rhythm

- T01: 0 
- T02: 3 ███
- T03: 0 
- T04: 0 
- T05: 1 █
- T06: 2 ██
- T07: 0 
- T08: 3 ███
- T09: 0 
- T10: 1 █
- T11: 0 
- T12: 1 █
- T13: 2 ██
- T14: 0 
- T15: 1 █
- T16: 2 ██
- T17: 0 
- T18: 2 ██
- T19: 3 ███
- T20: 3 ███
- T21: 0 
- T22: 2 ██
- T23: 1 █
- T24: 1 █
- T25: 1 █
- T26: 2 ██
- T27: 0 
- T28: 0 
- T29: 0 
- T30: 0 
- Storms: [[18, 19, 20]]
- Calms: [[3, 4], [27, 28, 29, 30]]

### C-8 hook payoff

- Engaged threads (1): unidentified_sail_approach
- Resolved (0): none
- Faded (0): none
- Open at end of run: 3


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
| extraction_retry_rates | 7 |
| location_description_consistency | 6 |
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
| new_thread_validity | 0 |
| npc_presence | 0 |
| npc_presence_decay | 0 |
| pacing_directives | 0 |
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
