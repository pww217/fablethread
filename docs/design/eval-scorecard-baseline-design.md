# Eval scorecard and baseline — Design Document

> **Status:** reviewed
> **Related tickets:**
> - [F-35: World step — world agency and novelty](../../roadmap/features/F-35-world-step-world-agency-novelty.md) — the baseline and ablation give this ticket its first numbers
> - [I-33: Narrator context optimization](../../roadmap/improvements/I-33-optimize-narrator-context-world-inspiration-arc.md) — unchanged by this design
> - [B-56: Base URL slash normalization](../../roadmap/bugs/B-56-base-url-slash-normalization.md) — fixed first, as Step 0 of the Implementation Layer
> - [I-49: Eval scorecard, World-step switch, baseline](../../roadmap/improvements/I-49-eval-scorecard-baseline.md) — the ticket for this design

## Problem

The eval pipeline reports whether the engine obeys its own mechanics, not whether the game is good, and it cannot tell us what any one system contributes.

- **The report does not measure the game.** The noir run from 2026-12-10 (`evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t/report.md`) scores 97.8% with 32 of 32 checkers passing. In that run the player fires a revolver in a city at turn 11 and nothing in the world ever responds. Two checkers passed with "no GM beat to evaluate" and "nothing to verify".
- **The rubric describes mechanics that no longer exist.** `docs/ev/RUBRIC.md` still checks beat expiry (`beat_expires_turn`), the Curtain Call and the Storyteller step. All were removed in earlier work.
- **Nothing is scored by what the owner cares about.** The PRD lists eight design criteria with measures (`docs/PRD.md` §3) and marks every one of its automatic measures as "needs an audit script". None exists.
- **We cannot tell what a system contributes.** Every eval run uses the default configuration, so there is no comparison that isolates one system.
- **There is no current baseline.** The newest usable runs are from 2026-12-10 at 20 turns. No 30-turn run has ever been made; the longest before this was 25 turns.

Target state: a report scored by design criterion, a fixed baseline on the current code, and one comparison run set with the World step switched off.

## Firm Decisions

These were decided by the owner on 2026-12-27 and 2026-12-28. Do not reopen them without a new owner decision.

1. **The report is qualitative first and scored by criterion.** The existing mechanical checkers stay, only as a short "defect signals" list with no pass rate at the top of the report.
2. **Criteria C-1 to C-8 from the PRD are the questions, with these changes.**
   - C-3 measures both sides of pacing: relief when the player struggles, and pushback when the player is winning too easily. Relief is the more important side.
   - C-6 (voice) is dropped as a criterion. The model, the scenario and the prompt all change it, so a score would not say what to fix.
   - C-1 (remembered cast) is scored only by the owner, in the owner's own sessions. Eval runs cannot measure it.
   - The measures for C-2, C-4, C-7 and C-8 are replaced, because the PRD's versions would pass the game as it is. Details under Target State.
3. **The baseline is five genre and persona pairings, two runs each, 30 turns each** (10 runs):

   | Genre | Persona |
   |---|---|
   | noir-1930s | driven |
   | space-western | speedrunner |
   | zombie-survival | cautious |
   | golden-piracy | completionist |
   | allied-ww2 | aggressive |

   These are the pairings used in most earlier runs.
4. **One ablation set: the same five pairings, one run each, 30 turns, with the World step switched off** (5 runs). Nothing else is changed between the sets.
5. **One source model, two servers.** Every model call in an eval, in every stage (the player, each engine step, the model-based checkers and the scorecard judges), uses a compression of the same weights, `huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated`. Each server keeps one model loaded for the whole job, and nothing in an eval may request any other model. Loading a different model takes too long to switch between stages.

   | Server | Address | Model name to pass |
   |---|---|---|
   | Joseph (LM Studio) | `http://10.75.100.51:1234/v1` | `gemma-4-26b-a4b-it-abliterated-i1` |
   | Mac (MLX) | `http://10.75.100.50:8000/v1` | `mlx-community/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq` |

   `config.yaml` names a different default model (`gemma-4-26b-a4b-it`) and only the Joseph address, so every command must set the model and the server explicitly or take them from the run's own metadata.
6. **No scripted probes.** The baseline uses ordinary playthroughs, generated the same non-deterministic way as earlier runs. The owner rejected injecting fixed events into baseline runs because it would change how the game is played.
7. **The owner rates one run per genre** and reads excerpts for the rest.
8. **The baseline runs on the current code before any redesign work.** The thread replacement and the World step redesign each get their own design doc, written after the baseline numbers exist.
9. **No separate plan document.** The implementation layer in this doc is the plan.
10. **Two servers may be used at the same time, never two runs on one server.** The owner chose this on 2026-12-29 to shorten the total time. Each pairing runs entirely on one server, so a pairing's baseline runs and its World-step-off run never differ in server:

    | Server | Pairings | Runs |
    |---|---|---|
    | Mac (MLX) | noir-1930s, space-western | 2 pairings × 3 runs = 6 |
    | Joseph (LM Studio) | zombie-survival, golden-piracy, allied-ww2 | 3 pairings × 3 runs = 9 |

    The two servers compress the model in different ways, so it is not known how alike their outputs are. Before any run, Step 7b sends the same two engine prompts to both servers and the agent doing the work judges the replies. If they are judged different, every run goes to Joseph, one at a time. The server is recorded in every run either way.

## Design Principles

- **Score what the player experiences.** Every measure uses either the narration text, the dice result, or state changes the player can see. Engine-internal signals (thread urgency, convergence score, scene phase) are not inputs to any measure. In the Dec 10 runs the threat signal fired on 78 of 80 turns, so it cannot tell an easy run from a hard one.
- **A measure that cannot fail is not reported as a pass.** If there is nothing to measure, the report says "not measured" and explains why.
- **Automatic measures are provisional until they agree with the owner.** Each criterion's report line says whether it has been checked against the owner's rating. None have been yet.
- **Change one thing between comparison sets.** The ablation differs from the baseline only in whether the World step runs. A pairing's runs all come from one server, so the server is never a second difference.
- **Change nothing in how the game plays.** The only engine change is a switch to skip the World step. Prompts, pacing, threads and extraction are untouched.

## Target State

### A. Criterion measures

All measures read `events.jsonl` and `state.yaml` from a run directory. Turn events are lines with `"type": "turn"`; each has `input`, `ruling`, `narrate.output`, `applied`, `extraction.record.output`, `extraction.world.output`, `pacing_context`.

Judgments about narration text are made by a language model call ("the judge"). The judge receives only narration text and the specific question. It never receives engine state. Judge calls use the same model as the run and are recorded in the report.

#### C-2 World trace

- **Trigger:** a turn is a *dramatic action* when the player's input matches the violence and public-act word list in `fablethread/ev/scorecard_lexicon.py` (words for firing or drawing a weapon, hitting, stabbing, threatening, shouting, destroying property, and other public acts). The list starts from the taxonomy in PRD Appendix C and is a plain Python list that can be edited.
- **Measure:** for each dramatic action at turn N, the judge reads the narration of turns N+1 to N+2 and answers: "Does anyone or anything other than the player's character act because of what the player did?" Examples of yes: police arrive, a witness reacts, an NPC changes what they were doing because of the act. Examples of no: the act is only mentioned again, or nothing refers to it.
- **Report:** number of dramatic actions, number with a trace, the rate, the average number of turns until the first trace, and the judge's quote for each.
- **Why not the PRD version:** the PRD counts any state change caused by the action. The warning shot already changes state (one revolver round removed), so that version passes the run that motivated the criterion.
- **Update 2027-01-01 (E-22, criterion v2-novelty):** the measure above was audited and
  found too lenient — it credited NPC affective reactions to the player (the carousel
  F-16 named), player-action restatements and mental-state claims as world traces; the
  owner overturned 6 of 8 borderline cases on the calibration sheet. The judge question is
  now the owner's novelty rule: a trace requires a world element **not in direct response
  to the player's act** (independent NPC act, environment act, or a new thread/fact
  forming on its own); the judge also receives the player's action for contrast. See
  `roadmap/evals/E-22-calibration-pass.md`. Scorecards written after this change are
  stamped `criterion v2-novelty`; earlier preserved scorecards use the original measure.

#### C-3 Relief and pushback

- **Struggle:** two turns in a row with a roll result of `fail`, `setback` or `crit_fail`.
- **Relief:** within two turns after a struggle, either (a) the ruling's final difficulty is lower than its original difficulty, or (b) the judge answers yes to "Does the game offer the player a way forward here — an easier path, an opening, or a character giving ground or helping?" for the narration of those turns.
- **Easy streak:** three turns in a row with a roll result of `success` or `crit_success`.
- **Pushback:** within two turns after an easy streak, either (a) the final difficulty is higher than the original, or (b) the judge answers yes to "Does something in the world oppose or complicate what the player is doing here, without simply undoing a success the player already earned?"
- **Forced exit:** the scene ends on a turn whose roll result is `success` or `partial`. A scene ends when the location changes or when `scene.turn_entered` moves to a later turn without a location change.
- **Report:** struggles, reliefs, relief rate; easy streaks, pushbacks, pushback rate; forced exits while progressing.

#### C-4 Convergence

- **Measure:** threads created by the Record step (`thread_add` entries in `extraction.record.output`) and the share of them that are updated on a later turn (`thread_update` entries with the same id). Report the share, and the mean number of distinct threads updated per turn.
- **Why:** in the Dec 10 runs only 25 of 90 threads were touched again. A story that tightens works a few threads; one that scatters keeps starting new ones.
- **Owner question (unchanged from the PRD):** can you state the current question of the story, and how much does it feel like it is tightening, 1 to 5?

#### C-5 Consistency

- **Sample:** up to five characters that appear by turn 5 and have a recorded motivation. For each, the judge reads the character's first recorded description and the narration of three later turns in which the character appears (turns closest to 10, 20 and 30).
- **Question:** "Is the character's later behaviour consistent with this earlier description of what they want and how they carry themselves?"
- **Report:** characters checked, contradictions found, with the quote for each.

#### C-7 Rhythm

- **Per-turn tension score, 0 to 3:** 1 point if the roll result is `fail`, 2 if it is `setback` or `crit_fail`, plus 1 point if the turn is a dramatic action (same trigger as C-2). No other inputs.
- **Shape:** a *storm* is two or more consecutive turns with a score of 2 or more. A *calm* is two or more consecutive turns with a score of 0. A *flat stretch* is six or more consecutive turns with the same non-zero score, or ten or more consecutive turns with score 0.
- **Report:** the score for each turn as a short chart, the number of storms, the number of calms, the longest flat stretch, and whether both a storm and a calm occurred.
- **Status:** provisional. This score has not been compared with the owner's sense of tension.

#### C-8 Hook payoff

- **Engaged thread:** a thread created by the Record step and updated on a later turn.
- **Measure:** of engaged threads, how many end in a resolution (`thread_resolve` with the same id) and how many are retired as "faded from relevance" (in `completed_threads` with that outcome in `state.yaml`).
- **Report:** engaged threads, resolved, faded, payoff rate, and the number of threads open at the end of the run.
- **Why not the PRD version:** it counts open hooks at the end of a turn, and there is always at least one.

#### Not scored by eval

- **C-1 remembered cast:** owner rating only.
- **C-6 voice:** dropped.

### B. The scorecard report

A new command writes `scorecard.md` into each run directory:

```
.venv/bin/python scripts/debug/ev.py scorecard --save-dir <run-dir>
```

A second invocation writes `SCORECARD.md` at the group level, with one row per run, the mean per criterion, and, when a World-step-off group is given, a side-by-side table:

```
.venv/bin/python scripts/debug/ev.py scorecard --group <group-dir> [--group <group-dir> ...] [--compare <group-dir> [--compare <group-dir> ...]]
```

The judge uses the server (`host`) and the `model` recorded in each run's `run-meta.yaml`, so a run is judged by the same model that wrote it. `--host URL` and `--model NAME` may override them. The command stops with an error that lists the values if, without an override, the runs in one invocation name more than one server or more than one model. A run whose `run-meta.yaml` has no `host` or no `model` (every run older than this change) needs both flags. `--group` and `--compare` may each be repeated, because runs started on either side of midnight, or on different servers, land in different group directories.

In the group report, every table that lists runs has a server column. The side-by-side table pairs a genre's baseline runs with its World-step-off runs only when both come from the same server; otherwise the row says "baseline and comparison are on different servers" and leaves the cells blank.

The per-run report has five sections, in this order:

1. **Run facts:** genre, persona, turns completed, git commit, server address, model, whether the World step ran.
2. **Criterion table:** one row per criterion with its measure, its value, and a status of `measured`, `provisional` (not yet compared with the owner) or `not measured` (with the reason). Every automatic measure starts as `provisional`.
3. **Evidence:** for each criterion, the turn numbers and the judge's quotes that the value is based on.
4. **Owner section:** the four owner questions, each with a blank answer field:
   - C-4: what is the current question of the story, and how much does it tighten, 1 to 5?
   - C-3: was there a time you were struggling and the game helped, or a time you were winning easily and the game pushed back? Which turn?
   - C-2: name one thing the world did that the player did not cause. If there is none, write "none".
   - C-7: did the run have a calm part and a stormy part?
5. **Defect signals:** the existing checkers, shown as counts of failed turns per checker, sorted with the largest first. No pass rate anywhere in the report.

The group report ends with a list of every run whose `events.jsonl` is empty or has fewer turn events than `max_turns` in `run-meta.yaml`.

### C. Switch for the World step

- A new engine config field `world_enabled: bool = True` in `EngineConfig` (`fablethread/engine/config.py`), read from `game.world_enabled` in `config.yaml` next to `recent_beats_max`.
- In `fablethread/engine/turn.py`, where `_run_world_step` is called (around line 923), skip the call when `config.world_enabled` is false. Leave `beat_candidates` as the empty list it is initialised to, and log at INFO: `turn.world_skipped turn=<n>`.
- A new `ev.py play` flag `--no-world` sets `config.world_enabled = False`, in the same place and manner as the existing `--no-sanitize` flag in `fablethread/ev/play.py` (`_build_play_config`).
- A new `ev.py play` flag `--host URL` sets the model server address, overriding `llm.host` from `config.yaml`. Without the flag the address in `config.yaml` is used. The URL must be given in full, ending in `/v1` and with no trailing slash (for example `http://10.75.100.50:8000/v1`). The reason is open bug B-56: the client code in `fablethread/llm_client.py` (`_get_client`) turns an address ending in a slash into a broken one.
- A new `ev.py play` flag `--group-suffix TEXT` adds a short marker to the group directory name. Runs against the Mac pass `--group-suffix -mlx`. Runs against Joseph do not pass it.
- Group directory names are built as `<date>_<tag>[-<group-suffix>][-no-world]`. Examples: `2026-12-30_0.32.3-1-gabc1234` (Joseph, baseline), `2026-12-30_0.32.3-1-gabc1234-mlx` (Mac, baseline), `2026-12-30_0.32.3-1-gabc1234-no-world` (Joseph, World step off), `2026-12-30_0.32.3-1-gabc1234-mlx-no-world` (Mac, World step off). This keeps the sets apart without renaming anything afterwards.

### D. Run metadata

`run-meta.yaml` (written by `_write_run_meta` in `fablethread/ev/play.py`) gains five fields: `persona`, `model`, `host`, `world_enabled` and `flags` (the full flag list). `actual_turns` and `duration_ms` already exist in the file but are written as 0 or left empty; they must be filled with the real turn count and the elapsed time in milliseconds when the run ends.

## Collision / Interaction Analysis

| System | Collision | Mitigation |
|---|---|---|
| Thread sanitizer | With the World step off, no beat candidates reach the next turn's ruling. The convergence score's beat component will read lower. | Expected. It is one of the things the comparison measures. Do not compensate. |
| Ruling step | Reads `beat_candidates` and may be written to expect a non-empty list. | The existing failure path already runs with an empty list when the World step fails. Confirm by reading the beat-selection code before running the ablation. |
| `latest` symlink | Every `play` run re-points `evals/runs/latest`. | Never use `latest` in the baseline procedure. Always pass the explicit run directory. |
| Run directory names | Two runs of the same genre on the same day differ only by start time, and the persona is not in the name. | Recorded in `run-meta.yaml` (section D). Names are unchanged. |
| LLM judges | The judge model is the same model that wrote the narration. | Recorded in the report. Owner spot-checks of judge quotes are the check on this. |
| `.gitignore` | `evals/runs/2026-*/` is ignored, so run data is never committed and can be lost (the October runs already were). | The baseline's `SCORECARD.md` and each `scorecard.md` are copied to `evals/reports/baseline-2026-12/`, which is tracked. |
| LLM fallback server | `llm.fallback_host` in `config.yaml` lets the engine send a failed request to a second server, which may hold a different model. | It is empty in `config.yaml`, so a failing server stops the run with an error instead. Never set it for an eval run. |
| Server address form | Bug B-56: an address ending in a slash is turned into a broken address by `_get_client`. | Fixed first, in Step 0. The `--host` values in this doc are also written in full, ending in `/v1`. |
| Two servers, one model | The Mac and Joseph compress the same weights differently, so their outputs may differ in style or quality. | A pairing never mixes servers (Decision 10). The server is recorded per run and shown in every report table. Step 7b compares the two servers before any run and records a verdict. |
| Mac shared with the supervising agent | The agent that starts the runs may itself use the Mac's model server, so a run on the Mac can be slower while the agent is working. | Latency is not measured, so slower runs do not change the results. Only speed is affected. |
| Untracked files in the repository | `scripts/debug/model_bench.py`, `scripts/debug/mtp_bench.py` and `.openchamber/` are untracked and are not part of this work, so `git status --porcelain` is never empty and `git_dirty` reads `true` in every run. | Ignore those files and never delete or commit them. Check for changes with `git status --porcelain --untracked-files=no`. The `git_sha` in `run-meta.yaml` identifies the code. |

## Risks

1. **Risk:** a 30-turn run exceeds the narration context or breaks in a way 20-turn runs did not. **Mitigation:** the group report lists incomplete runs; an incomplete run is repeated once, and if it fails twice it is reported as a finding, not hidden.
2. **Risk:** two runs of the same pairing differ greatly, which would mean two runs cannot characterise a pairing. **Mitigation:** the group report shows both runs side by side. If they disagree, say so and do not average them away.
3. **Risk:** the judge's answers do not match what a person would see. **Mitigation:** every judged value carries its quote, and every measure is marked provisional until the owner's ratings are compared with it.
4. **Risk:** the total run time is long (15 runs × 30 turns, roughly 7.5 hours at one minute per turn on one server). **Mitigation:** two servers are used, one run on each, which brings it to about 4.5 hours. The group report accepts more than one group directory, so runs do not have to finish on the same day.
5. **Risk:** the ablation flag changes behaviour in some way other than skipping the World step. **Mitigation:** the diff for the flag is limited to the three places named in section C and is checked before the ablation set is run.
6. **Risk:** the Mac's model writes differently enough from Joseph's that the baseline mixes two behaviours. **Mitigation:** a pairing never mixes servers, and Step 7b compares the two servers before any run is made. If they are judged different, all 15 runs go to Joseph, one at a time (about 7.5 hours).
7. **Risk:** a run is started against the wrong server or model by leaving out a flag. **Mitigation:** the run commands are written out in full in Step 7, and each run's `run-meta.yaml` is checked for `host` and `model` right after the run starts.

## Rejected Alternatives

1. **Keeping the checker pass rate as the headline** — it reads 97.8% on a run where the world ignores a gunshot.
2. **Scripted reaction probes inside the baseline runs** — the owner rejected injecting fixed events into runs meant to show how the game plays. Probes may be designed later as a separate set.
3. **Using thread urgency and the convergence score as inputs to the rhythm or pacing measures** — they are saturated and are the engine's opinion of itself, not something the player sees.
4. **Fixing the existing rubric in place** — most of it describes removed mechanics, and it is organised by engine system rather than by what the owner cares about.
5. **One run per pairing** — it gives no idea of how much runs vary. The owner chose two.
6. **Writing a separate plan document** — the owner asked for the implementation details in this doc.
7. **Running two eval runs at the same time against one server** — it has never been tried here, and we do not know whether the server handles two requests at once or whether that would change what the model writes. One run per server is the limit.
8. **Using only Joseph, one run at a time** — about 7.5 hours in total. The owner chose to use the Mac as a second server, with each pairing kept on one server.
9. **Splitting a pairing's runs across the two servers** (one baseline run on each) — it would put the difference between the servers inside the pairing, where the baseline cannot tell it from run-to-run variation.

## Deferred Items

- **A Mac build of the model that matches the Joseph file exactly** — not possible. The two servers read different file formats and compress the weights differently. The builds in Decision 5 come from the same source weights, which is the closest available.
- **Scripted reaction probes** — a separate set with fixed events, to be designed only if ordinary playthroughs too rarely contain dramatic actions.
- **An automated judge checked against the owner's ratings** — becomes possible once the owner has rated the five baseline runs.
- **Replacing the thread system, and redesigning the World step** — separate design docs, each written after the baseline numbers exist.
- **Retiring the stale sections of `docs/ev/RUBRIC.md`** — the scorecard replaces the rubric as the way to read a run; the rubric file is reduced to the defect-signal list in this change, and anything left that refers to removed mechanics is deleted.

## What an Implementer Needs to Read

- `fablethread/ev/play.py` — `cmd_play`, `_build_play_config` (the `--no-sanitize` pattern), `_create_play_session`, `_write_run_meta`
- `fablethread/engine/config.py` — `EngineConfig`, and where `game.*` keys and `llm.host` are read into it
- `fablethread/llm_client.py` — `_get_client`, which turns the server address into a client (bug B-56 lives here; Step 0 fixes it)
- `fablethread/ev/prompt_eval.py` — `cmd_prompt_eval_call`, which Step 1 gives the `--host` and `--model` flags
- `fablethread/engine/turn.py` around line 923 — the World step call
- `fablethread/ev/eval.py` — `_compute_pass_rate`, `_build_rubric_areas` (how checker results are grouped and written)
- `fablethread/ev/checkers/_llm.py` — how existing checkers call a language model
- `fablethread/ev/checkers/__init__.py` — how checkers are registered and listed
- `scripts/debug/ev.py` and `fablethread/ev/__init__.py` — how commands and flags are dispatched
- `docs/ev/COMMANDS.md`, `docs/ev/EVAL-RUNS.md`, `docs/ev/CHECKERS.md`, `docs/ev/RUBRIC.md` — the docs this change must update
- An example run: `evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t/` (`events.jsonl`, `state.yaml`, `run-meta.yaml`)

## Dependencies on Other Designs

- **Thread replacement (not yet written)** — depends on this design's C-4 and C-8 numbers.
- **World step redesign (not yet written)** — depends on this design's baseline-versus-ablation comparison.

## Implementation Layer

Work in this order. Step 0 is one small fix in its own commit. Steps 1 to 6 change code and docs and are committed together. Steps 7 to 9 produce run data.

Work directly on the `main` branch. Do not create a branch or a worktree. Never edit a prompt file under `fablethread/prompts/`.

### Step 0 — Fix the server-address bug (ticket B-56)

Do this first, in its own commit, because the `--host` flag in Step 1 sends addresses through the code it fixes.

1. In `fablethread/llm_client.py`, in `_get_client`, replace the two lines that strip and extend the address with:

   ```python
   base_url = base_url.rstrip("/")
   if not base_url.endswith("/v1"):
       base_url = f"{base_url}/v1"
   ```

2. Add one test in `tests/` that runs the normalisation on `http://host:1234` and `http://host:1234/` and expects `http://host:1234/v1` for both. If the normalisation cannot be called on its own, move those lines into a small function that takes and returns the address, and test that function.
3. Run `make check` and `make test`, then commit with the prefix `[base-url] [B-56]` and set B-56 to `done` in its ticket file (`roadmap/bugs/B-56-base-url-slash-normalization.md`).

### Step 1 — World step switch and run flags

1. In `fablethread/engine/config.py`, add `world_enabled: bool = True` to `EngineConfig`, and read it from `game.world_enabled` in the function that builds the config (default `True`).
2. In `fablethread/engine/turn.py`, immediately before the `try:` that calls `_run_world_step`, add a check: if `config.world_enabled` is false, log `turn.world_skipped` at INFO with the trace id and turn number, and do not call it. The variables initialised just above (`beat_candidates`, `world_state`, `world_usage`, `world_ms` and the three text variables) must keep their initialised values. Make sure `world_ms` is set to `0.0` in that case.
3. In `fablethread/ev/play.py` `_build_play_config`, after the `--no-sanitize` handling, add: if `"no-world" in flags`, set `config.world_enabled = False`.
4. In the same function, before the line `config = build_engine_config(raw_cfg)`, add: if `"host" in flags`, set `raw_cfg.setdefault("llm", {})["host"] = flags["host"]`. This goes before `build_engine_config` because that function copies `llm.host` into the config. Give `prompt-eval call` the same two flags, `--host URL` and `--model NAME`, applied to its own `load_config()` result in `cmd_prompt_eval_call` in `fablethread/ev/prompt_eval.py`, and add them to the usage text printed for `prompt-eval`. Step 7b depends on them.
5. Add these flags to the usage text printed by `cmd_play` (two places, around lines 753 and 839):

   | Flag | Description in the usage text |
   |---|---|
   | `--no-world` | Skip the World step (ablation runs) |
   | `--host URL` | Model server address, default `llm.host` from config.yaml (must end in `/v1`, no trailing slash) |
   | `--group-suffix TEXT` | Text appended to the group directory name (the Mac runs use `-mlx`) |

7. In `_create_play_session`, add a keyword argument `group_suffix: str = ""` and append it to `group_name` after the commit segment. In `cmd_play`, pass `group_suffix=("-mlx" if ...)`: build the suffix from the flags so that a present `--group-suffix TEXT` comes first and `-no-world` comes last when `--no-world` is present. A run with neither flag keeps today's group name unchanged.

### Step 2 — Run metadata

In `_write_run_meta`, add the keyword arguments `persona: str`, `model: str`, `host: str`, `world_enabled: bool` and `flags: list[str]`, and write them into the dictionary in this order, after `pack`: `persona`, `model`, `host`, `world_enabled`, `flags`. `model` and `host` are the values the engine config actually uses (`config.model` and `config.host` after `_build_play_config`). Update the caller in `_create_play_session` and its callers in `cmd_play` to pass them.

At the end of `_llm_session` (around lines 726 to 728), `actual_turns` and `duration_ms` are written with `duration_ms` fixed at 0. Record the time the first turn starts and write the real elapsed milliseconds there. The auto-report block (around line 722) also passes `"duration_ms": 0` to the report template; pass the same real value.

### Step 3 — Word list

Create `fablethread/ev/scorecard_lexicon.py` containing one list:

```python
DRAMATIC_ACTION_PATTERNS: list[str] = [
    r"\bfire[sd]?\b", r"\bshoot(s|ing)?\b", r"\bshot\b", r"\bdraw(s|ing)? (my|the|a) .*(gun|revolver|pistol|knife|blade|sword|weapon)",
    r"\bstab(s|bing)?\b", r"\bslash(es|ing)?\b", r"\bhit(s|ting)?\b", r"\bpunch(es|ing)?\b", r"\bkick(s|ing)?\b",
    r"\bshove(s|ding)?\b", r"\bslam(s|ming)?\b", r"\bthrow(s|ing)?\b", r"\bsmash(es|ing)?\b", r"\bbreak(s|ing)?\b",
    r"\bthreaten(s|ing)?\b", r"\bgrab(s|bing)?\b", r"\bshout(s|ing)?\b", r"\byell(s|ing)?\b", r"\bscream(s|ing)?\b",
    r"\bburn(s|ing)?\b", r"\bblow(s|ing)? up\b", r"\bexplod(e|es|ing)\b",
]
```

Matching is case-insensitive against the turn's `input`. Compile the patterns once at import.

### Step 4 — Measures

Create `fablethread/ev/scorecard.py` with these functions. Each takes the list of turn events (sorted by `turn`) and returns a dictionary; none prints or writes files.

| Function | Returns |
|---|---|
| `load_run(run_dir: Path) -> RunData` | turn events, sanitizer events, final state from `state.yaml`, and `run-meta.yaml` contents |
| `dramatic_action_turns(turns) -> list[int]` | turns whose input matches the word list |
| `world_trace(turns, judge) -> dict` | `actions`, `traced`, `rate`, `mean_latency`, `items` (turn, traced, quote) |
| `relief_and_pushback(turns, judge) -> dict` | `struggles`, `reliefs`, `relief_rate`, `easy_streaks`, `pushbacks`, `pushback_rate`, `forced_exits`, `items` |
| `thread_pickup(run) -> dict` | `created`, `touched_again`, `rate`, `mean_per_turn` |
| `consistency(run, judge) -> dict` | `checked`, `contradictions`, `items` |
| `rhythm(turns) -> dict` | `scores`, `storms`, `calms`, `longest_flat`, `has_both` |
| `hook_payoff(run) -> dict` | `engaged`, `resolved`, `faded`, `rate`, `open_at_end` |

`judge` is an object with one method, `ask(question: str, text: str) -> JudgeAnswer`, where `JudgeAnswer` has `answer: bool`, `quote: str` and `model: str`. Build it on the model-calling code in `fablethread/ev/checkers/_llm.py`. It sends a short fixed instruction: answer with JSON `{"answer": true|false, "quote": "..."}`, where the quote is copied exactly from the text or is empty.

Roll results come from `ruling.band`; difficulties from `ruling.original_difficulty` and `ruling.difficulty`, ordered `easy < normal < hard < very_hard`. Thread ids come from the `id` of each entry in `extraction.record.output.thread_add`, `thread_update` and `thread_resolve` (some `thread_add` entries are plain strings; accept both). Open and completed threads are found by locating the keys `threads` and `completed_threads` anywhere in the final state.

If a measure has nothing to measure (for example, no dramatic actions), return `rate` as `None`. The report shows "not measured" with the reason.

### Step 5 — Command and reports

1. Add a `scorecard` command to the dispatcher in `fablethread/ev/__init__.py` with flags `--save-dir DIR`, `--group DIR` (may be repeated), `--compare DIR` (may be repeated), `--host URL` and `--model NAME`. The flag reader in `fablethread/ev/__init__.py` keeps one value per flag name, so the command must read repeated `--group` and `--compare` values from the raw argument list.
2. The judge uses `host` and `model` from the run's `run-meta.yaml`. With `--host URL` or `--model NAME`, that value is used instead. If several runs name different servers or different models and the matching flag is not given, stop with an error that lists the values. If a run has no `host` or no `model` in its `run-meta.yaml`, require both flags, or stop with an error naming the run. Never fall back to the values in `config.yaml`.
3. Build the judge's model client from the run's own `host` and `model` by constructing an `EngineConfig` with those two fields set and passing it to the existing model-calling code in `fablethread/ev/checkers/_llm.py`.
4. With `--save-dir`, compute all measures and write `scorecard.md` in that directory, with the five sections in the order given under Target State B.
5. With `--group`, run the per-run report for every run directory under the given group directories that has a non-empty `events.jsonl`, then write `SCORECARD.md` in the first group directory given: one table with one row per run; a table of means per criterion per genre; a side-by-side table when `--compare` is given (rows: genre; columns: each criterion's rate, baseline then comparison, then the difference); and the list of incomplete runs. The server column and the same-server rule are described under Target State B.
6. Table cells for a `None` rate read "not measured". Never print a pass rate.

### Step 6 — Documentation

- `docs/ev/COMMANDS.md`: add the `scorecard` command, the `--no-world`, `--host` and `--group-suffix` flags of `play`, and the `--host` and `--model` flags of `prompt-eval call`.
- `docs/ev/EVAL-RUNS.md`: replace the multi-persona example with the baseline procedure in Step 7.
- `docs/ev/RUBRIC.md`: reduce it to the list of mechanical checkers, under the heading "Defect signals", with one line each. Delete everything that refers to removed mechanics.
- `docs/ev/CHECKERS.md`: no change to checker descriptions; add a first paragraph saying checkers are defect signals and the scorecard is how a run is read.
- `docs/architecture/OVERVIEW.md` (config section) and `docs/repomap.md`: add `game.world_enabled`, the `scorecard.py` and `scorecard_lexicon.py` modules, and the new `host` field of `run-meta.yaml`.
- Delete the `full-eval` target from the `Makefile`; it calls a script that no longer exists.

Commit everything from Steps 1 to 6 in one commit on `main`, with the message prefix `[eval-scorecard] [I-49]`. Run `make check` before committing and fix everything it reports. Do not commit `scripts/debug/model_bench.py`, `scripts/debug/mtp_bench.py` or `.openchamber/`.

### Step 7 — Baseline runs

**7a. Before any run**

1. Record `git rev-parse HEAD`. Confirm `git status --porcelain --untracked-files=no` prints nothing. If it prints anything, stop and tell the owner; do not commit or discard anything to make it clean.
2. Confirm each server answers and holds the expected model:

   ```bash
   curl -s http://10.75.100.51:1234/v1/models
   ```

   ```bash
   curl -s http://10.75.100.50:8000/v1/models
   ```

   Joseph must list `gemma-4-26b-a4b-it-abliterated-i1`. The Mac must list exactly one model, expected to be `mlx-community/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq`; if the name differs, use the name the Mac reports in every Mac command below and tell the owner. If either server does not answer, tell the owner and stop. Do not load, unload or switch models on either server **while a run is in flight**. Between work sessions the model may be unloaded to free memory: the run itself reloads it on its first request, which costs about 30–60 seconds against a 50-minute run. To unload, use `POST /api/v1/models/unload` with body `{"instance_id": "<model>"}` — the `/api/v0/models/unload` path does not exist on this LMStudio version.

**7b. Check that the two servers write alike**

The two servers compress the same weights differently. This check sends the same two real engine prompts to both servers and compares the replies. The agent doing this work judges the replies; the owner does not have to.

1. Two scenario files exist for this check and must not be edited: `evals/scenarios/backend-check-narrate.yaml` and `evals/scenarios/backend-check-ruling.yaml`. Both use turn 11 of the 2026-12-10 noir run (the turn in which the player fires a revolver in public), with temperature 0.
2. Create the directory `evals/reports/baseline-2026-12/backend-check/`.
3. Run the `prompt-eval call` command four times, once per scenario per server, one at a time. Each command prints the prompt, the reply and the checks; save all of it to the file named at the end of the command:

   ```bash
   .venv/bin/python scripts/debug/ev.py prompt-eval call evals/scenarios/backend-check-narrate.yaml --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1 > evals/reports/baseline-2026-12/backend-check/joseph-narrate.txt
   ```

   ```bash
   .venv/bin/python scripts/debug/ev.py prompt-eval call evals/scenarios/backend-check-ruling.yaml --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1 > evals/reports/baseline-2026-12/backend-check/joseph-ruling.txt
   ```

   ```bash
   .venv/bin/python scripts/debug/ev.py prompt-eval call evals/scenarios/backend-check-narrate.yaml --host http://10.75.100.50:8000/v1 --model <Mac model name> > evals/reports/baseline-2026-12/backend-check/mlx-narrate.txt
   ```

   ```bash
   .venv/bin/python scripts/debug/ev.py prompt-eval call evals/scenarios/backend-check-ruling.yaml --host http://10.75.100.50:8000/v1 --model <Mac model name> > evals/reports/baseline-2026-12/backend-check/mlx-ruling.txt
   ```

   `<Mac model name>` is the name the Mac reported in 7a.
4. Read the four files after the line `--- OUTPUT ---` and apply these tests in order:
   1. **Both answered.** Each file holds a reply, not an error message.
   2. **Right shape.** Each narrate reply is story prose with no preamble, no list and no remark about the task. Each ruling reply is one JSON object, and the Joseph and Mac ruling replies have the same keys.
   3. **Grounded.** Each reply uses the place, the characters and the situation named in its prompt, and does not contradict them.
   4. **Alike in quality.** Read the two narrate replies side by side, then the two ruling replies. Decide `alike` if a reader would accept either reply as coming from the same game. Decide `different` if one reply is clearly weaker (flat or generic, ignores part of the prompt, breaks off, or repeats itself) or clearly unlike the other in voice.
5. If a Joseph reply fails a test, stop and tell the owner. Joseph is the reference server, and something is wrong with it or with the prompt.
6. If a Mac reply fails test 1, 2 or 3, the verdict is `different`. Otherwise the verdict is the result of test 4.
7. Write `evals/reports/baseline-2026-12/backend-check/VERDICT.md` with three things: the verdict (`alike` or `different`), one sentence of reasoning, and one short quote from each of the four replies.
8. What the verdict decides:
   - `alike`: continue with two servers as this step describes.
   - `different`: run all 15 runs on Joseph, one at a time, using the Joseph command line from 7c for all five pairings. Tell the owner the verdict before starting.

**7c. The run commands**

Each pairing uses one command line for its baseline runs and the same line with `--no-world` for its World-step-off run. The lines are written out in full. Copy them exactly.

Mac, noir-1930s (persona `driven`):

```
.venv/bin/python scripts/debug/ev.py play --llm --turns 30 --pack noir-1930s --persona driven --host http://10.75.100.50:8000/v1 --model mlx-community/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq --group-suffix -mlx --auto-report
```

Mac, space-western (persona `speedrunner`):

```
.venv/bin/python scripts/debug/ev.py play --llm --turns 30 --pack space-western --persona speedrunner --host http://10.75.100.50:8000/v1 --model mlx-community/Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq --group-suffix -mlx --auto-report
```

Joseph, zombie-survival (persona `cautious`):

```
.venv/bin/python scripts/debug/ev.py play --llm --turns 30 --pack zombie-survival --persona cautious --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1 --auto-report
```

Joseph, golden-piracy (persona `completionist`):

```
.venv/bin/python scripts/debug/ev.py play --llm --turns 30 --pack golden-piracy --persona completionist --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1 --auto-report
```

Joseph, allied-ww2 (persona `aggressive`):

```
.venv/bin/python scripts/debug/ev.py play --llm --turns 30 --pack allied-ww2 --persona aggressive --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1 --auto-report
```

If the Mac reported a different model name in 7a, use that name in the two Mac lines. If the verdict in 7b was `different`, use the Joseph line for all five pairings and pass no `--group-suffix`.

**7d. Running the ten baseline runs**

1. Rules that apply to every run in this design:
   - Never two runs against the same server at the same time. One run on Joseph and one run on the Mac may run at the same time.
   - A run takes 30 minutes or longer, which is more than one foreground command may run. Start every run as a background command and wait for the notice that it has finished. Do not check on its progress while it waits.
   - When a run finishes, write down its run directory before starting the next run on that server. Never rely on `evals/runs/latest`.
   - Each run writes `run-meta.yaml` into its run directory when it starts. Shortly after starting a run, open that file and confirm `host`, `model`, `pack` and `persona` are what the command asked for. If any is wrong, stop that run, delete its run directory and start again.
2. Start the first baseline run for noir-1930s on the Mac and the first baseline run for zombie-survival on Joseph, one as a background command each.
3. Whenever a run finishes, start the next baseline run for a pairing on the same server. Each pairing's two baseline runs use the same command line. The order on each server is the order of the list in 7c.
4. A run that stops before 30 turns is repeated once with the same command line. If it stops early twice, leave it, write down both run directories and report them in Step 9. Do not start a third attempt.
5. The ten runs are complete when every pairing has two baseline runs that reached 30 turns, or has been reported as failed twice.

### Step 8 — Ablation runs (World step off)

1. Start only after all ten baseline runs are complete.
2. Each pairing's World-step-off run uses that pairing's command line from 7c with `--no-world` added at the end, on the same server as its baseline runs. One run per pairing, five in all.
3. The same rules as in 7d apply. Start noir-1930s on the Mac and zombie-survival on Joseph at the same time, then continue down each server's list as runs finish.
4. A World-step-off run is saved in a group directory ending in `-no-world` (Joseph) or `-mlx-no-world` (Mac).

### Step 9 — Score and preserve

1. Run the per-run scorecard for each of the 15 run directories, with no `--host` or `--model` flag, so that each run is judged by the model that wrote it:

   ```
   .venv/bin/python scripts/debug/ev.py scorecard --save-dir <run-dir>
   ```

   The runs on Joseph and the runs on the Mac may be scored at the same time, one scoring command per server. Each scoring command makes many model calls and may take longer than one foreground command may run; start it as a background command and wait for the notice that it has finished.
2. Write the group report. Give every baseline group directory to `--group` and every World-step-off group directory to `--compare`. There are normally two of each:

   ```
   .venv/bin/python scripts/debug/ev.py scorecard --group <joseph-baseline-group> --group <mlx-baseline-group> --compare <joseph-no-world-group> --compare <mlx-no-world-group>
   ```

   Runs that cross midnight land in further group directories. Add each one to the matching flag.
3. Create `evals/reports/baseline-2026-12/` if it does not exist yet. Copy `SCORECARD.md` into it. Copy each run's `scorecard.md` into it renamed to `<run-directory-name>.scorecard.md`, so that runs are told apart (for example `0557_noir-1930s_30t.scorecard.md`). The `backend-check` directory with its four reply files and `VERDICT.md` is already there from 7b. This directory is not ignored by git; commit it in a second commit with the prefix `[eval-scorecard] [I-49]`.
4. Report to the owner, and nothing more:
   - the path of the group report;
   - the verdict in `backend-check/VERDICT.md`, with its path;
   - the list of incomplete runs and of runs that were repeated;
   - the five runs to rate: the first baseline run of each pairing, naming its server.

   Do not interpret the scores.

## Verification Criteria

- `make check` and `make test` pass after Step 0, and `make check` passes after Step 6.
- `ev.py prompt-eval call evals/scenarios/backend-check-narrate.yaml --host http://10.75.100.50:8000/v1 --model <Mac model name>` prints a reply from the Mac model, and the same command with the Joseph address and model prints a reply from Joseph.
- `ev.py play --llm --turns 1 --pack noir-1930s --no-world` writes a turn event whose `extraction.world.output` is an empty list, and `logs/game.log` contains `turn.world_skipped`.
- `ev.py play --llm --turns 1 --pack noir-1930s --host http://10.75.100.50:8000/v1 --model <Mac model name> --group-suffix -mlx` creates a group directory whose name ends in `-mlx` and a `run-meta.yaml` whose `host` and `model` equal the two flags. Delete that run directory afterwards; it is not part of the baseline.
- A run started with neither `--host` nor `--group-suffix` lands in a group directory with no suffix, and its `run-meta.yaml` has `host: http://10.75.100.51:1234/v1`.
- `ev.py scorecard --save-dir evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t --host http://10.75.100.51:1234/v1 --model gemma-4-26b-a4b-it-abliterated-i1` produces a report in which C-2 lists turn 11 as a dramatic action, and C-4 shows 8 of 27 threads touched again. That run predates the new metadata, which is why both flags are needed.
- No `scorecard.md` contains a pass rate, and no empty measure is shown as passing.
- The two sets together contain 15 runs with 30 turn events each, or the shortfalls are listed in the group report.
- Every `run-meta.yaml` pairs a server with its model: `http://10.75.100.51:1234/v1` with `gemma-4-26b-a4b-it-abliterated-i1`, and `http://10.75.100.50:8000/v1` with the Mac model name. No other server or model appears in any run.
- Each pairing's three runs (two baseline, one World step off) have the same `host`.
- If `VERDICT.md` says `different`, every run has `host: http://10.75.100.51:1234/v1` and no group directory ends in `-mlx`.
- Every run in a group directory ending in `-mlx` or `-mlx-no-world` has `host: http://10.75.100.50:8000/v1`, and no run outside those directories does.
- Each World-step-off run has `world_enabled: false` in `run-meta.yaml` and sits in a group directory ending in `-no-world`.
- No two runs on the same server overlapped in time: for any two runs with the same `host`, one run's start time (the time in its directory name) is later than the other's start time plus its `duration_ms`.
- No `duration_ms` in a `run-meta.yaml` is 0 for a completed run.
- `evals/reports/baseline-2026-12/SCORECARD.md`, the 15 copied scorecards and the four reply files and `VERDICT.md` in `evals/reports/baseline-2026-12/backend-check/` are committed.
