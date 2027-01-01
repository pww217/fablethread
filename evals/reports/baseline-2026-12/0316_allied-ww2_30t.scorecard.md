# Scorecard — 0316_allied-ww2_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | allied-ww2 |
| Persona | aggressive |
| Turns completed | 30 of 30 |
| Git commit | eddc1c9a |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 20 of 21 dramatic actions traced (95.2%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 4/4 struggles (100.0%); pushback 1/2 easy streaks (50.0%); 7 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 6 of 7 threads touched again (85.7%); mean 1.40 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 6 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 4 storms, 1 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 0 resolved, 2 faded, payoff 33.3%; 6 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 1: traced=True, latency 1 — judge quote: "François Moulin does not recoil; he merely tightens his grip on the edge of the table, his eyes narrowing with a cold, proprietary stillness."
- Turn 2: traced=True, latency 1 — judge quote: "Charles Costa flinches under your scrutiny"
- Turn 6: traced=True, latency 1 — judge quote: "The threat of a formal report strikes a chord of hesitation in Luciano Hermighausen"
- Turn 7: traced=True, latency 1 — judge quote: "The men huddled in the shade scramble back from your sudden, aggressive presence."
- Turn 8: traced=True, latency 1 — judge quote: "Luciano Hermighausen freezes, his cold stoicism breaking into a visible tremor at the prospect of such scrutiny"
- Turn 9: traced=True, latency 1 — judge quote: "Two men are hauling crates near the loading bay, but they freeze as you storm past."
- Turn 10: traced=True, latency 1 — judge quote: "Simon Shepherd recoils from the sudden violence of your movement"
- Turn 11: traced=True, latency 1 — judge quote: "Simon Shepherd shrinks away, his eyes wide with the fear that your outburst will bring the weight of military discipline down upon his work."
- Turn 12: traced=True, latency 1 — judge quote: "You jerk Jesse Castro toward you, but your aggression triggers a visible recoil in his eyes rather than the cooperation you demand."
- Turn 13: traced=True, latency 1 — judge quote: "He reaches out, not to take the papers, but to firmly catch your wrist, his grip a crushing reminder of his physical dominance."
- Turn 15: traced=True, latency 1 — judge quote: "Łukasz Reiter does not flinch at your command; instead, his eyes narrow, fixing on the ledger with a cold, transactional hardness. He reaches out, not to push you away, but to firmly grip the edge of the book, his fingers steady against your knuckles."
- Turn 17: traced=True, latency 1 — judge quote: "Łukasz Reiter does not flinch; instead, his face darkens, his expression hardening into a mask of cold, professional defiance that shuts down your momentum."
- Turn 18: traced=True, latency 1 — judge quote: "Гедеон Зиновьеva recoils from your shadow, her eyes wide with a sudden, sharp terror"
- Turn 19: traced=True, latency 1 — judge quote: "He steps forward, closing the gap you created, his shadow engulfing the desk."
- Turn 22: traced=True, latency 2 — judge quote: "Simon Barnes trembles in your grip, his eyes wide and frantic"
- Turn 24: traced=True, latency 1 — judge quote: "You shove Simon Barnes aside, leaving him to stumble against a stack of empty crates"
- Turn 25: traced=True, latency 1 — judge quote: "a sudden, sharp shove from Natan Wyrwich sent you stumbling sideways"
- Turn 27: traced=True, latency 1 — judge quote: "Natan Wyrwich recoils slightly, his clinical composure fracturing as he realizes your pursuit of the theft has bypassed his ability to suppress it."
- Turn 28: traced=True, latency 1 — judge quote: "Mathew Ross flinches, his sunken eyes darting toward the heavy crate where his papers now lie."
- Turn 29: traced=True, latency 1 — judge quote: "Mathew Ross shrieks, his twitching hands clawing at your sleeve as he recoils from your snarl. He lunges toward a heavy leather satchel"
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [1, 2], window [3, 4]: relief=yes via judge — judge quote: "The wounded are being moved through the old quarry paths instead"
- struggle turns [12, 13, 14], window [15, 16]: relief=yes via judge — judge quote: "He lets go of the ledger, stepping aside just enough to permit your passage"
- struggle turns [18, 19, 20], window [21, 22]: relief=yes via judge — judge quote: "You head toward the supply depot, knowing that if the records are being scrubbed here, the physical intake of goods is where the next truth will be found."
- struggle turns [26, 27], window [28, 29]: relief=yes via judge — judge quote: "Carl-Heinz Wulf turns away from your confrontation, his attention captured by the new arrival. He gestures for Natan Wyrwich to attend to the matter, leaving you alone with your captive."
- easy_streak turns [7, 8, 9], window [10, 11]: pushback=yes via judge — judge quote: "He moves to intercept your path, his presence blocking the route to the quartermaster's office."
- easy_streak turns [28, 29, 30], window []: pushback=no
- Forced exits while progressing: turn 3 (success), turn 5 (success), turn 9 (success), turn 11 (success), turn 15 (success), turn 21 (success), turn 28 (success)

### C-4 convergence

- Created threads (7): grain_manifest_discrepancy, quarry_path_disruption, railhead_transfer_interference, registry_obstruction, supply_depot_diversion, unrecorded_casualties_investigation, unrecorded_cellar_stock
- Touched again (6): grain_manifest_discrepancy, quarry_path_disruption, registry_obstruction, supply_depot_diversion, unrecorded_casualties_investigation, unrecorded_cellar_stock

### C-5 consistency

- Franois Moulin at turn 3: CONTRADICTION
- Charles Costa at turn 4: CONTRADICTION — judge quote: "leaving him frozen in the dirt"
- Charles Costa at turn 29: CONTRADICTION
- Charles Costa at turn 30: CONTRADICTION
- Albert Davis at turn 5: consistent — judge quote: "Albert Davis shrinks back behind you, his face pale as he watches the tension escalate, terrified that your interference will bring the battalion's wrath down upon them all."
- Ulf Mchlichen at turn 10: CONTRADICTION
- Joshua Hill at turn 6: consistent — judge quote: "Joshua Hill wheezes under your hand, his eyes wide with a primal fear that his struggle is being eclipsed by your paper crusade."
- Joshua Hill at turn 30: CONTRADICTION — judge quote: "appears physically spent. A casualty of the recent shelling who seems resigned to his fate."

### C-7 rhythm

- T01: 2 ██
- T02: 2 ██
- T03: 0 
- T04: 0 
- T05: 0 
- T06: 2 ██
- T07: 1 █
- T08: 1 █
- T09: 1 █
- T10: 2 ██
- T11: 1 █
- T12: 2 ██
- T13: 3 ███
- T14: 1 █
- T15: 1 █
- T16: 2 ██
- T17: 1 █
- T18: 2 ██
- T19: 2 ██
- T20: 2 ██
- T21: 0 
- T22: 3 ███
- T23: 0 
- T24: 1 █
- T25: 1 █
- T26: 2 ██
- T27: 2 ██
- T28: 1 █
- T29: 1 █
- T30: 1 █
- Storms: [[1, 2], [12, 13], [18, 19, 20], [26, 27]]
- Calms: [[3, 4, 5]]

### C-8 hook payoff

- Engaged threads (6): grain_manifest_discrepancy, quarry_path_disruption, registry_obstruction, supply_depot_diversion, unrecorded_casualties_investigation, unrecorded_cellar_stock
- Resolved (0): none
- Faded (2): quarry_path_disruption, registry_obstruction
- Open at end of run: 6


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
| extraction_retry_rates | 5 |
| thread_urgency_decay | 1 |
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
| location_description_consistency | 0 |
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
| turns_in_phase_counter | 0 |
| world_state_facts | 0 |
| world_state_ttl | 0 |
