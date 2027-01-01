# AGENTS.md — Fablethread

Signpost — where to go, not what to build. Before touching code, read `docs/repomap.md` (module index) and `docs/architecture/OVERVIEW.md` (pipeline).

## Runtime

- Game server: `localhost:8765` (turn reviewer at `/turn_reviewer`). Assume it is running; `curl` it for live templates or state.
- LLM backends (OpenAI-compatible): primary `localhost:1234` (LMStudio, `google/gemma-4-26b-a4b-it`); fallback `localhost:8000` (OMLX, Gemma 4-26B).
- `make` is the reference for build/lint/run targets.

## Commands

- `make check` — lint (ruff) + typecheck (mypy) + validate-packs + deadcode (vulture). Run it once when all work is done, not incrementally.
- `make test` / `make test-v` / `make test-x` — pytest. `make run` / `make dev` — start the server. `make roadmap` — regenerate the roadmap TOC files.
- Python: always `.venv/bin/python` directly. `source .venv/bin/activate` does not work reliably in this environment.
- Tests follow the estate testing policy (global AGENTS.md): default none, each one earned by naming the regression it catches. This repo's behavioral layer for LLM behavior is the eval system (`evals/`, the `ev` skills).

## Navigation

This file → `docs/repomap.md` → `docs/architecture/OVERVIEW.md` → the relevant arch subdoc → source files for the specific functions you are changing. Grep and glob before reading; read narrow line ranges, not whole files.

Cross-cutting tasks:

- **Turn pipeline** → `docs/architecture/OVERVIEW.md` + the step subdocs. `run_turn()` in `turn.py` orchestrates `_narrate_phase` / `_extract_phase` / `_apply_phase` / `_persist_and_async_cleanup`; order is rules → narrate → extract → apply → persist, with async Sanitize + World after `yield("complete")`.
- **Extraction / NPC routing** → `docs/repomap.md` (two-channel routing) + the relevant `step2*.md` subdoc.
- **Events / eval runs / checkers** → `docs/ev/COMMANDS.md`, `docs/ev/EVAL-RUNS.md`, `docs/ev/CHECKERS.md`.
- **Fast prompt testing** → `ev.py prompt-eval dump|call` (see the `ev` skill).

Fix any repomap or doc inaccuracies you find, in the same commit.

## State model

- `fablethread/models/state.py` defines `WorldState` (root Pydantic model) and every section model (`Meta`, `PC`, `Scene`, `NPCEntry`, `Compendium`, ...).
- Engine/state functions take `WorldState`, never `dict[str, Any]`.
- State is **immutable**. Mutate only through typed mutator methods (`state.set_turn(n)`, `state.add_npc(id, entry)`) that return a new `WorldState`. Never `state["key"] = value`.
- I/O: `fablethread/state/io.py` (`load_state`, `save_state`, `init_save_dir`, `default_world_state`). Mutator list and field routing: `docs/architecture/state-models.md`.

## Logging

- `logging.getLogger(__name__)` — never global loggers; follow existing patterns.
- Infra: `logging_setup.py` (JSONL RotatingFileHandler → `logs/game.log` + console). Server errors use the `fablethread.server` logger → `logs/server.log` + `saves/server_errors.jsonl`.
- Config: `server.logging.level` (file), `server.logging.console_level` (stdout).
- No bare `except: pass` — every handler logs at least a warning with the exception string. Standards: `docs/architecture/logging-standards.md`.

## Boundaries

- **Always** update `docs/architecture/`, `docs/repomap.md`, or this file when a change touches a module, config key, model field, prompt, or public API. Stale docs are bugs.
- **Always** ask before creating a branch or worktree.
- **Never** alter prompts unless explicitly asked; if you must, preserve the spirit and intent of the existing wording. Shared templates live in `fablethread/prompts/sections/` (two template systems — see `docs/architecture/cross-module-contracts.md`).
- **Never** keep backwards compatibility or design migration paths — delete unused fields, routes, config keys, and models, and replace them.
- **Never** treat a passing checker as proof of health. A checker signals "might be healthy"; validate tickets by pulling live data via CLI and examining it directly.

## Gotchas

- **New eval runs need owner permission.** Before launching any new game run or scoring
  batch against the inference endpoints (Joseph `10.75.100.51:1234`, Mac `10.75.100.50:8000`),
  get the owner's explicit go-ahead in the session and confirm the endpoint is not already
  serving another job. Preparing staged artifacts (run lists, batch scripts, ticket entries)
  is fine; launching is not. (Owner, 2027-01-01, after an unrequested re-score batch.)
- Server route handlers use untyped FastAPI decorators; mypy overrides disable `untyped-decorator`, `no-untyped-def`, `no-untyped-call`, `attr-defined`, and `no-any-return` for `fablethread.server`.
- `ev.py`: always `.venv/bin/python scripts/debug/ev.py <cmd>`; for `play --llm --turns N`, set the bash timeout to at least `N × 60000` ms. Pack validation: `.venv/bin/python scripts/validate_packs.py`.
- Stumped by a bug? Form one hypothesis, write a minimal `/tmp/` script to test it in isolation, confirm or refute, then act. Do not go in circles.

## Tickets & history

- `roadmap/` is the canonical tracker (supersedes Linear): `bugs/`, `features/`, `improvements/`, `evals/`, `archive/`; the TOC files are auto-generated by `make roadmap`. Every file needs YAML frontmatter (schema and lifecycles: `roadmap/README.md`). Create tickets with the `ticket` skill or `scripts/new-ticket.py`.
- Update tickets continuously — they are the memory that survives compaction. Write findings to the ticket the moment you have them.
- Design docs use their own lifecycle: `scoping` → `reviewed` → `implemented`. Active designs live in `docs/design/`.
- **Cold storage:** `plans/` (532 completed plans) and `docs/design/completed/` are history. Grep them as leads; read only when a live ticket references them.

## Conventions

- Commit prefix `[<slug>] [<ticket_id>]` (e.g. `[pacing-fix] [B-42]`), with a detailed message covering all major changes.
- `execute` and `review-code` create branches/worktrees (`git worktree add -b <slug> ../fablethread-<slug> main`); design and review skills work on `main`.
- Local skills: `ev`, `ev-run`, `ev-review` (evals), `bug-triage`, `release`, and `ticket` (a pointer to the global ticket skill plus the roadmap deltas above). The global workflow skills (create-design, review-design, review-code, execute, wrap-up) apply as usual.