# Scorecard — 0905_space-western_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | space-western |
| Persona | speedrunner |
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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 3 of 3 dramatic actions traced (100.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/4 struggles (75.0%); pushback 1/1 easy streaks (100.0%); 6 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 3 of 3 threads touched again (100.0%); mean 1.03 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 1 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 1 storms, 4 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 1 resolved, 1 faded, payoff 66.7%; 1 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 5: traced=True, latency 1 — judge quote: "Esperanza Ureña shakes her head and marks a red flag on your digital file, her refusal to grant clearance stalling your progress."
- Turn 19: traced=True, latency 1 — judge quote: "Xiulan Chen freezes, her clinical gaze faltering as she weighs the cost of pursuing a distraught pilot against her mandate for order, while Joseph Roman pauses his heavy-footed stride, his focus shifting from the cargo to your sudden breakdown."
- Turn 20: traced=True, latency 2 — judge quote: "Qiuxiang Lin halts her advance, her hawk-like gaze hardening as she weighs her authority against the pathetic display."

### C-3 relief and pushback

- struggle turns [5, 6], window [7, 8]: relief=no
- struggle turns [15, 16], window [17, 18]: relief=yes via judge — judge quote: "You extend your hands, offering the Engineering Multitool in a submissive gesture that draws her sharp gaze toward the tool rather than your pockets."
- struggle turns [18, 19], window [20, 21]: relief=yes via judge — judge quote: "Xiulan Chen abruptly turns her back on you, her expression hardening into a mask of cold dismissal as she commands Hilda Collado to move to the next station to avoid further disruption."
- struggle turns [28, 29], window [30]: relief=yes via difficulty lowered
- easy_streak turns [8, 9, 10], window [11, 12]: pushback=yes via judge — judge quote: "her presence a silent pressure against your recent deception."
- Forced exits while progressing: turn 10 (success), turn 14 (success), turn 17 (success), turn 20 (success), turn 21 (partial), turn 27 (partial)

### C-4 convergence

- Created threads (3): coalition_registry_check, patrol_inspection_threat, resource_hoarding
- Touched again (3): coalition_registry_check, patrol_inspection_threat, resource_hoarding

### C-5 consistency

- Enforcer Patrol at turn 4: CONTRADICTION
- Fernando Guevara at turn 1: consistent — judge quote: "A seasoned station dweller who handles currency with practiced, heavy-handed movements."
- Clemente Saldivar at turn 6: consistent — judge quote: "You turn away from the standoff and head toward the repair bay to scavenge discarded scrap"
- Mckenzie Parker at turn 5: consistent — judge quote: "Mckenzie Parker halts nearby, her hands resting on her utility belt as she watches the exchange with tactical focus, her presence a silent pressure in the corridor."
- Esperanza Urea at turn 6: consistent — judge quote: "her eyes hardening as she cross-references your lie against the digital manifest on her scanner"

### C-7 rhythm

- T01: 2 ██
- T02: 0 
- T03: 0 
- T04: 0 
- T05: 3 ███
- T06: 1 █
- T07: 0 
- T08: 0 
- T09: 0 
- T10: 0 
- T11: 0 
- T12: 2 ██
- T13: 0 
- T14: 0 
- T15: 1 █
- T16: 2 ██
- T17: 0 
- T18: 1 █
- T19: 2 ██
- T20: 1 █
- T21: 0 
- T22: 2 ██
- T23: 0 
- T24: 0 
- T25: 0 
- T26: 1 █
- T27: 0 
- T28: 2 ██
- T29: 2 ██
- T30: 0 
- Storms: [[28, 29]]
- Calms: [[2, 3, 4], [7, 8, 9, 10, 11], [13, 14], [23, 24, 25]]

### C-8 hook payoff

- Engaged threads (3): coalition_registry_check, patrol_inspection_threat, resource_hoarding
- Resolved (1): patrol_inspection_threat
- Faded (1): resource_hoarding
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
| extraction_retry_rates | 9 |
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
