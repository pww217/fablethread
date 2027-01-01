# Scorecard — 0909_space-western_30t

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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 13 of 15 dramatic actions traced (86.7%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 4/4 struggles (100.0%); pushback 1/2 easy streaks (50.0%); 5 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 11 of 12 threads touched again (91.7%); mean 1.33 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 3 storms, 1 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 3 resolved, 3 faded, payoff 54.5%; 3 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 3: traced=True, latency 1 — judge quote: "Fernando Guevara lets out a strangled cry of despair as he watches his career's work disintegrate under your assault."
- Turn 6: traced=True, latency 1 — judge quote: "Salvador Blanco, a sleek man in a charcoal suit with eyes like cold flint, turns sharply from a console. He stares at your disheveled form, his expression shifting from annoyance to sharp suspicion"
- Turn 11: traced=True, latency 1 — judge quote: "Martha Martin stops mid-stride, her scarred brow furrowing in suspicion as she glares at the device instead of retreating to the core."
- Turn 12: traced=True, latency 1 — judge quote: "Martha Martin lunges toward the opening, her face contorted by the need to maintain order and secure the intruder"
- Turn 15: traced=True, latency 1 — judge quote: "Esteban Godoy lets out a strangled cry as the terminal sparks"
- Turn 16: traced=True, latency 1 — judge quote: "You collide with Esteban Godoy, shoving him toward the door as he gasps in terror"
- Turn 17: traced=True, latency 1 — judge quote: "Esteban Godoy shrieks, his hands clawing at your arm in a frantic, uncoordinated struggle"
- Turn 18: traced=True, latency 1 — judge quote: "Esteban Godoy, who collapses into a heap of frantic, clawing limbs against the deck."
- Turn 20: traced=True, latency 1 — judge quote: "Kimberly Ramirez and Deanna Reid lunge forward to seize you, but the sudden chime of your successful upload provides a momentary distraction."
- Turn 21: traced=False — judge quote: "(no quote)"
- Turn 24: traced=True, latency 1 — judge quote: "Deanna Reid rounds the corner, her face contorted by a desperate need to secure the terminal's contents before they vanish into the station's underbelly. You watch through the narrow viewport as she slams her fist against the sealed bulkhead"
- Turn 27: traced=True, latency 1 — judge quote: "Monica Hanson reacts with disciplined precision, her finger tightening on the trigger of her kinetic rifle to neutralize you."
- Turn 28: traced=True, latency 1 — judge quote: "You shove Monica Hanson hard, sending her stumbling into Emilia Grijalva"
- Turn 29: traced=True, latency 1 — judge quote: "The man hits the bulkhead with a heavy thud, his momentum neutralized as he slumps against the metal."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [4, 5], window [6, 7]: relief=yes via judge — judge quote: "You lunged through the gap between his legs, scrambling past his heavy boots and into the dark mouth of the ventilation shaft."
- struggle turns [14, 15, 16, 17, 18, 19, 20], window [21, 22]: relief=yes via difficulty lowered
- struggle turns [22, 23, 24], window [25, 26]: relief=yes via difficulty lowered
- struggle turns [26, 27], window [28, 29]: relief=yes via judge — judge quote: "creating a momentary tangle of limbs and rifle barrels that clears your path"
- easy_streak turns [6, 7, 8], window [9, 10]: pushback=yes via judge — judge quote: "a security team led by Bradley Wright rounds the far corner of the corridor"
- easy_streak turns [28, 29, 30], window []: pushback=no
- Forced exits while progressing: turn 6 (success), turn 10 (success), turn 11 (partial), turn 28 (success), turn 29 (success)

### C-4 convergence

- Created threads (12): archives_access_denied, archives_terminal_search, catwalk_sniper_threat, courier_observation, docking_bay_interception, hub_sanctum_confrontation, maintenance_supervisor_intervention, security_confrontation, security_officer_confrontation, security_team_ambush, shuttle_launch_escape, utility_room_encounter
- Touched again (11): archives_access_denied, archives_terminal_search, courier_observation, docking_bay_interception, hub_sanctum_confrontation, maintenance_supervisor_intervention, security_confrontation, security_officer_confrontation, security_team_ambush, shuttle_launch_escape, utility_room_encounter

### C-5 consistency

- Fernando Guevara at turn 4: consistent — judge quote: "Fernando Guevara lets out a strangled cry of despair as he watches his career's work disintegrate under your assault."
- Antonio Herrera at turn 7: consistent — judge quote: "his obsession with protocol driving him to demand a pursuit"
- Antonio Herrera at turn 16: CONTRADICTION — judge quote: "The core drive doesn't release; it fractures, the delicate internal components grinding into useless grit under your desperate pull."
- Russell Fitzgerald at turn 3: consistent — judge quote: "He is a wiry man with grease-stained knuckles and a nervous, twitching gaze."
- Adriana Rodarte at turn 5: consistent — judge quote: "Leads security responses with disciplined, rapid movements."
- Pamela Walker at turn 6: CONTRADICTION — judge quote: "Pamela Walker freezes, her hand hovering near her sidearm as she hesitates to breach protocol by engaging a civilian in such a chaotic manner."

### C-7 rhythm

- T01: 0 
- T02: 2 ██
- T03: 1 █
- T04: 2 ██
- T05: 1 █
- T06: 1 █
- T07: 0 
- T08: 0 
- T09: 0 
- T10: 0 
- T11: 1 █
- T12: 2 ██
- T13: 0 
- T14: 1 █
- T15: 2 ██
- T16: 3 ███
- T17: 2 ██
- T18: 3 ███
- T19: 1 █
- T20: 2 ██
- T21: 1 █
- T22: 1 █
- T23: 2 ██
- T24: 2 ██
- T25: 0 
- T26: 2 ██
- T27: 2 ██
- T28: 1 █
- T29: 1 █
- T30: 1 █
- Storms: [[15, 16, 17, 18], [23, 24], [26, 27]]
- Calms: [[7, 8, 9, 10]]

### C-8 hook payoff

- Engaged threads (11): archives_access_denied, archives_terminal_search, courier_observation, docking_bay_interception, hub_sanctum_confrontation, maintenance_supervisor_intervention, security_confrontation, security_officer_confrontation, security_team_ambush, shuttle_launch_escape, utility_room_encounter
- Resolved (3): archives_terminal_search, security_officer_confrontation, security_team_ambush
- Faded (3): archives_access_denied, hub_sanctum_confrontation, security_confrontation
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
| location_description_consistency | 3 |
| extraction_retry_rates | 1 |
| sanitizer_lifecycle | 1 |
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
