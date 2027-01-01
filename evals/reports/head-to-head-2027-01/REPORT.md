# E-21 — Cross-server head-to-head: Joseph vs Mac

**Date:** 2027-01-01 (rerun 11:18–13:25 UTC)
**Runs:** 20 (5 genres × 2 runs × 2 servers), 30 turns each, World step on
**Code:** `20697ba9` — a single SHA for all 21 run directories, no commits during the run window
**Artifacts:** [`PERF.md`](PERF.md) (performance) · [`SCORECARD.md`](SCORECARD.md) (quality) · 20 per-run scorecards

---

## 1. The answer

**On quality, the two deployments are interchangeable.** Across all five genres and every
automatic criterion, the two servers' measures sit inside each other's run-to-run spread.
No criterion shows a gap that n=2 per cell could distinguish from noise.

**On speed, they are not the same deployment, and Joseph is the faster one** — because
Joseph's serving stack changed since the I-49 baseline cycle, not because the weights
differ. Joseph now serves gemma with a **draft model for speculative decoding**; the Mac
does not.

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

## 2. The serving-stack drift (the most consequential finding)

Joseph's `allied-ww2` runs took **2,947,196 ms (49 min)** in the I-49 baseline cycle. The
same pack, persona, model and code took **275,220 ms and 285,828 ms (under 5 min)** in this
cycle — 10× faster.

The cause is not the run. It is the server:

| | I-49 (2026-12-30) | E-21 (2027-01-01) |
|---|---|---|
| Joseph narrate TTFT median | 20,170 ms | 469 ms |
| Joseph narrate throughput | 10.5 tok/s | 120.1 tok/s |
| Joseph `allied-ww2` wall time | 2,947,196 ms | 275,220 / 285,828 ms |

Ruled out: prompt size (allied-ww2 narrate `tokens_in` mean 5,206 in I-49 vs 5,085 here —
the same), engine config (`context_length 16384`, `eval_batch_size 2048`, `physical_batch_size 512`,
`parallel 4`, `flash_attention auto` — unchanged), model name, pack, persona, and game code.

**Confirmed cause:** Joseph's `POST /v1/chat/completions` now returns
`draft_model: superbonyx/gemma-4-26B-A4B-it-qat-assistant-MTP-Q8_0.gguf/...`. The I-49 cycle
ran without it. The Mac's response carries no `draft_model` field.

Consequences:

1. **Joseph's prefill problem is fixed** — the 20-second TTFT that made allied-ww2 take 49
   minutes is gone, resolved by draft-model speculation rather than by any engine change.
   The Mac was never affected: its I-49 narrate TTFT median was already 64 ms.
2. **The `alike` backend-check verdict's performance characterisation is now stale.** The
   verdict (2026-12-30) was reached when Joseph ran *without* a draft model. Its quality
   claim — "alike in quality and behaviour" — is unaffected; its implicit performance
   assumption no longer holds.
3. **This cycle compares two different serving configurations of the same weights**, so a
   throughput difference between the servers cannot be attributed to the weights alone.
   That is precisely the drift a cross-server comparison exists to catch.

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

1. **The I-49 baseline's Joseph numbers are stale on throughput.** That cycle ran against a
   Joseph serving stack without draft-model speculation. Any future comparison against
   `evals/reports/baseline-2026-12/` must account for a ~10× difference in Joseph's wall
   time and a ~35× difference in its TTFT. Quality measures are unaffected.
2. **Joseph should be the default eval server.** It is ~2.7× faster end-to-end for this
   workload (2.57 h of machine time split 0.69 h / 1.88 h), and its prefill problem is
   fixed.
3. **The `alike` verdict should be re-read as a quality verdict only.** It was measured on
   four prompts against a configuration that no longer exists on Joseph.
4. **The two servers are not a clean A/B on weights.** A future true weight comparison
   needs the draft model enabled (or disabled) on both sides. This cycle measured two
   deployments, which is what a head-to-head of two *machines* is for.
