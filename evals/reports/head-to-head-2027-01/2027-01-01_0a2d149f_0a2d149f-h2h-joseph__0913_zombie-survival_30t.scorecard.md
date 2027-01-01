# Scorecard — 0913_zombie-survival_30t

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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 19 of 21 dramatic actions traced (90.5%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/3 struggles (100.0%); pushback 1/1 easy streaks (100.0%); 4 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 3 of 5 threads touched again (60.0%); mean 1.47 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 3 storms, 1 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 1 resolved, 0 faded, payoff 33.3%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 5: traced=True, latency 2 — judge quote: "She spins toward you, her face a mask of terror as she stares past your arm toward the door."
- Turn 6: traced=True, latency 1 — judge quote: "She spins toward you, her face a mask of terror as she stares past your arm toward the door."
- Turn 7: traced=True, latency 1 — judge quote: "Ricky Short trembles in your grasp, his breath coming in shallow, jagged gasps as he stares at the blade. "The spire... the tall one by the ridge!" he chokes out"
- Turn 8: traced=True, latency 1 — judge quote: "Ricky Short collapses into a heap of trembling limbs"
- Turn 10: traced=True, latency 1 — judge quote: "she collapses heavily against the stone instead of climbing"
- Turn 11: traced=True, latency 1 — judge quote: "Michael Miller flinches, his wide-eyed terror breaking for a fleeting second as the sound pulls him from his stupor"
- Turn 12: traced=True, latency 1 — judge quote: "Charlotte Griffin lunges forward to seize Miriam's hand"
- Turn 13: traced=True, latency 2 — judge quote: "Michael Miller, colliding with his frozen frame and forcing him backward into the shadows"
- Turn 14: traced=True, latency 1 — judge quote: "Michael Miller, colliding with his frozen frame and forcing him backward into the shadows"
- Turn 15: traced=True, latency 1 — judge quote: "Matthew Bentley lunges toward you, his eyes wide with terror as he tries to grab your sleeve to pull you back toward the light."
- Turn 16: traced=True, latency 1 — judge quote: "his frantic grip on your sleeve drags you off balance"
- Turn 17: traced=True, latency 1 — judge quote: "Matthew Bentley seizes your arm, his wide eyes fixed on the sky through the cave mouth; he screams that the growth knows where we hide, his terror fueling a desperate, useless struggle to pull you toward the light rather than the safety of the deep."
- Turn 18: traced=True, latency 1 — judge quote: "Matthew Bentley lunges toward you, his hands shaking violently as he shrieks that the growth is hunting us."
- Turn 19: traced=True, latency 1 — judge quote: "Mary Rodriguez screams as you lunge, her body sliding through the dirt as you force her toward the opening."
- Turn 20: traced=False — judge quote: "(no quote)"
- Turn 22: traced=True, latency 1 — judge quote: "Cody Martinez, his eyes wide and skin mottled with violet bruises, scrambles toward the light"
- Turn 24: traced=True, latency 1 — judge quote: "he shrieks and rolls away"
- Turn 25: traced=True, latency 1 — judge quote: "Cody Martinez lunges forward with his rusted scrap metal, his movements erratic and violent."
- Turn 27: traced=True, latency 1 — judge quote: "Madison Mckay suddenly reaches out, her fingers digging into your forearm with surprising strength."
- Turn 29: traced=True, latency 1 — judge quote: "Giacinto Gotti screams, his eyes fixed on the hardening shapes that threaten to entomb the motionless Kyle Thompson."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [13, 14, 15], window [16, 17]: relief=yes via judge — judge quote: "The tunnels beneath us—they're still clear!"
- struggle turns [17, 18, 19, 20, 21, 22], window [23, 24]: relief=yes via judge — judge quote: "Cody lunges forward with his rusted scrap metal, not to attack you, but to strike at the source of the noise, leaving you exposed and stumbling in the sudden, violent surge of sound."
- struggle turns [24, 25, 26, 27, 28], window [29, 30]: relief=yes via difficulty lowered
- easy_streak turns [7, 8, 9, 10], window [11, 12]: pushback=yes via judge — judge quote: "your fingers slip against her sweat-slicked skin and she collapses heavily against the stone instead of climbing"
- Forced exits while progressing: turn 5 (success), turn 7 (success), turn 10 (success), turn 12 (partial)

### C-4 convergence

- Created threads (5): bloom_aggression, cavern_retreat, fissure_descent, fissure_encounters, perimeter_breach
- Touched again (3): bloom_aggression, fissure_encounters, perimeter_breach

### C-5 consistency

- Daniel Carr at turn 3: CONTRADICTION
- Antonio Herrera at turn 3: CONTRADICTION
- Russell Fitzgerald at turn 5: consistent — judge quote: "seeking to break the transmission's hold"
- Alexis Monroe at turn 7: consistent — judge quote: "her obsession with technical order rendering her blind to the physical slaughter unfolding outside"
- Pamela Walker at turn 6: consistent — judge quote: "her eyes fixed on the red-lining meters with an unyielding, flinty stare that refuses to yield to your alarm."

### C-7 rhythm

- T01: 1 █
- T02: 0 
- T03: 0 
- T04: 1 █
- T05: 1 █
- T06: 2 ██
- T07: 1 █
- T08: 1 █
- T09: 0 
- T10: 1 █
- T11: 2 ██
- T12: 1 █
- T13: 3 ███
- T14: 2 ██
- T15: 3 ███
- T16: 1 █
- T17: 2 ██
- T18: 2 ██
- T19: 3 ███
- T20: 3 ███
- T21: 1 █
- T22: 3 ███
- T23: 0 
- T24: 3 ███
- T25: 2 ██
- T26: 2 ██
- T27: 3 ███
- T28: 2 ██
- T29: 1 █
- T30: 1 █
- Storms: [[13, 14, 15], [17, 18, 19, 20], [24, 25, 26, 27, 28]]
- Calms: [[2, 3]]

### C-8 hook payoff

- Engaged threads (3): bloom_aggression, fissure_encounters, perimeter_breach
- Resolved (1): perimeter_breach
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
