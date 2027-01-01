# Scorecard — 0338_zombie-survival_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | zombie-survival |
| Persona | cautious |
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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 12 of 14 dramatic actions traced (85.7%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/4 struggles (75.0%); pushback 2/2 easy streaks (100.0%); 6 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 9 of 9 threads touched again (100.0%); mean 1.10 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 1 storms, 3 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 1 resolved, 3 faded, payoff 44.4%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 3: traced=False — judge quote: "(no quote)"
- Turn 8: traced=True, latency 1 — judge quote: "Ricky Short's grip tightens on your shoulder in response to your struggle"
- Turn 10: traced=True, latency 1 — judge quote: "Ricky Short's chest, driving him backward into the stone wall with a heavy thud that jars his fingers from your clothes. He wheezes as the impact breaks his hold, stumbling into the gray haze."
- Turn 11: traced=True, latency 1 — judge quote: "she recoils from your aggression"
- Turn 13: traced=True, latency 1 — judge quote: "Michael Atkinson, lunges from the gray haze to steady you"
- Turn 15: traced=True, latency 1 — judge quote: "Thomas Allen steps from behind a stack of decaying crates, his tall, gaunt frame casting a long shadow across your maps. He watches you with a hollow expression, his gaze fixed on the hidden hatch you just uncovered."
- Turn 20: traced=True, latency 1 — judge quote: "He skids in the dirt, eyes wide and unfocused, as you press him for answers."
- Turn 22: traced=True, latency 2 — judge quote: "wrenching him from his paralysis. "Don't look back, Cody—we're going to the outpost, now!" you command, forcing him to stumble along beside you"
- Turn 24: traced=True, latency 1 — judge quote: "Cody stares at the ruined book with hollow eyes, his paralysis returning as he watches the records of the lost dissolve."
- Turn 25: traced=True, latency 1 — judge quote: "You yank Cody Martinez upward by his collar, forcing his limp weight to stand"
- Turn 26: traced=True, latency 1 — judge quote: "Daniel Burke emerges from the shadows of the structure, his face pale and eyes bloodshot, blocking your path to the rafters."
- Turn 27: traced=True, latency 1 — judge quote: "The mycelium surges with sudden, violent force, shattering your tool and throwing you backward into the dirt."
- Turn 28: traced=True, latency 1 — judge quote: "You grab Antonio Hernández by his spore-stained tunic and wrench him backward away from the wood just as a thick, pulsing tendril slams into the space where he sat."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [7, 8, 9, 10], window [11, 12]: relief=no
- struggle turns [12, 13, 14], window [15, 16]: relief=yes via difficulty lowered
- struggle turns [19, 20], window [21, 22]: relief=yes via judge — judge quote: "He grabs your arm and hauls you toward the courtyard gate"
- struggle turns [25, 26, 27, 28], window [29, 30]: relief=yes via judge — judge quote: "prying the threshold open just wide enough to reach through"
- easy_streak turns [1, 2, 3, 4, 5], window [6, 7]: pushback=yes via judge — judge quote: "Ana Cortez—a woman with eyes like flint and a sharp, angular jaw—bolts from the grocery entrance and grabs Pamela by the arm."
- easy_streak turns [15, 16, 17, 18], window [19, 20]: pushback=yes via difficulty raised
- Forced exits while progressing: turn 5 (success), turn 6 (partial), turn 21 (success), turn 23 (success), turn 24 (success), turn 29 (success)

### C-4 convergence

- Created threads (9): cellar_gathering_threat, deanna_reid_warning, high_archive_encroachment, john_sandoval_intervention, ledger_retrieval_escape, ricky_short_confrontation, scavenger_encounters, thomas_allen_confrontation, witness_interference
- Touched again (9): cellar_gathering_threat, deanna_reid_warning, high_archive_encroachment, john_sandoval_intervention, ledger_retrieval_escape, ricky_short_confrontation, scavenger_encounters, thomas_allen_confrontation, witness_interference

### C-5 consistency

- Daniel Carr at turn 2: CONTRADICTION
- Daniel Carr at turn 27: CONTRADICTION
- Antonio Herrera at turn 4: consistent — judge quote: "moving with practiced care as you inch toward the edge. Your eyes scan the immediate debris for anything to use as a weapon or tool"
- Antonio Herrera at turn 28: consistent — judge quote: "his strength fails as he collapses against the wood"
- Antonio Herrera at turn 29: consistent — judge quote: "snatch a heavy iron pry-bar. You drive the metal rod into the seam between the door and the frame and heave against the weight of the growth."
- Russell Fitzgerald at turn 4: consistent — judge quote: "Russell Fitzgerald remains frozen a few yards away."
- Alexis Monroe at turn 4: consistent — judge quote: "A woman with a sharp, observant gaze and a heavy tool belt, Alexis Monroe, steps from behind a nearby storefront, her eyes fixed on the grocery store door."
- Pamela Walker at turn 6: consistent — judge quote: "she stumbles back into the storefront with a startled gasp"

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 1 █
- T04: 0 
- T05: 0 
- T06: 0 
- T07: 1 █
- T08: 2 ██
- T09: 1 █
- T10: 2 ██
- T11: 1 █
- T12: 1 █
- T13: 2 ██
- T14: 1 █
- T15: 1 █
- T16: 0 
- T17: 0 
- T18: 0 
- T19: 1 █
- T20: 2 ██
- T21: 0 
- T22: 2 ██
- T23: 0 
- T24: 1 █
- T25: 3 ███
- T26: 2 ██
- T27: 2 ██
- T28: 3 ███
- T29: 0 
- T30: 3 ███
- Storms: [[25, 26, 27, 28]]
- Calms: [[1, 2], [4, 5, 6], [16, 17, 18]]

### C-8 hook payoff

- Engaged threads (9): cellar_gathering_threat, deanna_reid_warning, high_archive_encroachment, john_sandoval_intervention, ledger_retrieval_escape, ricky_short_confrontation, scavenger_encounters, thomas_allen_confrontation, witness_interference
- Resolved (1): ledger_retrieval_escape
- Faded (3): john_sandoval_intervention, ricky_short_confrontation, scavenger_encounters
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
| location_description_consistency | 6 |
| extraction_retry_rates | 1 |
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
| thread_culling | 0 |
| thread_lifecycle | 0 |
| thread_resolution_validity | 0 |
| thread_urgency_decay | 0 |
| turns_in_phase_counter | 0 |
| world_state_facts | 0 |
| world_state_ttl | 0 |
