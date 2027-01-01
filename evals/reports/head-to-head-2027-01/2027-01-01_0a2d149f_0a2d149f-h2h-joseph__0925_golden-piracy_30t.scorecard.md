# Scorecard — 0925_golden-piracy_30t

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
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 20 of 21 dramatic actions traced (95.2%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/4 struggles (75.0%); pushback 1/1 easy streaks (100.0%); 7 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 1 of 1 threads touched again (100.0%); mean 1.77 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 3 storms, 1 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 0 resolved, 0 faded, payoff 0.0%; 4 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 3: traced=True, latency 1 — judge quote: "Cristóbal Hierro recoils, his face pale and eyes darting toward the door as he clutches his stool for stability."
- Turn 4: traced=True, latency 1 — judge quote: "Salvador Barroso lunges forward from the periphery"
- Turn 5: traced=True, latency 1 — judge quote: "Austin Smith recoils from the confrontation, his sharp tongue silenced by a sudden, palpable fear of the chaos you are inciting."
- Turn 6: traced=True, latency 1 — judge quote: "The man cowers from your gaze, his hands trembling against his knees as he realizes you will not be silenced by a ruined ledger."
- Turn 7: traced=True, latency 1 — judge quote: "The man lets out a strangled yelp as you shove him toward Rómulo Andres"
- Turn 8: traced=True, latency 1 — judge quote: "Andrew Thomas collapses against a crate, weeping silently."
- Turn 9: traced=True, latency 1 — judge quote: "Justin Jackson stiffens, his calculated stillness fracturing as he realizes your composure is turning this confrontation into a public inquiry rather than a private correction."
- Turn 12: traced=True, latency 1 — judge quote: "Adam Brooks, lunges from the crowd behind you."
- Turn 13: traced=True, latency 1 — judge quote: "The heavy-set man freezes, his iron gaze meeting yours, and the predatory hunger in his eyes falters against the logic of your threat."
- Turn 14: traced=True, latency 1 — judge quote: "Nazario Colom stiffens, his hand tightening on his knife as he recoils from your gaze"
- Turn 15: traced=True, latency 1 — judge quote: "Jeffrey Smith, a tall man with a nervous twitch in his jaw and eyes that dart toward the mainmast, pushes through the sailors to stand near the hatch."
- Turn 17: traced=True, latency 2 — judge quote: "Gervasio Manjón freezes, his fingers trembling against the hempen rope as your grip tightens on his shoulder."
- Turn 19: traced=True, latency 2 — judge quote: "Gervasio Manjón, panicked by your threat, jerks away from you and lunges toward a gap in the casks."
- Turn 21: traced=True, latency 1 — judge quote: "Jason Jones shoves you aside to reach the pile"
- Turn 23: traced=True, latency 1 — judge quote: "You shove past Duncan Johnson, who stumbles into a stack of crates with a muttered curse"
- Turn 24: traced=True, latency 1 — judge quote: "Honoré Briand stiffens, his authoritative mask flickering as he calculates the cost of his silence against the growing roar of the crew."
- Turn 26: traced=True, latency 1 — judge quote: "Gael Cavalcante skids to a halt, his face twisting from greed into a panicked, cornered mask."
- Turn 27: traced=True, latency 1 — judge quote: "Instead, the sailors lean inward, their faces hardening as they weigh your challenge against the promise of more plunder."
- Turn 28: traced=True, latency 1 — judge quote: "Gilbert Fontaine stiffens, his sneer faltering as his eyes dart toward the Captain's quarters."
- Turn 29: traced=True, latency 1 — judge quote: "Gilbert Fontaine watches your retreat, his sneer replaced by a pale, frantic mask as he realizes the crowd is no longer following his lead, but his own momentum."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [5, 6, 7, 8, 9], window [10, 11]: relief=yes via judge — judge quote: "Harry Barker's scowl falters under your steady gaze, his hand dropping from his belt as the weight of your question settles over the hold."
- struggle turns [15, 16], window [17, 18]: relief=yes via difficulty lowered
- struggle turns [20, 21, 22], window [23, 24]: relief=yes via judge — judge quote: "The momentary vacuum of fear provides the opening you need to shove through the periphery of the fray toward the spirit casks."
- struggle turns [28, 29, 30], window []: relief=no
- easy_streak turns [23, 24, 25], window [26, 27]: pushback=yes via judge — judge quote: "The circle of sailors does not part for you; instead, the aggressive knot tightens around the mast"
- Forced exits while progressing: turn 2 (success), turn 12 (success), turn 17 (success), turn 19 (partial), turn 24 (success), turn 25 (success), turn 27 (success)

### C-4 convergence

- Created threads (1): stolen_cargo_mystery
- Touched again (1): stolen_cargo_mystery

### C-5 consistency

- Cristbal Hierro at turn 5: consistent — judge quote: "Cristóbal Hierro lets out a strangled cry, his eyes wide with terror as he watches the ink of the precious records bleed into the dark liquid."
- Salvador Barroso at turn 6: consistent — judge quote: "Salvador Barroso watches your failed charge with a desperate, hungry intensity"
- Graham Newman at turn 3: consistent — judge quote: "One man, Graham Newman, steps out from the shadows of the companionway with a heavy, deliberate tread. He is a broad-shouldered sailor with a broken nose and knuckles scarred from years of brawling."
- Austin Smith at turn 6: CONTRADICTION — judge quote: "Austin Smith recoils from the confrontation, his sharp tongue silenced by a sudden, palpable fear of the chaos you are inciting."
- Austin Smith at turn 18: CONTRADICTION — judge quote: "Slater and Smith fumble with the light, casting long, jerking shadows that dance wildly against the hull."
- Jacob Roberts at turn 6: consistent — judge quote: "Jacob Roberts and Marc Parry do not budge. They plant their feet firmly against the bulkhead, their heavy tools held like clubs to bar your path."

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 2 ██
- T04: 1 █
- T05: 3 ███
- T06: 2 ██
- T07: 3 ███
- T08: 2 ██
- T09: 2 ██
- T10: 0 
- T11: 1 █
- T12: 1 █
- T13: 3 ███
- T14: 1 █
- T15: 2 ██
- T16: 2 ██
- T17: 1 █
- T18: 1 █
- T19: 1 █
- T20: 1 █
- T21: 3 ███
- T22: 1 █
- T23: 1 █
- T24: 1 █
- T25: 0 
- T26: 2 ██
- T27: 1 █
- T28: 3 ███
- T29: 2 ██
- T30: 3 ███
- Storms: [[5, 6, 7, 8, 9], [15, 16], [28, 29, 30]]
- Calms: [[1, 2]]

### C-8 hook payoff

- Engaged threads (1): stolen_cargo_mystery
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
| extraction_retry_rates | 3 |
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
