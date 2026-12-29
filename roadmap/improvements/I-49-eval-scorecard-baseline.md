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

The design doc is the full specification, including the implementation steps: `docs/design/eval-scorecard-baseline-design.md`. There is no separate plan document.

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
- One model for everything: `gemma-4-26b-a4b-it-abliterated-i1` on `http://10.75.100.51:1234/v1`. Loading another model takes too long, so nothing in an eval may request a different model.
- No scripted probes in the baseline. Runs are ordinary non-deterministic playthroughs.
- The owner rates one run per genre.
- The baseline runs before any redesign. The thread replacement and the World step redesign each get their own design doc, written after the baseline numbers exist.
- Running two evals at once (one on MLX, one on the server) is out of scope for this ticket.

## Phases

- [ ] Phase 1 — Engine switch, run metadata, scorecard module, docs (Steps 1 to 6 of the design doc). One commit, prefix `[eval-scorecard] [I-49]`.
- [ ] Phase 2 — Baseline runs, 10 runs of 30 turns, one at a time (Step 7).
- [ ] Phase 3 — World-step-off runs, 5 runs of 30 turns (Step 8).
- [ ] Phase 4 — Score all 15 runs, write the group report, copy the scorecards to `evals/reports/baseline-2026-12/`, commit them (Step 9).
- [ ] Phase 5 — Owner rates one run per genre. Compare the owner's ratings with the automatic measures and record which measures agree.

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
