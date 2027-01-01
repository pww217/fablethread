# Scorecard — 0916_zombie-survival_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | zombie-survival |
| Persona | cautious |
| Turns completed | 30 of 30 |
| Git commit | 0a2d149f |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 15 of 15 dramatic actions traced (100.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/4 struggles (75.0%); pushback 2/2 easy streaks (100.0%); 8 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 5 of 5 threads touched again (100.0%); mean 1.13 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 0 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 4 storms, 3 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 2 resolved, 1 faded, payoff 60.0%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 6: traced=True, latency 2 — judge quote: "Joshua Diaz steps from behind a stack of burlap, his eyes fixed on the ledger with a piercing, knowing intensity. He remains perfectly still, waiting for your reaction to the theft you have documented."
- Turn 7: traced=True, latency 1 — judge quote: "Joshua Diaz steps from behind a stack of burlap, his eyes fixed on the ledger with a piercing, knowing intensity. He remains perfectly still, waiting for your reaction to the theft you have documented."
- Turn 13: traced=True, latency 1 — judge quote: "forces everyone to recoil"
- Turn 15: traced=True, latency 1 — judge quote: "Cody Hall collapses against your legs"
- Turn 16: traced=True, latency 1 — judge quote: "You leap from the ledge, landing hard against the stable walkway as you haul Cody Hall upward by his arm."
- Turn 17: traced=True, latency 1 — judge quote: "Joseph Roman shouts, his face pale beneath a layer of grime as he lunges forward to steady a worker. He grabs your shoulder to pull you back from the gears"
- Turn 18: traced=True, latency 1 — judge quote: "she jerks her sleeve from your grasp with a violent, frantic motion"
- Turn 19: traced=True, latency 2 — judge quote: "Your words draw a sudden, sharp gaze from Jennifer Chaney"
- Turn 20: traced=True, latency 1 — judge quote: "Your words draw a sudden, sharp gaze from Jennifer Chaney"
- Turn 21: traced=True, latency 1 — judge quote: "Jennifer Chaney locks eyes with you, her grim expression shifting from realization to a sharp, focused urgency as she absorbs your demand to expose the empty lines. She turns abruptly toward the stairwell to spread the word"
- Turn 22: traced=True, latency 1 — judge quote: "Darío Guerra, a man with a heavy brow and eyes like flint, lunges from the shadows of the upper landing to intercept your flight."
- Turn 23: traced=True, latency 1 — judge quote: "Darío Guerra freezes, his flinty eyes tracking your aggressive movement"
- Turn 24: traced=True, latency 1 — judge quote: "Susana Bustos, does not look up; she merely flinches at the clang"
- Turn 25: traced=True, latency 1 — judge quote: "He flinches, his eyes darting toward the Unnamed Terminal Operator as if seeking a reprieve from your demand"
- Turn 26: traced=True, latency 1 — judge quote: "Esparta Aragón stiffens, her piercing gaze locking onto yours as she weighs your words against her mandate for discipline."

### C-3 relief and pushback

- struggle turns [4, 5, 6, 7], window [8, 9]: relief=yes via difficulty lowered
- struggle turns [18, 19], window [20, 21]: relief=yes via judge — judge quote: "Jennifer Chaney turns toward the stairs to relay your warning"
- struggle turns [21, 22, 23], window [24, 25]: relief=no
- struggle turns [25, 26], window [27, 28]: relief=yes via difficulty lowered
- easy_streak turns [1, 2, 3], window [4, 5]: pushback=yes via judge — judge quote: "If you're hiding a deficit behind 'logistics,' the people will find out regardless."
- easy_streak turns [12, 13, 14], window [15, 16]: pushback=yes via judge — judge quote: "the deluge is no longer imminent, but occurring."
- Forced exits while progressing: turn 2 (success), turn 9 (partial), turn 12 (success), turn 13 (success), turn 16 (success), turn 17 (success), turn 24 (partial), turn 30 (success)

### C-4 convergence

- Created threads (5): danielle_kidd_suspicion, diaz_confrontation, esparta_aragon_confrontation, madison_mckay_scrutiny, pump_housing_failure
- Touched again (5): danielle_kidd_suspicion, diaz_confrontation, esparta_aragon_confrontation, madison_mckay_scrutiny, pump_housing_failure

### C-5 consistency

- Daniel Carr at turn 8: consistent — judge quote: "the frantic, panicked murmurs of Daniel Carr suggest the man is already preparing to flee the coming fallout."
- Antonio Herrera at turn 3: consistent — judge quote: "his voice heavy and authoritative"
- Russell Fitzgerald at turn 7: consistent — judge quote: "his eyes darting toward the ledger with a desperate, starving intensity as he realizes his grip on the narrative is slipping."
- Alexis Monroe at turn 5: consistent — judge quote: "clinical, unyielding stare"
- Logan Hicks at turn 6: consistent — judge quote: "Logan Hicks shifts his weight, his bowed shoulders tensing as the tension escalates"

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 0 
- T04: 2 ██
- T05: 1 █
- T06: 2 ██
- T07: 2 ██
- T08: 0 
- T09: 0 
- T10: 0 
- T11: 0 
- T12: 0 
- T13: 1 █
- T14: 0 
- T15: 2 ██
- T16: 1 █
- T17: 1 █
- T18: 2 ██
- T19: 2 ██
- T20: 1 █
- T21: 3 ███
- T22: 2 ██
- T23: 3 ███
- T24: 1 █
- T25: 2 ██
- T26: 3 ███
- T27: 0 
- T28: 0 
- T29: 1 █
- T30: 0 
- Storms: [[6, 7], [18, 19], [21, 22, 23], [25, 26]]
- Calms: [[1, 2, 3], [8, 9, 10, 11, 12], [27, 28]]

### C-8 hook payoff

- Engaged threads (5): danielle_kidd_suspicion, diaz_confrontation, esparta_aragon_confrontation, madison_mckay_scrutiny, pump_housing_failure
- Resolved (2): diaz_confrontation, pump_housing_failure
- Faded (1): danielle_kidd_suspicion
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
| location_description_consistency | 12 |
| extraction_retry_rates | 2 |
| arc_goal_updates | 0 |
| arc_resolution_validity | 0 |
| arc_resolve_lifecycle | 0 |
| beat_candidates_present | 0 |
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
