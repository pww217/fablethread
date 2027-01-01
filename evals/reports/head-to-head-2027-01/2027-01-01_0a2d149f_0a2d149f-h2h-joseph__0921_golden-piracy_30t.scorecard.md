# Scorecard — 0921_golden-piracy_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | golden-piracy |
| Persona | completionist |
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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 18 of 19 dramatic actions traced (94.7%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 2/3 struggles (66.7%); pushback 5/5 easy streaks (100.0%); 5 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 2 of 2 threads touched again (100.0%); mean 1.27 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 3 storms, 3 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 0 resolved, 0 faded, payoff 0.0%; 4 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 1: traced=True, latency 1 — judge quote: "He flinches from your shadow"
- Turn 9: traced=True, latency 1 — judge quote: "The man stares through your challenge with eyes as frozen as a winter gale, offering no defense and no allegiance as he turns his back to walk toward the companionway."
- Turn 10: traced=True, latency 1 — judge quote: "The man freezes, his aggressive scowl faltering under your direct challenge"
- Turn 11: traced=True, latency 1 — judge quote: "Cody Griffin, a wiry man with sun-bleached hair and a panicked expression, scrambles down the ladder. He halts beside you, his chest heaving as he points toward the horizon."
- Turn 12: traced=True, latency 1 — judge quote: "Cody Griffin, whose panicked eyes dart between you and the companionway as he scrambles back toward the rigging to fulfill your command."
- Turn 13: traced=True, latency 1 — judge quote: "John Sandoval flinches, his hands trembling so violently that he nearly drops the ramrod"
- Turn 16: traced=True, latency 1 — judge quote: "Diogo Sales freezes, the powder flask trembling in his grip as he stares at you."
- Turn 17: traced=True, latency 1 — judge quote: "your strength forcing Robert Estrada to snap out of his trance and heave the lead toward the gun mount"
- Turn 18: traced=True, latency 1 — judge quote: "He snaps his eyes to yours, the hollow terror in his gaze momentarily eclipsed by your command."
- Turn 19: traced=True, latency 1 — judge quote: "Jorge Long, a man with sun-bleached hair and a face like weathered leather, slides down the ratlines to reach the main deck, his boots thudding heavily against the wood. He lunges toward the helm, his expression one of grim determination as he attempts to intercept your path to the wheel."
- Turn 20: traced=True, latency 1 — judge quote: "Jorge Long skids to a halt, his weathered face twisting as he yields the path"
- Turn 21: traced=True, latency 2 — judge quote: "sending him sprawling into the dirt rather than toward the gun"
- Turn 22: traced=True, latency 1 — judge quote: "sending him sprawling into the dirt rather than toward the gun"
- Turn 23: traced=True, latency 2 — judge quote: "George Lowe seizes the opening, stepping over the railing of the cutter to board with a predatory grin."
- Turn 24: traced=True, latency 1 — judge quote: "George Lowe seizes the opening, stepping over the railing of the cutter to board with a predatory grin."
- Turn 26: traced=True, latency 1 — judge quote: "As Simon Barnes lunges forward with lethal intent, a man named Carl Bean leaps from the cutter's rail to join the fray"
- Turn 27: traced=True, latency 1 — judge quote: "Bean freezes, his eyes darting from the barrel to your face"
- Turn 28: traced=True, latency 1 — judge quote: "The heavy-set man thuds onto the deck, his eyes burning with the intent to seize the helm, but you step firmly into his path to bar the way."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [9, 10], window [11, 12]: relief=yes via judge — judge quote: "Philippe Barthelemy lowers his head, the fight draining from his posture"
- struggle turns [22, 23], window [24, 25]: relief=no
- struggle turns [25, 26], window [27, 28]: relief=yes via difficulty lowered
- easy_streak turns [1, 2, 3, 4], window [5, 6]: pushback=yes via judge — judge quote: "the rhythmic chanting of the crew breaks into a jagged, discordant roar as the men surge forward, emboldened by the refusal to back down."
- easy_streak turns [6, 7, 8], window [9, 10]: pushback=yes via judge — judge quote: "the man only recoils further into the shadows. His jaw twitches violently, eyes darting toward the exit as his fear of the coming violence outweighs any impulse to speak."
- easy_streak turns [11, 12, 13, 14], window [15, 16]: pushback=yes via judge — judge quote: "his hands shaking so violently he fumbles the breech block"
- easy_streak turns [17, 18, 19, 20, 21], window [22, 23]: pushback=yes via judge — judge quote: "the wood groans under the weight of an approaching boarding party"
- easy_streak turns [27, 28, 29], window [30]: pushback=yes via judge — judge quote: "Above, the heavy boots of the boarding party stomp across the lid, their weight pressing down like a physical threat."
- Forced exits while progressing: turn 2 (success), turn 3 (success), turn 12 (success), turn 28 (success), turn 29 (success)

### C-4 convergence

- Created threads (2): crew_rout, naval_confrontation
- Touched again (2): crew_rout, naval_confrontation

### C-5 consistency

- Cristbal Hierro at turn 1: consistent — judge quote: "He wears a salt-stained tunic and carries himself with the heavy gait of a man who has spent too many years hauling lines."
- Salvador Barroso at turn 6: CONTRADICTION — judge quote: "his eyes wide with the terror of a man watching a fuse burn toward powder"
- Graham Newman at turn 5: consistent — judge quote: "He is currently rallying the crew in the forecastle against the current command."
- Austin Smith at turn 7: consistent — judge quote: "fixing Bertrand Guichard with a hard stare. "Then tell me exactly what's coming, Bertrand," you demand, stepping into his space to isolate him from the jeering men."
- Austin Smith at turn 28: consistent — judge quote: "You pivot on a salt-slicked heel to face Carl Bean, leveling your Flintlock Pistol at his midsection with practiced steady hands. "Not another step, Bean!" you roar"
- Austin Smith at turn 29: CONTRADICTION — judge quote: "Motivation: To resist the authority of the boatswain and join the crew's unrest."
- Jacob Roberts at turn 5: consistent — judge quote: "A man named Jacob Roberts, a wiry sailor with grease-stained fingers, suddenly emerges from a darkened bunk and strikes the bulkhead with a heavy fist. "Newman is right here!" Jacob Roberts shouts"

### C-7 rhythm

- T01: 1 █
- T02: 0 
- T03: 0 
- T04: 0 
- T05: 1 █
- T06: 0 
- T07: 0 
- T08: 0 
- T09: 2 ██
- T10: 3 ███
- T11: 1 █
- T12: 1 █
- T13: 1 █
- T14: 0 
- T15: 0 
- T16: 2 ██
- T17: 1 █
- T18: 1 █
- T19: 1 █
- T20: 1 █
- T21: 1 █
- T22: 2 ██
- T23: 3 ███
- T24: 1 █
- T25: 2 ██
- T26: 2 ██
- T27: 1 █
- T28: 1 █
- T29: 0 
- T30: 1 █
- Storms: [[9, 10], [22, 23], [25, 26]]
- Calms: [[2, 3, 4], [6, 7, 8], [14, 15]]

### C-8 hook payoff

- Engaged threads (2): crew_rout, naval_confrontation
- Resolved (0): none
- Faded (0): none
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
| extraction_retry_rates | 14 |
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
