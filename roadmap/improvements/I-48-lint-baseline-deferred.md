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

The signpost-refresh campaign (2026-12-28) restored the lint stack. Two
measurement passes, kept distinct because they answer different questions:

**Default rule set.** `make lint` under ruff's default select surfaced 197
mechanically fixable findings: 185 via safe auto-fix, 3 via targeted unsafe
fixes (FURB162, PIE810, RUF015), 6 shebang scripts got their executable bit
back (EXE001), and 2 dead `sys.version_info < (3, 13)` guards were removed
(UP036 — the project requires ==3.15.3). One real bug surfaced and was
fixed: a function-level bare `raise` outside its handler (PLE0704) in
`llm_client.py` could only raise RuntimeError instead of propagating the
primary stream error.

**Judgment-heavy classes.** The ten classes below are not part of ruff's
default select, so `make lint` never showed them; the sites were counted
with an explicit pass:

```
uv run ruff check . --select BLE001,SIM102,TRY004,RUF059,PERF102,SIM103,F841,C408,S112,S110 --statistics --no-cache
```

They are declared in `[tool.ruff.lint] extend-select` (pyproject.toml) and
suppressed by `ignore` until burned down — tracked, not waived, same pattern
as xanscan's `lint-baseline-deferred`:

| Rule | Sites | Per-site review needs |
|------|-------|-----------------------|
| BLE001 | 66 | blind `except Exception` — narrow the type or log meaningfully |
| SIM102 | 15 | collapsible ifs — merge when readability holds |
| TRY004 | 9 | exception type for invalid input — ValueError vs TypeError per site |
| RUF059 | 8 | unused unpacked variables — dead-code sweep |
| PERF102 | 4 | dict iteration where `values()` suffices |
| SIM103 | 3 | return the condition directly |
| F841 | 2 | unused variables — dead-code sweep |
| C408 | 2 | unnecessary `dict()` calls |
| S112 | 1 | try-except-continue — log per site |
| S110 | 1 | try-except-pass — log per site |

111 sites, recounted at review time (2026-12-28) after campaign cleanup.

Rules: never widen the list. Burn classes down one at a time; when a class
hits zero sites, delete its `ignore` entry in the same commit. Because
`extend-select` keeps the class selected, that deletion immediately turns
enforcement on — verified: removing the BLE001 entry makes `ruff check`
report its 66 sites. `make check` (lint + typecheck + validate-packs +
deadcode) and the CI workflow then gate the class; everything else ruff
selects is already enforced by those gates.

## Done when

All ten classes are at zero sites and their `ignore` entries are deleted —
the rules stay in `extend-select`, so they remain enforced permanently.