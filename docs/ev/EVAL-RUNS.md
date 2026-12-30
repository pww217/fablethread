# Eval Runs — Storage & Workflow

Save directories for automated/CI evals live in `evals/runs/`. (Web UI saves remain in `saves/`.)

Run data (events, state, chronicle, metadata) is gitignored. Reports (group-level `REPORT.md` and per-run `report.md`) are gittracked.

## Directory layout

```
evals/runs/
├── .gitkeep
├── 2026-06-16_fix-pack-loading_a1b2c3d4/
│   ├── .gitkeep
│   ├── REPORT.md                          ← group-level consolidated report (gittracked)
│   ├── 0930_noir-1930s_aggressive_10t/
│   │   ├── .gitkeep
│   │   ├── report.md                      ← per-run report (gittracked, optional)
│   │   ├── events.jsonl                   ← gitignored
│   │   ├── prompts.jsonl                  ← gitignored
│   │   ├── state.yaml                     ← gitignored
│   │   ├── chronicle.md                   ← gitignored
│   │   └── run-meta.yaml                  ← gitignored
│   └── 0945_zombie-survival_explorer_5t/
│       ├── .gitkeep
│       ├── report.md
│       └── ...
├── 2026-06-17_arc-refactor_e5f6g7h8/
│   └── ...
└── latest -> 2026-06-17_arc-refactor_e5f6g7h8/0930_noir-1930s_aggressive_10t/
```

## Report files

- **`REPORT.md`** (group-level): Written at the group directory level (`evals/runs/<group>/REPORT.md`). Contains a consolidated report for all runs in the group.
- **`report.md`** (per-run): Written inside each run directory (`evals/runs/<group>/<run>/report.md`). Optional — only generated if the user requests a per-run report (via `--auto-report` or `--report`).

## Run metadata (`run-meta.yaml`)

Auto-generated on `play --llm` or `play` with a pack (gitignored):

```yaml
created_at: "2026-06-16T09:30:00"
git_sha: "a1b2c3d4"
git_branch: "main"
git_tag: "0.32.3"
git_dirty: false
pack: "noir-1930s"
persona: "aggressive"
model: "gemma-4-26b-a4b-it-abliterated-i1"
host: "http://10.75.100.51:1234/v1"
world_enabled: true
flags:
  - --llm
  - --turns 30
  - --pack noir-1930s
  - --persona aggressive
  - --auto-report
max_turns: 30
actual_turns: 30
duration_ms: 1830000
pass_rate: null
```

`actual_turns` and `duration_ms` are filled in when the run ends. `host` and `model` record which server wrote the run, so the scorecard can judge each run with the model that wrote it.

## Creating runs

```bash
# New session with all metadata
.venv/bin/python scripts/debug/ev.py play --llm --turns 10 \
    --pack noir-1930s --persona aggressive

# Different persona
.venv/bin/python scripts/debug/ev.py play --llm --turns 10 \
    --pack noir-1930s --persona cautious
```

## Running checkers

```bash
# After the session completes
.venv/bin/python scripts/debug/ev.py check --all \
    --save-dir evals/runs/latest

# Generate report from eval run (not from check)
.venv/bin/python scripts/debug/ev.py eval run <scenario.yaml> --auto-report
```

## Generating reports

```bash
# Per-run report (auto after eval run)
.venv/bin/python scripts/debug/ev.py eval run <scenario.yaml> --auto-report

# Per-run report (explicit path)
.venv/bin/python scripts/debug/ev.py eval run <scenario.yaml> --report report.md

# Per-run report (play mode)
.venv/bin/python scripts/debug/ev.py play --llm --turns 10 --pack noir-1930s --auto-report
```

Reports are rendered from `evals/ev-tooling/templates/report.md.j2`. The template groups checkers by rubric area. Rubric section numbers map to the corresponding checker lists for focused evals.

## Viewing in web UI

1. Open the game at `localhost:8765`
2. In the save picker, check **"Show eval runs"**
3. Eval runs appear with a `runs/` prefix in the dropdown
4. Switch to one to browse its turns in the turn log

## Practical workflow

```bash
# Single-shot debug
.venv/bin/python scripts/debug/ev.py play --llm --turns 3 \
    --pack noir-1930s
.venv/bin/python scripts/debug/ev.py check --all \
    --save-dir evals/runs/latest

# Multi-run eval: see the baseline procedure below
```

## Baseline procedure

The December 2026 baseline is a fixed set of 15 runs: five pairings (pack × persona), two baseline runs each, plus one World-step-off (`--no-world`) run per pairing. The full procedure, including the exact command lines, is Step 7 of `docs/design/eval-scorecard-baseline-design.md`. In summary:

1. **Pre-checks.** The tree is clean (`git status --porcelain --untracked-files=no` prints nothing) and both servers answer with the expected model (`curl -s http://10.75.100.51:1234/v1/models`, `curl -s http://10.75.100.50:8000/v1/models`). Never load, unload or switch models on a server.
2. **Backend check.** Send the same two engine prompts (`evals/scenarios/backend-check-narrate.yaml`, `backend-check-ruling.yaml`) to both servers with `prompt-eval call --host ... --model ...`, judge the four replies, and write `evals/reports/baseline-2026-12/backend-check/VERDICT.md`. If the verdict is `different`, all 15 runs go to Joseph.
3. **Ten baseline runs.** Mac: noir-1930s/driven and space-western/speedrunner, each with `--host http://10.75.100.50:8000/v1 --model <mac model> --group-suffix -mlx`. Joseph: zombie-survival/cautious, golden-piracy/completionist and allied-ww2/aggressive, each with `--host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1`. All use `--llm --turns 30 --auto-report`. One run per server at a time; a run is started as a background command; its `run-meta.yaml` is checked for host/model/pack/persona shortly after it starts; a run that stops before 30 turns is repeated once.
4. **Five ablation runs.** The same command lines with `--no-world` added, started only after all ten baseline runs are complete. Their group directories end in `-no-world` / `-mlx-no-world`.
5. **Score and preserve.** `ev.py scorecard --save-dir <run-dir>` for each of the 15 runs (no `--host`/`--model` flags, so each run is judged by the model that wrote it), then the group report with `--group` per baseline group directory and `--compare` per World-step-off group directory. Copy `SCORECARD.md` and each run's `scorecard.md` (renamed `<run-dir-name>.scorecard.md`) into `evals/reports/baseline-2026-12/` and commit it.

Never use `evals/runs/latest` in the baseline procedure; always pass the explicit run directory.

## Git tracking

Only reports are gittracked:
- `evals/runs/.gitkeep` (directory placeholder)
- `evals/runs/<group>/.gitkeep` (directory placeholder)
- `evals/runs/<group>/REPORT.md` (group-level consolidated report)
- `evals/runs/<group>/<run>/.gitkeep` (directory placeholder)
- `evals/runs/<group>/<run>/report.md` (per-run report, optional)

Everything else (events.jsonl, prompts.jsonl, state.yaml, chronicle.md, run-meta.yaml) is gitignored.

## Comparison with saves/

| Aspect | `saves/` | `evals/runs/` |
|--------|----------|---------------|
| Created by | Web UI gameplay | CLI/ev.py play/prompt-eval |
| Naming | User chooses | Auto: `{YYYY-MM-DD}_{tag}_{sha:8}` (run: `{HHMM}_{pack}_{persona}_{turns}t`) |
| Metadata | No | `run-meta.yaml` (gitignored) |
| Turn count | Unlimited | Fixed (`--turns N`) |
| Checkers | Manual | Auto with `--eval` flag |
| Web UI visibility | Always | Only with "Show eval runs" checked |
| Git-tracked | No (gitignored) | Reports only (`.gitkeep`, `REPORT.md`, `report.md`) |

## Future work

- `--rubric` flag for focused checker suites
- CI integration: auto-run on PR, report as comment
- Cross-run comparison: `ev.py compare runA runB`
