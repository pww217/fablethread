# Scorecard — 0442_allied-ww2_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | allied-ww2 |
| Persona | aggressive |
| Turns completed | 30 of 30 |
| Git commit | 8e891f27 |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 27 of 28 dramatic actions traced (96.4%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/4 struggles (75.0%); pushback 1/1 easy streaks (100.0%); 2 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 3 of 4 threads touched again (75.0%); mean 1.20 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 5 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 4 storms, 0 calms, longest flat stretch 0, both occurred: no | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 1 resolved, 0 faded, payoff 33.3%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 1: traced=True, latency 1 — judge quote: "The sudden volume of your outburst causes the young soldier to jerk violently"
- Turn 2: traced=True, latency 1 — judge quote: "As you grab Steven Barnes by the shoulder, his violent trembling hitches into a sharp, choked sob"
- Turn 3: traced=True, latency 1 — judge quote: "Maciej Zegar does not flinch; instead, his scowl deepens into a mask of cold authority as he eyes your defiance."
- Turn 5: traced=True, latency 1 — judge quote: "Morton stiffens, his flinty expression fracturing as you force your way around his shoulder into the dim light of the tent."
- Turn 6: traced=True, latency 1 — judge quote: "François Moulin watches you depart, his jaw tightening in a silent, visible dread"
- Turn 7: traced=True, latency 1 — judge quote: "the impact jarring Sébastien Faure's frame and forcing him to meet your gaze"
- Turn 8: traced=True, latency 2 — judge quote: "The branch snagged by your rope snaps under the pressure of the tilting cart, and the line whips through your fingers"
- Turn 9: traced=True, latency 1 — judge quote: "The branch snagged by your rope snaps under the pressure of the tilting cart, and the line whips through your fingers"
- Turn 10: traced=True, latency 2 — judge quote: "Startled by your aggression, Duncan West stumbles back and heaves the crate toward the ridge"
- Turn 11: traced=True, latency 1 — judge quote: "Startled by your aggression, Duncan West stumbles back and heaves the crate toward the ridge"
- Turn 12: traced=True, latency 1 — judge quote: "Duncan West, seeing you brandish your M3 Trench Knife near the edge, lets out a choked sob and abandons his crate to scramble toward your position."
- Turn 13: traced=True, latency 1 — judge quote: "He stumbles backward toward the ridge, his breath hitching as you shove him away from the water's edge."
- Turn 14: traced=True, latency 1 — judge quote: "You shove Duncan West's trembling hands from your waist and redirect him toward the rope. He fumbles with the sodden coil"
- Turn 15: traced=True, latency 1 — judge quote: "Damian Henck, a stocky man with a heavy brow and grease-stained fatigues, lunges toward the bank to seize the loose end of the line."
- Turn 16: traced=True, latency 1 — judge quote: "Damian Henck lunges forward, his face pale with the dread of losing his grip on the line"
- Turn 17: traced=True, latency 1 — judge quote: "he recoils from your grip"
- Turn 18: traced=True, latency 1 — judge quote: "Vincent recoils, blinded and cursing"
- Turn 19: traced=True, latency 2 — judge quote: "You shove him toward the higher ground, forcing him to heave the box away from the churning edge."
- Turn 20: traced=True, latency 1 — judge quote: "You shove him toward the higher ground, forcing him to heave the box away from the churning edge."
- Turn 21: traced=True, latency 1 — judge quote: "Reza Wilms shrieks, his wide eyes reflecting a terror that goes beyond the river, as you both slide toward the churning edge."
- Turn 22: traced=True, latency 1 — judge quote: "The man’s panicked shrieks cut through the roar of the river as you wrench yourself free from his grasp"
- Turn 23: traced=True, latency 2 — judge quote: "He collapses back into the mud against your pull"
- Turn 24: traced=True, latency 1 — judge quote: "He collapses back into the mud against your pull"
- Turn 25: traced=True, latency 1 — judge quote: "The sudden movement triggers a frantic spasm in Nikolaos Wernecke"
- Turn 26: traced=True, latency 1 — judge quote: "As his rifle barrel dips toward the mud, you drive the point of your M3 Trench Knife upward with lethal precision, the blade catching him beneath the ribs."
- Turn 27: traced=True, latency 2 — judge quote: "Nikolaos Wernecke shrieks in response to the movement"
- Turn 29: traced=True, latency 1 — judge quote: "He stumbles, his terrified scream dying into a choked sob as you shove him toward the center of the group."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [1, 2, 3, 4, 5], window [6, 7]: relief=yes via difficulty lowered
- struggle turns [18, 19, 20], window [21, 22]: relief=no
- struggle turns [24, 25, 26], window [27, 28]: relief=yes via difficulty lowered
- struggle turns [28, 29], window [30]: relief=yes via difficulty lowered
- easy_streak turns [6, 7, 8, 9], window [10, 11]: pushback=yes via judge — judge quote: "the mud beneath your feet liquefies"
- Forced exits while progressing: turn 17 (partial), turn 23 (partial)

### C-4 convergence

- Created threads (4): approaching_infantry, retreating_soldiers_panic, river_crossing_emergency, unidentified_soldier_confrontation
- Touched again (3): approaching_infantry, retreating_soldiers_panic, river_crossing_emergency

### C-5 consistency

- Franois Moulin at turn 7: consistent — judge quote: "Maintaining order and discipline within the unit."
- Maciej Zegar at turn 6: CONTRADICTION — judge quote: "I have business with him that doesn't involve your permission or Zegar's posturing."
- John Carpenter at turn 4: consistent — judge quote: "John Carpenter steps forward, his face pale. "Sergeant, please. The Captain is in a foul mood today.""
- Stout Man at turn 11: CONTRADICTION
- Stout Man at turn 20: CONTRADICTION — judge quote: "Moves with purpose to intercept intruders."
- Stout Man at turn 26: consistent — judge quote: "Moves with purpose to intercept intruders."
- Robert Morton at turn 7: CONTRADICTION — judge quote: "You cast a searing look toward the command tent, eyes burning with a challenge that ignores Robert Morton entirely."
- Robert Morton at turn 16: CONTRADICTION

### C-7 rhythm

- T01: 2 ██
- T02: 2 ██
- T03: 3 ███
- T04: 2 ██
- T05: 3 ███
- T06: 1 █
- T07: 1 █
- T08: 1 █
- T09: 1 █
- T10: 1 █
- T11: 2 ██
- T12: 1 █
- T13: 3 ███
- T14: 1 █
- T15: 3 ███
- T16: 1 █
- T17: 1 █
- T18: 2 ██
- T19: 3 ███
- T20: 2 ██
- T21: 1 █
- T22: 3 ███
- T23: 1 █
- T24: 2 ██
- T25: 3 ███
- T26: 3 ███
- T27: 1 █
- T28: 2 ██
- T29: 2 ██
- T30: 1 █
- Storms: [[1, 2, 3, 4, 5], [18, 19, 20], [24, 25, 26], [28, 29]]

### C-8 hook payoff

- Engaged threads (3): approaching_infantry, retreating_soldiers_panic, river_crossing_emergency
- Resolved (1): river_crossing_emergency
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
| extraction_retry_rates | 1 |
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
| thread_urgency_decay | 0 |
| turns_in_phase_counter | 0 |
| world_state_facts | 0 |
| world_state_ttl | 0 |
