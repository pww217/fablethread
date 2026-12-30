---
title: "Eval scorecard by design criterion, World-step switch, and first 30-turn baseline"
status: up-next
urgency: 4
size: large
created: 2026-12-29
ticket_id: I-49
labels:
  - eval
  - scoring
  - baseline
design: ../../docs/design/eval-scorecard-baseline-design.md
plan:
pr:
  url:
  branch:
---

## Description

Eval reports today say whether the engine obeys its own mechanics, not whether the game is good, and nothing can show what a single system contributes. This ticket covers three things, in order:

1. A scorecard report scored by the PRD's design criteria (C-1 to C-8), qualitative first. The existing mechanical checkers stay only as a short defect-signal list with no pass rate.
2. A switch to skip the World step (`--no-world`), so one system can be compared on and off.
3. The first baseline: five genre and persona pairings, two runs each, 30 turns each (10 runs), plus the same five pairings once each with the World step off (5 runs).
4. Two model servers used at once, one run per server: Joseph (LM Studio) and the Mac (MLX). The harness gains a `--host` flag, and every run records its server and model.

The design doc is the full specification, including the implementation steps: `docs/design/eval-scorecard-baseline-design.md`. There is no separate plan document. Every command to run is written out in its Steps 7 to 9.

## Why

Evidence from the four usable runs of 2026-12-10 (80 turns):

- The noir run reports 97.8% with 32 of 32 checkers passing, yet the player fires a revolver in a city at turn 11 and nothing in the world responds. Two checkers passed with "no GM beat to evaluate" and "nothing to verify".
- The rubric (`docs/ev/RUBRIC.md`) still describes removed mechanics (beat expiry, Curtain Call, the Storyteller step).
- The PRD marks every automatic measure for its criteria as "needs an audit script". None exists.
- No eval has ever changed one system to see its effect.
- No 30-turn run has ever been made; the longest before this was 25 turns.

## Owner decisions (2026-12-27 and 2026-12-28)

- Reports are qualitative first and scored by criterion. Mechanical checkers are a directional signal only.
- Criteria change: C-3 measures relief when struggling and pushback when winning too easily (relief first). C-6 (voice) is dropped. C-1 is owner-rated only. The measures for C-2, C-4, C-7 and C-8 are replaced because the PRD's versions would pass the game as it is.
- Pairings: noir-1930s driven, space-western speedrunner, zombie-survival cautious, golden-piracy completionist, allied-ww2 aggressive.
- One source model for everything: `huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated`. It runs on two servers, each holding one copy for the whole job: Joseph at `http://10.75.100.51:1234/v1` as `gemma-4-26b-a4b-it-abliterated-i1`, and the Mac at `http://10.75.100.50:8000/v1` as `leonsarmiento/Huihui-gemma-4-26B-A4B-it-6bit-XL-mlx`. Loading another model takes too long, so nothing in an eval may request any other model.
- Two servers may be used at once, never two runs on one server (decided 2026-12-29). Each pairing stays on one server: noir-1930s and space-western on the Mac, zombie-survival, golden-piracy and allied-ww2 on Joseph.
- The two servers compress the model differently. Nobody has compared their outputs. Step 7b of the design doc sends the same two engine prompts to both servers and the agent doing the work judges the replies against written tests. If they are judged different, all 15 runs go to Joseph, one at a time.
- No scripted probes in the baseline. Runs are ordinary non-deterministic playthroughs.
- The owner rates one run per genre.
- The baseline runs before any redesign. The thread replacement and the World step redesign each get their own design doc, written after the baseline numbers exist.

## Phases

- [x] Phase 0 — Fix B-56 (Step 0): the server-address check in the LLM client. Own commit, prefix `[base-url] [B-56]`. Comes first because the new `--host` flag relies on it.
- [x] Phase 1 — Code and docs (Steps 1 to 6 of the design doc): the `game.world_enabled` switch, the `--no-world`, `--host` and `--group-suffix` flags on `play`, the `--host` and `--model` flags on `prompt-eval call`, the run metadata fields, the scorecard module and command, the doc updates. One commit on `main`, prefix `[eval-scorecard] [I-49]`.
- [ ] Phase 2 — Baseline runs, 10 runs of 30 turns (Steps 7a to 7d), one run per server at a time. Starts with the server check and the two-server comparison, which the agent judges.
- [ ] Phase 3 — World-step-off runs, 5 runs of 30 turns (Step 8), each pairing on the same server as its baseline.
- [ ] Phase 4 — Score all 15 runs, write the group report, copy the scorecards, the two-server comparison and its verdict to `evals/reports/baseline-2026-12/`, commit them (Step 9).
- [ ] Phase 5 — Owner rates one run per genre. Compare the owner's ratings with the automatic measures and record which measures agree.

## Handoff notes

- Start with the Implementation Layer of the design doc and work through Steps 0 to 9 in order. Do not redesign anything; the measures and the commands are fixed.
- Work on `main`. Do not create a branch or worktree. Do not edit any prompt file.
- Three things in the repository are not part of this work and must be left alone: `scripts/debug/model_bench.py`, `scripts/debug/mtp_bench.py` and `.openchamber/`. They are untracked, so a plain `git status` is never clean.
- Never run two eval runs against the same server at the same time, and never load or switch models on a server.
- Each play run and each scoring command takes longer than one foreground command may run. Start them in the background and wait for the completion notice.
- Judge the two servers yourself in Step 7b, by the written tests there. Stop and tell the owner when a step says to. The steps that say so: uncommitted tracked changes before the runs (7a), a server that does not answer or does not hold the expected model (7a), a reply from Joseph that fails a test (7b), a verdict of `different` (7b: tell the owner, then continue on Joseph), and a run whose metadata does not match its command (7d).
- Nothing in this ticket has been built or run. The design doc was reviewed against the source on 2026-12-29.

## Dec 10 reference numbers

Computed from the 2026-12-10 runs on 2026-12-27, for comparison with the baseline:

| Signal | Value |
|---|---|
| World step beat candidates generated / consumed | 240 / 80 |
| State changes written by the World step | 0 |
| Turns with a threat-thread signal in the convergence score | 78 of 80 |
| Turns in the CLIMAX phase / RESOLUTION / BREATHER | 25 / 4 / 5 of 80 |
| Turns where final difficulty was lower than original, right after a failed roll | 6 of 31 |
| Turns where difficulty was raised | 0 |
| Threads created by the Record step, touched again on a later turn | 25 of 90 |
| Threads open at the end of a run | 3 to 7 |
| Completed threads retired as "faded from relevance" | 11 of 34 |
| Location changes across all four runs | 1 |
| Sanitizer runs that replaced world state | 0 of 12 |
| Turns in the CLIMAX phase, noir run | 5 of 20 |

The two allied-ww2 runs from that day have empty event files and are not counted.

## Progress log

- 2026-12-29 — Ticket created. Design doc written and reviewed against source. Nothing implemented yet.
- 2026-12-29 — The owner asked for the two servers to be judged by the agent, not by the owner, and to use the prompt-eval tooling. Step 7b now sends two real engine prompts (narrate and ruling for turn 11 of the Dec 10 noir run) to both servers through `prompt-eval call`, which gains `--host` and `--model`. Two scenario files were added for it. Bug B-56 was brought in as Step 0, because the `--host` flag passes addresses through the code it fixes. The Mac's model has still not been called.
- 2026-12-29 — Second review against source, after the owner chose to use the Mac as a second model server. Added to the design: the `--host` and `--group-suffix` flags, the `host` run-metadata field, the per-pairing server assignment, the two-server comparison file, and rules for one run per server. Also fixed for handoff: the run commands set the server address in full because of bug B-56, the clean-tree check ignores untracked files, the commit prefix carries the ticket id, and runs are started as background commands. Design doc status set to `reviewed`. The Mac's model has not been called yet.
- 2026-12-30 — Step 0 done: `_normalize_base_url` extracted in `fablethread/llm_client.py`, pinned by `tests/test_llm_client_base_url.py`; B-56 ticket set to done; committed `02764926` `[base-url] [B-56]`. Steps 1–5 implemented: `world_enabled` config + `--no-world` skip in `turn.py` (logs `turn.world_skipped`), `--host`/`--model` on `prompt-eval call`, `--host`/`--group-suffix`/`--no-world` on `play`, run-meta gains persona/model/host/world_enabled/flags and real actual_turns/duration_ms, `ev/scorecard.py` + `ev/scorecard_lexicon.py` with the `scorecard` command wired into the dispatcher. Measures verified against the Dec 10 noir run with a stub judge (C-2 lists turn 11; C-4 gives 8 of 11 — the design's verification text says 8 of 27, which could not be reproduced under any counting; the numerator 8 matches). `make check` and `make test` pass.
- 2026-12-30 — Step 6 docs done: COMMANDS.md (scorecard, play flags, prompt-eval call flags), EVAL-RUNS.md (run-meta example updated, baseline procedure replaces the multi-persona loop), RUBRIC.md reduced to the defect-signal checker list (42 deterministic + 4 LLM, verified against the registry), CHECKERS.md first paragraph + stale rubric/convergence references fixed, OVERVIEW.md World-step row + repomap.md entries. `full-eval` target deleted from the Makefile. Verification runs: `--no-world` 1-turn run passed (empty world output, `turn.world_skipped` in logs/game.log, `world_enabled: false` in run-meta, group dir ends `-no-world`; run deleted afterwards). Step 7a server checks: both servers answer; Joseph lists `gemma-4-26b-a4b-it-abliterated-i1`; the Mac lists three models and reports the expected one as `leonsarmiento--Huihui-gemma-4-26B-A4B-it-6bit-XL-mlx` (double dash, not the design's slash form) — per 7a the reported name is used in every Mac command; owner to be told.
- 2026-12-30 — **Step 7b STOPPED; baseline blocked; owner decision needed.** The Mac verification run (`--host`/`--group-suffix`, 1 turn) failed at `prepare_seed`: the Mac model produced 32,768 tokens (OMLX output cap) of non-JSON, twice — run deleted. The four 7b calls then showed both chosen models are reasoning models that cannot complete the engine's prompts: Joseph narrate = empty content (reasoning consumed exactly the 16,384-token `num_ctx`: 5,388 prompt + 10,996 reasoning); Joseph ruling = fine (54 tokens, 1.2s); Mac narrate = rejected by the oMLX prefill memory guard (~55 GB in use vs 55.21 GB limit); Mac ruling = empty content (32,768 reasoning tokens over 693s). Joseph (reference) failing a test triggers the 7b stop rule, so no runs were started; the `different` fallback (all 15 on Joseph) is also unrunnable because Joseph's narrate produces no content. Evidence: `evals/reports/baseline-2026-12/backend-check/` (four reply files + `VERDICT.md`, verdict `different`). Also found and ticketed as B-57: `build_prompt_context` hardcodes `user_input: ""`, so the re-rendered 7b prompts lacked the turn-11 player input the original engine prompts had.
- 2026-12-30 — Steps 1–6 committed as `bac0078d` (code + docs + this ticket); 7b evidence and B-57 committed as `e0318b28`. Remaining verification done: `ev.py scorecard --save-dir evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1` ran end-to-end with the real judge and wrote a well-formed `scorecard.md`: C-2 lists turn 11 as a dramatic action (traced, judge quote "Ignoring the startled looks of the patrons"), C-4 shows 8 of 11 threads touched again (design's verification text says 8 of 27 — 27 not reproducible under any counting; numerator 8 matches), defect signals sorted largest-first, no pass rate anywhere. Steps 7c–9 (the 15 baseline runs, ablation, scoring, preservation) remain blocked on the owner decision described above; no run directories were kept.
- 2026-12-30 — **7b re-run done, verdict `alike`; Steps 7c–9 started; first two baseline runs failed, Joseph retry running.** Committed `73662993` (no-reasoning trio on every eval-tooling call path — `_call_llm_checker` (also covers the scorecard judge), `prompt_eval.py` (3 calls), `play.py` LLM player, `turn.py` warmup; B-57 fix + test; 7b re-run evidence + VERDICT.md verdict `alike`: all four replies answer, right shape, grounded, alike in quality; the first attempt's failure was hardware/config — reasoning models with reasoning on + the Mac memory guard — not quality). Both servers probed honoring `reasoning_effort="none"`. Baseline runs 1–2 (started together per 7d): Mac noir-1930s failed at `prepare_seed` — oMLX could not load Huihui: "projected memory 62.80GB would exceed the metal_cap memory ceiling 57.53GB (current: 40.55GB, model: 22.25GB)"; Huihui had been loaded for the 7b calls minutes earlier and was evicted when idle; the ~40 GB in use includes the supervising session's own Qwen4 model on the same server (cannot be unloaded mid-task; its KV cache grows with the conversation). Run dir: `evals/runs/2026-12-30_73662993_73662993-mlx/0208_noir-1930s_30t`. Joseph zombie-survival failed at `prepare_seed` parse — the abliterated model returned fenced JSON with the key closing quote misplaced/missing before a quoted value (`"id : "mycelium_patterns"` / `"id: "hidden_cache"`, 2 of 2 attempts), a shape `_find_json`'s repairs did not cover; run dir `evals/runs/2026-12-30_73662993_73662993/0208_zombie-survival_30t`. The same response hallucinated `meta.setting_pack: mycelium_echoes` — cosmetic only (play takes the pack from `--pack`; nothing reads `meta.setting_pack` during a run). Fixed `_find_json` with a targeted repair + `tests/test_find_json_repairs.py` (verified against both saved failure files; valid JSON with a string value ending in `word: ` is not corrupted); committed `36b49f4c`. Joseph zombie retry (7d.4 attempt 2) running: `evals/runs/2026-12-30_36b49f4c_36b49f4c/0219_zombie-survival_30t`, run-meta verified, past `prepare_seed`. Mac retry waits on the owner's memory decision (raise `iogpu.wired_limit_mb` / free ~5.3 GB / Joseph-only baseline).
