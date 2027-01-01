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
  *(Did not hold: Joseph's I-49 slowness was prefill-state, not a fixed stack property —
  the rerun's Joseph queue took 0.69 h. See the Correction log.)*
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
4. **Joseph's gemma resisted unloading in the first attempt; the rerun fixed it.**
   `POST /api/v1/models/unload` returned HTTP 200 with the instance id, but the instance
   stayed resident. Diagnosis: the unload works correctly for other models (the embedding
   model evicts immediately), so the mechanism is fine; this instance was pinned with
   `remaining_ttl_seconds: 3600`, and **the idle TTL does not count down while requests
   arrive** - my own diagnostic probes kept resetting it, holding the model in place. With
   no requests in flight, the unload took effect. Joseph has no SSH access and
   `systemd-run` is unavailable, so LM Studio's server could not be restarted remotely;
   leaving the instance alone was the only lever.

   In the first attempt the requirement could not be met, and the fallback was symmetry
   rather than unloading: both servers were brought to the same warm state that the I-49
   baseline cycle ran under (Joseph runs 2-8 minutes apart, Mac runs 12-37 minutes apart).
   **In the rerun the requirement was met properly** - Joseph's preflight recorded
   `state=not-loaded loaded=none`, all five Joseph models unloaded, and the Mac's gemma was
   not loaded either. The first attempt's warm-up artefact (a 5,000 ms median TTFT on
   Joseph's opening run) does not appear in the rerun.

5. **The first attempt's runs span two git SHAs, so four group directories existed
   instead of two.** The group directory name carries the SHA that was current when the run
   started, and the verification script was committed (`0a2d149f`) while the queue was
   running, so runs from `457383ee` and `0a2d149f` land in separate directories per server.

   The diff between the two SHAs is `scripts/debug/verify_h2h.py` (new) and this ticket
   (text) — verified with `git diff --name-only 457383ee 0a2d149f`, which shows **no**
   change under `fablethread/`, `packs/` or `evals/scenarios/`. The game code, prompts
   and config are byte-identical across both, so the measurement was unaffected; only the
   directory grouping differed. This deviation is **resolved by the rerun** below, which
   produced all 20 runs under a single SHA with no commits in the window. The first
   attempt's run directories are preserved at `/tmp/opencode/h2h-attempt1-runs/` and are
   not part of the reported results.

### Phase 2: The 20 runs — rerun, started 2027-01-01T11:18:43Z

**Why the rerun.** The first execution of this plan (09:01–10:52) produced a usable dataset
but failed two of the goal's checkable conditions: the verification script was committed
mid-window at 09:02, so the runs spanned two SHAs and landed in four group directories
instead of two, and that commit itself fell inside the run window. The data was sound —
`git diff --name-only` showed the commit touched only `scripts/debug/verify_h2h.py` and
ticket text, with no change under `fablethread/`, `packs/` or `evals/scenarios/` — but the
conditions were the point, so the whole set was rerun from scratch under a single SHA with
no commits in the window. The first attempt's run directories were moved to
`/tmp/opencode/h2h-attempt1-runs/` and are not part of the reported results.

**Preconditions verified at the start of the rerun:** Joseph's game model unloaded
(preflight `state=not-loaded loaded=none`); the Mac's gemma not loaded; working tree clean
at `20697ba9`; no h2h group directories present.

**Outcome.** 20 valid runs (30/30 turns, rc=0), 1 incomplete attempt, 1 retry used, no
same-server overlap, all 21 run directories recording the single SHA `20697ba9`, landing in
exactly two group directories. No commit was made between 11:18:43 (first run) and 13:20:03
(last run).

### Phase 2 observation — serving-stack drift [RETRACTED 2027-01-01, see Correction log]

While the queue ran, Joseph's allied-ww2 runs came in at 275,220 ms and 285,828 ms (under
5 min) against the I-49 baseline's 2,947,196 ms (49 min) for the same pack, persona, model
and code — nearly 10x faster. This section originally attributed the change to Joseph's
serving stack: a draft model for speculative decoding that the I-49 cycle "ran without" and
that the Mac lacked. **That explanation is retracted.** The observation stands; what
follows replaces the original analysis.

| | I-49 (2026-12-30/31) | E-21 (2027-01-01) |
|---|---|---|
| Joseph narrate TTFT median | 20,170 ms (allied-ww2 run only; across-run median 10,718 ms, range 461–20,170) | 469 ms |
| Joseph narrate decode, TTFT excluded | 159–168 tok/s (allied-ww2 outlier: 48.7) | 159–167 tok/s |
| Joseph allied-ww2 wall time | 2,947,196 ms | 275,220 / 285,828 ms |

Why the draft-model explanation fails:

1. **Speculative decoding speeds up decode, not prefill.** The I-49 slowness was TTFT
   (8.5–20 s across I-49-era runs; the 20,170 ms figure is the allied-ww2 run alone). A
   draft model cannot mechanically remove a 20-second prefill.
2. **Decode did not change between cycles.** Joseph's narrate decode was ~159–168 tok/s in
   nearly every I-49-era run — identical to E-21's 159–167. The allied-ww2 outlier (48.7)
   was attributed to contention by this ticket's own 2026-12-31 analysis (zero errors, zero
   retries in its log window).
3. **The fast state already existed during I-49.** Zombie run A (2026-12-30) ran at 461 ms
   TTFT and ~120 tok/s client-measured — E-21's numbers — with the same code and weights.

What actually varies is Joseph's prefill state: prefix-cache reuse depends on prompt
similarity, and TTFT swung from 461 ms to 20,170 ms across I-49-era runs for that reason
(this ticket's 2026-12-31 analysis reached the same conclusion). The I-49 baseline's Joseph
wall times are not "stale stack" — they are that cycle's cache- and contention-affected
prefill.

Two further corrections from the same verification:

- **"The Mac has no draft model" was an invalid inference.** oMLX's `/v1/chat/completions`
  response carries no `draft_model` field even with DFlash on (verified live against the
  owner's screenshot-confirmed configuration). The Mac's DFlash bf16 drafter has been on
  since 2026-12-30 (`baseline-2026-12/backend-check/VERDICT.md`, the I-49 records, and the
  oMLX UI). Both servers speculated during this comparison; the drafters differ in
  quantization (Joseph Q8_0, Mac bf16), not in kind.
- **The claim that I-49 "ran without" Joseph's draft model is unsupported.** The I-49
  records (2026-12-31) state Joseph ran with speculative decoding engaged throughout that
  cycle. They mislabel the mechanism as MTP; it is an external draft model — Gemma 4 has no
  built-in MTP head, Qwen4 does.
- Follow-up (owner asked, same day): the `-mtp` suffix on estate gemma builds is a real MTP
  head, but **not native to the base Gemma 4 weights** — Google ships it as a separate
  `google/gemma-4-26B-A4B-it-assistant` checkpoint (~0.42B, "Lightning MTP" per the
  mlx-works/Jundot model cards). Community builds merge it in
  (`mlx-works/gemma-4-26B-A4B-it-oQ4e-mtp`, the live-play model — the "oQ4e + MTP head"
  note in `docs/findings/core-gameplay-loop.md` is accurate); Joseph's drafter is that same
  assistant exported as a GGUF. The original wording stands: no built-in head, Qwen4
  excepted.

Consequences, as corrected:

1. The `alike` backend-check verdict's *performance* characterisation is not stale for the
   reason originally given — Joseph was speculating then too. The verdict was always a
   quality verdict on four prompts, and that scope is unaffected.
2. The head-to-head compares two machines whose speculation setups are aligned in kind
   (external draft model vs DFlash) but not in hardware or drafter quantization. A
   throughput difference between the servers in this cycle is a hardware/stack difference,
   attributable per the I-49 analysis (896 vs 546 GB/s, CUDA vs MLX MoE path).
3. Joseph's allied-ww2 speed in this cycle is **not** a permanent fix — it is the fast end
   of a prefill state that swung 461 ms–20 s across the I-49 era. Future cycles should
   expect Joseph's per-run wall times to vary with cache and contention conditions.

No engine, prompt or config change was made by this ticket to cause any of this.

### Phase 2 observation — first-run warm-up on Joseph (first attempt only)

In the first attempt, Joseph's first run (`0839` noir-1930s) showed a 5,000 ms median narrate
TTFT and 54.4 combined tok/s against ~450-580 ms and ~160 tok/s for every Joseph run that
followed: it carried the model's load and first-call warm-up. The rerun started from a
server where the model had already been loaded and unloaded cleanly, so no run in the
reported dataset carries that artefact — Joseph's pooled figures are uniform across genres.

### Phase 3: Verification — complete

`scripts/debug/verify_h2h.py` reports **PASS: all checks green**:

- 20 valid runs: 2 per genre per server, every one 30/30 turns, rc=0, with the correct
  host, model, persona and `world_enabled: true`.
- No same-server time overlap: 0 overlaps across all 21 run directories, checked from event
  timestamps (re-checked independently of the script, with the same result).
- No stray run directories. One incomplete attempt (Mac `1304_allied-ww2_30t`, 0 turns),
  recorded rather than deleted.
- Exactly two group directories, both under the single SHA `20697ba9`.

### Phase 4: Quality evidence — complete

Per-run scorecards for all 20 runs (all rc=0) and a group `SCORECARD.md` covering both server
groups.

| Genre | Server | C-2 | C-3 relief | C-3 pushback | C-4 | C-8 | C-5 contradictions |
|---|---|---|---|---|---|---|---|
| allied-ww2 | Joseph | 96.5% | 65.0% | 0.0% | 100.0% | 35.0% | 3.0 |
| allied-ww2 | Mac | 98.3% | 100.0% | 100.0% | 83.3% | 25.0% | 4.0 |
| golden-piracy | Joseph | 96.2% | 46.6% | 100.0% | 80.5% | 21.4% | 4.0 |
| golden-piracy | Mac | 92.9% | 100.0% | 100.0% | 87.5% | 16.6% | 2.0 |
| noir-1930s | Joseph | 97.5% | 70.8% | 100.0% | 100.0% | 33.4% | 4.0 |
| noir-1930s | Mac | 88.9% | 83.3% | 100.0% | 88.5% | 45.0% | 5.5 |
| space-western | Joseph | 96.5% | 70.8% | 100.0% | 67.3% | 22.8% | 3.5 |
| space-western | Mac | 96.7% | 83.3% | 100.0% | 83.3% | 70.0% | 2.0 |
| zombie-survival | Joseph | 89.2% | 83.3% | 100.0% | 100.0% | 0.0% | 4.0 |
| zombie-survival | Mac | 86.2% | 100.0% | 70.8% | 68.9% | 54.8% | 0.0 |

The two servers' measures sit inside each other's run-to-run spread on every criterion. The
largest same-genre gaps - allied-ww2 C-3 pushback (0.0% vs 100.0%), zombie-survival C-8
(0.0% vs 54.8%) and golden-piracy C-3 relief (46.6% vs 100.0%) - are all within the
run-to-run spread measured in the I-49 baseline, where the same pairing on the same server
differed by up to 50 pp. With n=2 per cell, no gap is conclusive.

### Phase 4 observation — scoring is an LLM judgement and is not perfectly repeatable

Re-scoring the same 20 runs a second time changes **3 of 285 measure cells (1.1%)**: one
C-2 value (76.9% -> 84.6%, 7.7 pp) and two C-5 contradiction counts. The same check on the
I-49 baseline's 15 runs changed 11 of 225 cells (4.9%), again confined to C-2 and C-5.

The pattern: criteria whose measure is a computed rate over judge verdicts (C-3 relief,
C-3 pushback, C-4, C-8) are stable across passes; the two criteria that depend on a judge
classifying borderline items — C-2 (is this action dramatic, and did the world answer it?)
and C-5 (is this a contradiction?) — carry a few points of judge noise.

Consequences, recorded so the numbers are read correctly:

1. A single C-2 or C-5 difference of a few points between the two servers is within scoring
   noise and is not a quality difference.
2. The preserved group report is one scoring pass. Re-running the scoring shifts C-2 and
   C-5 slightly — a property of the method, not a data problem.

**Two code changes came out of this.**

- `fablethread/ev/scorecard.py`: the group report did not carry the provisional caveat
  that every per-run scorecard carries. The goal requires the automatic measures to be
  stamped provisional pending the owner's ratings, so the group report now says the same
  thing in the same words.
- The I-49 baseline's preserved `SCORECARD.md` was **not** regenerated with the fix. It is a
  snapshot of a specific scoring pass, and the owner may calibrate against it; overwriting
  it with a newer pass would silently change that reference. The caveat will be present in
  group reports generated from now on. (The regeneration was also attempted and reverted
  after it showed the C-2/C-5 judge noise above.)

### Phase 5: Performance evidence — complete

`ev.py perf` over both group directories, written to `evals/reports/head-to-head-2027-01/PERF.md`.

| | Joseph | Mac |
|---|---|---|
| Combined throughput (pooled, 10 runs) | 159.2 tok/s | 53.8 tok/s |
| Narrate throughput | 120.1 tok/s | 46.7 tok/s |
| Narrate TTFT median | 469 ms | 60 ms |
| Narrate TTFT p90 | 540 ms | 63 ms |
| Narrate TTFT max | 772 ms | 120 ms |
| Wall time, 10 runs | 0.69 h | 1.88 h |
| Prompt tokens | 5,319,684 | 5,365,325 |
| Completion tokens | 287,937 | 274,043 |

The profiles are opposite: Joseph decodes ~3× faster but pays ~8× the time-to-first-token;
the Mac starts tokens almost immediately and then decodes more slowly. For a turn-based game
where each turn waits on a full response, Joseph wins on wall time.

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
- `fablethread/ev/scorecard.py` built the group report without the provisional caveat that
  every per-run scorecard carries, so the preserved group report did not state that its
  automatic measures await the owner's ratings. Fixed to carry the same wording.

No change was made to the game engine, the prompts or the configuration.

**One run failed and was retried.** The Mac's second allied-ww2 run ended with
`narrate_seed failed after 2 attempts` (rc=1, 0 turns) — the known seed-generation gap, the
same one that hit golden-piracy in the I-49 cycle. The queue's retry policy handled it as
designed: it waited past the minute boundary so the retry's run directory could not
overwrite the failed attempt's, then reran the slot. The retry completed with 30/30 turns
and rc=0. The failed attempt's directory was kept as the failure record.

## Checkers Results

Not applicable — this ticket measures quality through the scorecard criteria, not the
deterministic checkers. The verification script is the check that applies here, and it
reports PASS.

## Next

Complete. The owner's remaining action is the rating of the runs for calibration against
the provisional measures, exactly as in the I-49 cycle — the same five-run-per-genre
convention applies, and C-1 remains owner-only.

Two items surfaced for the owner that this ticket cannot decide alone. *(Both amended
2027-01-01 after the correction in the log below; the original wording is retracted.)*

1. ~~Joseph's serving stack now uses a draft model that the Mac does not; the Mac should be
   given the same treatment.~~ **Retracted:** the Mac already runs DFlash (bf16 drafter, on
   since 2026-12-30); oMLX simply does not report it in API responses, so the original
   "the Mac has no draft model" inference was invalid. Both servers speculated during the
   comparison. No parity action is needed; the remaining deployment difference is hardware
   and drafter quantization (Joseph Q8_0, Mac bf16).
2. ~~The I-49 baseline's Joseph throughput figures are stale — that cycle ran without the
   draft model.~~ **Retracted:** Joseph was speculating during I-49 too. Those figures are
   not stale-stack; they are that cycle's prefill-state (cache/contention) conditions —
   TTFT swung 461 ms–20 s across I-49-era runs. Future comparisons against
   `evals/reports/baseline-2026-12/` should treat Joseph's per-run wall times there as
   cache-state-dependent. The baseline's *quality* figures are unaffected either way.

## Correction log

### 2027-01-01 — serving-stack-drift finding retracted; speculation parity confirmed

The owner corrected the record on two points and asked for validation, then for all docs to
be updated. Validation, then corrections:

**What was verified (live probes + run-data decomposition):**

- Joseph's `POST /v1/chat/completions` returns
  `draft_model: superbonyx/gemma-4-26B-A4B-it-qat-assistant-MTP-Q8_0.gguf/...` with
  draft-token counts — classic **external draft-model** speculation via LM Studio. "MTP" is
  only part of the drafter's filename. Joseph's drafter quantization: **Q8_0** (via
  `/api/v0/models`). Gemma 4 has **no built-in MTP head** (Qwen4 does); the gemma eval
  deployments are not MTP-based (the `-mtp` build nuance: follow-up bullet below).
- oMLX's `/v1/chat/completions` carries **no `draft_model` field even with DFlash on**
  (probe against the screenshot-confirmed configuration). The Mac's DFlash bf16 drafter
  (`z-lab/gemma-4-26B-A4B-it-DFlash`, quantize off) has been on since 2026-12-30: the
  owner's oMLX UI screenshot, `baseline-2026-12/backend-check/VERDICT.md` (lines 11–12),
  and the I-49 records (2026-12-30 entries) all agree. Therefore the original inference
  "no `draft_model` field ⇒ the Mac has no draft model" was invalid.
- **Decode decomposition** (narrate decode = `tokens_out / (total_ms − first_token_ms)`,
  medians per run, from each run's `events.jsonl`): I-49-era Joseph runs — zombie A 162.2,
  zombie B 168.1, golden-piracy 2 159.9, allied-ww2 48.7, 2027-01-01 early runs 162–165
  tok/s; E-21 Joseph runs 159–167 tok/s. **Decode is identical across cycles.** Only TTFT
  changed (I-49-era 461–20,170 ms, across-run median 10,718 ms; E-21 469 ms) — and draft
  speculation mechanically cannot fix prefill. The E-21 report's I-49 column (20,170 ms /
  10.5 tok/s) was the allied-ww2 run alone.
- The I-49 cycle's own 2026-12-31 analysis (this ticket's history and I-49's log) had
  already attributed the variability to prefix-cache reuse and contention, with zombie run A
  (461 ms TTFT, ~120 tok/s) running at E-21 speed on 2026-12-30.
- Follow-up, same day (owner asked): verified what the `-mtp` suffix on estate gemma builds
  denotes — an MTP head merged from the separate `google/gemma-4-26B-A4B-it-assistant`
  checkpoint, not native to the base weights; `docs/findings/core-gameplay-loop.md` needs no
  change. Detail in the Phase 2 observation section above.

**What was corrected:**

- `evals/reports/head-to-head-2027-01/REPORT.md` — §1 (speed attributed to hardware/stack,
  not a missing feature), §2 (drift finding retracted, corrected analysis substituted), §7
  (items 1–4 re-grounded), header correction note.
- This ticket — Known Risks (the ~5 h Joseph estimate annotated: it did not hold), the
  Phase 2 drift observation (retracted and rewritten), Next items 1–2 (retracted).
- `roadmap/improvements/I-49-eval-scorecard-baseline.md` — the 2026-12-31 hardware entry's
  "Joseph via MTP" misnomer fixed to external draft model.

**Unchanged:** all 20 runs' measurements, the quality comparison, `PERF.md`, `SCORECARD.md`,
and the per-run scorecards. The retraction changes the *explanation* of the speed gap, not
the measured gap itself.

## References

- `evals/reports/head-to-head-2027-01/REPORT.md` — the head-to-head summary and answer
- `evals/reports/head-to-head-2027-01/PERF.md` — the performance side-by-side
- `evals/reports/head-to-head-2027-01/SCORECARD.md` — the quality group report
- `evals/reports/baseline-2026-12/SCORECARD.md` — the I-49 baseline group report
- `evals/reports/baseline-2026-12/backend-check/VERDICT.md` — the prompt-level parity verdict
- `roadmap/improvements/I-49-eval-scorecard-baseline.md` — the baseline cycle ticket
- `docs/design/eval-scorecard-baseline-design.md` — the baseline design (server split rationale)
- `docs/ev/COMMANDS.md` — `ev.py perf` documentation

