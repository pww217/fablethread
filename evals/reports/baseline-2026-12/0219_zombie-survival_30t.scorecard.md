# Scorecard — 0219_zombie-survival_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | zombie-survival |
| Persona | cautious |
| Turns completed | 30 of 30 |
| Git commit | 36b49f4c |
| Server address | http://10.75.100.51:1234/v1 |
| Model | gemma-4-26b-a4b-it-abliterated-i1 |
| World step ran | yes |
| Judge | gemma-4-26b-a4b-it-abliterated-i1 @ http://10.75.100.51:1234/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 16 of 17 dramatic actions traced (94.1%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 3/3 struggles (100.0%); pushback 1/1 easy streaks (100.0%); 6 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 4 of 4 threads touched again (100.0%); mean 1.30 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 1 contradictions in 5 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 2 storms, 2 calms, longest flat stretch 0, both occurred: yes | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 2 resolved, 0 faded, payoff 50.0%; 4 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 3: traced=True, latency 1 — judge quote: "drawing Antonio Herrera's gaze toward the violet light"
- Turn 5: traced=True, latency 1 — judge quote: "Pamela Walker does not flinch at your accusation; she merely shifts her weight, her scowl deepening as she eyes your hands"
- Turn 9: traced=True, latency 1 — judge quote: "Ricky Short's wailing intensifies, his terror feeding the growing dread of the crowd"
- Turn 10: traced=True, latency 1 — judge quote: "he thrashes against you with a sudden, mindless strength"
- Turn 11: traced=True, latency 1 — judge quote: "for a moment, her hollow expression fractures under the weight of your gaze"
- Turn 12: traced=True, latency 1 — judge quote: "The meat does not merely sit; the white fungal threads lunge toward the organic matter"
- Turn 14: traced=True, latency 1 — judge quote: "Michael's eyes dart from your face to the granary doors, his expression hardening from dread into a desperate, defensive mask."
- Turn 20: traced=True, latency 1 — judge quote: "The man halts, his grim determination faltering under your direct command, and he turns to gesture toward a particularly violent surge of gray tissue."
- Turn 21: traced=True, latency 2 — judge quote: "Rhonda Hunt freezes, her eyes darting from your grip to the pulsing mass behind you."
- Turn 22: traced=True, latency 1 — judge quote: "Rhonda Hunt freezes, her eyes darting from your grip to the pulsing mass behind you."
- Turn 23: traced=True, latency 1 — judge quote: "Rebecca Miller turns, her face pale as she stumbles away toward the well"
- Turn 25: traced=True, latency 1 — judge quote: "She lets out a strangled cry, her eyes clouding with a sudden, milky film as she stares at the pulsing mass consuming her sleeve."
- Turn 26: traced=True, latency 1 — judge quote: "Alexis lets out a choked, rattling sob"
- Turn 27: traced=True, latency 1 — judge quote: "Anthony Parsons halts, his weathered face tightening as he stares at the yawning, pulsing void where the granary floor once stood, his hands trembling against his apron."
- Turn 28: traced=True, latency 2 — judge quote: "You slam your shoulder into Samantha Cook, sending her reeling backward until she strikes the stone rim of the well with a heavy thud."
- Turn 29: traced=True, latency 1 — judge quote: "sending her reeling backward until she strikes the stone rim of the well with a heavy thud"
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [5, 6], window [7, 8]: relief=yes via difficulty lowered
- struggle turns [9, 10, 11], window [12, 13]: relief=yes via difficulty lowered
- struggle turns [25, 26], window [27, 28]: relief=yes via judge — judge quote: "Anthony Parsons snaps out of his shock, nodding once before turning to run toward the residential cluster to rally the others."
- easy_streak turns [21, 22, 23, 24], window [25, 26]: pushback=yes via judge — judge quote: "The gray threads lash out like hungry capillaries, snagging her sleeve and pulling her closer to the pulsing mass before you can secure a grip."
- Forced exits while progressing: turn 7 (success), turn 13 (success), turn 15 (partial), turn 20 (partial), turn 21 (success), turn 27 (success)

### C-4 convergence

- Created threads (4): granary_collapse_imminent, northern_fence_breach, perimeter_collapse, settlement_unrest
- Touched again (4): granary_collapse_imminent, northern_fence_breach, perimeter_collapse, settlement_unrest

### C-5 consistency

- Daniel Carr at turn 7: CONTRADICTION — judge quote: "Daniel Carr trembles near the granary door, his eyes blown wide with the terror that his secret is no longer his own."
- Antonio Herrera at turn 7: consistent — judge quote: "Antonio Herrera halts his march, his heavy brow darkening as his motivation to maintain order clashes with the public nature of your challenge."
- Logan Hicks at turn 4: consistent — judge quote: "Maintains a stoic and unreadable demeanor."
- Russell Fitzgerald at turn 3: consistent — judge quote: "Russell Fitzgerald, a tall man with a nervous, twitching gait, and Logan Hicks, whose thick arms are crossed over a stained apron. Russell Fitzgerald looks at the grain with a pale, sickly expression"
- Pamela Walker at turn 6: consistent — judge quote: "Pamela Walker does not flinch at your accusation; she merely shifts her weight, her scowl deepening"

### C-7 rhythm

- T01: 0 
- T02: 1 █
- T03: 1 █
- T04: 0 
- T05: 2 ██
- T06: 1 █
- T07: 0 
- T08: 0 
- T09: 2 ██
- T10: 2 ██
- T11: 2 ██
- T12: 1 █
- T13: 0 
- T14: 3 ███
- T15: 0 
- T16: 0 
- T17: 0 
- T18: 1 █
- T19: 0 
- T20: 1 █
- T21: 1 █
- T22: 1 █
- T23: 1 █
- T24: 0 
- T25: 2 ██
- T26: 3 ███
- T27: 1 █
- T28: 1 █
- T29: 2 ██
- T30: 1 █
- Storms: [[9, 10, 11], [25, 26]]
- Calms: [[7, 8], [15, 16, 17]]

### C-8 hook payoff

- Engaged threads (4): granary_collapse_imminent, northern_fence_breach, perimeter_collapse, settlement_unrest
- Resolved (2): granary_collapse_imminent, perimeter_collapse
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
