# Scorecard — 0950_zombie-survival_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | zombie-survival |
| Persona | cautious |
| Turns completed | 30 of 30 |
| Git commit | 0a2d149f |
| Server address | http://10.75.100.50:8000/v1 |
| Model | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq |
| World step ran | yes |
| Judge | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq @ http://10.75.100.50:8000/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 5 of 5 dramatic actions traced (100.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 2/3 struggles (66.7%); pushback 2/3 easy streaks (66.7%); 5 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 2 of 9 threads touched again (22.2%); mean 1.00 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 1 contradictions in 4 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 0 storms, 5 calms, longest flat stretch 0, both occurred: no | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 1 resolved, 1 faded, payoff 100.0%; 2 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 10: traced=True, latency 1 — judge quote: "your sweep of the saber forces Kenneth Harris back"
- Turn 22: traced=True, latency 1 — judge quote: "The sudden, violent lurch of the soil sends the entire group stumbling toward the edge of the treeline, forced to scramble away from the center of the clearing as the very earth begins to part."
- Turn 24: traced=True, latency 2 — judge quote: "Michael Franco gasps, his eyes widening in fresh terror as your grip pulls him upright"
- Turn 27: traced=True, latency 1 — judge quote: "Anthony Parsons recoils from your gaze, his breathing coming in shallow, jagged bursts as he stares at your blade, momentarily tethered to the present by your intensity."
- Turn 28: traced=True, latency 2 — judge quote: "Marissa Pratt suddenly lunges into the fray, her eyes wide with a terror that mirrors Jenna Kirby's desperation."

### C-3 relief and pushback

- struggle turns [12, 13], window [14, 15]: relief=yes via difficulty lowered
- struggle turns [18, 19, 20], window [21, 22]: relief=no
- struggle turns [23, 24], window [25, 26]: relief=yes via difficulty lowered
- easy_streak turns [1, 2, 3], window [4, 5]: pushback=yes via judge — judge quote: "The sudden movement causes your footing to slip on the slick, fungal-choked earth, leaving your posture precarious and open."
- easy_streak turns [7, 8, 9], window [10, 11]: pushback=yes via judge — judge quote: "the ground heaves with a sudden, violent spasm that throws your aim wide"
- easy_streak turns [25, 26, 27, 28, 29, 30], window []: pushback=no
- Forced exits while progressing: turn 2 (success), turn 7 (success), turn 17 (success), turn 25 (success), turn 30 (success)

### C-4 convergence

- Created threads (9): adalberto_gallegos_arrival, ancient_vellum_discovery, april_watson_arrival, michael_franco_encounter, mycelium_tunnel_descent, new_encounter_clearing, new_encounter_thicket, samantha_cook_arrival, unburied_emergence
- Touched again (2): ancient_vellum_discovery, new_encounter_clearing

### C-5 consistency

- Daniel Carr at turn 8: consistent — judge quote: "his unblinking eyes fixed on the dirt as if he alone can see the symmetry being lost to the chaos"
- Benito Muro at turn 8: CONTRADICTION
- Mario Jones at turn 8: consistent — judge quote: "Mario Jones ignores the chaos to lunge headlong into the light, his body a frantic blur of muscle as he chases the unfolding biological phenomenon."
- Tabitha McBride at turn 6: consistent — judge quote: "her attention easily diverted by any sudden change in her environment."

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 0 
- T04: 1 █
- T05: 0 
- T06: 1 █
- T07: 0 
- T08: 0 
- T09: 0 
- T10: 2 ██
- T11: 0 
- T12: 1 █
- T13: 1 █
- T14: 0 
- T15: 0 
- T16: 0 
- T17: 0 
- T18: 2 ██
- T19: 1 █
- T20: 1 █
- T21: 0 
- T22: 1 █
- T23: 1 █
- T24: 2 ██
- T25: 0 
- T26: 0 
- T27: 1 █
- T28: 1 █
- T29: 0 
- T30: 0 
- Calms: [[1, 2, 3], [7, 8, 9], [14, 15, 16, 17], [25, 26], [29, 30]]

### C-8 hook payoff

- Engaged threads (2): ancient_vellum_discovery, new_encounter_clearing
- Resolved (1): new_encounter_clearing
- Faded (1): ancient_vellum_discovery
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
