# Scorecard — 0345_space-western_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | space-western |
| Persona | speedrunner |
| Turns completed | 30 of 30 |
| Git commit | 4f6125ee |
| Server address | http://10.75.100.50:8000/v1 |
| Model | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq |
| World step ran | yes |
| Judge | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq @ http://10.75.100.50:8000/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 13 of 13 dramatic actions traced (100.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 2/2 struggles (100.0%); pushback not measured (no easy streaks); 6 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 8 of 9 threads touched again (88.9%); mean 1.30 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 2 storms, 3 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 5 resolved, 0 faded, payoff 62.5%; 2 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 6: traced=True, latency 1 — judge quote: "The Coalition Guards, sensing the chaos and fearing the sudden, violent motion, lose their tight formation and stumble back toward the bay wall."
- Turn 7: traced=True, latency 1 — judge quote: "She scrambles through the debris, her hands trembling as she snatches up the Emergency Ration Pack and lunges toward you, her eyes fixed on the buckling bulkhead."
- Turn 8: traced=True, latency 1 — judge quote: "Esperanza Ureña reacts instantly to your command, her hands flying across the control console as she dumps the remaining fuel into the stabilizer coils."
- Turn 9: traced=True, latency 1 — judge quote: "Amanda Gray yells, her eyes wide with alarm as the ship's nose veers off-course, missing the intended docking bay latch by several meters."
- Turn 10: traced=True, latency 2 — judge quote: "Amanda Gray looks up from the console, her hair matted with sweat, and nods once before you push through the heavy, vibrating bulkhead."
- Turn 11: traced=True, latency 1 — judge quote: "Amanda Gray looks up from the console, her hair matted with sweat, and nods once before you push through the heavy, vibrating bulkhead."
- Turn 12: traced=True, latency 1 — judge quote: "Jos Collazo, a lean pilot with eyes like flint, snaps her hands to the targeting arrays, her movements fluid and certain."
- Turn 16: traced=True, latency 1 — judge quote: "Xiulan Chen's fingers dance across the console, her hands trembling as she fights to lock onto the flagship's frequency"
- Turn 17: traced=True, latency 1 — judge quote: "José Carlos Tamayo's face contorts, his eyes darting toward his own command deck as if searching for a way to escape your ultimatum. He hesitates, the silence stretching until the proximity alarms scream, and then he sputters, "Fine! You want a deal? You take the cargo, but you hand over your remaining credits to the local council as a tithe—a tax for your survival.""
- Turn 18: traced=True, latency 1 — judge quote: "Xiulan Chen lets out a sharp, terrified gasp, her eyes widening in pure alarm as the reactor heat-readings spike into the red"
- Turn 19: traced=True, latency 1 — judge quote: "Xiulan Chen stares at the console, her hands trembling so violently she can barely tap the long-range comms array"
- Turn 20: traced=True, latency 1 — judge quote: "Xiulan Chen stares at the screaming, uneven drone of the reactor, her hands trembling so violently that her fingers slip repeatedly across the control interface."
- Turn 22: traced=True, latency 2 — judge quote: "Xiulan Chen's hands fly back to the console, her fingers finding a rhythmic, clear frequency that cuts through the previous static, her eyes widening as she locks onto the incoming data stream."

### C-3 relief and pushback

- struggle turns [5, 6, 7], window [8, 9]: relief=yes via difficulty lowered
- struggle turns [19, 20, 21], window [22, 23]: relief=yes via difficulty lowered
- Forced exits while progressing: turn 3 (success), turn 9 (success), turn 14 (partial), turn 16 (success), turn 24 (success), turn 28 (partial)

### C-4 convergence

- Created threads (9): blockade_confrontation_imminent, coalition_fleet_arrival, debris_field_navigation, docking_maneuver_failure, drifting_into_the_rim, interceptor_confrontation_imminent, new_contact_signal, reactor_instability_crisis, scavenger_encounter_approaching
- Touched again (8): blockade_confrontation_imminent, coalition_fleet_arrival, docking_maneuver_failure, drifting_into_the_rim, interceptor_confrontation_imminent, new_contact_signal, reactor_instability_crisis, scavenger_encounter_approaching

### C-5 consistency

- Fernando Guevara at turn 4: consistent — judge quote: "standing with military precision"
- The Archon at turn 10: CONTRADICTION
- The Archon at turn 20: CONTRADICTION — judge quote: "Rules the station with a practiced, detached hand."
- The Archon at turn 30: consistent — judge quote: "You demand a status report and a sweep of the long-range communications"
- Clemente Saldivar at turn 4: consistent — judge quote: "Clemente Saldivar's hands tremble violently against his silk robes as he watches your sudden retreat, his eyes darting toward the Archon in a desperate, silent plea for order."
- Mckenzie Parker at turn 3: consistent — judge quote: "Mckenzie Parker, a tall woman wearing the silvered uniform of a High Councilor, steps forward to join the official, her expression unreadable but her presence adding weight to the sudden tension."
- Esperanza Urea at turn 10: consistent — judge quote: "She spends her shifts managing the heavy machinery and docking procedures of the industrial sector."

### C-7 rhythm

- T01: 0 
- T02: 1 █
- T03: 0 
- T04: 0 
- T05: 1 █
- T06: 2 ██
- T07: 3 ███
- T08: 1 █
- T09: 1 █
- T10: 2 ██
- T11: 1 █
- T12: 1 █
- T13: 0 
- T14: 0 
- T15: 0 
- T16: 1 █
- T17: 1 █
- T18: 1 █
- T19: 3 ███
- T20: 2 ██
- T21: 1 █
- T22: 1 █
- T23: 1 █
- T24: 0 
- T25: 0 
- T26: 0 
- T27: 0 
- T28: 0 
- T29: 0 
- T30: 1 █
- Storms: [[6, 7], [19, 20]]
- Calms: [[3, 4], [13, 14, 15], [24, 25, 26, 27, 28, 29]]

### C-8 hook payoff

- Engaged threads (8): blockade_confrontation_imminent, coalition_fleet_arrival, docking_maneuver_failure, drifting_into_the_rim, interceptor_confrontation_imminent, new_contact_signal, reactor_instability_crisis, scavenger_encounter_approaching
- Resolved (5): blockade_confrontation_imminent, docking_maneuver_failure, drifting_into_the_rim, interceptor_confrontation_imminent, new_contact_signal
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
| extraction_retry_rates | 2 |
| ruling_reason_quality | 2 |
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
