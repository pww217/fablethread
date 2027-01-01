# Scorecard — 0415_allied-ww2_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | allied-ww2 |
| Persona | aggressive |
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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 27 of 28 dramatic actions traced (96.4%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/3 struggles (33.3%); pushback 1/1 easy streaks (100.0%); 7 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 10 of 11 threads touched again (90.9%); mean 1.27 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 6 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 3 storms, 0 calms, longest flat stretch 0, both occurred: no | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 2 resolved, 5 faded, payoff 70.0%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 1: traced=True, latency 2 — judge quote: "Albert Davis stops short, his face pale under the brim of his helmet as he stares at your hand on the knife."
- Turn 2: traced=True, latency 1 — judge quote: "Albert Davis stops short, his face pale under the brim of his helmet as he stares at your hand on the knife."
- Turn 3: traced=True, latency 1 — judge quote: "He does not flinch or offer a confession; instead, his gaze remains steady and cold, meeting your aggression with a clinical detachment"
- Turn 4: traced=True, latency 1 — judge quote: "his jaw tightens as you accuse him of complicity"
- Turn 5: traced=True, latency 1 — judge quote: "François Moulin says, his voice cutting through your growl with a chilling, clinical calm. He stands up, brushing mud from his sleeves, and gestures toward the dark mouth of the dugout behind him."
- Turn 6: traced=True, latency 1 — judge quote: "Luciano Hermighausen cough"
- Turn 7: traced=True, latency 2 — judge quote: "Bartek Łokietek, who does not move an inch to accommodate you."
- Turn 8: traced=True, latency 1 — judge quote: "Bartek Łokietek, who does not move an inch to accommodate you."
- Turn 9: traced=True, latency 1 — judge quote: "Anthony Owen drops his coil of rope and turns his back on the scene"
- Turn 10: traced=True, latency 1 — judge quote: "The sudden, violent command forces Anthony Owen to freeze"
- Turn 11: traced=True, latency 1 — judge quote: "Kay-Uwe Beckmann stiffens as you close the distance, his scowl deepening into a mask of pure resentment under your interrogation."
- Turn 13: traced=True, latency 1 — judge quote: "Two officers freeze mid-sentence, their expressions shifting from confusion to sharp irritation as you bellow your accusations."
- Turn 14: traced=True, latency 1 — judge quote: "Victor Grondin's jaw tightens, his flinty gaze locking onto yours as your accusation of a cover-up hangs in the air."
- Turn 15: traced=True, latency 1 — judge quote: "Denis Watkins stumbles back into the sludge"
- Turn 16: traced=True, latency 1 — judge quote: "He shrinks away from your gaze"
- Turn 17: traced=True, latency 1 — judge quote: "Isaiah Castillo recoils from your blade, his jaw twitching violently as he stares at the weapon."
- Turn 18: traced=True, latency 1 — judge quote: "He intercepts your path with two other men, his presence cutting off your access to the tents."
- Turn 19: traced=True, latency 1 — judge quote: "The calm mask on his face doesn't just slip; it shatters under the weight of your fury."
- Turn 20: traced=True, latency 1 — judge quote: "Zachary Roberts scrambles backward into the sludge"
- Turn 21: traced=True, latency 1 — judge quote: "drawing startled gasps from the subordinates"
- Turn 22: traced=True, latency 1 — judge quote: "your momentum forcing him to stumble aside into the mud"
- Turn 24: traced=True, latency 1 — judge quote: "You shove the blood-stained satchel into Adam Carr's chest, watching him stagger under the weight of the messenger's trauma."
- Turn 25: traced=True, latency 1 — judge quote: "he slowly lowers the serrated blade, the crimson droplets splashing into the mud as he complies."
- Turn 26: traced=True, latency 1 — judge quote: "Gilbert Fontaine stumbles backward, his boots skidding in the muck as he catches your warning."
- Turn 27: traced=True, latency 1 — judge quote: "You yank Gilbert Fontaine forward by his collar, forcing him to stare at the corpse before shoving him aside toward the treeline."
- Turn 28: traced=True, latency 1 — judge quote: "Marten Naser recoils from your looming shadow"
- Turn 29: traced=True, latency 1 — judge quote: "He moves with sudden, practiced speed to intercept your path toward the command hub, his hand clamping firmly onto your forearm to halt your advance."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [4, 5, 6, 7, 8, 9, 10], window [11, 12]: relief=yes via judge — judge quote: "Anthony Owen slowly lowers his head, the defiance draining out of him as he realizes the standoff has reached its breaking point. He turns back toward the deeper, unlit passages, gesturing with a trembling hand toward a stack of heavy, tarp-covered shapes tucked behind a support beam."
- struggle turns [17, 18, 19], window [20, 21]: relief=no
- struggle turns [29, 30], window []: relief=no
- easy_streak turns [22, 23, 24], window [25, 26]: pushback=yes via judge — judge quote: "He holds a long, serrated blade that drips with fresh crimson, and he turns toward you with a cold, clinical gaze."
- Forced exits while progressing: turn 11 (success), turn 12 (success), turn 15 (success), turn 22 (success), turn 24 (success), turn 25 (partial), turn 27 (partial)

### C-4 convergence

- Created threads (11): alcove_confrontation_castillo, command_confrontation, fontaine_witness_confrontation, logistics_architect_identification, logistics_officer_intervention, officer_enforcement_intervention, patrol_disappearance, perimeter_breach_threat, supply_alcove_incident, supply_tent_disruption, treeline_assassin_encounter
- Touched again (10): alcove_confrontation_castillo, command_confrontation, fontaine_witness_confrontation, logistics_officer_intervention, officer_enforcement_intervention, patrol_disappearance, perimeter_breach_threat, supply_alcove_incident, supply_tent_disruption, treeline_assassin_encounter

### C-5 consistency

- Franois Moulin at turn 6: consistent — judge quote: "his voice cutting through your growl with a chilling, clinical calm. He stands up, brushing mud from his sleeves"
- Arthur Adam at turn 2: CONTRADICTION — judge quote: "Moves with a heavy, cautious gait through the sludge."
- Arthur Adam at turn 21: CONTRADICTION
- Arthur Adam at turn 25: CONTRADICTION
- Charles Costa at turn 5: CONTRADICTION — judge quote: "You march toward Ulf Möchlichen, your finger stabbing the air toward his chest to deny him the comfort of his silence."
- Albert Davis at turn 3: CONTRADICTION — judge quote: "Motivation: Avoiding direct confrontation with superiors"
- Ulf Mchlichen at turn 5: CONTRADICTION

### C-7 rhythm

- T01: 1 █
- T02: 1 █
- T03: 1 █
- T04: 2 ██
- T05: 3 ███
- T06: 2 ██
- T07: 2 ██
- T08: 2 ██
- T09: 3 ███
- T10: 3 ███
- T11: 1 █
- T12: 0 
- T13: 2 ██
- T14: 1 █
- T15: 1 █
- T16: 1 █
- T17: 2 ██
- T18: 3 ███
- T19: 2 ██
- T20: 1 █
- T21: 2 ██
- T22: 1 █
- T23: 0 
- T24: 1 █
- T25: 1 █
- T26: 1 █
- T27: 1 █
- T28: 1 █
- T29: 3 ███
- T30: 2 ██
- Storms: [[4, 5, 6, 7, 8, 9, 10], [17, 18, 19], [29, 30]]

### C-8 hook payoff

- Engaged threads (10): alcove_confrontation_castillo, command_confrontation, fontaine_witness_confrontation, logistics_officer_intervention, officer_enforcement_intervention, patrol_disappearance, perimeter_breach_threat, supply_alcove_incident, supply_tent_disruption, treeline_assassin_encounter
- Resolved (2): fontaine_witness_confrontation, treeline_assassin_encounter
- Faded (5): alcove_confrontation_castillo, command_confrontation, logistics_officer_intervention, perimeter_breach_threat, supply_alcove_incident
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
| location_description_consistency | 3 |
| thread_culling | 1 |
| thread_urgency_decay | 1 |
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
| thread_lifecycle | 0 |
| thread_resolution_validity | 0 |
| turns_in_phase_counter | 0 |
| world_state_facts | 0 |
| world_state_ttl | 0 |
