---
title: "Prompt-Eval Re-Render Drops Player Input (User_Input Hardcoded Empty)"
status: done
urgency: 3
size: medium
created: 2026-12-30
ticket_id: B-57
labels:
  - eval
design:
plan:
pr:
  url:
  branch:
---

## Resolution (2026-12-30)

Fixed in the I-49 no-reasoning commit: `build_prompt_context` now sets
`user_input: turn_ev.get("input", "")` in both the ruling and narrate branches.
Verified: the re-rendered 7b narrate prompt contains the turn-11 revolver input
(`evals/reports/baseline-2026-12/backend-check/joseph-narrate.txt`). Test:
`tests/test_prompt_context_user_input.py` pins both branches.

Decision on `recent_turns`: left as `[]`. Building it from preceding events is a
larger change; the re-render path is an approximation by design (the same
approximate prompt goes to both servers, so comparisons stay valid). Documented
as caveat 2 in the 7b VERDICT.md.

## Description

`fablethread/ev/prompt_context.py::build_prompt_context` hardcodes
`"user_input": ""` in both the `ruling` branch (line ~165) and the `narrate`
branch (line ~212). The re-render path of `ev.py prompt-eval call` (without
`--from-events`) therefore renders prompts whose `=== PLAYER INPUT ===` block
is empty, even though the turn event carries the real input in its `input`
field.

Observed 2026-12-30 during the I-49 Step 7b backend check: the scenarios
`evals/scenarios/backend-check-narrate.yaml` and `backend-check-ruling.yaml`
target turn 11 of the 2026-12-10 noir run, whose input is "I draw the Smith
and Wesson Model 10 and fire a warning shot...". The original engine prompts
(in that run's `prompts.jsonl`, `rendered_user`) contain the input; the
re-rendered prompts from `prompt-eval call` do not. The Joseph ruling reply
correctly answered "The player has not provided an input." — grounded in the
broken prompt.

The same branches also hardcode `"recent_turns": []`, so re-rendered prompts
lack the recent-turns history the engine sends; whether that is intended
approximation or part of the same oversight should be decided with the fix.

Consequence: any `prompt-eval call` comparison or probe that relies on
re-rendered prompts silently tests the model against a prompt missing the
player's action. `--from-events` sends the exact original prompts and is
unaffected.

## Proposed fix

Populate `user_input` from the turn event (`turn_ev.get("input", "")`) in the
ruling and narrate branches, and decide whether `recent_turns` should be built
from preceding events the way the engine does. A test that pins "re-rendered
ruling prompt contains the turn's input" would name the regression.

## Done when

- `prompt-eval call` (re-render path) prompts contain the turn's player input.
- A test in `tests/` covers it.

## Context

- Found: 2026-12-30, I-49 Step 7b backend check (see
  `evals/reports/baseline-2026-12/backend-check/VERDICT.md`).
- The I-49 design intended 7b to send "the same two real engine prompts"; the
  re-render path does not do that.
