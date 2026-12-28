---
title: "Judgment-heavy ruff debt: lint baseline with per-site review"
status: idea
urgency: 3
size: medium
created: 2026-12-28
ticket_id: I-48
labels: []
design:
plan:
pr:
  url:
  branch:
---

## Description

`make lint` surfaced 309 ruff errors during the signpost-refresh campaign
(2026-12-28). 185 went via safe auto-fix, 3 via targeted unsafe fixes
(FURB162, PIE810, RUF015), 6 shebang scripts got their executable bit back
(EXE001), and 2 dead `sys.version_info < (3, 13)` guards were removed
(UP036 — the project requires ==3.15.3). One real bug surfaced and was
fixed: a function-level bare `raise` outside its handler (PLE0704) in
`llm_client.py` could only raise RuntimeError instead of propagating the
primary stream error. The remaining 112 are judgment-heavy classes, now
ignored in `[tool.ruff.lint]` (pyproject.toml) — tracked, not waived, same
pattern as xanscan's `lint-baseline-deferred`:

| Rule | Sites | Per-site review needs |
|------|-------|-----------------------|
| BLE001 | 67 | blind `except Exception` — narrow the type or log meaningfully |
| SIM102 | 15 | collapsible ifs — merge when readability holds |
| TRY004 | 9 | exception type for invalid input — ValueError vs TypeError per site |
| RUF059 | 8 | unused unpacked variables — dead-code sweep |
| PERF102 | 4 | dict iteration where `values()` suffices |
| SIM103 | 3 | return the condition directly |
| F841 | 2 | unused variables — dead-code sweep |
| C408 | 2 | unnecessary `dict()` calls |
| S112 | 1 | try-except-continue — log per site |
| S110 | 1 | try-except-pass — log per site |

Rules: never widen the ignore list; burn classes down one at a time and
remove each from `ignore` when its sites hit zero. `make check` (lint +
typecheck + validate-packs + deadcode) and the CI workflow enforce the
baseline.

## Done when

All ten classes are at zero sites and the `ignore` list is empty.