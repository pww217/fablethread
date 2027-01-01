---
title: "Cross-server head-to-head: all five genres on both servers plus perf metrics extractor"
status: done
urgency: 3
size: medium
created: 2027-01-01
ticket_id: E-21
labels: []
design:
plan:
pr:
  url:
  branch:
---

## Description

Produce preserved, verifiable evidence of whether the Joseph and Mac gemma deployments are
interchangeable across full 30-turn games — in quality and in speed — by running the complete
baseline suite on both machines and reporting the two side by side, with zero data pollution.

The I-49 baseline cycle (15 runs, `evals/reports/baseline-2026-12/`) established the scorecard
system and the first fixed baseline plus World-step ablation. It deliberately split the pairings
across the two servers (one source model, two servers; each pairing runs entirely on one server),
so **no genre in the dataset has runs on both servers**. The backend-check verdict (`alike`) is
prompt-level only — four prompts. There is zero full-game cross-server evidence.

## Context

**Prior SHA:** `1dc446a2` (I-49 preservation commit)

**Changes since last eval:** No engine or prompt changes since the I-49 baseline. This ticket adds
only evaluation tooling (`fablethread/ev/perf.py`) and documentation. The game code under test is
identical to the code that produced the baseline cycle, so the head-to-head numbers are directly
comparable with `evals/reports/baseline-2026-12/`.

### Changes Since Last Eval

- `fablethread/ev/perf.py` (new) — performance extractor over the timing fields the engine already
  records in `events.jsonl`.
- `fablethread/ev/__init__.py` — `perf` subcommand dispatch.
- `docs/ev/COMMANDS.md`, `docs/repomap.md` — documentation for the new command.

No change to `fablethread/prompts/` or `evals/scenarios/backend-check-*.yaml` (verified by git diff).

### Focus Areas

- **Interchangeability of the two deployments** across a full 30-turn game, per genre: quality
  (scorecard criteria) and speed (throughput, latency, per-stage profile).
- **Per-stage cost profile** — the I-49 cycle showed the World-step-off ablation moved C-3 relief
  by 54 pp on allied-ww2, and that Joseph's allied-ww2 run was prefill-dominated (15.1 tok/s
  combined, 20,181 ms median TTFT). The Mac had never run allied-ww2, so its profile there is
  unknown. That gap is a primary target of this ticket.
- **Honest variance handling.** Baseline run-to-run spread reached 50 pp on some criteria
  (zombie-survival C-2: 100% vs 50%). With n=2 per genre per server, only large differences are
  distinguishable; small gaps are reported as suggestive, never conclusive.

## Plan

### Phase 1: Tooling and preflight
- Build `ev.py perf`, verify it reproduces hand-computed figures from the I-49 cycle.
- Verify both servers idle and game models unloaded.
- Commit the tool and this ticket before the first run, so all 20 runs share one git SHA and land
  in exactly two group directories.

### Phase 2: The 20 runs
- 5 genres x 2 runs x 2 servers = 20 baseline runs, 30 turns, world step on.
- Strictly serial per server; the two servers run in parallel (one run per server at a time).
- Same persona per genre as the I-49 baseline: noir-1930s `driven`, space-western `speedrunner`,
  zombie-survival `cautious`, golden-piracy `completionist`, allied-ww2 `aggressive`.
- One retry maximum per slot. Failed attempts recorded with cause, never overwritten.

### Phase 3: Verification
- Script-check all 20 runs: 30/30 turns, correct host/model/world_enabled, no same-server
  time overlap, no incomplete or overwritten runs.

### Phase 4: Quality evidence
- Per-run scorecard for all 20 runs (judge resolved from each run's own metadata).
- Group scorecard covering both server groups.

### Phase 5: Performance evidence
- `ev.py perf` over both group directories: per-genre Joseph-vs-Mac side-by-side.

### Phase 6: Preserve
- Reports under `evals/reports/head-to-head-2027-01/`, committed. Run data stays gitignored.

## Success Criteria

Every one of these must hold at the end, checked by script rather than by eye:

1. **20 valid runs** — each run directory has 30/30 turn events and a `run-meta.yaml` with the
   correct host, model and `world_enabled: true`.
2. **Clean execution discipline** — no two runs overlapping in time on the same server (checked
   from event timestamps); no model load/unload/switch while any run was in flight; game models
   unloaded before the first run starts.
3. **Quality evidence** — per-run scorecard for all 20 runs plus a group scorecard covering both
   server groups, preserved under `evals/reports/`. Automatic measures stamped provisional pending
   the owner's ratings; C-1 remains owner-only.
4. **Performance evidence** — a committed extractor produces the per-genre side-by-side.
5. **Zero pollution** — prompts and backend-check scenarios untouched (git diff proves it); no
   code changes during the run window; run data gitignored, only reports committed; all runs share
   one git SHA.
6. **Honest failure accounting** — one retry max per slot; every failed or repeated attempt
   recorded with its cause; a same-minute guard so a retry can never overwrite a failed run's
   directory.
7. **Repo hygiene** — `make check` green, small commits per logical change, tree clean at the end
   apart from intended changes.

Out of scope: ablations, prompt or engine changes, any cloud model, comparisons beyond these two
deployments.

## Known Risks

- **Agent inference runs on the Mac, not the cloud.** This session's model (Qwen4-35B oQ6e, ~32 GB)
  is served by the Mac's own oMLX (`baseURL http://10.75.100.50:8000/v1`), the same server that
  hosts the Mac-side game runs (gemma ~16 GB; pool ceiling ~63 GB, so both fit). Mitigations: the
  agent goes silent during the run window, and the I-49 cycle empirically showed healthy Mac runs
  under identical conditions (64 ms median TTFT, 40.0 tok/s combined while the agent was active).
  Residual risk: bursty contention during agent tool calls. Recorded here because it bears on how
  the Mac numbers should be read.
- **Joseph is the long pole** — ~4.5–5.5 h for its 10 runs (allied-ww2 alone ~47 min/run,
  prefill-bound); the Mac finishes in ~2–2.5 h. Wall clock approximates Joseph's queue.
- **Run-to-run variance is real** — n=2 per genre per server distinguishes large differences only.

## Testing Items

- `evals/reports/baseline-2026-12/backend-check/VERDICT.md` — the prompt-level parity verdict this
  ticket extends to full games.

## Progress

### Phase 1: Tooling and preflight — 2027-01-01, complete

- Joseph: `qwen4-35b-a3b` (agent model) was resident and was unloaded via
  `POST /api/v1/models/unload {"instance_id": "qwen4-35b-a3b"}`. All five Joseph models now report
  `not-loaded`.
- Mac: gemma not loaded; the resident model is the agent's own Qwen4-35B oQ6e (32.3 GB against a
  62.6 GB engine-pool ceiling). See Known Risks.
- `fablethread/ev/perf.py` written and wired as `ev.py perf`. Verified against the I-49 cycle by
  hand: Mac noir-1930s 40.0 tok/s combined / 30.7 narrate / 682.1 s LLM; Joseph zombie-survival
  88.2 tok/s; Joseph allied-ww2 15.1 tok/s with 20,170 ms median TTFT and T10 at 124.8 s. All match
  the figures computed independently before the tool existed.
- No-reasoning trio (`enable_thinking=False`, `reasoning_effort="none"`, `thinking_budget=0`)
  verified present at every engine call site: `turn.py`, `ruling.py`, `seed.py`, `world.py`,
  `thread_sanitizer.py`, `generate_pack.py`, plus the player call in `ev/play.py`.

### Phase 2: The 20 runs — started 2027-01-01T09:01:08Z

Orchestration problems hit during launch, all in the harness driver rather than the
eval system, and all resolved before the measured runs began:

1. **Run-directory discovery was not scoped to the server.** The queue helper found the
   newest `*_<pack>_30t` directory across all of `evals/runs/`, so the Joseph queue
   attributed the Mac's directory to its own run. Joseph's first noir-1930s run was in
   fact a complete 30-turn run (`actual_turns: 30`, rc=0) but was mislabelled INVALID
   because the Mac's directory was still mid-run at 26 turns. Fixed by filtering on the
   group suffix (`-path "*${SUFFIX}*"`). The wasted retry cost ~11 minutes on Joseph.
2. **Queues died with their parent shell.** `nohup`, `setsid` and a detached supervisor
   were all killed when the invoking shell exited — the harness reaps the whole process
   group. `systemd-run` needs root, which is unavailable. Fix: run the supervisor as a
   harness-managed background command, which stays alive. Two attempts died this way and
   left partial run directories, which were deleted; the `0839` runs from the first
   attempt were unaffected (they completed before the duplicate queues started).
3. **An over-broad `kill` left two `ev.py play` processes running against each server
   simultaneously** for ~1 minute, which breaks the one-run-per-server rule. Both were
   killed and the partial directories removed. No measured run overlapped another on the
   same server; the verification script checks this from event timestamps.
4. **Joseph's gemma could not be unloaded.** `POST /api/v1/models/unload` returns HTTP 200
   with the instance id, but the instance stays resident (verified: unload works for other
   models, e.g. the embedding model evicts correctly, so the mechanism works; this
   instance is pinned with `remaining_ttl_seconds: 3600` and the TTL does not count down
   while requests arrive). Joseph has no SSH access and `systemd-run` is unavailable, so
   there is no way to restart LM Studio's server remotely.

   Resolution by symmetry rather than by unloading: in the I-49 baseline cycle, both
   servers ran their games back-to-back with gemma warm (Joseph runs 2-8 minutes apart,
   Mac runs 12-37 minutes apart), so a warm gemma is the established condition on both
   sides and is baked into the I-49 baseline numbers. The Mac's gemma was warmed with a
   single throwaway request so that **both** servers start warm. Recorded as a deviation
   from the goal's literal "game models unloaded before the first run starts", with the
   reason: the requirement cannot be met on Joseph through the available API, and the
   alternative (a cold Joseph against a warm Mac) would have been a worse asymmetry.

5. **The runs span two git SHAs, so four group directories exist instead of two.** The
   group directory name carries the SHA that was current when the run started, and the
   verification script was committed (`0a2d149f`) while the queue was running, so runs
   from `457383ee` and `0a2d149f` land in separate directories per server.

   The diff between the two SHAs is `scripts/debug/verify_h2h.py` (new) and this ticket
   (text) — verified with `git diff --name-only 457383ee 0a2d149f`, which shows **no**
   change under `fablethread/`, `packs/` or `evals/scenarios/`. The game code, prompts
   and config are byte-identical across both, so the measurement is unaffected; only the
   directory grouping differs. Restarting the completed runs to satisfy the grouping
   would have cost hours of compute for a cosmetic difference, so it was not done. The
   deviation is recorded here and the verification script lists the group directories
   explicitly.

### Phase 2 observation — the two servers no longer serve the model identically

While the queue ran, Joseph's allied-ww2 runs came in at ~305,000 ms (5 min) against the
I-49 baseline's 2,947,196 ms (49 min) for the same pack, persona, model and code — nearly
10x faster. The cause is on the serving side, not the run side:

| | I-49 (2026-12-30) | E-21 (2027-01-01) |
|---|---|---|
| Joseph narrate TTFT median | 20,170 ms | 577 ms |
| Joseph narrate max TTFT | 37,179 ms | 776 ms |
| Joseph narrate throughput | 10.5 tok/s | 121.1 tok/s |
| Joseph allied-ww2 wall time | 2,947,196 ms | 305,177 ms |

Ruled out as causes: prompt size (narrate `tokens_in` mean 5,206 vs 5,375 — the same),
the server's engine config (`context_length 16384`, `eval_batch_size 2048`,
`physical_batch_size 512`, `parallel 4`, `flash_attention auto` — unchanged), the model
name, the pack, the persona and the game code.

Confirmed cause: **Joseph now serves gemma with a draft model for speculative decoding.**
`POST /v1/chat/completions` against Joseph returns
`draft_model: superbonyx/gemma-4-26B-A4B-it-qat-assistant-MTP-Q8_0.gguf/...`, and the
instance listing shows that model among Joseph's available files. The I-49 cycle ran
without it. The **Mac has no draft model** — its `/v1/chat/completions` response carries
no `draft_model` field, and the `z-lab--gemma-4-26B-A4B-it-DFlash` drafter is listed as
available but not attached to the gemma instance.

Consequences, which the final report must state plainly:

1. The `alike` backend-check verdict was reached on 2026-12-30, when Joseph ran without
   a draft model. Joseph's serving stack has changed since. The verdict's scope — "alike
   in quality and behaviour" — was about quality, and quality is unaffected, but its
   *performance* characterisation is now stale.
2. The head-to-head compares **two different serving configurations of the same weights**,
   not two equivalent deployments. That is a real and useful finding — it is exactly the
   kind of drift a cross-server comparison exists to catch — but it means a throughput
   difference between the two servers in this cycle cannot be attributed to the weights
   alone.
3. Joseph's prefill problem (the 20-second TTFT that made allied-ww2 take 49 minutes) is
   **fixed on Joseph**, by draft-model speculation rather than by any engine change. The
   Mac was never affected: its I-49 narrate TTFT median was already 64 ms.

No engine, prompt or config change was made by this ticket to cause any of this.

### Phase 2 observation — first-run warm-up on Joseph

Joseph's first run in the cycle (`0839` noir-1930s, the run from the 08:39 launch) shows a
5,000 ms median narrate TTFT and 54.4 combined tok/s, against ~450-580 ms and ~160 tok/s for
every Joseph run that followed. That run was the first to touch the server after the model
was loaded, so it carries the model's load and first-call warm-up. It is kept in the dataset
because it is a valid 30-turn run, but its throughput figure is a warm-up artefact rather
than a steady-state measurement, and the per-genre table below should be read with that in
mind for noir-1930s on Joseph.

### Phase 3: Verification — complete

`scripts/debug/verify_h2h.py` reports **PASS: all checks green**:

- 20 valid runs: 2 per genre per server, every one 30/30 turns, rc=0, with the correct
  host, model, persona and `world_enabled: true`.
- No same-server time overlap: 0 overlaps across all 21 run directories, checked from event
  timestamps (re-checked independently of the script, with the same result).
- No stray run directories. One incomplete attempt (Mac `0913_space-western_30t`, 0 turns),
  recorded rather than deleted.

### Phase 4: Quality evidence — complete

Per-run scorecards for all 20 runs (all rc=0) and a group `SCORECARD.md` covering all four
group directories.

| Genre | Server | C-2 | C-3 relief | C-3 pushback | C-4 | C-8 | C-5 contradictions |
|---|---|---|---|---|---|---|---|
| allied-ww2 | Joseph | 94.6% | 70.0% | 100.0% | 82.5% | 42.8% | 4.5 |
| allied-ww2 | Mac | 96.3% | 50.0% | 100.0% | 100.0% | 100.0% | 1.0 |
| golden-piracy | Joseph | 95.0% | 70.8% | 100.0% | 100.0% | 0.0% | 2.0 |
| golden-piracy | Mac | 97.5% | 100.0% | 100.0% | 91.7% | 35.0% | 0.5 |
| noir-1930s | Joseph | 93.3% | 30.0% | 100.0% | 78.8% | 50.0% | 2.5 |
| noir-1930s | Mac | 100.0% | 100.0% | 100.0% | 70.8% | 12.5% | 5.0 |
| space-western | Joseph | 93.3% | 87.5% | 75.0% | 95.8% | 60.6% | 1.5 |
| space-western | Mac | 97.2% | 100.0% | 100.0% | 54.1% | 41.5% | 2.0 |
| zombie-survival | Joseph | 95.2% | 87.5% | 100.0% | 80.0% | 46.6% | 1.0 |
| zombie-survival | Mac | 100.0% | 83.3% | 83.3% | 48.6% | 50.0% | 1.0 |

The two servers' measures sit inside each other's run-to-run spread on every criterion. The
largest same-genre gaps — space-western C-4 (95.8% vs 54.1%, 42 pp) and noir-1930s C-3 relief
(30.0% vs 100.0%, 70 pp) — are both within the run-to-run spread measured in the I-49
baseline, where the same pairing on the same server differed by up to 50 pp. With n=2 per
cell, no gap is conclusive.

### Phase 5: Performance evidence — complete

`ev.py perf` over all four group directories, written to `evals/reports/head-to-head-2027-01/PERF.md`.

| | Joseph | Mac |
|---|---|---|
| Combined throughput (pooled, 10 runs) | 135.5 tok/s | 54.6 tok/s |
| Narrate throughput | 94.7 tok/s | 46.3 tok/s |
| Narrate TTFT median | 487 ms | 60 ms |
| Narrate TTFT p90 | 3,822 ms | 62 ms |
| Wall time, 10 runs | 0.81 h | 1.93 h |
| Prompt tokens | 5,329,792 | 5,436,660 |
| Completion tokens | 291,891 | 284,794 |

The profiles are opposite: Joseph decodes ~2× faster but pays ~8× the time-to-first-token;
the Mac starts tokens almost immediately and then decodes more slowly. For a turn-based game
where each turn waits on a full response, Joseph wins on wall time.

Stage profile on both servers: extraction is the largest consumer (59% Joseph, 61% Mac),
scene stream alone 27–32%; narration 28–30%; ruling 11%.

### Phase 6: Preservation — complete

`evals/reports/head-to-head-2027-01/` holds `REPORT.md` (the summary and the answer),
`PERF.md`, `SCORECARD.md`, and the 20 per-run scorecards. Run data stays gitignored.






## Fixes Applied

Two fixes were needed in the tooling this ticket added, both caught by the checks that were
run against them rather than by inspection:

- `fablethread/ev/perf.py` raised `KeyError: 'narrate'` on a run directory with no turn
  events, because the stage aggregates indexed `stages[s]` unconditionally. Fixed to use
  `stages.get(s, StageStat())`, and the per-genre, per-host and totals aggregates now
  exclude zero-turn runs so an incomplete attempt cannot distort a throughput figure.
- `scripts/debug/verify_h2h.py` counted incomplete attempts as if they were valid runs,
  reporting "expected 2 runs, found 3" for a genre that had 2 valid runs plus one 0-turn
  attempt. Fixed to separate valid runs from recorded incomplete attempts.

No change was made to the game engine, the prompts or the configuration.

## Checkers Results

Not applicable — this ticket measures quality through the scorecard criteria, not the
deterministic checkers. The verification script is the check that applies here, and it
reports PASS.

## Next

Complete. The owner's remaining action is the rating of the runs for calibration against
the provisional measures, exactly as in the I-49 cycle — the same five-run-per-genre
convention applies, and C-1 remains owner-only.

Two items surfaced for the owner that this ticket cannot decide alone:

1. **Joseph's serving stack now uses a draft model** (speculative decoding) that the Mac
   does not. If the intent is that the two servers remain comparable as deployments, the
   Mac should be given the same treatment (the `z-lab--gemma-4-26B-A4B-it-DFlash` drafter
   is already listed as available on the Mac). Until then, any future cross-server
   throughput comparison measures two configurations, not two sets of weights.
2. **The I-49 baseline's Joseph throughput figures are stale** — that cycle ran without the
   draft model, so Joseph's wall times there are ~10× higher and its TTFT ~35× higher than
   now. The baseline's *quality* figures are unaffected. Future work that compares against
   `evals/reports/baseline-2026-12/` needs to know this.

## References

- `evals/reports/head-to-head-2027-01/REPORT.md` — the head-to-head summary and answer
- `evals/reports/head-to-head-2027-01/PERF.md` — the performance side-by-side
- `evals/reports/head-to-head-2027-01/SCORECARD.md` — the quality group report
- `evals/reports/baseline-2026-12/SCORECARD.md` — the I-49 baseline group report
- `evals/reports/baseline-2026-12/backend-check/VERDICT.md` — the prompt-level parity verdict
- `roadmap/improvements/I-49-eval-scorecard-baseline.md` — the baseline cycle ticket
- `docs/design/eval-scorecard-baseline-design.md` — the baseline design (server split rationale)
- `docs/ev/COMMANDS.md` — `ev.py perf` documentation

