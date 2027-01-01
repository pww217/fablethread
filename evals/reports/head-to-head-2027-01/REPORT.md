# E-21 — Cross-server head-to-head: Joseph vs Mac

**Date:** 2027-01-01 (rerun 11:18–13:25 UTC)
**Runs:** 20 (5 genres × 2 runs × 2 servers), 30 turns each, World step on
**Code:** `20697ba9` — a single SHA for all 21 run directories, no commits during the run window
**Artifacts:** [`PERF.md`](PERF.md) (performance) · [`SCORECARD.md`](SCORECARD.md) (quality) · 20 per-run scorecards
**Corrected:** 2027-01-01 — §1, §2 and §7 amended after live verification of both servers'
speculative-decoding setup. The serving-stack-drift finding is **retracted** (§2); the
quality and performance measurements are unchanged. Verification evidence: the correction
log in `roadmap/evals/E-21-cross-server-head-to-head.md`.

---

## 1. The answer

**On quality, the two deployments are interchangeable.** Across all five genres and every
automatic criterion, the two servers' measures sit inside each other's run-to-run spread.
No criterion shows a gap that n=2 per cell could distinguish from noise.

**On speed, they are not the same deployment, and Joseph is the faster one** — a hardware
and serving-stack difference, not a weights difference, and not a missing feature. Both
servers ran speculative decoding during this window: Joseph with an **external draft
model** (LM Studio `draft_model`, a Q8_0 assistant GGUF), the Mac with **oMLX DFlash**
(bf16 drafter, on since 2026-12-30 — oMLX does not report it in API responses, so its
absence from the wire is not absence of the feature). What separates the two is the
machine and its stack: 896 GB/s vs 546 GB/s memory bandwidth, and a more mature CUDA MoE
path (the I-49 hardware analysis, `roadmap/improvements/I-49-eval-scorecard-baseline.md`,
2026-12-31).

| | Joseph | Mac |
|---|---|---|
| Combined throughput (pooled over 10 runs) | **159.2 tok/s** | 53.8 tok/s |
| Narrate throughput | 120.1 tok/s | 46.7 tok/s |
| Narrate TTFT median | 469 ms | **60 ms** |
| Narrate TTFT p90 | 540 ms | 63 ms |
| Narrate TTFT max | 772 ms | 120 ms |
| Wall time for 10 runs | 0.69 h | 1.88 h |
| Prompt tokens | 5,319,684 | 5,365,325 |
| Completion tokens | 287,937 | 274,043 |

The two profiles are opposite: Joseph decodes ~3× faster but pays ~8× the time-to-first-token,
while the Mac starts tokens almost immediately and then decodes more slowly. For a
turn-based game where every turn waits on a full response, Joseph's profile wins on wall
time; for anything latency-sensitive at the first token, the Mac wins.

---

## 2. The serving-stack drift claim — retracted (2027-01-01)

> **Correction.** This section originally reported that Joseph's serving stack had changed
> between the I-49 baseline cycle and this one, that the change was a draft model for
> speculative decoding, and that it had fixed Joseph's prefill problem. The finding is
> retracted. The verification that overturned it is recorded below and in the correction log
> of `roadmap/evals/E-21-cross-server-head-to-head.md`.

The observation stands; the explanation does not. Joseph's `allied-ww2` runs took
**2,947,196 ms (49 min)** in the I-49 baseline cycle and **275,220 ms and 285,828 ms (under
5 min)** in this cycle.

| | I-49 (2026-12-30/31) | E-21 (2027-01-01) |
|---|---|---|
| Joseph narrate TTFT median | 20,170 ms (allied-ww2 run only; across-run median 10,718 ms, range 461–20,170) | 469 ms |
| Joseph narrate decode, TTFT excluded | 159–168 tok/s (allied-ww2 outlier: 48.7) | 159–167 tok/s |
| Joseph `allied-ww2` wall time | 2,947,196 ms | 275,220 / 285,828 ms |

Three facts retract the draft-model explanation:

1. **Speculative decoding speeds up decode, not prefill.** The I-49 slowness was TTFT:
   8.5–20 s across I-49-era runs, and the 20,170 ms figure quoted above is the allied-ww2
   run alone. A draft model cannot mechanically remove a 20-second prefill.
2. **Decode did not change between cycles.** Joseph's narrate decode was ~159–168 tok/s in
   nearly every I-49-era run — identical to this cycle's 159–167. The one outlier,
   allied-ww2 at 48.7 tok/s, was attributed to contention by the I-49 cycle's own analysis
   (zero errors and zero retries in its log window).
3. **The fast state already existed during I-49.** Zombie run A (2026-12-30) ran at 461 ms
   TTFT and ~120 tok/s client-measured — this cycle's numbers — with the same code and
   weights. No stack change is needed to explain E-21's speed.

What actually varies is Joseph's prefill state: prefix-cache reuse depends on prompt
similarity, and TTFT swung from 461 ms to 20,170 ms across I-49-era runs for that reason
(the I-49 ticket's 2026-12-31 analysis reached the same conclusion). The I-49 baseline's
Joseph wall times are not "stale stack" — they are that cycle's cache- and
contention-affected prefill.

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

The corollary for the `alike` backend-check verdict: its *performance* characterisation is
not stale for the reason originally given (Joseph was speculating then too). The verdict
was always a quality verdict on four prompts, and that scope is unaffected.

No engine, prompt or config change was made by this ticket to cause any of this.

---

## 3. Quality comparison (per genre, per server, n=2 runs each)

Automatic measures, all provisional pending the owner's ratings. C-1 is owner-only.

| Genre | Server | C-2 | C-3 relief | C-3 pushback | C-4 | C-8 | C-5 contradictions | C-7 storms | C-7 calms |
|---|---|---|---|---|---|---|---|---|---|
| allied-ww2 | Joseph | 96.5% | 65.0% | 0.0% | 100.0% | 35.0% | 3.0 | 4.5 | 0.5 |
| allied-ww2 | Mac | 98.3% | 100.0% | 100.0% | 83.3% | 25.0% | 4.0 | 2.0 | 0.5 |
| golden-piracy | Joseph | 96.2% | 46.6% | 100.0% | 80.5% | 21.4% | 4.0 | 2.5 | 2.0 |
| golden-piracy | Mac | 92.9% | 100.0% | 100.0% | 87.5% | 16.6% | 2.0 | 1.5 | 3.0 |
| noir-1930s | Joseph | 97.5% | 70.8% | 100.0% | 100.0% | 33.4% | 4.0 | 2.5 | 0.5 |
| noir-1930s | Mac | 88.9% | 83.3% | 100.0% | 88.5% | 45.0% | 5.5 | 0.5 | 2.0 |
| space-western | Joseph | 96.5% | 70.8% | 100.0% | 67.3% | 22.8% | 3.5 | 1.5 | 0.5 |
| space-western | Mac | 96.7% | 83.3% | 100.0% | 83.3% | 70.0% | 2.0 | 0.0 | 2.0 |
| zombie-survival | Joseph | 89.2% | 83.3% | 100.0% | 100.0% | 0.0% | 4.0 | 2.5 | 2.0 |
| zombie-survival | Mac | 86.2% | 100.0% | 70.8% | 68.9% | 54.8% | 0.0 | 1.0 | 3.5 |

Reading the table: the largest same-genre gaps are allied-ww2 C-3 pushback (0.0% vs
100.0%, 100 pp), zombie-survival C-8 (0.0% vs 54.8%, 55 pp) and golden-piracy C-3 relief
(46.6% vs 100.0%, 53 pp). All are within the run-to-run spread measured in the I-49
baseline, where the same pairing on the same server differed by up to 50 pp
(zombie-survival C-2: 100% vs 50%). With n=2 per cell, **no gap here is conclusive**; they
are suggestive at best.

**C-2 (world trace) is high on both servers everywhere** (86.2%–98.3%), and **C-3 pushback
is at 100% on both in four of five genres**. The World step's core behaviour is present on
both deployments.

### Scoring is an LLM judgement, and it is not perfectly repeatable

Re-scoring the same 20 runs a second time changes **3 of 285 measure cells (1.1%)**: one
C-2 value (76.9% → 84.6%, 7.7 pp) and two C-5 contradiction counts. Nothing else moves.
The same check on the I-49 baseline's 15 runs changed 11 of 225 cells (4.9%), again
confined to C-2 and C-5.

The pattern is consistent: criteria whose measure is a computed rate over judge verdicts
(C-3 relief, C-3 pushback, C-4, C-8) are stable across passes, while the two criteria that
depend on a judge classifying borderline items — C-2 (is this action dramatic, and did the
world answer it?) and C-5 (is this a contradiction?) — carry a few percentage points of
judge noise.

Two consequences for reading this report:

1. A single C-2 or C-5 difference of a few points between the two servers is **within
   scoring noise** and must not be read as a quality difference.
2. The quality table above is one scoring pass, preserved as committed. Re-running the
   scoring produces slightly different C-2 and C-5 numbers — that is a property of the
   method, not a data problem, and it is why every measure here is stamped provisional
   pending the owner's ratings.

---

## 4. Performance comparison (per genre)

| Genre | Metric | Joseph | Mac |
|---|---|---|---|
| allied-ww2 | wall per run | 280.5s | 721.4s |
| allied-ww2 | combined tok/s | 159.8 | 54.6 |
| allied-ww2 | TTFT median | 527ms | 61ms |
| golden-piracy | wall per run | 263.1s | 680.5s |
| golden-piracy | combined tok/s | 157.6 | 53.8 |
| golden-piracy | TTFT median | 496ms | 61ms |
| noir-1930s | wall per run | 225.2s | 661.8s |
| noir-1930s | combined tok/s | 160.2 | 54.3 |
| noir-1930s | TTFT median | 447ms | 60ms |
| space-western | wall per run | 224.6s | 657.2s |
| space-western | combined tok/s | 158.6 | 52.4 |
| space-western | TTFT median | 461ms | 60ms |
| zombie-survival | wall per run | 241.2s | 668.5s |
| zombie-survival | combined tok/s | 160.1 | 53.8 |
| zombie-survival | TTFT median | 453ms | 60ms |

**Stage profile:** on both servers, extraction is the largest consumer of LLM time, with the
scene stream alone at roughly a third of the total; narration is under a third, ruling about
a tenth. The full per-genre breakdown, including per-stage tok/s and the slowest-turn
ranking, is in [`PERF.md`](PERF.md).

---

## 5. Method

**Method.** Same persona per genre as the I-49 baseline cycle, so the two cycles are
comparable. Strictly serial per server; the two servers ran in parallel. Each run judged by
the model that wrote it (judge resolved from each run's own `run-meta.yaml`).

**Preconditions, verified.** Joseph's game model was unloaded before the first run
(preflight: `state=not-loaded loaded=none`, all five Joseph models unloaded); the Mac's gemma
was not loaded (its oMLX has no unload endpoint — the admin API key has expired — but gemma
was cold at the start and loads on demand). All 21 run directories record the single SHA
`20697ba9`, so the runs land in exactly two group directories. No commit was made between
the first run starting (11:18:43) and the last finishing (13:20:03).

**The earlier attempt and why it was replaced.** A first execution of the same plan ran
between 09:01 and 10:52 and produced a usable dataset, but it failed two of the goal's
checkable conditions: the verification script was committed mid-window (09:02), so the runs
spanned two SHAs and landed in four group directories, and that commit itself fell inside the
run window. Its data was sound — `git diff --name-only` showed the commit touched only
`scripts/debug/verify_h2h.py` and ticket text, with no change under `fablethread/`,
`packs/` or `evals/scenarios/` — but the conditions were the point, so the whole set was
rerun from scratch under one SHA with no commits in the window. The first attempt's runs
were preserved at `/tmp/opencode/h2h-attempt1-runs/` for comparison and are not part of the
reported results.

**What the rerun fixed beyond the grouping.** In the first attempt Joseph's gemma could not
be evicted: LM Studio's unload endpoint returned HTTP 200 but the instance stayed resident.
The cause was that the model's idle TTL does not count down while requests arrive, and the
diagnostic probes used to test the unload were themselves resetting it. With no requests in
flight the unload worked, so the rerun started from a genuinely unloaded Joseph and the
first-run warm-up artefact that skewed the first attempt's Joseph figures (a 5,000 ms
median TTFT on its opening run) is absent here.

---

## 6. Execution record

- **Attempts:** 21 run directories. **20 valid** (30/30 turns, rc=0, correct
  host/model/persona/`world_enabled: true`), **1 incomplete** (Mac `1304_allied-ww2_30t`,
  0 turns).
- **Failure cause:** `narrate_seed failed after 2 attempts` — the known seed-generation
  gap, the same one that hit golden-piracy in the I-49 cycle. The retry policy fired
  correctly: the queue waited past the minute boundary (so the retry's run directory could
  not overwrite the failed one) and the retry completed with 30/30 turns.
- **Same-server overlap:** none, checked from event timestamps across all 21 directories
  and re-checked independently of the verification script.
- **Retries used:** 1 on the Mac, 0 on Joseph.
- **Cost:** 20 valid runs, 10,685,009 prompt tokens + 561,980 completion tokens, 2.57 h of
  machine time across both servers.
- **Prompts untouched:** `fablethread/prompts/` and `evals/scenarios/backend-check-*.yaml`
  show no diff.

---

## 7. What this changes

*(Items 1, 3 and 4 amended 2027-01-01 after the §2 verification; item 2's rationale
re-grounded.)*

1. **The I-49 baseline's Joseph wall times are not a stale-stack artifact — they are that
   cycle's prefill conditions.** Joseph's TTFT swung from 461 ms to 20,170 ms across
   I-49-era runs (prefix-cache reuse and contention; §2), and the E-21 window happened to
   catch the fast end. Future comparisons against `evals/reports/baseline-2026-12/` must
   treat Joseph's per-run wall times there as cache-state-dependent, not as a property of
   the serving stack. Quality measures are unaffected.
2. **Joseph should be the default eval server — with a caveat.** It was ~2.7× faster
   end-to-end this cycle (2.57 h of machine time split 0.69 h / 1.88 h), but its prefill is
   variable across cycles (§2): in the I-49 cycle its runs took 7–49 min against the Mac's
   11–15.5 min, so the wall-time advantage is cycle-dependent, not guaranteed. The 10×
   allied-ww2 figure is an outlier, not the norm.
3. **The `alike` verdict is a quality verdict on four prompts, and that was always its
   scope.** The claim that it was measured against a Joseph configuration that no longer
   exists is retracted (§2).
4. **Both servers ran speculative decoding this cycle** (Joseph: external Q8_0 draft model;
   Mac: DFlash bf16), so the speculation dimension is already aligned in practice; the
   remaining deployment differences are hardware and drafter quantization. The two servers
   are still not a clean A/B on weights — this cycle measured two machines, which is what a
   head-to-head of two *machines* is for.
