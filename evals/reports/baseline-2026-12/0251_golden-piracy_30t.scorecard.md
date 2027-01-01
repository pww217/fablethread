# Scorecard — 0251_golden-piracy_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | golden-piracy |
| Persona | completionist |
| Turns completed | 30 of 30 |
| Git commit | b4aa4f62 |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 24 of 26 dramatic actions traced (92.3%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/2 struggles (50.0%); pushback 3/3 easy streaks (100.0%); 7 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | not measured (no threads created) | not measured |
| C-5 consistency | later narration against early descriptions | 0 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 2 storms, 1 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | not measured (no engaged threads) | not measured |

## 3. Evidence

### C-2 world trace

- Turn 3: traced=True, latency 1 — judge quote: "Graham Newman glares up at you, his scowl deepening as he absorbs the command to abandon his coil, yet he nods once and breaks for the mainmast"
- Turn 4: traced=True, latency 2 — judge quote: "He bristles, his scowl deepening as he struggles against your grip, but the sheer force of your command silences the surrounding murmurs. "Aye, Captain!" he bellows back"
- Turn 5: traced=True, latency 1 — judge quote: "He bristles, his scowl deepening as he struggles against your grip, but the sheer force of your command silences the surrounding murmurs."
- Turn 6: traced=True, latency 2 — judge quote: "Jacob Roberts recoils from your proximity, his eyes bulging as you loom over him, but the threat of the lash forces a sudden, frantic clarity into his gaze. He abandons the clattering powder flask and scrambles toward the hatch"
- Turn 7: traced=True, latency 1 — judge quote: "Jacob Roberts recoils from your proximity, his eyes bulging as you loom over him, but the threat of the lash forces a sudden, frantic clarity into his gaze. He abandons the clattering powder flask and scrambles toward the hatch"
- Turn 8: traced=True, latency 1 — judge quote: "He stumbles, his face a mask of confusion as you demand an inventory of the supplies."
- Turn 9: traced=True, latency 1 — judge quote: "forcing the stout man to recoil as your words bite through the roar of the wind"
- Turn 12: traced=True, latency 1 — judge quote: "He collapses against you, his weight pulling you toward the edge"
- Turn 13: traced=True, latency 1 — judge quote: "Lewis Cole turns his back on you, pulling a crate toward the shadows to hide from the impending fire."
- Turn 14: traced=True, latency 2 — judge quote: "Theodore Pham snarls at your command, his eyes flashing with a defiant hunger for labor that ignores your authority, yet he lunges forward to grip the edge alongside you."
- Turn 15: traced=True, latency 1 — judge quote: "Theodore Pham snarls at your command, his eyes flashing with a defiant hunger for labor that ignores your authority, yet he lunges forward to grip the edge alongside you."
- Turn 16: traced=True, latency 1 — judge quote: "Theodore Pham bristles at your threat, his jaw set in a hard line of defiance, yet he finally relents and begins hauling the man toward the powder room to secure the stores."
- Turn 17: traced=True, latency 1 — judge quote: "Bartolomé Amores ignores your command to man the pieces"
- Turn 18: traced=True, latency 1 — judge quote: "He flinches away from your grip"
- Turn 19: traced=True, latency 1 — judge quote: "Bartolomé freezes, his wide eyes finally locking onto yours as your fury cuts through his panic."
- Turn 20: traced=True, latency 1 — judge quote: "Bartolomé's face pales further under your threat of the noose, and he scrambles toward his station with frantic, uncoordinated movements."
- Turn 21: traced=True, latency 1 — judge quote: "Isaac Baudry lunges for the midship guns as ordered"
- Turn 22: traced=True, latency 1 — judge quote: "he wrenches himself free"
- Turn 23: traced=False — judge quote: "(no quote)"
- Turn 24: traced=True, latency 2 — judge quote: "Jorge Long stops mid-stride, his jaw set as he eyes the steel inches from his foot"
- Turn 25: traced=True, latency 1 — judge quote: "Jorge Long stops mid-stride, his jaw set as he eyes the steel inches from his foot"
- Turn 26: traced=True, latency 1 — judge quote: "The man's wiry frame trembles against your grip, his wide, glassy eyes darting toward the hatchway as he struggles to find purchase on the slanted floor."
- Turn 27: traced=True, latency 1 — judge quote: "Carl Bean freezes, his breath hitching as he looks from your face to the dark, water-logged corner behind him. He collapses into a seated position, his singular need to flee the ship broken by the iron certainty of your grip."
- Turn 28: traced=True, latency 2 — judge quote: "Mohammed Smith lunges forward to assist"
- Turn 29: traced=True, latency 1 — judge quote: "Mohammed Smith lunges forward to assist"
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [11, 12, 13, 14, 15], window [16, 17]: relief=yes via difficulty lowered
- struggle turns [22, 23], window [24, 25]: relief=no
- easy_streak turns [2, 3, 4], window [5, 6]: pushback=yes via judge — judge quote: "The distant silhouette breaks through the mist, revealing the unmistakable white ensign of the colonial navy. One frigate looms large, her bow cutting a violent wake that churns the sea into foam."
- easy_streak turns [16, 17, 18], window [19, 20]: pushback=yes via judge — judge quote: "Jerry Allen, a wiry man with a jagged scar across his brow, rushes into the fray to pull the coil clear, inadvertently crowding your space and further obscuring the guns."
- easy_streak turns [26, 27, 28, 29], window [30]: pushback=yes via judge — judge quote: "The tool slips against the wet wood, failing to find purchase as the heavy cargo groans under its own weight."
- Forced exits while progressing: turn 2 (success), turn 3 (success), turn 10 (partial), turn 17 (success), turn 20 (success), turn 24 (success), turn 27 (success)

### C-4 convergence

- Created threads (0): none
- Touched again (0): none

### C-5 consistency

- Cristbal Hierro at turn 3: consistent — judge quote: "Cristóbal Hierro ignores the man's terror, his eyes burning with a predatory hunger for the potential prize as he follows you."
- Salvador Barroso at turn 6: consistent — judge quote: "his face ashen and eyes darting toward the approaching white ensign in a trance of terror"
- Graham Newman at turn 10: consistent — judge quote: "he turns with a heavy stomp to bark orders at the men, his desire for order narrowly masking the resentment in his eyes."
- Graham Newman at turn 12: consistent — judge quote: "Graham Newman bellows a curse at your failed attempt to exert order, his face twisted by the terror of imminent chaos as he turns his back to you to focus on the looming threat."
- Austin Smith at turn 8: consistent — judge quote: "wrenches the tiller to bring the *Sea Wraith* about"
- Austin Smith at turn 28: consistent — judge quote: "the sheer weight of your command"
- Austin Smith at turn 30: consistent — judge quote: "Moves with practiced agility through the rigging and handles the vessel's controls with ease."
- Jacob Roberts at turn 8: consistent — judge quote: "Moves with frantic energy when under pressure."

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 1 █
- T04: 1 █
- T05: 3 ███
- T06: 1 █
- T07: 1 █
- T08: 1 █
- T09: 2 ██
- T10: 0 
- T11: 1 █
- T12: 3 ███
- T13: 2 ██
- T14: 2 ██
- T15: 2 ██
- T16: 1 █
- T17: 1 █
- T18: 1 █
- T19: 2 ██
- T20: 1 █
- T21: 1 █
- T22: 2 ██
- T23: 2 ██
- T24: 1 █
- T25: 3 ███
- T26: 1 █
- T27: 1 █
- T28: 1 █
- T29: 1 █
- T30: 2 ██
- Storms: [[12, 13, 14, 15], [22, 23]]
- Calms: [[1, 2]]

### C-8 hook payoff

- Engaged threads (0): none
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
| extraction_retry_rates | 2 |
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
