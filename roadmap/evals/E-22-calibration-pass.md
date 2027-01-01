---
title: "Scorecard calibration pass: discrimination audit + noise bands"
status: up-next
urgency: 2
size: medium
created: 2027-01-01
ticket_id: E-22
labels: [calibration, scorecard, world-step]
design:
plan:
pr:
  url:
  branch:
---

## Description

Turn the scorecard's automatic measures from `provisional` into verdicts, and answer the
owner's actual question — **are the mechanics (chiefly the World step) justifying
themselves?** — without requiring the owner to rate whole runs.

Owner constraint (2027-01-01): "I'm probably not going to be personally looking through
multiple runs. I mainly care about whether the mechanics are justifying themselves."
Therefore:

- **No new game runs.** The corpus is the 35 scored runs already on disk: 15 I-49 baseline
  runs (10 baselines + 5 World-step-off ablations, `evals/reports/baseline-2026-12/`) and
  20 E-21 head-to-head runs (`evals/reports/head-to-head-2027-01/`). Re-scoring with a
  corrected instrument is judge calls (minutes), not gameplay (hours).
- **Parts 1–2 are agent-only.** Part 3 (a ~10-question yes/no sheet over quoted judge
  verdicts, ~15 min of owner time) is optional and produced at the end; skipping it leaves
  judge-vs-human agreement unmeasured, stated as a caveat.
- C-1 (remembered cast) stays owner-dependent and out of scope: it is the product's
  promise, not a mechanic's earn-test.

## Context

**The uncomfortable preview already in the data.** The I-49 cycle ran the same five
pairings with the World step off (`--no-world`, one run per genre, same-server
comparison). From `evals/reports/baseline-2026-12/SCORECARD.md` (world-off minus
world-on):

| Genre | C-2 Δ | C-3 relief Δ | C-8 Δ |
|---|---|---|---|
| allied-ww2 | +0.6 pp | −54.2 pp | +36.7 pp |
| golden-piracy | −7.3 pp | −42.5 pp | −100.0 pp |
| noir-1930s | +4.2 pp | 0.0 pp | −59.8 pp |
| space-western | −3.3 pp | 0.0 pp | −11.3 pp |
| zombie-survival | −6.3 pp | 0.0 pp | +11.1 pp |

- **C-2 world trace — the criterion the World step was built for (F-16/F-35, the warning
  shot that was tracked then ignored) — does not move when the World step is off.** All
  deltas within ±7.3 pp, mixed signs; no-World runs still score 85.7–100% on C-2. Two
  readings, indistinguishable at n=1: (a) the World step is not producing traces (the
  original problem persists), or (b) the C-2 measure is too lenient to see the difference
  (judge counts any narration mention as a "trace"). **Resolving (a) vs (b) is Part 1.**
- C-3 relief moves hard on 2 of 5 genres (−54.2, −42.5), plausibly beyond run-to-run
  spread: the World step may earn its place on pacing relief for aggressive/completionist
  packs. Part 2 gives the decision rule for whether these counts.
- C-8 mixed-sign: noise-dominated at n=1.

**Why the record needs recomputing anyway.** E-21's REPORT.md quotes a 50 pp
run-to-run-spread example ("zombie-survival C-2: 100% vs 50%") that does not reconcile
with the preserved baseline scorecard (zombie-survival C-2: 94.1% / 90.0%; the 50 pp
pairing it resembles is allied-ww2 C-3 pushback 50% vs 100%). Part 2 recomputes all
variance figures from the run directories instead of quoting them.

**Noise evidence already in hand.** E-21 re-scoring moved 3 of 285 measure cells (1.1%),
confined to C-2 and C-5; the I-49 re-scoring moved 11 of 225 (4.9%), same two criteria.
Criteria whose measure is a computed rate over judge verdicts (C-3 relief, C-3 pushback,
C-4, C-8) were stable across passes.

**Corpus locations.**

- I-49 baselines + ablations: groups under `evals/runs/2026-12-30_*`,
  `evals/runs/2027-01-01_81b02f8c_*`, `2027-01-01_8e891f27_*`, `2027-01-01_4f6125ee_*`
  (plus `-mlx`, `-no-world`, `-mlx-no-world` suffixed dirs); preserved reports in
  `evals/reports/baseline-2026-12/`.
- E-21: `evals/runs/2027-01-01_20697ba9_20697ba9-h2h-joseph/` (10 runs),
  `...-h2h-mac/` (10 runs); preserved in
  `evals/reports/head-to-head-2027-01/`.
- Per-run scorecards: `evals/reports/baseline-2026-12/*.scorecard.md` and the E-21
  report dir; run data (`events.jsonl`, `state.yaml`, `prompts.jsonl`) under
  `evals/runs/`.

**Related:** [E-21](E-21-cross-server-head-to-head.md) (head-to-head + retraction),
[I-49](../improvements/I-49-eval-scorecard-baseline.md) (baseline cycle + ablation),
[eval-scorecard-baseline-design](../../docs/design/eval-scorecard-baseline-design.md)
(measure definitions, "a measure that cannot fail is not reported as a pass"),
[F-35](../features/F-35-world-step-world-agency-novelty.md) (the World step),
[docs/PRD.md](../../docs/PRD.md) §3 (criteria + † uncalibrated bars), §3.10 (aggregate).

## Plan

No new runs. Three parts; Part 3 optional and owner-light.

### Part 1 — Discrimination audit (agent-only)

Can each measure fail, and does a low score correspond to a real defect?

1. Inventory the per-run scorecard evidence format (what quotes each judged value carries).
2. Audit C-2 first: read the quoted judge evidence for the 5 no-World runs — is a scored
   "trace" a world reaction, or the narrator restating the player's action? Contrast with
   world-on runs in the same genre.
3. Spot-audit C-3 relief/pushback and C-8 quotes (the criteria the ablation says move).
4. Verdict per criterion: `valid` / `too lenient` / `conflates X with Y`, with the quoted
   examples that drive each verdict. If C-2 is too lenient, draft the stricter measure
   (what would make it fail) as a follow-up — do not change `fablethread/ev/scorecard*.py`
   in this ticket without recording the decision here first.

### Part 2 — Noise bands + decision rule (agent-only)

1. Recompute run-to-run spread from the run directories: same server, same genre, within
   cycle (n=2 cells) and cross-cycle (I-49 vs E-21, Joseph). Per criterion.
2. Combine with the re-scoring drift figures (judge noise) into per-criterion noise bands.
3. Decision rule: "a delta must exceed band X to count as real." Apply to the ablation
   table above and to E-21's cross-server table; state which deltas survive.
4. World-step cost side of the earn-test: per-turn World-step tokens and ms from
   `events.jsonl` (`extraction.world`), across both servers; cost per criterion point.

### Part 3 — 10-question owner sheet (optional, ~15 min)

Build from Part 1's borderline cases: ~10 yes/no questions over quoted judge verdicts,
stratified across the five genres and World on/off, biased to cases where the audit is
unsure. Deliver in chat; record the sheet in this ticket when handed over. If the owner
skips it, Parts 1–2 still stand with the caveat that judge-vs-human agreement is
unmeasured.

## Progress

(Update continuously — this ticket is long-term memory between compactions. Timestamped
entries: what was observed, what changed, what the next step targets.)

### 2027-01-01 — Ticket opened

- Created from the owner's question after E-21 closed. Scope fixed: Parts 1–2 agent-only,
  Part 3 optional owner sheet; no new game runs; C-1 out of scope.
- Corpus verified on disk: all I-49 and E-21 run directories present, including the three
  no-World groups (`2027-01-01_4f6125ee_4f6125ee-no-world`,
  `2027-01-01_4f6125ee_4f6125ee-mlx-no-world`) and the five ablation runs.

## Fixes Applied

(none yet)

## Next

1. Part 2 first (computable from preserved tables + events): noise bands, decision rule,
   World-step cost. Write results here after each step.
2. Part 1 audit, C-2 focus (no-World runs), then C-3/C-8 spot-audit. Write verdicts here.
3. Part 3 sheet from Part 1 borderline cases; hand to owner.

## References

- `evals/reports/baseline-2026-12/SCORECARD.md` — ablation deltas table
- `evals/reports/head-to-head-2027-01/REPORT.md` — cross-server quality table, re-scoring
  drift figures
- `docs/design/eval-scorecard-baseline-design.md` — measure definitions and the
  "cannot fail ⇒ not a pass" principle
- `roadmap/improvements/I-49-eval-scorecard-baseline.md` — ablation run history