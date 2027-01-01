# E-21 cross-server head-to-head — performance (20 runs, Joseph vs Mac)

Runs: 20 complete of 21 found | Hosts: Joseph, Mac | Genres: allied-ww2, golden-piracy, noir-1930s, space-western, zombie-survival

All timings come from the `events.jsonl` files the engine already writes; `total_ms` is client-measured and bundles network, queueing, prefill and decode. Time to first token is recorded for narration only.

## 1. Per-genre comparison

| Genre | Metric | Joseph | Mac |
|---|---|---|---|
| allied-ww2 | runs | 2 | 2 |
| allied-ww2 | turns | 60 | 60 |
| allied-ww2 | wall per run | 280.5s | 721.4s |
| allied-ww2 | LLM per run | 194.6s | 532.7s |
| allied-ww2 | combined tok/s | 159.8 | 54.6 |
| allied-ww2 | narrate tok/s | 120.4 | 47.4 |
| allied-ww2 | ruling tok/s | 173.0 | 57.1 |
| allied-ww2 | extract tok/s | 178.2 | 57.8 |
| allied-ww2 | TTFT median | 527ms | 61ms |
| allied-ww2 | TTFT max | 760ms | 66ms |
| allied-ww2 | slowest turn | 8.1s | 23.6s |
| allied-ww2 | completion tokens | 62,199 | 58,118 |
| golden-piracy | runs | 2 | 2 |
| golden-piracy | turns | 60 | 60 |
| golden-piracy | wall per run | 263.1s | 680.5s |
| golden-piracy | LLM per run | 189.6s | 499.5s |
| golden-piracy | combined tok/s | 157.6 | 53.8 |
| golden-piracy | narrate tok/s | 122.2 | 48.7 |
| golden-piracy | ruling tok/s | 179.1 | 59.2 |
| golden-piracy | extract tok/s | 172.1 | 55.5 |
| golden-piracy | TTFT median | 496ms | 61ms |
| golden-piracy | TTFT max | 747ms | 120ms |
| golden-piracy | slowest turn | 7.8s | 20.6s |
| golden-piracy | completion tokens | 59,756 | 53,787 |
| noir-1930s | runs | 2 | 2 |
| noir-1930s | turns | 60 | 60 |
| noir-1930s | wall per run | 225.2s | 661.8s |
| noir-1930s | LLM per run | 170.9s | 510.0s |
| noir-1930s | combined tok/s | 160.2 | 54.3 |
| noir-1930s | narrate tok/s | 120.2 | 44.4 |
| noir-1930s | ruling tok/s | 196.1 | 57.7 |
| noir-1930s | extract tok/s | 172.2 | 58.1 |
| noir-1930s | TTFT median | 447ms | 60ms |
| noir-1930s | TTFT max | 701ms | 96ms |
| noir-1930s | slowest turn | 7.4s | 23.3s |
| noir-1930s | completion tokens | 54,765 | 55,393 |
| space-western | runs | 2 | 2 |
| space-western | turns | 60 | 60 |
| space-western | wall per run | 224.6s | 657.2s |
| space-western | LLM per run | 169.8s | 496.5s |
| space-western | combined tok/s | 158.6 | 52.4 |
| space-western | narrate tok/s | 112.5 | 45.3 |
| space-western | ruling tok/s | 199.1 | 61.3 |
| space-western | extract tok/s | 172.0 | 54.1 |
| space-western | TTFT median | 461ms | 60ms |
| space-western | TTFT max | 772ms | 65ms |
| space-western | slowest turn | 6.8s | 22.2s |
| space-western | completion tokens | 53,862 | 52,061 |
| zombie-survival | runs | 2 | 2 |
| zombie-survival | turns | 60 | 60 |
| zombie-survival | wall per run | 241.2s | 668.5s |
| zombie-survival | LLM per run | 179.2s | 508.4s |
| zombie-survival | combined tok/s | 160.1 | 53.8 |
| zombie-survival | narrate tok/s | 123.9 | 47.6 |
| zombie-survival | ruling tok/s | 186.8 | 59.8 |
| zombie-survival | extract tok/s | 173.7 | 55.6 |
| zombie-survival | TTFT median | 453ms | 60ms |
| zombie-survival | TTFT max | 724ms | 66ms |
| zombie-survival | slowest turn | 7.4s | 23.0s |
| zombie-survival | completion tokens | 57,355 | 54,684 |

## 2. Per-host stage profile

| Host | Runs | Narrate | Ruling | Extract | Extract: scene | Extract: state | Extract: record | Prompt tokens | Completion tokens |
|---|---|---|---|---|---|---|---|---|---|
| Joseph | 10 | 30% | 11% | 59% | 27% | 12% | 20% | 5,319,684 | 287,937 |
| Mac | 10 | 29% | 13% | 58% | 29% | 9% | 20% | 5,365,325 | 274,043 |

## 3. Per-run detail

| Run | Genre | Host | Turns | Wall | LLM | Combined tok/s | Narrate tok/s | Ruling tok/s | Extract tok/s | TTFT med | TTFT max | Slowest turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1152_allied-ww2_30t | allied-ww2 | Joseph | 30 | 275.2s | 188.8s | 161.5 | 120.6 | 176.7 | 180.5 | 532ms | 747ms | T20 7.2s |
| 1157_allied-ww2_30t | allied-ww2 | Joseph | 30 | 285.8s | 200.4s | 158.2 | 120.3 | 169.5 | 175.9 | 523ms | 760ms | T29 8.1s |
| 1252_allied-ww2_30t | allied-ww2 | Mac | 30 | 692.3s | 510.6s | 54.7 | 47.9 | 56.8 | 57.9 | 61ms | 66ms | T25 22.1s |
| 1304_allied-ww2_30t | allied-ww2 | Mac | 0 | 0.0s | 0.0s | 0.0 | 0.0 | 0.0 | 0.0 | 0ms | 0ms | T0 0.0s |
| 1306_allied-ww2_30t | allied-ww2 | Mac | 30 | 750.5s | 554.7s | 54.4 | 47.0 | 57.5 | 57.7 | 60ms | 64ms | T27 23.6s |
| 1143_golden-piracy_30t | golden-piracy | Joseph | 30 | 261.7s | 190.4s | 159.1 | 123.5 | 183.5 | 172.9 | 492ms | 747ms | T17 7.6s |
| 1147_golden-piracy_30t | golden-piracy | Joseph | 30 | 264.6s | 188.8s | 156.0 | 120.9 | 175.0 | 171.3 | 521ms | 597ms | T7 7.8s |
| 1228_golden-piracy_30t | golden-piracy | Mac | 30 | 677.3s | 493.3s | 53.3 | 49.0 | 59.4 | 54.4 | 61ms | 120ms | T26 20.6s |
| 1240_golden-piracy_30t | golden-piracy | Mac | 30 | 683.7s | 505.7s | 54.4 | 48.4 | 59.1 | 56.4 | 61ms | 63ms | T22 20.0s |
| 1118_noir-1930s_30t | noir-1930s | Joseph | 30 | 223.3s | 168.6s | 159.7 | 120.3 | 199.3 | 170.7 | 447ms | 701ms | T25 7.4s |
| 1118_noir-1930s_30t | noir-1930s | Mac | 30 | 654.2s | 513.3s | 55.6 | 41.3 | 60.6 | 60.4 | 60ms | 63ms | T15 20.6s |
| 1122_noir-1930s_30t | noir-1930s | Joseph | 30 | 227.1s | 173.2s | 160.8 | 120.2 | 192.9 | 173.7 | 447ms | 508ms | T20 6.9s |
| 1130_noir-1930s_30t | noir-1930s | Mac | 30 | 669.3s | 506.6s | 53.0 | 47.1 | 55.0 | 55.6 | 60ms | 96ms | T1 23.3s |
| 1126_space-western_30t | space-western | Joseph | 30 | 222.1s | 168.8s | 155.5 | 115.5 | 197.6 | 166.6 | 454ms | 772ms | T19 6.8s |
| 1130_space-western_30t | space-western | Joseph | 30 | 227.0s | 170.8s | 161.7 | 109.3 | 200.5 | 177.1 | 465ms | 764ms | T25 6.7s |
| 1142_space-western_30t | space-western | Mac | 30 | 667.8s | 510.7s | 51.9 | 45.6 | 60.2 | 53.3 | 60ms | 63ms | T1 22.2s |
| 1153_space-western_30t | space-western | Mac | 30 | 646.5s | 482.2s | 53.0 | 44.9 | 62.4 | 54.9 | 60ms | 65ms | T1 21.1s |
| 1134_zombie-survival_30t | zombie-survival | Joseph | 30 | 243.8s | 180.8s | 160.1 | 127.2 | 182.3 | 173.2 | 451ms | 502ms | T16 7.4s |
| 1138_zombie-survival_30t | zombie-survival | Joseph | 30 | 238.6s | 177.5s | 160.0 | 120.5 | 191.5 | 174.2 | 484ms | 724ms | T16 7.1s |
| 1205_zombie-survival_30t | zombie-survival | Mac | 30 | 698.8s | 533.9s | 53.4 | 48.9 | 58.2 | 54.6 | 60ms | 66ms | T16 23.0s |
| 1217_zombie-survival_30t | zombie-survival | Mac | 30 | 638.2s | 482.8s | 54.2 | 46.1 | 61.5 | 56.6 | 60ms | 66ms | T27 20.3s |

## 4. Totals

- LLM time across all complete runs: 6902.2s
- Completion tokens: 561,980
- Prompt tokens: 10,685,009
- Mean combined throughput: 81.4 tok/s

## 5. Runs with incomplete data

- 1304_allied-ww2_30t: no turn events
- 1304_allied-ww2_30t: no stage timings
