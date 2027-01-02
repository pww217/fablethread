---
title: "PRD criteria deep-dive: per-criterion mechanics-vs-evidence analysis plus severity integrity"
status: active
urgency: 3
size: medium
created: 2027-01-02
ticket_id: E-23
labels: []
design:
plan:
pr:
  url:
  branch:
---

## Description

Headless analysis of the eight PRD criteria (C-1…C-8): for each, what the PRD claims,
what mechanics actually exist for it, what the preserved evidence shows, what the gaps
are, and whether the mechanics earn their keep. Plus one cross-cutting section the owner
asked for: **severity integrity** — does the game allow genuinely bad outcomes, or is it
structurally sycophantic (bad rolls get leeway, nobody dies, no disasters)?

**No new game runs and no inference.** This reads preserved artifacts only
(`evals/runs/`, `evals/reports/`, code, prompts). The v2 re-score (E-22) stays frozen
pending owner go-ahead; no v2-novelty numbers exist.

## Context

- Owner commissioned 2027-01-01 after the E-22 calibration work: "use the EV tool to
  really dig into some of these things, especially trying to analyze each of the main PRD
  criteria for yourself… It's a very subjective exercise, and you're going to have to use
  your best judgment."
- Owner then raised the drama hypothesis: aligned models are sycophantic, so real drama
  can't exist — nothing terrible befalls the player seriously; abliterated models make
  dark outcomes at least possible.
- E-22 carries the calibration record (C-2 v1 too lenient → v2-novelty rule in scorer,
  no v2 numbers; C-5 quotes missing in v1; noise bands; World-step cost ~12% of turn
  tokens). Preserved v1 scorecards are canonical.

## Plan

Five read-only analyst passes (local MLX, low variant), integrated by the lead session:

1. **Severity integrity** — roll mechanics and committed state effects; sample of worst
   rolls across preserved runs classified enacted / softened / deferred / cosmetic /
   absent; prompt check (does narration have to honor roll severity?); host/model
   comparison if the corpus pairs abliterated vs non-abliterated models.
2. **C-2 world trace + C-8 next-minute hook** — what v1 numbers measured vs what the v2
   novelty rule would demand; hook instrumentation and whether "voluntarily continues"
   is observable.
3. **C-3 chosen exits + C-7 rhythm** — relief/pushback data (where the ablation deltas
   were largest; the E-21 "50 pp spread" example is wrong and cites C-3 here); Appendix
   B tension index calibration status and the preserved runs' tension profiles.
4. **C-5 consistency + C-4 earned convergence** — identity-stability instrumentation
   vs plan; thread-focus measurability from state diffs.
5. **C-1 remembered cast + C-6 voice** — no automated measurement exists by design
   (owner-debrief only); what partial instrumentation exists, feasibility probes
   (NPC recurrence counts; model-ism greps), and what the cheapest honest instrument
   would be.

Output: `evals/reports/criteria-deep-dive-2027-01/REPORT.md` — per-criterion sections
(claim → mechanics → evidence → gaps → verdict), severity section, cross-cutting
synthesis on whether the mechanics (especially the World step) earn their keep.
Subjective verdicts explicitly marked as agent judgment.

## Progress

### 2027-01-02 — Ticket opened; analysts dispatched

- Five analyst sessions dispatched (local MLX, low variant, read-only, no endpoint
  load): sev, C-2/C-8, C-3/C-7, C-5/C-4, C-1/C-6. Each returns a structured analysis
  (claim / mechanics / evidence / gaps / verdict) in its final message; nothing is
  written to the repo by analysts.
- Constraints passed to every analyst: no inference commands (`play`, `scorecard`,
  `perf`, `prompt-eval`, `eval`, `init` forbidden); preserved v1 scorecards canonical;
  known facts supplied (no ablation delta survives the noise rule; E-21 spread example
  wrong; C-1/C-6 unmeasured by design).
- E-22's seven commits rebased onto the renovate fastapi bump and pushed
  (`51825d04`…`a1c27cba` → `…bee33a10`).

## Next

- Collect analyst reports; verify citations against source (spot-check run paths,
  scorecard rows, code references).
- Integrate REPORT.md; apply lead judgment; mark subjective verdicts.
- Commit + push; update this ticket and the E-22 cross-reference.

## References

- `docs/PRD.md` — criteria lines 128–195, tiers 197–200, leading indicators ~287–300,
  Appendix B (C-7 tension), Appendix C (C-2 taxonomy), §6.1 MVP bias.
- `roadmap/evals/E-22-calibration-pass.md` — calibration record, noise bands, rollback.
- `evals/reports/baseline-2026-12/`, `evals/reports/head-to-head-2027-01/` — preserved
  v1 artifacts.
- `fablethread/ev/scorecard.py`, `fablethread/ev/checkers/`, `docs/ev/COMMANDS.md`.