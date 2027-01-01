# Scorecard — 0939_zombie-survival_30t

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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 4 of 4 dramatic actions traced (100.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/1 struggles (100.0%); pushback 1/1 easy streaks (100.0%); 4 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 3 of 4 threads touched again (75.0%); mean 1.03 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 1 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 1 storms, 2 calms, longest flat stretch 11, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 0 resolved, 0 faded, payoff 0.0%; 2 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 15: traced=True, latency 1 — judge quote: "Anel Rascón does not move to assist you; she simply shifts her weight, her clinical gaze remaining detached even as you struggle to find purchase."
- Turn 16: traced=True, latency 1 — judge quote: "Michael Atkinson seizes this moment of total vulnerability, his heavy, bark-skinned limbs lunging with predatory intent toward your exposed throat."
- Turn 17: traced=True, latency 1 — judge quote: "Recognizing the immediate danger to your throat, Nicole King reaches out a hand"
- Turn 18: traced=True, latency 1 — judge quote: "Anel Rascón steps closer, her translucent skin catching the dim light as she watches your failed escape with a detached, clinical interest."

### C-3 relief and pushback

- struggle turns [14, 15, 16, 17, 18, 19, 20, 21], window [22, 23]: relief=yes via difficulty lowered
- easy_streak turns [6, 7, 8, 9, 10, 11], window [12, 13]: pushback=yes via judge — judge quote: "It is a pursuit, Wayfinder, but not one that cares for your survival"
- Forced exits while progressing: turn 2 (success), turn 22 (partial), turn 27 (success), turn 28 (success)

### C-4 convergence

- Created threads (4): hollow_confrontation, jacqueline_briggs_encounter, joshua_reed_confrontation, perimeter_encounter
- Touched again (3): hollow_confrontation, jacqueline_briggs_encounter, perimeter_encounter

### C-5 consistency

- Daniel Carr at turn 6: consistent — judge quote: "struggling to find his voice amidst the crowd"
- Hallshire Crowd at turn 10: CONTRADICTION — judge quote: "A dense throng of merchants and laborers, eyes darting nervously toward the perimeter walls, exchanging fearful glances."
- Hallshire Crowd at turn 26: consistent — judge quote: "positioning your back to the encroaching shadows"
- Bruce Hodges at turn 2: consistent — judge quote: "aggressively gesturing at a scale"
- Mckenzie Parker at turn 3: consistent — judge quote: "eyes fixed on the perimeter walls, steps closer to the fountain, her expression hardening as she ignores your presence to stare at the parchment in Daniel Carr's hands."
- Deanna Young at turn 8: consistent — judge quote: "She is a vocal member of the community who actively works to direct attention toward important news."

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 0 
- T04: 0 
- T05: 0 
- T06: 0 
- T07: 0 
- T08: 0 
- T09: 0 
- T10: 0 
- T11: 0 
- T12: 2 ██
- T13: 0 
- T14: 1 █
- T15: 3 ███
- T16: 2 ██
- T17: 2 ██
- T18: 3 ███
- T19: 1 █
- T20: 1 █
- T21: 1 █
- T22: 0 
- T23: 2 ██
- T24: 0 
- T25: 0 
- T26: 0 
- T27: 0 
- T28: 0 
- T29: 0 
- T30: 1 █
- Storms: [[15, 16, 17, 18]]
- Calms: [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [24, 25, 26, 27, 28, 29]]
- Flat stretches (first turn, last turn, score): [(1, 11, 0)]

### C-8 hook payoff

- Engaged threads (3): hollow_confrontation, jacqueline_briggs_encounter, perimeter_encounter
- Resolved (0): none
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
| extraction_retry_rates | 0 |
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
