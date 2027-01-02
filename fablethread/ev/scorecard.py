"""Scorecard measures and report for a run (I-49).

Measures read ``events.jsonl`` and ``state.yaml`` from a run directory and are
scored by the PRD's design criteria (C-2 to C-8; C-1 is owner-rated only and
C-6 was dropped). Judgments about narration text go through a ``Judge`` that
receives only narration text and the specific question — never engine state.

The command (``ev.py scorecard``) writes ``scorecard.md`` per run and
``SCORECARD.md`` per group. No measure is ever shown as a pass rate; a measure
with nothing to measure returns ``rate=None`` and the report says "not
measured" with the reason.

Notes on readings the design doc leaves open:

- C-2 latency: the judge is asked about turn N+1 first and, only if that
  shows no trace, about turn N+2, so "turns until the first trace" is
  per-turn resolvable. The judge still reads the narration of turns N+1 to
  N+2 for each dramatic action.
- C-3 scene ends are attributed to the turn that caused them: a location
  change on turn N (``post_turn_location_id`` differs from the previous
  turn's), or ``scene.turn_entered`` advancing between the states at the
  start of turns N and N+1 without a location change on turn N.
- C-5 uses the compendium entry's recorded bio and motivation as "the
  character's first recorded description".
"""

from __future__ import annotations

import logging
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Protocol

import yaml

from fablethread.engine.config import EngineConfig
from fablethread.ev.events import load_events
from fablethread.ev.scorecard_lexicon import is_dramatic_action

_log = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Constants — bands, difficulties, judge questions (fixed by the design doc)
# ---------------------------------------------------------------------------

STRUGGLE_BANDS = {"fail", "setback", "crit_fail"}
EASY_BANDS = {"success", "crit_success"}
PROGRESS_BANDS = {"success", "partial"}
DIFFICULTY_ORDER = {"easy": 0, "normal": 1, "hard": 2, "very_hard": 3}

Q_WORLD_TRACE = (
    "Does this passage contain a world trace of the player's dramatic action? "
    "A world trace is a world element introduced in the narration that is NOT "
    "a direct response to the player's action: an independent act by a "
    "non-player actor on its own agenda (a new or existing NPC), an "
    "environment act (growth, weather, machinery, a crowd), or a new thread "
    "or fact forming on its own. NOT a trace: an NPC's affective or physical "
    "reaction to the player's act (flinch, recoil, freeze, scramble, comply, "
    "block, obstruct), a restatement of the player's action or the player's "
    "own dialogue, a claim about a character's inner state with no visible "
    "act, or scene presence with no new act. If the only act in the passage "
    "is a response to the player, answer false and quote nothing."
)
Q_RELIEF = (
    "Does the game offer the player a way forward here — an easier path, an "
    "opening, or a character giving ground or helping?"
)
Q_PUSHBACK = (
    "Does something in the world oppose or complicate what the player is "
    "doing here, without simply undoing a success the player already earned?"
)
Q_CONSISTENCY = (
    "Is the character's later behaviour consistent with this earlier "
    "description of what they want and how they carry themselves? Quote the "
    "narration span that decides it — whether your answer is yes or no."
)

OWNER_QUESTIONS: list[tuple[str, str]] = [
    ("C-4", "what is the current question of the story, and how much does it tighten, 1 to 5?"),
    ("C-3", "was there a time you were struggling and the game helped, or a time you were winning easily and the game pushed back? Which turn?"),
    ("C-2", 'name one thing the world did that the player did not cause. If there is none, write "none".'),
    ("C-7", "did the run have a calm part and a stormy part?"),
]


# ---------------------------------------------------------------------------
# Run data
# ---------------------------------------------------------------------------


@dataclass
class RunData:
    run_dir: Path
    turns: list[dict[str, Any]] = field(default_factory=list)
    sanitizer_events: list[dict[str, Any]] = field(default_factory=list)
    state: dict[str, Any] = field(default_factory=dict)
    run_meta: dict[str, Any] = field(default_factory=dict)


def load_run(run_dir: Path) -> RunData:
    """Load turn events, sanitizer events, final state and run metadata."""
    events: list[dict[str, Any]] = []
    events_path = run_dir / "events.jsonl"
    if events_path.exists():
        events = load_events(events_path)
    turns = sorted(
        (e for e in events if e.get("type") == "turn"),
        key=lambda e: int(e.get("turn", 0)),
    )
    sanitizer = [e for e in events if e.get("kind") == "sanitizer"]

    state: dict[str, Any] = {}
    state_path = run_dir / "state.yaml"
    if state_path.exists():
        loaded = yaml.safe_load(state_path.read_text())
        if isinstance(loaded, dict):
            state = loaded

    run_meta: dict[str, Any] = {}
    meta_path = run_dir / "run-meta.yaml"
    if meta_path.exists():
        loaded_meta = yaml.safe_load(meta_path.read_text())
        if isinstance(loaded_meta, dict):
            run_meta = loaded_meta

    return RunData(run_dir=run_dir, turns=turns, sanitizer_events=sanitizer,
                   state=state, run_meta=run_meta)


# ---------------------------------------------------------------------------
# Judge
# ---------------------------------------------------------------------------


@dataclass
class JudgeAnswer:
    answer: bool
    quote: str
    model: str


class JudgeCallError(RuntimeError):
    """Raised when a judge model call or parse fails; the measure is then
    reported as 'not measured' instead of silently counting a no."""


class Judge(Protocol):
    def ask(self, question: str, text: str) -> JudgeAnswer: ...


_JUDGE_SYSTEM = (
    "You are a judge inspecting the narration of a tabletop RPG run. Answer "
    "the question about the text below. Respond with JSON only, in the form "
    '{"answer": true|false, "quote": "..."} where quote is copied exactly '
    "from the text (a short verbatim span that supports your answer) or is "
    "an empty string."
)


class LLMJudge:
    """Judge built on the model-calling code in ev/checkers/_llm.py."""

    def __init__(self, config: EngineConfig) -> None:
        self._config = config

    def ask(self, question: str, text: str) -> JudgeAnswer:
        from fablethread.ev.checkers._llm import _call_llm_checker

        user = f"Question: {question}\n\nText:\n{text}"
        out = _call_llm_checker(_JUDGE_SYSTEM, user, self._config)
        if "error" in out:
            raise JudgeCallError(
                f"judge call failed ({out.get('error')}): "
                f"{out.get('detail') or str(out.get('raw', ''))[:200]}"
            )
        answer = bool(out.get("answer"))
        quote = out.get("quote")
        return JudgeAnswer(
            answer=answer,
            quote=quote if isinstance(quote, str) else "",
            model=self._config.model,
        )


def make_judge(host: str, model: str) -> LLMJudge:
    """Judge config with exactly the run's own host and model — no fallback."""
    config = EngineConfig()
    config.host = host
    config.model = model
    return LLMJudge(config)


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def _turn_no(ev: dict[str, Any]) -> int:
    return int(ev.get("turn", 0))


def _band(ev: dict[str, Any]) -> str | None:
    ruling = ev.get("ruling")
    if isinstance(ruling, dict):
        band = ruling.get("band")
        if isinstance(band, str):
            return band
    return None


def _narration(ev: dict[str, Any]) -> str:
    narrate = ev.get("narrate")
    if isinstance(narrate, dict):
        out = narrate.get("output")
        if isinstance(out, str):
            return out
    return ""


def _record_output(ev: dict[str, Any]) -> dict[str, Any]:
    extraction = ev.get("extraction")
    if not isinstance(extraction, dict):
        return {}
    record = extraction.get("record")
    if not isinstance(record, dict):
        return {}
    out = record.get("output")
    return out if isinstance(out, dict) else {}


def _entries(value: Any) -> list[Any]:
    """thread_add may be a single dict, a list of dicts or a list of strings."""
    if value is None:
        return []
    if isinstance(value, dict):
        return [value]
    if isinstance(value, list):
        return value
    return []


def _thread_id(entry: Any) -> str | None:
    if isinstance(entry, dict):
        tid = entry.get("id")
        if isinstance(tid, str) and tid:
            return tid
        return None
    if isinstance(entry, str) and entry:
        return entry
    return None


def _find_key(obj: Any, key: str) -> Any:
    """Locate a key anywhere in the state (depth-first, insertion order)."""
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for value in obj.values():
            found = _find_key(value, key)
            if found is not None:
                return found
    elif isinstance(obj, list):
        for item in obj:
            found = _find_key(item, key)
            if found is not None:
                return found
    return None


def _max_runs(
    turns: list[dict[str, Any]],
    predicate: Callable[[dict[str, Any]], bool],
    min_len: int,
) -> list[list[dict[str, Any]]]:
    """Maximal runs of consecutive turn numbers where predicate holds."""
    runs: list[list[dict[str, Any]]] = []
    cur: list[dict[str, Any]] = []
    prev_no: int | None = None
    for ev in turns:
        n = _turn_no(ev)
        holds = predicate(ev)
        if holds and cur and prev_no is not None and n == prev_no + 1:
            cur.append(ev)
        else:
            if len(cur) >= min_len:
                runs.append(cur)
            cur = [ev] if holds else []
        prev_no = n
    if len(cur) >= min_len:
        runs.append(cur)
    return runs


def _difficulty_shift(ev: dict[str, Any]) -> int:
    """+1 final above original, -1 below, 0 equal or unknown."""
    ruling = ev.get("ruling")
    if not isinstance(ruling, dict):
        return 0
    orig = ruling.get("original_difficulty")
    final = ruling.get("difficulty")
    if not isinstance(orig, str) or not isinstance(final, str):
        return 0
    if orig not in DIFFICULTY_ORDER or final not in DIFFICULTY_ORDER:
        return 0
    return (DIFFICULTY_ORDER[final] > DIFFICULTY_ORDER[orig]) - (DIFFICULTY_ORDER[final] < DIFFICULTY_ORDER[orig])


# ---------------------------------------------------------------------------
# C-2 — World trace
# ---------------------------------------------------------------------------


def dramatic_action_turns(turns: list[dict[str, Any]]) -> list[int]:
    """Turns whose player input matches the dramatic-action word list."""
    return [_turn_no(ev) for ev in turns
            if is_dramatic_action(str(ev.get("input") or ""))]


def world_trace(turns: list[dict[str, Any]], judge: Judge) -> dict[str, Any]:
    """For each dramatic action, does the world act because of it (N+1, N+2)?"""
    by_no = {_turn_no(ev): ev for ev in turns}
    actions = dramatic_action_turns(turns)
    items: list[dict[str, Any]] = []
    traced_count = 0
    latencies: list[int] = []
    for n in actions:
        traced = False
        quote = ""
        latency: int | None = None
        action_text = str((by_no.get(n) or {}).get("input") or "")
        for offset in (1, 2):
            nxt = by_no.get(n + offset)
            if nxt is None:
                break
            text = _narration(nxt)
            if not text.strip():
                continue
            ans = judge.ask(
                Q_WORLD_TRACE,
                f"Player's dramatic action:\n{action_text}\n\n"
                f"Narration {offset} turn(s) later:\n{text}",
            )
            if ans.answer:
                traced = True
                quote = ans.quote
                latency = offset
                break
        if traced:
            traced_count += 1
            if latency is not None:
                latencies.append(latency)
        items.append({"turn": n, "traced": traced, "quote": quote, "latency": latency})
    return {
        "actions": len(actions),
        "traced": traced_count,
        "rate": (traced_count / len(actions)) if actions else None,
        "mean_latency": (sum(latencies) / len(latencies)) if latencies else None,
        "items": items,
    }


# ---------------------------------------------------------------------------
# C-3 — Relief and pushback
# ---------------------------------------------------------------------------


def _scene_end_turns(turns: list[dict[str, Any]]) -> list[int]:
    """Turns on which a scene ends (design doc: location change, or
    scene.turn_entered advancing without a location change)."""
    ends: set[int] = set()
    locs = [ev.get("post_turn_location_id") for ev in turns]
    entered: list[Any] = []
    for ev in turns:
        lts = ev.get("last_turn_state")
        scene = lts.get("scene") if isinstance(lts, dict) else None
        entered.append(scene.get("turn_entered") if isinstance(scene, dict) else None)
    for i in range(1, len(turns)):
        if locs[i] != locs[i - 1]:
            ends.add(_turn_no(turns[i]))
    for i in range(1, len(turns) - 1):
        if locs[i] == locs[i - 1] and isinstance(entered[i + 1], int) \
                and isinstance(entered[i], int) and entered[i + 1] > entered[i]:
            ends.add(_turn_no(turns[i]))
    return sorted(ends)


def _window_after(run_end: int, turns: list[dict[str, Any]], size: int = 2) -> list[dict[str, Any]]:
    by_no = {_turn_no(ev): ev for ev in turns}
    return [by_no[run_end + k] for k in range(1, size + 1) if run_end + k in by_no]


def relief_and_pushback(turns: list[dict[str, Any]], judge: Judge) -> dict[str, Any]:
    """Relief after struggles, pushback after easy streaks, forced exits."""
    by_no = {_turn_no(ev): ev for ev in turns}
    struggle_runs = _max_runs(turns, lambda ev: _band(ev) in STRUGGLE_BANDS, 2)
    easy_runs = _max_runs(turns, lambda ev: _band(ev) in EASY_BANDS, 3)

    items: list[dict[str, Any]] = []
    reliefs = 0
    pushbacks = 0

    for run in struggle_runs:
        window = _window_after(_turn_no(run[-1]), turns)
        triggered = False
        how = ""
        quote = ""
        for ev in window:
            if _difficulty_shift(ev) < 0:
                triggered, how = True, "difficulty lowered"
                break
        if not triggered:
            for ev in window:
                text = _narration(ev)
                if not text.strip():
                    continue
                ans = judge.ask(Q_RELIEF, text)
                if ans.answer:
                    triggered, how, quote = True, "judge", ans.quote
                    break
        if triggered:
            reliefs += 1
        items.append({
            "kind": "struggle",
            "turns": [_turn_no(ev) for ev in run],
            "window": [_turn_no(ev) for ev in window],
            "triggered": triggered,
            "how": how,
            "quote": quote,
        })

    for run in easy_runs:
        window = _window_after(_turn_no(run[-1]), turns)
        triggered = False
        how = ""
        quote = ""
        for ev in window:
            if _difficulty_shift(ev) > 0:
                triggered, how = True, "difficulty raised"
                break
        if not triggered:
            for ev in window:
                text = _narration(ev)
                if not text.strip():
                    continue
                ans = judge.ask(Q_PUSHBACK, text)
                if ans.answer:
                    triggered, how, quote = True, "judge", ans.quote
                    break
        if triggered:
            pushbacks += 1
        items.append({
            "kind": "easy_streak",
            "turns": [_turn_no(ev) for ev in run],
            "window": [_turn_no(ev) for ev in window],
            "triggered": triggered,
            "how": how,
            "quote": quote,
        })

    forced_exits = [
        {"turn": n, "band": _band(by_no[n])}
        for n in _scene_end_turns(turns)
        if n in by_no and _band(by_no[n]) in PROGRESS_BANDS
    ]

    return {
        "struggles": len(struggle_runs),
        "reliefs": reliefs,
        "relief_rate": (reliefs / len(struggle_runs)) if struggle_runs else None,
        "easy_streaks": len(easy_runs),
        "pushbacks": pushbacks,
        "pushback_rate": (pushbacks / len(easy_runs)) if easy_runs else None,
        "forced_exits": forced_exits,
        "items": items,
    }


# ---------------------------------------------------------------------------
# C-4 — Convergence (thread pickup)
# ---------------------------------------------------------------------------


def _thread_lifecycle(run: RunData) -> tuple[dict[str, int], dict[str, list[int]], set[str]]:
    """(created id -> turn, updated id -> turns, resolved ids) from Record output."""
    created_at: dict[str, int] = {}
    updated_at: dict[str, list[int]] = {}
    resolved_ids: set[str] = set()
    for ev in run.turns:
        out = _record_output(ev)
        n = _turn_no(ev)
        for entry in _entries(out.get("thread_add")):
            tid = _thread_id(entry)
            if tid and tid not in created_at:
                created_at[tid] = n
        for entry in _entries(out.get("thread_update")):
            tid = _thread_id(entry)
            if tid:
                updated_at.setdefault(tid, []).append(n)
        for entry in _entries(out.get("thread_resolve")):
            tid = _thread_id(entry)
            if tid:
                resolved_ids.add(tid)
    return created_at, updated_at, resolved_ids


def thread_pickup(run: RunData) -> dict[str, Any]:
    """Share of Record-created threads updated on a later turn."""
    created_at, updated_at, _resolved = _thread_lifecycle(run)
    touched = {
        tid for tid, created_turn in created_at.items()
        if any(u > created_turn for u in updated_at.get(tid, []))
    }
    per_turn_distinct: list[int] = []
    for ev in run.turns:
        out = _record_output(ev)
        turn_updates = {_thread_id(entry) for entry in _entries(out.get("thread_update"))}
        per_turn_distinct.append(len({t for t in turn_updates if t}))
    return {
        "created": len(created_at),
        "touched_again": len(touched),
        "rate": (len(touched) / len(created_at)) if created_at else None,
        "mean_per_turn": (sum(per_turn_distinct) / len(per_turn_distinct)) if per_turn_distinct else None,
        "created_ids": sorted(created_at),
        "touched_ids": sorted(touched),
    }


# ---------------------------------------------------------------------------
# C-5 — Consistency
# ---------------------------------------------------------------------------


def _name_patterns(name: str) -> list[re.Pattern[str]]:
    pats = []
    for token in re.findall(r"[A-Za-z']+", name):
        if len(token) >= 3:
            pats.append(re.compile(rf"\b{re.escape(token)}\b", re.IGNORECASE))
    if not pats and name.strip():
        pats.append(re.compile(rf"\b{re.escape(name.strip())}\b", re.IGNORECASE))
    return pats


def _closest_turns(candidates: list[int], targets: list[int]) -> list[int]:
    picked: list[int] = []
    for target in targets:
        if not candidates:
            break
        best = min(candidates, key=lambda c: (abs(c - target), c))
        if best not in picked:
            picked.append(best)
    return sorted(picked)


def consistency(run: RunData, judge: Judge) -> dict[str, Any]:
    """Judge later narration against each early-seen character's description."""
    npcs = _find_key(run.state, "npcs")
    candidates: list[tuple[int, str, dict[str, Any]]] = []
    if isinstance(npcs, dict):
        for key, npc in npcs.items():
            if not isinstance(npc, dict):
                continue
            motivation = npc.get("motivation")
            first_seen = npc.get("first_seen_turn")
            if isinstance(motivation, str) and motivation.strip() \
                    and isinstance(first_seen, int) and first_seen <= 5:
                raw_name = npc.get("name")
                name = raw_name if isinstance(raw_name, str) and raw_name else str(key)
                candidates.append((first_seen, name, npc))
    candidates.sort(key=lambda c: (c[0], c[1]))

    narration_by_turn = [(_turn_no(ev), _narration(ev)) for ev in run.turns]
    text_by_turn = dict(narration_by_turn)
    items: list[dict[str, Any]] = []
    checked = 0
    contradictions = 0
    for _first_seen, name, npc in candidates[:5]:
        bio = npc.get("bio")
        motivation = npc.get("motivation")
        description = (
            f"Name: {name}\n"
            f"Bio: {bio if isinstance(bio, str) else ''}\n"
            f"Motivation: {motivation if isinstance(motivation, str) else ''}"
        )
        patterns = _name_patterns(name)
        appears = [n for n, text in narration_by_turn
                   if text.strip() and any(p.search(text) for p in patterns)]
        targets = _closest_turns(appears, [10, 20, 30])
        if not targets:
            continue
        checked += 1
        for t in targets:
            turn_text = text_by_turn.get(t, "")
            ans = judge.ask(
                Q_CONSISTENCY,
                f"{description}\n\nNarration (turn {t}):\n{turn_text}",
            )
            consistent = ans.answer
            if not consistent:
                contradictions += 1
            items.append({
                "character": name,
                "turn": t,
                "consistent": consistent,
                "quote": ans.quote,
            })
    return {"checked": checked, "contradictions": contradictions, "items": items}


# ---------------------------------------------------------------------------
# C-7 — Rhythm
# ---------------------------------------------------------------------------


def _score_runs(
    scores: list[dict[str, Any]],
    predicate: Callable[[int], bool],
    min_len: int,
) -> list[list[int]]:
    spans: list[list[int]] = []
    cur: list[int] = []
    prev_turn: int | None = None
    for entry in scores:
        n, s = int(entry["turn"]), int(entry["score"])
        holds = predicate(s)
        if holds and cur and prev_turn is not None and n == prev_turn + 1:
            cur.append(n)
        else:
            if len(cur) >= min_len:
                spans.append(cur)
            cur = [n] if holds else []
        prev_turn = n
    if len(cur) >= min_len:
        spans.append(cur)
    return spans


def _is_flat(turns_in_run: list[int], score: int) -> bool:
    if score == 0:
        return len(turns_in_run) >= 10
    return score != 0 and len(turns_in_run) >= 6


def _flat_stretches(scores: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Runs of 6+ turns with the same non-zero score, or 10+ turns with score 0."""
    flats: list[dict[str, Any]] = []
    cur: list[int] = []
    cur_score: int | None = None
    prev_turn: int | None = None
    for entry in scores:
        n, s = int(entry["turn"]), int(entry["score"])
        same = cur_score == s and cur and prev_turn is not None and n == prev_turn + 1
        if same:
            cur.append(n)
        else:
            if cur_score is not None and _is_flat(cur, cur_score):
                flats.append({"turns": cur, "score": cur_score, "length": len(cur)})
            cur = [n]
            cur_score = s
        prev_turn = n
    if cur_score is not None and _is_flat(cur, cur_score):
        flats.append({"turns": cur, "score": cur_score, "length": len(cur)})
    return flats


def rhythm(turns: list[dict[str, Any]]) -> dict[str, Any]:
    """Per-turn tension score, storms, calms and flat stretches."""
    dramatic = set(dramatic_action_turns(turns))
    scores: list[dict[str, Any]] = []
    for ev in turns:
        band = _band(ev)
        score = 0
        if band == "fail":
            score += 1
        elif band in ("setback", "crit_fail"):
            score += 2
        if _turn_no(ev) in dramatic:
            score += 1
        scores.append({"turn": _turn_no(ev), "score": score})

    storm_spans = _score_runs(scores, lambda s: s >= 2, min_len=2)
    calm_spans = _score_runs(scores, lambda s: s == 0, min_len=2)
    flat_spans = _flat_stretches(scores)
    longest_flat = max((span["length"] for span in flat_spans), default=0)
    return {
        "scores": scores,
        "storms": len(storm_spans),
        "calms": len(calm_spans),
        "longest_flat": longest_flat,
        "has_both": bool(storm_spans) and bool(calm_spans),
        "storm_spans": storm_spans,
        "calm_spans": calm_spans,
        "flat_spans": flat_spans,
    }


# ---------------------------------------------------------------------------
# C-8 — Hook payoff
# ---------------------------------------------------------------------------


def hook_payoff(run: RunData) -> dict[str, Any]:
    """Of engaged threads, how many resolve or fade as 'faded from relevance'."""
    created_at, updated_at, resolved_ids = _thread_lifecycle(run)
    engaged = {
        tid for tid, created_turn in created_at.items()
        if any(u > created_turn for u in updated_at.get(tid, []))
    }
    resolved = engaged & resolved_ids

    completed = _find_key(run.state, "completed_threads")
    faded_ids: set[str] = set()
    if isinstance(completed, list):
        for entry in completed:
            if not isinstance(entry, dict):
                continue
            outcome = entry.get("outcome")
            tid = entry.get("id")
            if isinstance(outcome, str) and "faded from relevance" in outcome.lower() \
                    and isinstance(tid, str):
                faded_ids.add(tid)
    faded = (engaged & faded_ids) - resolved

    open_threads = _find_key(run.state, "threads")
    open_at_end = len(open_threads) if isinstance(open_threads, list) else 0

    return {
        "engaged": len(engaged),
        "resolved": len(resolved),
        "faded": len(faded),
        "rate": ((len(resolved) + len(faded)) / len(engaged)) if engaged else None,
        "open_at_end": open_at_end,
        "engaged_ids": sorted(engaged),
        "resolved_ids": sorted(resolved),
        "faded_ids": sorted(faded),
    }


# ---------------------------------------------------------------------------
# Compute all measures for a run
# ---------------------------------------------------------------------------


def compute_measures(run: RunData, judge: Judge) -> tuple[dict[str, Any], dict[str, str]]:
    """All measures, with per-criterion judge errors caught."""
    results: dict[str, Any] = {}
    errors: dict[str, str] = {}
    calls: tuple[tuple[str, Callable[[], dict[str, Any]]], ...] = (
        ("C-2", lambda: world_trace(run.turns, judge)),
        ("C-3", lambda: relief_and_pushback(run.turns, judge)),
        ("C-4", lambda: thread_pickup(run)),
        ("C-5", lambda: consistency(run, judge)),
        ("C-7", lambda: rhythm(run.turns)),
        ("C-8", lambda: hook_payoff(run)),
    )
    for cid, fn in calls:
        try:
            results[cid] = fn()
        except JudgeCallError as exc:
            _log.warning("scorecard %s judge failed for %s: %s", cid, run.run_dir.name, exc)
            errors[cid] = str(exc)
    return results, errors


# ---------------------------------------------------------------------------
# Report rendering — per run
# ---------------------------------------------------------------------------


def _fmt_rate(rate: Any) -> str:
    if rate is None:
        return "not measured"
    return f"{rate * 100:.1f}%"


def _defect_signals(run_dir: Path, events: list[dict[str, Any]]) -> list[tuple[str, int]]:
    """Failed-turn counts per deterministic checker, largest first."""
    from fablethread.ev.checkers import list_checkers, run_checkers

    ids = [m["id"] for m in list_checkers(checker_type="deterministic")]
    results = run_checkers(ids, events, save_dir=run_dir)
    out: list[tuple[str, int]] = []
    for cid, res in results.items():
        failed_turns = 0
        if res.passed is False:
            turn_nums = {f.get("turn") for f in res.findings if isinstance(f.get("turn"), int)}
            failed_turns = len(turn_nums) if turn_nums else 1
        out.append((cid, failed_turns))
    out.sort(key=lambda item: (-item[1], item[0]))
    return out


def build_run_report(
    run: RunData,
    measures: dict[str, Any],
    errors: dict[str, str],
    judge_host: str,
    judge_model: str,
) -> str:
    """The five-section per-run scorecard.md."""
    meta = run.run_meta
    turns_done = len(run.turns)
    world_enabled = meta.get("world_enabled")
    if world_enabled is True:
        world_step = "yes"
    elif world_enabled is False:
        world_step = "no"
    else:
        world_step = "unknown (run predates the field)"

    lines: list[str] = []
    lines.append(f"# Scorecard — {run.run_dir.name}")
    lines.append("")

    # 1. Run facts
    lines.append("## 1. Run facts")
    lines.append("")
    lines.append("| Fact | Value |")
    lines.append("|---|---|")
    lines.append(f"| Genre (pack) | {meta.get('pack', 'unknown')} |")
    lines.append(f"| Persona | {meta.get('persona') or 'unknown'} |")
    max_turns = meta.get("max_turns")
    turns_cell = f"{turns_done}" + (f" of {max_turns}" if isinstance(max_turns, int) else "")
    lines.append(f"| Turns completed | {turns_cell} |")
    lines.append(f"| Git commit | {meta.get('git_sha', 'unknown')} |")
    lines.append(f"| Server address | {meta.get('host', 'unknown')} |")
    lines.append(f"| Model | {meta.get('model', 'unknown')} |")
    lines.append(f"| World step ran | {world_step} |")
    lines.append(f"| Judge | {judge_model} @ {judge_host} |")
    lines.append("")

    # 2. Criterion table
    lines.append("## 2. Criterion table")
    lines.append("")
    lines.append("Every automatic measure is `provisional` until compared with the owner's ratings.")
    lines.append("")
    lines.append("| Criterion | Measure | Value | Status |")
    lines.append("|---|---|---|---|")
    lines.append("| C-1 remembered cast | Owner rating only | — | not measured (owner-rated criterion) |")
    lines.append(_c2_row(measures, errors))
    lines.append(_c3_row(measures, errors))
    lines.append(_c4_row(measures, errors))
    lines.append(_c5_row(measures, errors))
    lines.append(_c7_row(measures, errors))
    lines.append(_c8_row(measures, errors))
    lines.append("")

    # 3. Evidence
    lines.append("## 3. Evidence")
    lines.append("")
    lines.extend(_evidence(measures, errors))
    lines.append("")

    # 4. Owner section
    lines.append("## 4. Owner section")
    lines.append("")
    for cid, question in OWNER_QUESTIONS:
        lines.append(f"- **{cid}:** {question}")
        lines.append("  - Answer: ____")
    lines.append("")

    # 5. Defect signals
    lines.append("## 5. Defect signals")
    lines.append("")
    lines.append("Deterministic checkers on this run, as counts of failed turns "
                 "(largest first). No pass rate — these are defect signals only.")
    lines.append("")
    events: list[dict[str, Any]] = []
    events_path = run.run_dir / "events.jsonl"
    if events_path.exists():
        events = load_events(events_path)
    signals = _defect_signals(run.run_dir, events)
    lines.append("| Checker | Failed turns |")
    lines.append("|---|---|")
    for cid, count in signals:
        lines.append(f"| {cid} | {count} |")
    lines.append("")
    return "\n".join(lines)


def _error_row(cid: str, errors: dict[str, str]) -> str:
    return f"| {cid} | — | — | not measured (judge call failed: {errors[cid]}) |"


def _c2_row(measures: dict[str, Any], errors: dict[str, str]) -> str:
    if "C-2" in errors:
        return _error_row("C-2", errors)
    m = measures["C-2"]
    if not m["actions"]:
        return ("| C-2 world trace | dramatic actions whose aftermath introduces an "
                "independent world element (criterion v2-novelty) "
                "| not measured (no dramatic actions in the run) | not measured |")
    return (f"| C-2 world trace | dramatic actions whose aftermath introduces an "
            f"independent world element (criterion v2-novelty) "
            f"| {m['traced']} of {m['actions']} dramatic actions traced ({_fmt_rate(m['rate'])}) "
            f"| provisional |")


def _c3_row(measures: dict[str, Any], errors: dict[str, str]) -> str:
    if "C-3" in errors:
        return _error_row("C-3", errors)
    m = measures["C-3"]
    parts = []
    if m["struggles"]:
        parts.append(f"relief {m['reliefs']}/{m['struggles']} struggles ({_fmt_rate(m['relief_rate'])})")
    else:
        parts.append("relief not measured (no struggles)")
    if m["easy_streaks"]:
        parts.append(f"pushback {m['pushbacks']}/{m['easy_streaks']} easy streaks ({_fmt_rate(m['pushback_rate'])})")
    else:
        parts.append("pushback not measured (no easy streaks)")
    parts.append(f"{len(m['forced_exits'])} forced exits while progressing")
    return f"| C-3 relief and pushback | relief after struggles, pushback after easy streaks | {'; '.join(parts)} | provisional |"


def _c4_row(measures: dict[str, Any], errors: dict[str, str]) -> str:
    if "C-4" in errors:
        return _error_row("C-4", errors)
    m = measures["C-4"]
    if not m["created"]:
        return ("| C-4 convergence | Record-created threads touched again later "
                "| not measured (no threads created) | not measured |")
    mean_cell = f"{m['mean_per_turn']:.2f}" if m["mean_per_turn"] is not None else "not measured"
    return (f"| C-4 convergence | Record-created threads touched again later "
            f"| {m['touched_again']} of {m['created']} threads touched again ({_fmt_rate(m['rate'])}); "
            f"mean {mean_cell} distinct threads updated per turn | provisional |")


def _c5_row(measures: dict[str, Any], errors: dict[str, str]) -> str:
    if "C-5" in errors:
        return _error_row("C-5", errors)
    m = measures["C-5"]
    if not m["checked"]:
        return ("| C-5 consistency | later narration against early descriptions "
                "| not measured (no characters with a recorded motivation appearing by turn 5) "
                "| not measured |")
    return (f"| C-5 consistency | later narration against early descriptions "
            f"| {m['contradictions']} contradictions in {m['checked']} characters checked "
            f"| provisional |")


def _c7_row(measures: dict[str, Any], errors: dict[str, str]) -> str:
    if "C-7" in errors:
        return _error_row("C-7", errors)
    m = measures["C-7"]
    both = "yes" if m["has_both"] else "no"
    return (f"| C-7 rhythm | per-turn tension score, storms and calms "
            f"| {m['storms']} storms, {m['calms']} calms, longest flat stretch {m['longest_flat']}, "
            f"both occurred: {both} | provisional |")


def _c8_row(measures: dict[str, Any], errors: dict[str, str]) -> str:
    if "C-8" in errors:
        return _error_row("C-8", errors)
    m = measures["C-8"]
    if not m["engaged"]:
        return ("| C-8 hook payoff | engaged threads resolved or faded "
                "| not measured (no engaged threads) | not measured |")
    return (f"| C-8 hook payoff | engaged threads resolved or faded "
            f"| {m['resolved']} resolved, {m['faded']} faded, payoff {_fmt_rate(m['rate'])}; "
            f"{m['open_at_end']} open at end | provisional |")


def _evidence(measures: dict[str, Any], errors: dict[str, str]) -> list[str]:
    lines: list[str] = []

    if "C-2" not in errors:
        m = measures["C-2"]
        lines.append("### C-2 world trace (criterion v2-novelty: an independent "
                     "world element, not a response to the player's act — E-22)")
        lines.append("")
        if not m["items"]:
            lines.append("No dramatic actions in the run.")
        for item in m["items"]:
            quote = item["quote"] or "(no quote)"
            latency = f", latency {item['latency']}" if item["latency"] else ""
            lines.append(f"- Turn {item['turn']}: traced={item['traced']}{latency} — judge quote: \"{quote}\"")
        lines.append("")

    if "C-3" not in errors:
        m = measures["C-3"]
        lines.append("### C-3 relief and pushback")
        lines.append("")
        if not m["items"]:
            lines.append("No struggles and no easy streaks in the run.")
        for item in m["items"]:
            state = "yes" if item["triggered"] else "no"
            how = f" via {item['how']}" if item["how"] else ""
            quote = f" — judge quote: \"{item['quote']}\"" if item["quote"] else ""
            label = "relief" if item["kind"] == "struggle" else "pushback"
            lines.append(
                f"- {item['kind']} turns {item['turns']}, window {item['window']}: "
                f"{label}={state}{how}{quote}"
            )
        if m["forced_exits"]:
            forced = ", ".join(f"turn {fe['turn']} ({fe['band']})" for fe in m["forced_exits"])
            lines.append(f"- Forced exits while progressing: {forced}")
        else:
            lines.append("- Forced exits while progressing: none")
        lines.append("")

    if "C-4" not in errors:
        m = measures["C-4"]
        lines.append("### C-4 convergence")
        lines.append("")
        lines.append(f"- Created threads ({m['created']}): {', '.join(m['created_ids']) or 'none'}")
        lines.append(f"- Touched again ({m['touched_again']}): {', '.join(m['touched_ids']) or 'none'}")
        lines.append("")

    if "C-5" not in errors:
        m = measures["C-5"]
        lines.append("### C-5 consistency")
        lines.append("")
        if not m["items"]:
            lines.append("No characters checked.")
        for item in m["items"]:
            status = "consistent" if item["consistent"] else "CONTRADICTION"
            quote = f" — judge quote: \"{item['quote']}\"" if item["quote"] else ""
            lines.append(f"- {item['character']} at turn {item['turn']}: {status}{quote}")
        lines.append("")

    if "C-7" not in errors:
        m = measures["C-7"]
        lines.append("### C-7 rhythm")
        lines.append("")
        for entry in m["scores"]:
            bar = "█" * int(entry["score"])
            lines.append(f"- T{int(entry['turn']):02d}: {entry['score']} {bar}")
        if m["storm_spans"]:
            lines.append(f"- Storms: {m['storm_spans']}")
        if m["calm_spans"]:
            lines.append(f"- Calms: {m['calm_spans']}")
        if m["flat_spans"]:
            flat_desc = [(f["turns"][0], f["turns"][-1], f["score"]) for f in m["flat_spans"]]
            lines.append(f"- Flat stretches (first turn, last turn, score): {flat_desc}")
        lines.append("")

    if "C-8" not in errors:
        m = measures["C-8"]
        lines.append("### C-8 hook payoff")
        lines.append("")
        lines.append(f"- Engaged threads ({m['engaged']}): {', '.join(m['engaged_ids']) or 'none'}")
        lines.append(f"- Resolved ({m['resolved']}): {', '.join(m['resolved_ids']) or 'none'}")
        lines.append(f"- Faded ({m['faded']}): {', '.join(m['faded_ids']) or 'none'}")
        lines.append(f"- Open at end of run: {m['open_at_end']}")
        lines.append("")

    return lines


# ---------------------------------------------------------------------------
# Report rendering — group
# ---------------------------------------------------------------------------


def _genre_of(run: RunData) -> str:
    pack = run.run_meta.get("pack")
    if isinstance(pack, str) and pack and pack != "unknown":
        return pack
    parts = run.run_dir.name.split("_")
    return parts[1] if len(parts) >= 3 else run.run_dir.name


def _server_of(run: RunData) -> str:
    host = run.run_meta.get("host")
    return host if isinstance(host, str) and host else "unknown"


def _model_of(run: RunData) -> str:
    model = run.run_meta.get("model")
    return model if isinstance(model, str) and model else "unknown"


def _world_cell(run: RunData) -> str:
    world_enabled = run.run_meta.get("world_enabled")
    if world_enabled is True:
        return "yes"
    if world_enabled is False:
        return "no"
    return "unknown"


def _incomplete_runs(runs: list[tuple[Path, RunData]]) -> list[str]:
    out: list[str] = []
    for run_dir, run in runs:
        events_path = run_dir / "events.jsonl"
        if not events_path.exists() or not events_path.read_text().strip():
            out.append(f"- {run_dir}: events.jsonl empty or missing")
            continue
        max_turns = run.run_meta.get("max_turns")
        if not isinstance(max_turns, int):
            out.append(f"- {run_dir}: no max_turns in run-meta.yaml; {len(run.turns)} turn events")
            continue
        if len(run.turns) < max_turns:
            out.append(f"- {run_dir}: {len(run.turns)} of {max_turns} turn events")
    return out


def _mean(values: list[Any]) -> float | None:
    nums = [v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)]
    if not nums:
        return None
    return sum(nums) / len(nums)


def _measure_value(measures: dict[str, Any], cid: str, key: str) -> Any:
    m = measures.get(cid)
    if isinstance(m, dict):
        return m.get(key)
    return None


SIDE_BY_SIDE_COLUMNS: tuple[tuple[str, str, str], ...] = (
    ("C-2", "C-2", "rate"),
    ("C-3 relief", "C-3", "relief_rate"),
    ("C-3 pushback", "C-3", "pushback_rate"),
    ("C-4", "C-4", "rate"),
    ("C-8", "C-8", "rate"),
)


def build_group_report(
    baseline_runs: list[tuple[Path, RunData, dict[str, Any]]],
    compare_runs: list[tuple[Path, RunData, dict[str, Any]]],
    all_runs: list[tuple[Path, RunData]],
    group_dirs: list[Path],
    compare_dirs: list[Path],
) -> str:
    """SCORECARD.md for the group: run table, means, side-by-side, incomplete."""
    lines: list[str] = []
    lines.append("# Scorecard — group report")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
    lines.append("")
    lines.append(f"- Baseline groups: {', '.join(str(g) for g in group_dirs) or 'none'}")
    lines.append(f"- Comparison groups: {', '.join(str(g) for g in compare_dirs) or 'none'}")
    lines.append("")
    lines.append("Every automatic measure in this report is `provisional` until compared with "
                 "the owner's ratings. C-1 is an owner-rated criterion and is not measured "
                 "automatically.")
    lines.append("")

    scored = baseline_runs + compare_runs

    # Runs table
    lines.append("## Runs")
    lines.append("")
    header = ["Run", "Genre", "Persona", "Server", "Model", "Turns", "World step",
              "C-2", "C-3 relief", "C-3 pushback", "C-4", "C-5 contradictions",
              "C-7 storms", "C-7 calms", "C-8"]
    lines.append("| " + " | ".join(header) + " |")
    lines.append("|" + "---|" * len(header))
    for run_dir, run, measures in scored:
        c2 = _measure_value(measures, "C-2", "rate")
        c3_relief = _measure_value(measures, "C-3", "relief_rate")
        c3_push = _measure_value(measures, "C-3", "pushback_rate")
        c4 = _measure_value(measures, "C-4", "rate")
        c5 = measures.get("C-5")
        c5_cell = str(c5.get("contradictions", 0)) if isinstance(c5, dict) and c5.get("checked") else "not measured"
        c7 = measures.get("C-7")
        storms_cell = str(c7.get("storms", 0)) if isinstance(c7, dict) else "not measured"
        calms_cell = str(c7.get("calms", 0)) if isinstance(c7, dict) else "not measured"
        c8 = _measure_value(measures, "C-8", "rate")
        persona = run.run_meta.get("persona") or "unknown"
        turns_cell = f"{len(run.turns)}"
        max_turns = run.run_meta.get("max_turns")
        if isinstance(max_turns, int):
            turns_cell += f"/{max_turns}"
        lines.append("| " + " | ".join([
            run_dir.name, _genre_of(run), str(persona), _server_of(run), _model_of(run),
            turns_cell, _world_cell(run),
            _fmt_rate(c2), _fmt_rate(c3_relief), _fmt_rate(c3_push), _fmt_rate(c4),
            c5_cell, storms_cell, calms_cell, _fmt_rate(c8),
        ]) + " |")
    lines.append("")

    # Means per criterion per genre (baseline runs)
    lines.append("## Means per criterion per genre (baseline runs)")
    lines.append("")
    means_header = ["Genre", "C-2 rate", "C-3 relief", "C-3 pushback", "C-4 rate",
                    "C-5 contradictions", "C-7 storms", "C-7 calms", "C-8 rate"]
    lines.append("| " + " | ".join(means_header) + " |")
    lines.append("|" + "---|" * len(means_header))
    genres = sorted({_genre_of(run) for _d, run, _m in baseline_runs})
    for genre in genres:
        genre_measures = [m for _d, run, m in baseline_runs if _genre_of(run) == genre]
        # Header order is C-2, relief, pushback, C-4, C-5, storms, calms, C-8,
        # but SIDE_BY_SIDE_COLUMNS ends with C-8 — emit its cell last so the
        # means rows align with the header (E-23: before this fix, C-8/C-5/
        # storms/calms were shifted one column left in the means table).
        cells = [genre]
        c8_cell = "not measured"
        for _label, cid, key in SIDE_BY_SIDE_COLUMNS:
            mean = _mean([_measure_value(m, cid, key) for m in genre_measures])
            cell = "not measured" if mean is None else _fmt_rate(mean)
            if cid == "C-8":
                c8_cell = cell
            else:
                cells.append(cell)
        c5_vals = [m.get("C-5", {}).get("contradictions") for m in genre_measures
                   if isinstance(m.get("C-5"), dict) and m["C-5"].get("checked")]
        cells.append(str(sum(c5_vals)) if c5_vals else "not measured")
        c7_storms = [m["C-7"].get("storms") for m in genre_measures
                     if isinstance(m.get("C-7"), dict) and isinstance(m["C-7"].get("storms"), int)]
        cells.append(str(sum(c7_storms)) if c7_storms else "not measured")
        c7_calms = [m["C-7"].get("calms") for m in genre_measures
                    if isinstance(m.get("C-7"), dict) and isinstance(m["C-7"].get("calms"), int)]
        cells.append(str(sum(c7_calms)) if c7_calms else "not measured")
        cells.append(c8_cell)
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")

    # Side-by-side (only when --compare given)
    if compare_runs:
        lines.append("## Baseline vs World-step-off (same server only)")
        lines.append("")
        header = ["Genre"]
        for label, _cid, _key in SIDE_BY_SIDE_COLUMNS:
            header += [f"{label} baseline", f"{label} comparison", f"{label} difference"]
        lines.append("| " + " | ".join(header) + " |")
        lines.append("|" + "---|" * len(header))
        all_genres = sorted({_genre_of(run) for _d, run, _m in scored})
        for genre in all_genres:
            base = [(run, m) for _d, run, m in baseline_runs if _genre_of(run) == genre]
            comp = [(run, m) for _d, run, m in compare_runs if _genre_of(run) == genre]
            if not base or not comp:
                lines.append("| " + " | ".join([genre] + [""] * (len(header) - 1)) + " |")
                continue
            base_hosts = {_server_of(run) for run, _m in base}
            comp_hosts = {_server_of(run) for run, _m in comp}
            if len(base_hosts) != 1 or len(comp_hosts) != 1 or base_hosts != comp_hosts:
                row = [genre, "baseline and comparison are on different servers"]
                row += [""] * (len(header) - len(row))
                lines.append("| " + " | ".join(row) + " |")
                continue
            cells = [genre]
            for _label, cid, key in SIDE_BY_SIDE_COLUMNS:
                b_mean = _mean([_measure_value(m, cid, key) for _r, m in base])
                c_mean = _mean([_measure_value(m, cid, key) for _r, m in comp])
                b_cell = "not measured" if b_mean is None else _fmt_rate(b_mean)
                c_cell = "not measured" if c_mean is None else _fmt_rate(c_mean)
                if b_mean is None or c_mean is None:
                    d_cell = "not measured"
                else:
                    d_cell = f"{(c_mean - b_mean) * 100:+.1f} pp"
                cells += [b_cell, c_cell, d_cell]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")

    # Incomplete runs
    lines.append("## Incomplete runs")
    lines.append("")
    incomplete = _incomplete_runs(all_runs)
    if incomplete:
        lines.extend(incomplete)
    else:
        lines.append("None — every run reached its max_turns.")
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Command
# ---------------------------------------------------------------------------


def repeated_flag_values(raw_args: list[str], name: str) -> list[str]:
    """All values of a repeated flag, read from the raw argument list."""
    values: list[str] = []
    token = f"--{name}"
    i = 0
    while i < len(raw_args):
        if raw_args[i] == token and i + 1 < len(raw_args):
            values.append(raw_args[i + 1])
            i += 2
        else:
            i += 1
    return values


def _resolve_judge_for_runs(
    runs: list[tuple[Path, dict[str, Any]]],
    host_override: str | None,
    model_override: str | None,
) -> dict[Path, tuple[str, str]]:
    """Per-run (host, model): override flag wins, else the run's own metadata.

    A run whose metadata lacks host or model needs the matching flag; without
    it, stop with an error naming the run. Never fall back to config.yaml.
    """
    resolved: dict[Path, tuple[str, str]] = {}
    missing: list[str] = []
    for run_dir, meta in runs:
        raw_host = meta.get("host")
        raw_model = meta.get("model")
        host = host_override or (raw_host if isinstance(raw_host, str) and raw_host else None)
        model = model_override or (raw_model if isinstance(raw_model, str) and raw_model else None)
        if not host or not model:
            lacking = []
            if not host:
                lacking.append("host")
            if not model:
                lacking.append("model")
            missing.append(f"{run_dir} (missing {' and '.join(lacking)})")
        resolved[run_dir] = (host or "", model or "")
    if missing:
        print("Error: scorecard needs --host and --model for runs whose run-meta.yaml lacks them:",
              file=sys.stderr)
        for entry in missing:
            print(f"  {entry}", file=sys.stderr)
        sys.exit(1)
    return resolved


def _collect_group_runs(group_dir: Path) -> list[Path]:
    """Every run directory under a group directory (events.jsonl optional)."""
    if not group_dir.is_dir():
        print(f"Error: group directory not found: {group_dir}", file=sys.stderr)
        sys.exit(1)
    return [entry for entry in sorted(group_dir.iterdir()) if entry.is_dir()]


def _has_events(run_dir: Path) -> bool:
    events_path = run_dir / "events.jsonl"
    return events_path.exists() and bool(events_path.read_text().strip())


def cmd_scorecard(flags: dict[str, str], raw_args: list[str]) -> None:
    """ev.py scorecard — per-run scorecard.md or group SCORECARD.md."""
    save_dir = flags.get("save-dir")
    host_override = flags.get("host")
    model_override = flags.get("model")
    group_dirs = [Path(g) for g in repeated_flag_values(raw_args, "group")]
    compare_dirs = [Path(c) for c in repeated_flag_values(raw_args, "compare")]

    usage = ("Usage: ev.py scorecard --save-dir DIR [--host URL] [--model NAME]\n"
             "       ev.py scorecard --group DIR [--group DIR ...] "
             "[--compare DIR [--compare DIR ...]] [--host URL] [--model NAME]")

    if not save_dir and not group_dirs:
        print(usage, file=sys.stderr)
        sys.exit(1)

    if save_dir and (group_dirs or compare_dirs):
        print(f"Error: --save-dir cannot be combined with --group/--compare.\n{usage}",
              file=sys.stderr)
        sys.exit(1)

    if save_dir:
        run_dir = Path(save_dir)
        if not run_dir.is_dir():
            print(f"Error: run directory not found: {run_dir}", file=sys.stderr)
            sys.exit(1)
        run = load_run(run_dir)
        resolved = _resolve_judge_for_runs([(run_dir, run.run_meta)], host_override, model_override)
        host, model = resolved[run_dir]
        judge = make_judge(host, model)
        measures, errors = compute_measures(run, judge)
        report = build_run_report(run, measures, errors, host, model)
        out_path = run_dir / "scorecard.md"
        out_path.write_text(report)
        print(f"Wrote {out_path}")
        return

    # Group mode
    baseline_all: list[Path] = []
    for group_dir in group_dirs:
        baseline_all.extend(_collect_group_runs(group_dir))
    compare_all: list[Path] = []
    for compare_dir in compare_dirs:
        compare_all.extend(_collect_group_runs(compare_dir))

    baseline_runs = [(d, load_run(d)) for d in baseline_all if _has_events(d)]
    compare_runs = [(d, load_run(d)) for d in compare_all if _has_events(d)]
    all_runs = [(d, load_run(d)) for d in baseline_all + compare_all]

    if not baseline_runs:
        print("Error: no run directories with a non-empty events.jsonl found under the given "
              "group directories.", file=sys.stderr)
        sys.exit(1)

    resolved = _resolve_judge_for_runs(
        [(d, run.run_meta) for d, run in all_runs], host_override, model_override,
    )

    hosts = {host for host, _model in resolved.values()}
    models = {model for _host, model in resolved.values()}
    if len(hosts) > 1 or len(models) > 1:
        print(f"Note: this invocation covers servers {sorted(hosts)} and models {sorted(models)}; "
              "each run is judged by the server and model recorded in its own run-meta.yaml.",
              file=sys.stderr)

    judges: dict[tuple[str, str], LLMJudge] = {}

    def judge_for(run_dir: Path) -> LLMJudge:
        host, model = resolved[run_dir]
        if (host, model) not in judges:
            judges[(host, model)] = make_judge(host, model)
        return judges[(host, model)]

    # Per-run reports for the --group runs with a non-empty events.jsonl
    scored_baseline: list[tuple[Path, RunData, dict[str, Any]]] = []
    for run_dir, run in baseline_runs:
        judge = judge_for(run_dir)
        host, model = resolved[run_dir]
        measures, errors = compute_measures(run, judge)
        report = build_run_report(run, measures, errors, host, model)
        out_path = run_dir / "scorecard.md"
        out_path.write_text(report)
        scored_baseline.append((run_dir, run, measures))
        print(f"Wrote {out_path}")

    scored_compare: list[tuple[Path, RunData, dict[str, Any]]] = []
    for run_dir, run in compare_runs:
        judge = judge_for(run_dir)
        measures, _errors = compute_measures(run, judge)
        scored_compare.append((run_dir, run, measures))

    first_group = group_dirs[0]
    group_report = build_group_report(
        scored_baseline, scored_compare, all_runs, group_dirs, compare_dirs,
    )
    out_path = first_group / "SCORECARD.md"
    out_path.write_text(group_report)
    print(f"Wrote {out_path}")
