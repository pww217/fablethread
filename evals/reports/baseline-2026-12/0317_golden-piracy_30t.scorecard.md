# Scorecard — 0317_golden-piracy_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | golden-piracy |
| Persona | completionist |
| Turns completed | 30 of 30 |
| Git commit | 81b02f8c |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 25 of 25 dramatic actions traced (100.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/4 struggles (75.0%); pushback 1/1 easy streaks (100.0%); 8 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 3 of 3 threads touched again (100.0%); mean 1.07 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 5 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 2 storms, 0 calms, longest flat stretch 0, both occurred: no | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 3 resolved, 0 faded, payoff 100.0%; 1 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 2: traced=True, latency 1 — judge quote: "his face turning a pale, sickly white as his grip on the satchel falters"
- Turn 3: traced=True, latency 1 — judge quote: "Graham Newman halts, his jaw tightening as he stares at your blade"
- Turn 4: traced=True, latency 1 — judge quote: "Austin Smith flinches at your shout, the musket barrel dipping toward the floor"
- Turn 5: traced=True, latency 1 — judge quote: "The longboat! Now!" you roar, catching Cristbal Hierro's gaze."
- Turn 7: traced=True, latency 1 — judge quote: "your decisive movement breaks Hierro's paralysis and pulls Burns back into the fray."
- Turn 8: traced=True, latency 1 — judge quote: "The man's panicked weight pulls you downward"
- Turn 9: traced=True, latency 1 — judge quote: "forcing the navy man to recoil and hesitate"
- Turn 10: traced=True, latency 1 — judge quote: "Declan Bailey lunges for the same sweep, yet his frantic movements only cause the longboat to pitch violently"
- Turn 11: traced=True, latency 1 — judge quote: "Toby Barker's knuckles, crushing his fingers against your ankle until he shrieks and recoils into the surf."
- Turn 12: traced=True, latency 2 — judge quote: "Clifford Wilson wipes salt from his eyes and shakes his head, his expression grim. "If we strike too shallow, we're lost, but if we time the swell, we can slide right over the edge into the lee of the reef!""
- Turn 13: traced=True, latency 1 — judge quote: "Clifford Wilson wipes salt from his eyes and shakes his head, his expression grim. "If we strike too shallow, we're lost, but if we time the swell, we can slide right over the edge into the lee of the reef!""
- Turn 14: traced=True, latency 1 — judge quote: "the rhythm of the boat breaks into a chaotic, splashing mess that kills your forward momentum."
- Turn 15: traced=True, latency 1 — judge quote: "You shake John Mendez with a violence that leaves him gasping, his frantic wails cutting into a stunned, terrified silence."
- Turn 16: traced=True, latency 1 — judge quote: "Clifford Wilson flinches at the impact"
- Turn 17: traced=True, latency 1 — judge quote: "Daniel Phillips, but the man sidesteps your strike with practiced ease, using the momentum of your miss to regain his footing"
- Turn 19: traced=True, latency 1 — judge quote: "Clifford Wilson flinches at your command"
- Turn 20: traced=True, latency 1 — judge quote: "Bartolomé Amores halts his charge, his heavy-set frame skidding against the wet deck as your threat rings out."
- Turn 21: traced=True, latency 2 — judge quote: "He bellows, clutching his side and stumbling backward"
- Turn 22: traced=True, latency 1 — judge quote: "He bellows, clutching his side and stumbling backward"
- Turn 23: traced=True, latency 1 — judge quote: "Nicols Cadenas freezes, his wide eyes darting between you and the churning swell"
- Turn 24: traced=True, latency 1 — judge quote: "Nicols Cadenas scrambles toward your side, his movements frantic as he helps you steady the youth against the swell."
- Turn 25: traced=True, latency 1 — judge quote: "The distraction of the wounded soldier's cries allows Simón Esparza to heave his torso over the railing"
- Turn 26: traced=True, latency 1 — judge quote: "Nicols Cadenas scrambles toward the rail as you command"
- Turn 27: traced=True, latency 1 — judge quote: "Mohammed Smith, pushes himself up from the floorboards and glares at you with unmistakable resentment. He ignores your command"
- Turn 28: traced=True, latency 1 — judge quote: "he sneers at your stumble"

### C-3 relief and pushback

- struggle turns [1, 2], window [3, 4]: relief=yes via judge — judge quote: "Austin Smith, a wiry man with a scarred neck and a nervous grip on his musket, hesitates in the doorway."
- struggle turns [5, 6, 7], window [8, 9]: relief=yes via judge — judge quote: "your decisive movement breaks Hierro's paralysis and pulls Burns back into the fray."
- struggle turns [15, 16, 17, 18], window [19, 20]: relief=yes via judge — judge quote: "Clifford Wilson lunges for his blade, hacking at the hempen cord to sever your connection to the cutter."
- struggle turns [28, 29], window [30]: relief=no
- easy_streak turns [23, 24, 25], window [26, 27]: pushback=yes via judge — judge quote: "His eyes remain fixed on the longboat's deck rather than your weapon, and he ignores your command to stay back."
- Forced exits while progressing: turn 3 (success), turn 8 (success), turn 10 (success), turn 12 (success), turn 20 (success), turn 21 (success), turn 24 (success), turn 27 (success)

### C-4 convergence

- Created threads (3): boarding_action_imminent, naval_boarding_struggle, naval_patrol_approach
- Touched again (3): boarding_action_imminent, naval_boarding_struggle, naval_patrol_approach

### C-5 consistency

- Cristbal Hierro at turn 8: CONTRADICTION — judge quote: "the frozen Cristobal Hierro"
- Salvador Barroso at turn 4: CONTRADICTION — judge quote: "Salvador Barroso cower behind you"
- Graham Newman at turn 9: consistent — judge quote: "his face set in a mask of grim determination to prevent any more cargo from escaping his reach"
- Austin Smith at turn 5: consistent — judge quote: "Austin Smith flinches at your shout, the musket barrel dipping toward the floor as he glances toward his officer for guidance."
- Austin Smith at turn 28: CONTRADICTION
- Austin Smith at turn 30: CONTRADICTION — judge quote: "Shows visible hesitation and panic when faced with direct confrontation."
- Amancio Crespo at turn 7: CONTRADICTION

### C-7 rhythm

- T01: 1 █
- T02: 2 ██
- T03: 1 █
- T04: 1 █
- T05: 3 ███
- T06: 2 ██
- T07: 2 ██
- T08: 1 █
- T09: 2 ██
- T10: 1 █
- T11: 2 ██
- T12: 1 █
- T13: 1 █
- T14: 1 █
- T15: 2 ██
- T16: 2 ██
- T17: 3 ███
- T18: 1 █
- T19: 1 █
- T20: 1 █
- T21: 1 █
- T22: 2 ██
- T23: 1 █
- T24: 1 █
- T25: 1 █
- T26: 2 ██
- T27: 1 █
- T28: 2 ██
- T29: 1 █
- T30: 0 
- Storms: [[5, 6, 7], [15, 16, 17]]

### C-8 hook payoff

- Engaged threads (3): boarding_action_imminent, naval_boarding_struggle, naval_patrol_approach
- Resolved (3): boarding_action_imminent, naval_boarding_struggle, naval_patrol_approach
- Faded (0): none
- Open at end of run: 1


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
| location_description_consistency | 9 |
| extraction_retry_rates | 5 |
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
