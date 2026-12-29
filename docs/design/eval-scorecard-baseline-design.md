# Eval scorecard and baseline — Design Document

> **Status:** scoping
> **Related tickets:**
> - [F-35: World step — world agency and novelty](../../roadmap/features/F-35-world-step-world-agency-novelty.md) — the baseline and ablation give this ticket its first numbers
> - [I-33: Narrator context optimization](../../roadmap/improvements/I-33-optimize-narrator-context-world-inspiration-arc.md) — unchanged by this design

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
5. **One model for everything: `gemma-4-26b-a4b-it-abliterated-i1`** on the server at `http://10.75.100.51:1234/v1`. This is a hard constraint of running locally: loading a different model takes too long to switch between stages. The player, every engine step, the mechanical checkers that call a model, and the judges in this design must all use this one model. Nothing in an eval may request a different model. `config.yaml` names a different default model (`gemma-4-26b-a4b-it`), so every command must set the model explicitly or take it from the run's own metadata.
6. **No scripted probes.** The baseline uses ordinary playthroughs, generated the same non-deterministic way as earlier runs. The owner rejected injecting fixed events into baseline runs because it would change how the game is played.
7. **The owner rates one run per genre** and reads excerpts for the rest.
8. **The baseline runs on the current code before any redesign work.** The thread replacement and the World step redesign each get their own design doc, written after the baseline numbers exist.
9. **No separate plan document.** The implementation layer in this doc is the plan.

## Design Principles

- **Score what the player experiences.** Every measure uses either the narration text, the dice result, or state changes the player can see. Engine-internal signals (thread urgency, convergence score, scene phase) are not inputs to any measure. In the Dec 10 runs the threat signal fired on 78 of 80 turns, so it cannot tell an easy run from a hard one.
- **A measure that cannot fail is not reported as a pass.** If there is nothing to measure, the report says "not measured" and explains why.
- **Automatic measures are provisional until they agree with the owner.** Each criterion's report line says whether it has been checked against the owner's rating. None have been yet.
- **Change one thing between comparison sets.** The ablation differs from the baseline only in whether the World step runs.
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

The judge model is taken from `model` in each run's `run-meta.yaml`. A `--model NAME` flag may override it; the command stops with an error if the runs in one invocation name more than one model and no override is given. `--group` and `--compare` may each be repeated, because runs started on either side of midnight land in different group directories.

The per-run report has five sections, in this order:

1. **Run facts:** genre, persona, turns completed, git commit, model, whether the World step ran.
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
- A run started with `--no-world` is saved in a group directory whose name ends in `-no-world` (for example `2026-12-29_0.32.3-1-gabc1234-no-world`). Baseline runs keep the existing group naming. This keeps the two sets apart without renaming anything afterwards.

### D. Run metadata

`run-meta.yaml` (written by `_write_run_meta` in `fablethread/ev/play.py`) gains four fields: `persona`, `model`, `world_enabled` and `flags` (the full flag list). `actual_turns` and `duration_ms` already exist in the file but are written as 0 or left empty; they must be filled with the real turn count and the elapsed time in milliseconds when the run ends.

## Collision / Interaction Analysis

| System | Collision | Mitigation |
|---|---|---|
| Thread sanitizer | With the World step off, no beat candidates reach the next turn's ruling. The convergence score's beat component will read lower. | Expected. It is one of the things the comparison measures. Do not compensate. |
| Ruling step | Reads `beat_candidates` and may be written to expect a non-empty list. | The existing failure path already runs with an empty list when the World step fails. Confirm by reading the beat-selection code before running the ablation. |
| `latest` symlink | Every `play` run re-points `evals/runs/latest`. | Never use `latest` in the baseline procedure. Always pass the explicit run directory. |
| Run directory names | Two runs of the same genre on the same day differ only by start time, and the persona is not in the name. | Recorded in `run-meta.yaml` (section D). Names are unchanged. |
| LLM judges | The judge model is the same model that wrote the narration. | Recorded in the report. Owner spot-checks of judge quotes are the check on this. |
| `.gitignore` | `evals/runs/2026-*/` is ignored, so run data is never committed and can be lost (the October runs already were). | The baseline's `SCORECARD.md` and each `scorecard.md` are copied to `evals/reports/baseline-2026-12/`, which is tracked. |

## Risks

1. **Risk:** a 30-turn run exceeds the narration context or breaks in a way 20-turn runs did not. **Mitigation:** the group report lists incomplete runs; an incomplete run is repeated once, and if it fails twice it is reported as a finding, not hidden.
2. **Risk:** two runs of the same pairing differ greatly, which would mean two runs cannot characterise a pairing. **Mitigation:** the group report shows both runs side by side. If they disagree, say so and do not average them away.
3. **Risk:** the judge's answers do not match what a person would see. **Mitigation:** every judged value carries its quote, and every measure is marked provisional until the owner's ratings are compared with it.
4. **Risk:** the total run time is long (15 runs × 30 turns, roughly 7.5 hours at one minute per turn). **Mitigation:** runs go one at a time and the work may be split across several sessions. The group report accepts more than one group directory, so runs do not have to finish on the same day.
5. **Risk:** the ablation flag changes behaviour in some way other than skipping the World step. **Mitigation:** the diff for the flag is limited to the three places named in section C and is checked before the ablation set is run.

## Rejected Alternatives

1. **Keeping the checker pass rate as the headline** — it reads 97.8% on a run where the world ignores a gunshot.
2. **Scripted reaction probes inside the baseline runs** — the owner rejected injecting fixed events into runs meant to show how the game plays. Probes may be designed later as a separate set.
3. **Using thread urgency and the convergence score as inputs to the rhythm or pacing measures** — they are saturated and are the engine's opinion of itself, not something the player sees.
4. **Fixing the existing rubric in place** — most of it describes removed mechanics, and it is organised by engine system rather than by what the owner cares about.
5. **One run per pairing** — it gives no idea of how much runs vary. The owner chose two.
6. **Writing a separate plan document** — the owner asked for the implementation details in this doc.
7. **Running two eval runs at the same time against the server** — it has never been tried here, and we do not know whether the server handles two requests at once or whether that would change what the model writes. Until that is tested, runs are sequential. Running one eval against MLX and one against the server at the same time would avoid that problem, but the abliterated model would first need to be available on MLX, and the eval harness would need to accept a backend per run. The owner ruled this out of scope for this work.

## Deferred Items

- **Scripted reaction probes** — a separate set with fixed events, to be designed only if ordinary playthroughs too rarely contain dramatic actions.
- **An automated judge checked against the owner's ratings** — becomes possible once the owner has rated the five baseline runs.
- **Replacing the thread system, and redesigning the World step** — separate design docs, each written after the baseline numbers exist.
- **Retiring the stale sections of `docs/ev/RUBRIC.md`** — the scorecard replaces the rubric as the way to read a run; the rubric file is reduced to the defect-signal list in this change, and anything left that refers to removed mechanics is deleted.

## What an Implementer Needs to Read

- `fablethread/ev/play.py` — `cmd_play`, `_build_play_config` (the `--no-sanitize` pattern), `_create_play_session`, `_write_run_meta`
- `fablethread/engine/config.py` — `EngineConfig`, and where `game.*` keys are read into it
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

Work in this order. Steps 1 to 6 change code and docs and are committed together. Steps 7 to 9 produce run data.

### Step 1 — World step switch

1. In `fablethread/engine/config.py`, add `world_enabled: bool = True` to `EngineConfig`, and read it from `game.world_enabled` in the function that builds the config (default `True`).
2. In `fablethread/engine/turn.py`, immediately before the `try:` that calls `_run_world_step`, add a check: if `config.world_enabled` is false, log `turn.world_skipped` at INFO with the trace id and turn number, and do not call it. The variables initialised just above (`beat_candidates`, `world_state`, `world_usage`, `world_ms` and the three text variables) must keep their initialised values. Make sure `world_ms` is set to `0.0` in that case.
3. In `fablethread/ev/play.py` `_build_play_config`, after the `--no-sanitize` handling, add: if `"no-world" in flags`, set `config.world_enabled = False`.
4. Add `--no-world` to the usage text printed by `cmd_play` (two places, around lines 753 and 839), with the description "Skip the World step (ablation runs)".
5. In `_create_play_session`, add a keyword argument `group_suffix: str = ""` and append it to `group_name` after the commit segment. In `cmd_play`, pass `group_suffix="-no-world"` when the `--no-world` flag is present.

### Step 2 — Run metadata

In `_write_run_meta`, add the keyword arguments `persona: str`, `model: str`, `world_enabled: bool` and `flags: list[str]`, and write them into the dictionary in this order, after `pack`: `persona`, `model`, `world_enabled`, `flags`. `model` is the model the engine config actually uses (`config.model` after `_build_play_config`). Update the caller in `_create_play_session` and its callers in `cmd_play` to pass them.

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

1. Add a `scorecard` command to the dispatcher in `fablethread/ev/__init__.py` with flags `--save-dir DIR`, `--group DIR` (may be repeated), `--compare DIR` (may be repeated) and `--model NAME`. The flag reader in `fablethread/ev/__init__.py` keeps one value per flag name, so the command must read repeated `--group` and `--compare` values from the raw argument list.
2. The judge uses `model` from the run's `run-meta.yaml`. With `--model NAME`, that name is used instead. If several runs name different models and `--model` is not given, stop with an error that lists the models. Never fall back to the model in `config.yaml`.
3. With `--save-dir`, compute all measures and write `scorecard.md` in that directory, with the five sections in the order given under Target State B.
4. With `--group`, run the per-run report for every run directory under the given group directories that has a non-empty `events.jsonl`, then write `SCORECARD.md` in the first group directory given: one table with one row per run; a table of means per criterion per genre; a side-by-side table when `--compare` is given (rows: genre; columns: each criterion's rate, baseline then comparison, then the difference); and the list of incomplete runs.
4. Table cells for a `None` rate read "not measured". Never print a pass rate.

### Step 6 — Documentation

- `docs/ev/COMMANDS.md`: add the `scorecard` command and the `--no-world` flag.
- `docs/ev/EVAL-RUNS.md`: replace the multi-persona example with the baseline procedure in Step 7.
- `docs/ev/RUBRIC.md`: reduce it to the list of mechanical checkers, under the heading "Defect signals", with one line each. Delete everything that refers to removed mechanics.
- `docs/ev/CHECKERS.md`: no change to checker descriptions; add a first paragraph saying checkers are defect signals and the scorecard is how a run is read.
- `docs/architecture/OVERVIEW.md` (config section) and `docs/repomap.md`: add `game.world_enabled` and the `scorecard.py` module.
- Delete the `full-eval` target from the `Makefile`; it calls a script that no longer exists.

Commit everything from steps 1 to 6 in one commit with the message prefix `[eval-scorecard]`.

### Step 7 — Baseline runs

1. Confirm the server answers: `curl -s http://10.75.100.51:1234/v1/models` must list `gemma-4-26b-a4b-it-abliterated-i1`.
2. Record `git rev-parse HEAD` and confirm `git status --porcelain` is empty.
3. For each of the five pairings, run the command twice, one run at a time. Wait for each run to finish before starting the next:

   ```
   .venv/bin/python scripts/debug/ev.py play --llm --turns 30 --pack <genre> --persona <persona> --model gemma-4-26b-a4b-it-abliterated-i1 --auto-report
   ```

   Set the command timeout to at least 30 × 60000 ms. The `--model` flag is required: without it the engine uses the default model from `config.yaml`, which is a different model.
4. Write down each run directory as it is created. Do not rely on `evals/runs/latest`.

### Step 8 — Ablation runs

1. Start only after all ten baseline runs are complete.
2. Repeat Step 7 once per pairing with `--no-world` added. These runs are saved in a group directory ending in `-no-world`.

### Step 9 — Score and preserve

1. Run `scorecard --save-dir` for each of the 15 run directories, with no `--model` flag.
2. Run `scorecard --group <baseline-group> --compare <no-world-group>`, repeating each flag if the runs split across more than one group directory.
3. Create `evals/reports/baseline-2026-12/` and copy `SCORECARD.md` and every `scorecard.md` into it. This directory is not ignored by git; commit it in a second commit.
4. Report to the owner: the group report path, the list of incomplete or repeated runs, and the five runs to rate (the first run of each pairing). Do not interpret the scores.

## Verification Criteria

- `make check` passes after Step 6.
- `ev.py play --llm --turns 1 --pack noir-1930s --no-world` writes a turn event whose `extraction.world.output` is an empty list, and `logs/game.log` contains `turn.world_skipped`.
- `ev.py scorecard --save-dir evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t` produces a report in which C-2 lists turn 11 as a dramatic action, and C-4 shows 8 of 27 threads touched again.
- No `scorecard.md` contains a pass rate, and no empty measure is shown as passing.
- The two groups together contain 15 runs with 30 turn events each, or the shortfalls are listed in the group report.
- `evals/reports/baseline-2026-12/SCORECARD.md` is committed.
- Every `run-meta.yaml` in both sets names `gemma-4-26b-a4b-it-abliterated-i1`, and every run's `events.jsonl` records only that model.
- The comparison group directory name ends in `-no-world`, and each of its runs has `world_enabled: false` in `run-meta.yaml`.
- No `duration_ms` in a `run-meta.yaml` is 0 for a completed run.
