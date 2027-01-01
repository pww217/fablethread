# E-21 cross-server head-to-head — performance (20 runs, Joseph vs Mac)

Runs: 20 complete of 21 found | Hosts: Joseph, Mac | Genres: allied-ww2, golden-piracy, noir-1930s, space-western, zombie-survival

All timings come from the `events.jsonl` files the engine already writes; `total_ms` is client-measured and bundles network, queueing, prefill and decode. Time to first token is recorded for narration only.

## 1. Per-genre comparison

| Genre | Metric | Joseph | Mac |
|---|---|---|---|
| allied-ww2 | runs | 2 | 2 |
| allied-ww2 | turns | 60 | 60 |
| allied-ww2 | wall per run | 304.1s | 744.3s |
| allied-ww2 | LLM per run | 207.8s | 553.4s |
| allied-ww2 | combined tok/s | 159.6 | 55.3 |
| allied-ww2 | narrate tok/s | 123.6 | 48.7 |
| allied-ww2 | ruling tok/s | 165.6 | 56.3 |
| allied-ww2 | extract tok/s | 178.4 | 58.7 |
| allied-ww2 | TTFT median | 561ms | 60ms |
| allied-ww2 | TTFT max | 776ms | 66ms |
| allied-ww2 | slowest turn | 8.1s | 22.5s |
| allied-ww2 | completion tokens | 66,334 | 61,254 |
| golden-piracy | runs | 2 | 2 |
| golden-piracy | turns | 60 | 60 |
| golden-piracy | wall per run | 252.4s | 679.1s |
| golden-piracy | LLM per run | 185.5s | 504.2s |
| golden-piracy | combined tok/s | 157.1 | 55.4 |
| golden-piracy | narrate tok/s | 119.5 | 48.1 |
| golden-piracy | ruling tok/s | 179.4 | 58.8 |
| golden-piracy | extract tok/s | 171.8 | 58.6 |
| golden-piracy | TTFT median | 504ms | 60ms |
| golden-piracy | TTFT max | 783ms | 64ms |
| golden-piracy | slowest turn | 7.6s | 25.9s |
| golden-piracy | completion tokens | 58,288 | 55,902 |
| noir-1930s | runs | 2 | 2 |
| noir-1930s | turns | 60 | 60 |
| noir-1930s | wall per run | 439.7s | 713.7s |
| noir-1930s | LLM per run | 337.7s | 540.6s |
| noir-1930s | combined tok/s | 82.1 | 53.5 |
| noir-1930s | narrate tok/s | 44.0 | 46.1 |
| noir-1930s | ruling tok/s | 112.3 | 58.5 |
| noir-1930s | extract tok/s | 98.5 | 56.3 |
| noir-1930s | TTFT median | 2175ms | 61ms |
| noir-1930s | TTFT max | 6715ms | 65ms |
| noir-1930s | slowest turn | 25.2s | 22.8s |
| noir-1930s | completion tokens | 55,484 | 57,799 |
| space-western | runs | 2 | 2 |
| space-western | turns | 60 | 60 |
| space-western | wall per run | 226.7s | 692.5s |
| space-western | LLM per run | 172.4s | 521.8s |
| space-western | combined tok/s | 159.9 | 53.4 |
| space-western | narrate tok/s | 114.0 | 43.5 |
| space-western | ruling tok/s | 199.0 | 62.1 |
| space-western | extract tok/s | 172.2 | 56.1 |
| space-western | TTFT median | 452ms | 60ms |
| space-western | TTFT max | 780ms | 84ms |
| space-western | slowest turn | 7.3s | 27.0s |
| space-western | completion tokens | 55,114 | 55,731 |
| zombie-survival | runs | 2 | 2 |
| zombie-survival | turns | 60 | 60 |
| zombie-survival | wall per run | 231.1s | 636.3s |
| zombie-survival | LLM per run | 173.7s | 487.7s |
| zombie-survival | combined tok/s | 163.2 | 55.5 |
| zombie-survival | narrate tok/s | 122.9 | 44.6 |
| zombie-survival | ruling tok/s | 192.9 | 61.1 |
| zombie-survival | extract tok/s | 177.1 | 59.3 |
| zombie-survival | TTFT median | 450ms | 60ms |
| zombie-survival | TTFT max | 516ms | 68ms |
| zombie-survival | slowest turn | 7.1s | 21.8s |
| zombie-survival | completion tokens | 56,671 | 54,108 |

## 2. Per-host stage profile

| Host | Runs | Narrate | Ruling | Extract | Extract: scene | Extract: state | Extract: record | Prompt tokens | Completion tokens |
|---|---|---|---|---|---|---|---|---|---|
| Joseph | 10 | 30% | 11% | 59% | 27% | 12% | 21% | 5,329,792 | 291,891 |
| Mac | 10 | 29% | 12% | 58% | 30% | 9% | 19% | 5,436,660 | 284,794 |

## 3. Per-run detail

| Run | Genre | Host | Turns | Wall | LLM | Combined tok/s | Narrate tok/s | Ruling tok/s | Extract tok/s | TTFT med | TTFT max | Slowest turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0929_allied-ww2_30t | allied-ww2 | Joseph | 30 | 305.2s | 207.8s | 159.7 | 121.1 | 165.1 | 179.7 | 577ms | 776ms | T21 8.1s |
| 0935_allied-ww2_30t | allied-ww2 | Joseph | 30 | 303.1s | 207.8s | 159.6 | 126.0 | 166.1 | 177.1 | 529ms | 594ms | T25 8.0s |
| 1025_allied-ww2_30t | allied-ww2 | Mac | 30 | 712.8s | 533.0s | 55.0 | 47.3 | 55.8 | 58.8 | 61ms | 66ms | T14 21.2s |
| 1038_allied-ww2_30t | allied-ww2 | Mac | 30 | 775.9s | 573.7s | 55.7 | 50.0 | 56.9 | 58.6 | 60ms | 64ms | T11 22.5s |
| 0921_golden-piracy_30t | golden-piracy | Joseph | 30 | 241.7s | 178.8s | 154.2 | 116.1 | 181.3 | 167.2 | 510ms | 783ms | T12 6.7s |
| 0925_golden-piracy_30t | golden-piracy | Joseph | 30 | 263.2s | 192.2s | 159.8 | 122.4 | 177.6 | 176.2 | 503ms | 563ms | T13 7.6s |
| 1002_golden-piracy_30t | golden-piracy | Mac | 30 | 674.5s | 507.9s | 55.2 | 48.0 | 58.5 | 58.5 | 60ms | 62ms | T27 23.0s |
| 1013_golden-piracy_30t | golden-piracy | Mac | 30 | 683.8s | 500.5s | 55.7 | 48.2 | 59.1 | 58.6 | 61ms | 64ms | T15 25.9s |
| 0839_noir-1930s_30t | noir-1930s | Joseph | 30 | 648.8s | 502.2s | 54.4 | 25.5 | 78.6 | 68.2 | 5000ms | 6715ms | T1 25.2s |
| 0839_noir-1930s_30t | noir-1930s | Mac | 30 | 707.3s | 541.5s | 53.8 | 46.8 | 59.1 | 56.3 | 61ms | 64ms | T8 22.8s |
| 0901_noir-1930s_30t | noir-1930s | Joseph | 30 | 230.6s | 173.2s | 162.5 | 114.4 | 197.1 | 176.7 | 456ms | 528ms | T8 7.3s |
| 0901_noir-1930s_30t | noir-1930s | Mac | 30 | 720.1s | 539.6s | 53.1 | 45.5 | 57.9 | 56.2 | 60ms | 65ms | T9 22.2s |
| 0905_space-western_30t | space-western | Joseph | 30 | 230.0s | 174.7s | 157.9 | 116.3 | 198.5 | 168.9 | 448ms | 780ms | T20 7.3s |
| 0909_space-western_30t | space-western | Joseph | 30 | 223.4s | 170.0s | 161.9 | 111.5 | 199.5 | 175.5 | 455ms | 522ms | T12 6.5s |
| 0913_space-western_30t | space-western | Mac | 0 | 0.0s | 0.0s | 0.0 | 0.0 | 0.0 | 0.0 | 0ms | 0ms | T0 0.0s |
| 0915_space-western_30t | space-western | Mac | 30 | 700.1s | 532.4s | 51.6 | 44.6 | 61.0 | 53.1 | 60ms | 84ms | T20 27.0s |
| 0927_space-western_30t | space-western | Mac | 30 | 685.0s | 511.3s | 55.3 | 42.3 | 63.2 | 59.1 | 60ms | 64ms | T20 23.5s |
| 0913_zombie-survival_30t | zombie-survival | Joseph | 30 | 215.3s | 163.7s | 161.6 | 115.4 | 194.3 | 175.7 | 443ms | 516ms | T13 6.4s |
| 0916_zombie-survival_30t | zombie-survival | Joseph | 30 | 247.0s | 183.6s | 164.6 | 128.7 | 191.5 | 178.3 | 457ms | 515ms | T17 7.1s |
| 0939_zombie-survival_30t | zombie-survival | Mac | 30 | 640.9s | 489.5s | 55.4 | 45.0 | 61.1 | 58.9 | 60ms | 68ms | T9 21.6s |
| 0950_zombie-survival_30t | zombie-survival | Mac | 30 | 631.6s | 485.8s | 55.6 | 44.1 | 61.1 | 59.6 | 60ms | 66ms | T30 21.8s |

## 4. Totals

- LLM time across all complete runs: 7369.3s
- Completion tokens: 576,685
- Prompt tokens: 10,766,452
- Mean combined throughput: 78.3 tok/s

## 5. Runs with incomplete data

- 0913_space-western_30t: no turn events
- 0913_space-western_30t: no stage timings
