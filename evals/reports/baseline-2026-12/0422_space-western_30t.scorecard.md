# Scorecard — 0422_space-western_30t

## 1. Run facts

| Fact | Value |
|---|---|
| Genre (pack) | space-western |
| Persona | speedrunner |
| Turns completed | 30 of 30 |
| Git commit | 4f6125ee |
| Server address | http://10.75.100.50:8000/v1 |
| Model | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq |
| World step ran | yes |
| Judge | mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq @ http://10.75.100.50:8000/v1 |

## 2. Criterion table

Every automatic measure is `provisional` until compared with the owner's ratings.

| Criterion | Measure | Value | Status |
|---|---|---|---|
| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |
| C-2 world trace | dramatic actions whose aftermath shows the world acting | 9 of 10 dramatic actions traced (90.0%) | provisional |
| C-3 relief and pushback | relief after struggles, pushback after easy streaks | relief 1/1 struggles (100.0%); pushback 2/2 easy streaks (100.0%); 6 forced exits while progressing | provisional |
| C-4 convergence | Record-created threads touched again later | 5 of 9 threads touched again (55.6%); mean 1.03 distinct threads updated per turn | provisional |
| C-5 consistency | later narration against early descriptions | 2 contradictions in 4 characters checked | provisional |
| C-7 rhythm | per-turn tension score, storms and calms | 0 storms, 3 calms, longest flat stretch 0, both occurred: no | provisional |
| C-8 hook payoff | engaged threads resolved or faded | 2 resolved, 1 faded, payoff 60.0%; 4 open at end | provisional |

## 3. Evidence

### C-2 world trace

- Turn 3: traced=True, latency 2 — judge quote: "You shove the Encrypted Data Pad toward Jianhong Chen, the device sliding across the heavy metal desk as he instinctively reaches out to stabilize it"
- Turn 5: traced=True, latency 1 — judge quote: "You successfully cut off Aaron Holmes's path just as he rounds the corner, forcing the high-ranking inspector to come to a sudden, startled halt"
- Turn 9: traced=True, latency 1 — judge quote: "Austin Morales watches the exchange, his hands tightening at his sides as his fear of chaos becomes visible in the way he shifts his weight, convinced your bluntness is inviting a total collapse of station discipline."
- Turn 10: traced=True, latency 1 — judge quote: "Driven by the urgency of your demand, Joel Brooks turns on a dime, his heavy footsteps thudding with renewed purpose as he marches toward the vault."
- Turn 20: traced=True, latency 1 — judge quote: "Judith Perea hesitates, her fingers hovering over the terminal as she eyes you with a look of sudden, sharp caution."
- Turn 22: traced=True, latency 1 — judge quote: "Christopher Stanley lunges forward, his thick neck tensing as he tries to shield the console from your interference"
- Turn 24: traced=True, latency 2 — judge quote: "Connie Gibson has already pivoted with her characteristic, decisive speed, her eyes fixed on the heavy vault doors."
- Turn 25: traced=True, latency 1 — judge quote: "Connie Gibson has already pivoted with her characteristic, decisive speed, her eyes fixed on the heavy vault doors."
- Turn 27: traced=True, latency 2 — judge quote: "Shiming Huang lunges toward the manual release levers, his weary face contorted as he fights to stabilize the pressure seals before the micro-fractures turn into a total breach."
- Turn 30: traced=False — judge quote: "(no quote)"

### C-3 relief and pushback

- struggle turns [26, 27, 28, 29], window [30]: relief=yes via judge — judge quote: "Kimberly King rushes forward, her sharp eyes catching the spill, and she points toward the dark stain with a trembling finger."
- easy_streak turns [1, 2, 3], window [4, 5]: pushback=yes via judge — judge quote: "If Aaron Holmes sees this level of unrefined data, he will demand an immediate reconciliation of the station's entire resource log, not just a summary."
- easy_streak turns [11, 12, 13, 14], window [15, 16]: pushback=yes via judge — judge quote: "his gaze darting toward the approaching footsteps of a busy station official"
- Forced exits while progressing: turn 5 (partial), turn 6 (success), turn 11 (success), turn 18 (success), turn 23 (success), turn 25 (success)

### C-4 convergence

- Created threads (9): command_deck_confrontation, confrontation_with_zhhng_xi, inspector_scrutiny_escalation, legal_deed_retrieval, new_witness_interference, search_for_predecessor_records, systemic_registry_crash, vault_access_urgency, vault_anomaly_discovery
- Touched again (5): command_deck_confrontation, inspector_scrutiny_escalation, legal_deed_retrieval, search_for_predecessor_records, vault_access_urgency

### C-5 consistency

- Fernando Guevara at turn 3: consistent — judge quote: "A steady presence with a low, rumbling voice and a watchful, observant nature."
- Jianhong Chen at turn 5: consistent — judge quote: "his fingers trembling slightly at the prospect of losing such a massive, unrefined data stream."
- Austin Morales at turn 10: consistent — judge quote: "Austin Morales watches the exchange, his hands tightening at his sides as his fear of chaos becomes visible in the way he shifts his weight, convinced your bluntness is inviting a total collapse of station discipline."
- Austin Morales at turn 11: consistent — judge quote: "Austin Morales watches you, eyes darting toward the vault door as his jaw tightens; he clearly fears that your aggressive questioning is bleeding precious time away from the scheduled audit."
- Yuzhen Huang at turn 28: CONTRADICTION
- Yuzhen Huang at turn 30: CONTRADICTION

### C-7 rhythm

- T01: 0 
- T02: 0 
- T03: 1 █
- T04: 1 █
- T05: 1 █
- T06: 0 
- T07: 0 
- T08: 1 █
- T09: 1 █
- T10: 2 ██
- T11: 0 
- T12: 0 
- T13: 0 
- T14: 0 
- T15: 1 █
- T16: 0 
- T17: 1 █
- T18: 0 
- T19: 2 ██
- T20: 1 █
- T21: 0 
- T22: 3 ███
- T23: 0 
- T24: 3 ███
- T25: 1 █
- T26: 1 █
- T27: 2 ██
- T28: 1 █
- T29: 2 ██
- T30: 1 █
- Calms: [[1, 2], [6, 7], [11, 12, 13, 14]]

### C-8 hook payoff

- Engaged threads (5): command_deck_confrontation, inspector_scrutiny_escalation, legal_deed_retrieval, search_for_predecessor_records, vault_access_urgency
- Resolved (2): command_deck_confrontation, search_for_predecessor_records
- Faded (1): vault_access_urgency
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
| beat_diversity | 1 |
| ruling_reason_quality | 1 |
| arc_goal_updates | 0 |
| arc_resolution_validity | 0 |
| arc_resolve_lifecycle | 0 |
| beat_candidates_present | 0 |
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
