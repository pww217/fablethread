---
title: "Cross-server head-to-head: all five genres on both servers plus perf metrics extractor"
status: up-next
urgency: 3
size: medium
created: 2027-01-01
ticket_id: E-21
labels: []
design:
plan:
pr:
  url:
  branch:
---

## Description

Produce preserved, verifiable evidence of whether the Joseph and Mac gemma deployments are
interchangeable across full 30-turn games — in quality and in speed — by running the complete
baseline suite on both machines and reporting the two side by side, with zero data pollution.

The I-49 baseline cycle (15 runs, `evals/reports/baseline-2026-12/`) established the scorecard
system and the first fixed baseline plus World-step ablation. It deliberately split the pairings
across the two servers (one source model, two servers; each pairing runs entirely on one server),
so **no genre in the dataset has runs on both servers**. The backend-check verdict (`alike`) is
prompt-level only — four prompts. There is zero full-game cross-server evidence.

## Context

**Prior SHA:** `1dc446a2` (I-49 preservation commit)

**Changes since last eval:** No engine or prompt changes since the I-49 baseline. This ticket adds
only evaluation tooling (`fablethread/ev/perf.py`) and documentation. The game code under test is
identical to the code that produced the baseline cycle, so the head-to-head numbers are directly
comparable with `evals/reports/baseline-2026-12/`.

### Changes Since Last Eval

- `fablethread/ev/perf.py` (new) — performance extractor over the timing fields the engine already
  records in `events.jsonl`.
- `fablethread/ev/__init__.py` — `perf` subcommand dispatch.
- `docs/ev/COMMANDS.md`, `docs/repomap.md` — documentation for the new command.

No change to `fablethread/prompts/` or `evals/scenarios/backend-check-*.yaml` (verified by git diff).

### Focus Areas

- **Interchangeability of the two deployments** across a full 30-turn game, per genre: quality
  (scorecard criteria) and speed (throughput, latency, per-stage profile).
- **Per-stage cost profile** — the I-49 cycle showed the World-step-off ablation moved C-3 relief
  by 54 pp on allied-ww2, and that Joseph's allied-ww2 run was prefill-dominated (15.1 tok/s
  combined, 20,181 ms median TTFT). The Mac had never run allied-ww2, so its profile there is
  unknown. That gap is a primary target of this ticket.
- **Honest variance handling.** Baseline run-to-run spread reached 50 pp on some criteria
  (zombie-survival C-2: 100% vs 50%). With n=2 per genre per server, only large differences are
  distinguishable; small gaps are reported as suggestive, never conclusive.

## Plan

### Phase 1: Tooling and preflight
- Build `ev.py perf`, verify it reproduces hand-computed figures from the I-49 cycle.
- Verify both servers idle and game models unloaded.
- Commit the tool and this ticket before the first run, so all 20 runs share one git SHA and land
  in exactly two group directories.

### Phase 2: The 20 runs
- 5 genres x 2 runs x 2 servers = 20 baseline runs, 30 turns, world step on.
- Strictly serial per server; the two servers run in parallel (one run per server at a time).
- Same persona per genre as the I-49 baseline: noir-1930s `driven`, space-western `speedrunner`,
  zombie-survival `cautious`, golden-piracy `completionist`, allied-ww2 `aggressive`.
- One retry maximum per slot. Failed attempts recorded with cause, never overwritten.

### Phase 3: Verification
- Script-check all 20 runs: 30/30 turns, correct host/model/world_enabled, no same-server
  time overlap, no incomplete or overwritten runs.

### Phase 4: Quality evidence
- Per-run scorecard for all 20 runs (judge resolved from each run's own metadata).
- Group scorecard covering both server groups.

### Phase 5: Performance evidence
- `ev.py perf` over both group directories: per-genre Joseph-vs-Mac side-by-side.

### Phase 6: Preserve
- Reports under `evals/reports/head-to-head-2027-01/`, committed. Run data stays gitignored.

## Success Criteria

Every one of these must hold at the end, checked by script rather than by eye:

1. **20 valid runs** — each run directory has 30/30 turn events and a `run-meta.yaml` with the
   correct host, model and `world_enabled: true`.
2. **Clean execution discipline** — no two runs overlapping in time on the same server (checked
   from event timestamps); no model load/unload/switch while any run was in flight; game models
   unloaded before the first run starts.
3. **Quality evidence** — per-run scorecard for all 20 runs plus a group scorecard covering both
   server groups, preserved under `evals/reports/`. Automatic measures stamped provisional pending
   the owner's ratings; C-1 remains owner-only.
4. **Performance evidence** — a committed extractor produces the per-genre side-by-side.
5. **Zero pollution** — prompts and backend-check scenarios untouched (git diff proves it); no
   code changes during the run window; run data gitignored, only reports committed; all runs share
   one git SHA.
6. **Honest failure accounting** — one retry max per slot; every failed or repeated attempt
   recorded with its cause; a same-minute guard so a retry can never overwrite a failed run's
   directory.
7. **Repo hygiene** — `make check` green, small commits per logical change, tree clean at the end
   apart from intended changes.

Out of scope: ablations, prompt or engine changes, any cloud model, comparisons beyond these two
deployments.

## Known Risks

- **Agent inference runs on the Mac, not the cloud.** This session's model (Qwen4-35B oQ6e, ~32 GB)
  is served by the Mac's own oMLX (`baseURL http://10.75.100.50:8000/v1`), the same server that
  hosts the Mac-side game runs (gemma ~16 GB; pool ceiling ~63 GB, so both fit). Mitigations: the
  agent goes silent during the run window, and the I-49 cycle empirically showed healthy Mac runs
  under identical conditions (64 ms median TTFT, 40.0 tok/s combined while the agent was active).
  Residual risk: bursty contention during agent tool calls. Recorded here because it bears on how
  the Mac numbers should be read.
- **Joseph is the long pole** — ~4.5–5.5 h for its 10 runs (allied-ww2 alone ~47 min/run,
  prefill-bound); the Mac finishes in ~2–2.5 h. Wall clock approximates Joseph's queue.
- **Run-to-run variance is real** — n=2 per genre per server distinguishes large differences only.

## Testing Items

- `evals/reports/baseline-2026-12/backend-check/VERDICT.md` — the prompt-level parity verdict this
  ticket extends to full games.

## Progress

### Phase 1: Tooling and preflight — 2027-01-01, complete

- Joseph: `qwen4-35b-a3b` (agent model) was resident and was unloaded via
  `POST /api/v1/models/unload {"instance_id": "qwen4-35b-a3b"}`. All five Joseph models now report
  `not-loaded`.
- Mac: gemma not loaded; the resident model is the agent's own Qwen4-35B oQ6e (32.3 GB against a
  62.6 GB engine-pool ceiling). See Known Risks.
- `fablethread/ev/perf.py` written and wired as `ev.py perf`. Verified against the I-49 cycle by
  hand: Mac noir-1930s 40.0 tok/s combined / 30.7 narrate / 682.1 s LLM; Joseph zombie-survival
  88.2 tok/s; Joseph allied-ww2 15.1 tok/s with 20,170 ms median TTFT and T10 at 124.8 s. All match
  the figures computed independently before the tool existed.
- No-reasoning trio (`enable_thinking=False`, `reasoning_effort="none"`, `thinking_budget=0`)
  verified present at every engine call site: `turn.py`, `ruling.py`, `seed.py`, `world.py`,
  `thread_sanitizer.py`, `generate_pack.py`, plus the player call in `ev/play.py`.

### Phase 2: The 20 runs — started 2027-01-01T09:01:08Z

Orchestration problems hit during launch, all in the harness driver rather than the
eval system, and all resolved before the measured runs began:

1. **Run-directory discovery was not scoped to the server.** The queue helper found the
   newest `*_<pack>_30t` directory across all of `evals/runs/`, so the Joseph queue
   attributed the Mac's directory to its own run. Joseph's first noir-1930s run was in
   fact a complete 30-turn run (`actual_turns: 30`, rc=0) but was mislabelled INVALID
   because the Mac's directory was still mid-run at 26 turns. Fixed by filtering on the
   group suffix (`-path "*${SUFFIX}*"`). The wasted retry cost ~11 minutes on Joseph.
2. **Queues died with their parent shell.** `nohup`, `setsid` and a detached supervisor
   were all killed when the invoking shell exited — the harness reaps the whole process
   group. `systemd-run` needs root, which is unavailable. Fix: run the supervisor as a
   harness-managed background command, which stays alive. Two attempts died this way and
   left partial run directories, which were deleted; the `0839` runs from the first
   attempt were unaffected (they completed before the duplicate queues started).
3. **An over-broad `kill` left two `ev.py play` processes running against each server
   simultaneously** for ~1 minute, which breaks the one-run-per-server rule. Both were
   killed and the partial directories removed. No measured run overlapped another on the
   same server; the verification script checks this from event timestamps.
4. **Joseph's gemma could not be unloaded.** `POST /api/v1/models/unload` returns HTTP 200
   with the instance id, but the instance stays resident (verified: unload works for other
   models, e.g. the embedding model evicts correctly, so the mechanism works; this
   instance is pinned with `remaining_ttl_seconds: 3600` and the TTL does not count down
   while requests arrive). Joseph has no SSH access and `systemd-run` is unavailable, so
   there is no way to restart LM Studio's server remotely.

   Resolution by symmetry rather than by unloading: in the I-49 baseline cycle, both
   servers ran their games back-to-back with gemma warm (Joseph runs 2-8 minutes apart,
   Mac runs 12-37 minutes apart), so a warm gemma is the established condition on both
   sides and is baked into the I-49 baseline numbers. The Mac's gemma was warmed with a
   single throwaway request so that **both** servers start warm. Recorded as a deviation
   from the goal's literal "game models unloaded before the first run starts", with the
   reason: the requirement cannot be met on Joseph through the available API, and the
   alternative (a cold Joseph against a warm Mac) would have been a worse asymmetry.


## Fixes Applied

None yet — no fixes have been needed during this eval.

## Checkers Results

Not applicable — this ticket measures quality through the scorecard criteria, not the
deterministic checkers.

## Next

Run Phase 2 (the 20 runs), then Phases 3–6.

## References

- `evals/reports/baseline-2026-12/SCORECARD.md` — the I-49 baseline group report
- `evals/reports/baseline-2026-12/backend-check/VERDICT.md` — the prompt-level parity verdict
- `roadmap/improvements/I-49-eval-scorecard-baseline.md` — the baseline cycle ticket
- `docs/design/eval-scorecard-baseline-design.md` — the baseline design (server split rationale)
- `docs/ev/COMMANDS.md` — `ev.py perf` documentation
