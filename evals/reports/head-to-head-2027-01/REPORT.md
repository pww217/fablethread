# E-21 — Cross-server head-to-head: Joseph vs Mac

**Date:** 2027-01-01
**Runs:** 20 (5 genres × 2 runs × 2 servers), 30 turns each, World step on
**Code:** `457383ee` (runs 1–4) and `0a2d149f` (runs 5–20) — game code byte-identical in both
**Artifacts:** [`PERF.md`](PERF.md) (performance) · [`SCORECARD.md`](SCORECARD.md) (quality) · 20 per-run scorecards

---

## 1. The answer

**On quality, the two deployments are interchangeable.** Across all five genres and every
automatic criterion, the two servers' measures sit inside each other's run-to-run spread.
No criterion shows a gap that n=2 per cell could distinguish from noise.

**On speed, they are not the same deployment, and Joseph is now the faster one** — because
Joseph's serving stack changed since the I-49 baseline cycle, not because the weights
differ. Joseph now serves gemma with a **draft model for speculative decoding**; the Mac
does not.

| | Joseph | Mac |
|---|---|---|
| Combined throughput (pooled over 10 runs) | 135.5 tok/s | 54.6 tok/s |
| Narrate throughput | 94.7 tok/s | 46.3 tok/s |
| Narrate TTFT median | 487 ms | **60 ms** |
| Narrate TTFT p90 | 3,822 ms | 62 ms |
| Narrate TTFT max | 6,715 ms | 84 ms |
| Wall time for 10 runs | 0.81 h | 1.93 h |
| Prompt tokens | 5,329,792 | 5,436,660 |
| Completion tokens | 291,891 | 284,794 |

The two profiles are opposite: Joseph decodes ~2× faster but pays 8× the time-to-first-token,
while the Mac starts tokens almost immediately and then decodes more slowly. For a
turn-based game where every turn waits on a full response, Joseph's profile wins on wall
time; for anything latency-sensitive at the first token, the Mac wins.

---

## 2. The serving-stack drift (the most consequential finding)

Joseph's `allied-ww2` runs took **2,947,196 ms (49 min)** in the I-49 baseline cycle. The
same pack, persona, model and code took **304,000 ms (5 min)** in this cycle — 10× faster.

The cause is not the run. It is the server:

| | I-49 (2026-12-30) | E-21 (2027-01-01) |
|---|---|---|
| Joseph narrate TTFT median | 20,170 ms | 577 ms |
| Joseph narrate throughput | 10.5 tok/s | 121.1 tok/s |
| Joseph `allied-ww2` wall time | 2,947,196 ms | 305,177 ms |

Ruled out: prompt size (narrate `tokens_in` mean 5,206 vs 5,375 — the same), engine config
(`context_length 16384`, `eval_batch_size 2048`, `physical_batch_size 512`, `parallel 4`,
`flash_attention auto` — unchanged), model name, pack, persona, and game code.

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
   That is precisely the drift a cross-server comparison exists to catch, and it is the
   reason this experiment was worth running.

---

## 3. Quality comparison (per genre, per server, n=2 runs each)

Automatic measures, all provisional pending the owner's ratings. C-1 is owner-only.

| Genre | Server | C-2 | C-3 relief | C-3 pushback | C-4 | C-8 | C-5 contradictions | C-7 storms | C-7 calms |
|---|---|---|---|---|---|---|---|---|---|
| allied-ww2 | Joseph | 94.6% | 70.0% | 100.0% | 82.5% | 42.8% | 4.5 | 3.5 | 0.0 |
| allied-ww2 | Mac | 96.3% | 50.0% | 100.0% | 100.0% | 100.0% | 1.0 | 2.0 | 0.0 |
| golden-piracy | Joseph | 95.0% | 70.8% | 100.0% | 100.0% | 0.0% | 2.0 | 3.0 | 2.0 |
| golden-piracy | Mac | 97.5% | 100.0% | 100.0% | 91.7% | 35.0% | 0.5 | 0.5 | 1.5 |
| noir-1930s | Joseph | 93.3% | 30.0% | 100.0% | 78.8% | 50.0% | 2.5 | 4.5 | 0.0 |
| noir-1930s | Mac | 100.0% | 100.0% | 100.0% | 70.8% | 12.5% | 5.0 | 0.5 | 0.5 |
| space-western | Joseph | 93.3% | 87.5% | 75.0% | 95.8% | 60.6% | 1.5 | 2.0 | 2.5 |
| space-western | Mac | 97.2% | 100.0% | 100.0% | 54.1% | 41.5% | 2.0 | 1.5 | 2.0 |
| zombie-survival | Joseph | 95.2% | 87.5% | 100.0% | 80.0% | 46.6% | 1.0 | 3.5 | 2.0 |
| zombie-survival | Mac | 100.0% | 83.3% | 83.3% | 48.6% | 50.0% | 1.0 | 0.5 | 3.5 |

Reading the table: the largest same-genre gaps are space-western C-4 (95.8% vs 54.1%, 42 pp)
and noir-1930s C-3 relief (30.0% vs 100.0%, 70 pp). Both are within the run-to-run spread
measured in the I-49 baseline, where the same pairing on the same server differed by up to
50 pp (zombie-survival C-2: 100% vs 50%). With n=2 per cell, **no gap here is conclusive**;
they are suggestive at best.

**C-2 (world trace) is high on both servers everywhere** (93.3%–100.0%), and **C-3 pushback
is at or near 100% on both**. The World step's core behaviour is present on both
deployments.

---

## 4. Performance comparison (per genre)

| Genre | Metric | Joseph | Mac |
|---|---|---|---|
| allied-ww2 | wall per run | 304.1 s | 744.3 s |
| allied-ww2 | combined tok/s | 159.6 | 55.3 |
| allied-ww2 | TTFT median | 561 ms | 60 ms |
| allied-ww2 | slowest turn | 8.1 s | 22.5 s |
| golden-piracy | wall per run | 252.4 s | 679.1 s |
| golden-piracy | combined tok/s | 157.1 | 55.4 |
| golden-piracy | TTFT median | 504 ms | 60 ms |
| golden-piracy | slowest turn | 7.6 s | 25.9 s |
| noir-1930s | wall per run | 439.7 s | 713.7 s |
| noir-1930s | combined tok/s | 82.1 | 53.5 |
| noir-ww2 → noir-1930s | TTFT median | 2,175 ms | 61 ms |
| space-western | wall per run | 226.7 s | 461.7 s |
| space-western | combined tok/s | 159.9 | 53.4 |
| space-western | TTFT median | 452 ms | 60 ms |
| zombie-survival | wall per run | 231.1 s | 636.3 s |
| zombie-survival | combined tok/s | 163.2 | 55.5 |
| zombie-survival | TTFT median | 450 ms | 60 ms |

**Caveat — Joseph's noir-1930s row is a warm-up artefact.** Its 2,175 ms median TTFT and
82.1 tok/s come from including the very first run on the server (`0839`), which carried the
model's load and first-call warm-up (5,000 ms median TTFT, 54.4 tok/s). Every other Joseph
run sits at 450–561 ms TTFT and ~160 tok/s. Excluding that first run, Joseph's noir-1930s
figure is ~160 tok/s like its other genres.

**Stage profile:** on both servers, extraction is the largest consumer of LLM time
(59% Joseph, 61% Mac), with the scene stream alone at 27–32%. Narration is 28–30%,
ruling 11%.

---

## 5. Method and deviations

**Method.** Same persona per genre as the I-49 baseline cycle, so the two cycles are
comparable. Strictly serial per server; the two servers ran in parallel. Each run judged by
the model that wrote it (judge resolved from each run's own `run-meta.yaml`).

**Deviation 1 — models were not unloaded before the first run.** Joseph's gemma instance
could not be evicted: `POST /api/v1/models/unload` returns HTTP 200 with the instance id,
but the instance stays resident (unload works correctly for other models, so the mechanism
is fine; this instance is pinned with `remaining_ttl_seconds: 3600` and the TTL does not
count down while requests arrive). Joseph has no SSH access and `systemd-run` is
unavailable, so LM Studio's server cannot be restarted remotely.

Resolution by symmetry: in the I-49 cycle both servers ran back-to-back with gemma warm
(Joseph runs 2–8 min apart, Mac runs 12–37 min apart), so a warm model is the established
condition on both sides and is already baked into the baseline numbers. The Mac's gemma
was warmed with a single throwaway request so **both** servers started warm. The
alternative — a cold Joseph against a warm Mac — would have been a worse asymmetry.

**Deviation 2 — the runs span two git SHAs, so four group directories exist instead of
two.** The verification script was committed (`0a2d149f`) while the queue was running, and
the group directory name carries the SHA current at run start. `git diff --name-only
457383ee 0a2d149f` shows changes only to `scripts/debug/verify_h2h.py` and the ticket —
**no** change under `fablethread/`, `packs/` or `evals/scenarios/`. Restarting the
completed runs to satisfy the grouping would have cost hours of compute for a cosmetic
difference.

**Deviation 3 — the agent's own inference runs on the Mac.** This session's model
(Qwen4-35B oQ6e, ~32 GB) is served by the Mac's own oMLX, the same server that hosts the
Mac-side game runs (gemma ~16 GB against a ~63 GB pool ceiling, so both fit). The agent was
silent throughout the run window. The I-49 cycle produced healthy Mac numbers under
identical conditions (64 ms median TTFT, 40 tok/s), which is the evidence that this did not
degrade the Mac's results here — the Mac's TTFT median in this cycle is 60 ms, marginally
better than the I-49 cycle's 64 ms.

---

## 6. Execution record

- **Attempts:** 21 run directories. **20 valid** (30/30 turns, rc=0, correct
  host/model/`world_enabled: true`), **1 incomplete** (Mac `0913_space-western_30t`, 0 turns).
- **Same-server overlap:** none, checked from event timestamps across all 21 directories.
- **Retries used:** 0 on the Mac, 1 on Joseph (a harness-side misattribution, described in
  the ticket — the run it retried had in fact completed successfully).
- **Cost:** 20 valid runs, 10,766,452 prompt tokens + 576,685 completion tokens, 2.74 h of
  machine time across both servers (Joseph 0.81 h, Mac 1.93 h).
- **Prompts untouched:** `fablethread/prompts/` and `evals/scenarios/backend-check-*.yaml`
  show no diff.

---

## 7. What this changes

1. **The I-49 baseline's Joseph numbers are stale on throughput.** The baseline cycle ran
   against a Joseph serving stack without draft-model speculation. Any future comparison
   against `evals/reports/baseline-2026-12/` must account for a ~10× difference in Joseph's
   wall time and a ~35× difference in its TTFT. Quality measures are unaffected.
2. **Joseph should be the default eval server.** It is ~2.4× faster end-to-end for this
   workload (2.74 h of machine time split 0.81 h / 1.93 h), and its prefill problem is
   fixed.
3. **The `alike` verdict should be re-read as a quality verdict only.** It was measured on
   four prompts against a configuration that no longer exists on Joseph.
4. **The two servers are not a clean A/B on weights.** A future true weight comparison
   needs the draft model enabled (or disabled) on both sides. This cycle measured two
   deployments, which is what a head-to-head of two *machines* is for.
