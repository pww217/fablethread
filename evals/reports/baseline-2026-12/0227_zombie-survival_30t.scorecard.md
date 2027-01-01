# Scorecard — 0227_zombie-survival_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | zombie-survival |
| Persona | cautious |
| Turns completed | 30 of 30 |
| Git commit | a8565eab |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 18 of 20 dramatic actions traced (90.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/2 struggles (50.0%); pushback 2/2 easy streaks (100.0%); 4 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 6 of 6 threads touched again (100.0%); mean 1.23 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 1 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 2 storms, 2 calms, longest flat stretch 9, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 0 resolved, 1 faded, payoff 16.7%; 4 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 9: traced=True, latency 1 — judge quote: "He twists violently, his frantic struggle sending you both tumbling into the dark, oily residue near the granary."
- Turn 10: traced=True, latency 1 — judge quote: "Raquel Blanco halts her advance, her eyes narrowing as she weighs your sudden command against the growing disorder."
- Turn 11: traced=True, latency 1 — judge quote: "Logan Hicks lunges for the torch mounted on the granary wall, his face tight with the need to comply."
- Turn 12: traced=True, latency 2 — judge quote: "Melvin Thomas recoils from your grip"
- Turn 14: traced=True, latency 1 — judge quote: "Carolina Garza snaps out of her paralysis, her scarred jaw tightening as she snatches the crate and retreats toward the well. Melvin Thomas whimpers, his eyes fixed on the white cords, but he begins fumbling with the door as ordered."
- Turn 15: traced=True, latency 1 — judge quote: "Elizabeth Sutton drops her crate of bandages, her face pale with the terror of the mycelium encroaching on the living quarters, but she snatches a heavy shovel from a nearby tool pile as ordered."
- Turn 16: traced=True, latency 1 — judge quote: "He stumbles forward, his eyes darting toward the cistern with a frantic, desperate hunger to warn the others, but he collapses into the circle of light as you pivot."
- Turn 17: traced=True, latency 1 — judge quote: "Cynthia Morgan screams as he watches the cistern's edge buckle"
- Turn 18: traced=True, latency 1 — judge quote: "He catches the iron with a grunt"
- Turn 20: traced=True, latency 1 — judge quote: "Donna Hernandez snaps her gaze from the disturbed earth to your face"
- Turn 21: traced=True, latency 1 — judge quote: "Jennifer Chaney nods grimly and retreats toward the tool shed"
- Turn 22: traced=True, latency 1 — judge quote: "Donna Hernandez fumbles with the wick, her hands shaking too violently to steady the light."
- Turn 23: traced=True, latency 1 — judge quote: "Daro Guerra recoils from your sudden authority"
- Turn 24: traced=True, latency 1 — judge quote: "Adán Villarreal scrambles to obey, his hands shaking as he grips the heavy timber you grab to help him wedge it against the gap."
- Turn 25: traced=False — judge quote: "(no quote)"
- Turn 26: traced=True, latency 2 — judge quote: "The sharp directive strikes her, and her suspicious gaze breaks; she begins a rapid, uncoordinated descent toward the granary"
- Turn 27: traced=True, latency 1 — judge quote: "The sharp directive strikes her, and her suspicious gaze breaks; she begins a rapid, uncoordinated descent toward the granary"
- Turn 28: traced=True, latency 2 — judge quote: "He flinches, his paralysis breaking just as you wrench him upward by his collar"
- Turn 29: traced=True, latency 1 — judge quote: "He flinches, his paralysis breaking just as you wrench him upward by his collar"
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [9, 10, 11, 12, 13, 14], window [15, 16]: relief=yes via judge — judge quote: "Carolina Garza snaps out of her paralysis, her scarred jaw tightening as she snatches the crate and retreats toward the well. Melvin Thomas whimpers, his eyes fixed on the white cords, but he begins fumbling with the door as ordered."
- struggle turns [29, 30], window []: relief=no
- easy_streak turns [19, 20, 21, 22, 23, 24], window [25, 26]: pushback=yes via judge — judge quote: "A thick filament lashes out from the breach, snaking around your ankle and pulling with a sickening, rhythmic force."
- easy_streak turns [26, 27, 28], window [29, 30]: pushback=yes via judge — judge quote: "The gate splinters under a weight that is not wind or beast, and the granary's safety vanishes."
- Forced exits while progressing: turn 7 (success), turn 19 (success), turn 20 (success), turn 21 (success)

### C-4 convergence

- Created threads (6): cistern_encroachment, granary_theft_allegation, perimeter_breach, ridge_entity_arrival, ridge_threat_approach, shadow_movement_threat
- Touched again (6): cistern_encroachment, granary_theft_allegation, perimeter_breach, ridge_entity_arrival, ridge_threat_approach, shadow_movement_threat

### C-5 consistency

- Daniel Carr at turn 3: consistent — judge quote: "Daniel's eyes fixate on the book, his breath hitching as he realizes the weight of what you are asking."
- Antonio Herrera at turn 7: consistent — judge quote: "Antonio Herrera shifts in his seat, his expression darkening with the fear that such unauthorized movement will only invite further social instability."
- Russell Fitzgerald at turn 4: consistent — judge quote: "Russell Fitzgerald says, his eyes dropping to the iron weight."
- Alexis Monroe at turn 7: consistent — judge quote: "Alexis Monroe watches you with a calculating stare, her fingers tightening over your vouchers as she weighs your sudden command against the chaos Pamela Walker's words have stirred."
- Pamela Walker at turn 7: CONTRADICTION — judge quote: "moves with a visible tremor"

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 2 ██
- T04: 0 
- T05: 0 
- T06: 0 
- T07: 0 
- T08: 0 
- T09: 2 ██
- T10: 3 ███
- T11: 3 ███
- T12: 3 ███
- T13: 1 █
- T14: 2 ██
- T15: 1 █
- T16: 1 █
- T17: 3 ███
- T18: 1 █
- T19: 0 
- T20: 1 █
- T21: 1 █
- T22: 1 █
- T23: 1 █
- T24: 1 █
- T25: 1 █
- T26: 1 █
- T27: 1 █
- T28: 1 █
- T29: 2 ██
- T30: 2 ██
- Storms: [[9, 10, 11, 12], [29, 30]]
- Calms: [[1, 2], [4, 5, 6, 7, 8]]
- Flat stretches (first turn, last turn, score): [(20, 28, 1)]

### C-8 hook payoff

- Engaged threads (6): cistern_encroachment, granary_theft_allegation, perimeter_breach, ridge_entity_arrival, ridge_threat_approach, shadow_movement_threat
- Resolved (0): none
- Faded (1): cistern_encroachment
- Open at end of run: 4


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
| extraction_retry_rates | 4 |
| sanitizer_lifecycle | 1 |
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
| thread_cap_eviction | 0 |
| thread_completion | 0 |
| thread_cooldown | 0 |
| thread_culling | 0 |
| thread_lifecycle | 0 |
| thread_resolution_validity | 0 |
| turns_in_phase_counter | 0 |
| world_state_facts | 0 |
| world_state_ttl | 0 |
