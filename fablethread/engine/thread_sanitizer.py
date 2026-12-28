"""Thread sanitizer: periodically reviews arc/thread state and applies corrections."""

from __future__ import annotations

import asyncio
import json
import logging
import re
from pathlib import Path
from typing import Any

from jinja2 import Environment

from fablethread.engine.config import EngineConfig, _build_jinja_env, _find_json
from fablethread.llm_client import chat_with_config as llm_chat
from fablethread.models import (
    ArcThread,
    LongTermObjective,
    ProgressEntry,
    SanitizedWorldStateFact,
    ThreadResolution,
    ThreadUpdate,
    WorldState,
)
from fablethread.state.chronicle import append_event, load_last_narration

_log = logging.getLogger(__name__)


async def sanitize_threads(
    save_dir: Path,
    state: WorldState,
    config: EngineConfig,
    trace_id: str = "",
) -> tuple[WorldState, bool]:
    """Run thread sanitization if current turn triggers it.

    Returns:
        (state, sanitize_ran) — sanitize_ran is True when any thread
        changes were applied.
    """
    try:
        return await _sanitize_threads_impl(save_dir, state, config, trace_id)
    except Exception as exc:
        _log.warning("thread_sanitizer: unexpected error, skipping sanitization: %s", exc)
        return state, False


async def _sanitize_threads_impl(
    save_dir: Path,
    state: WorldState,
    config: EngineConfig,
    trace_id: str = "",
) -> tuple[WorldState, bool]:
    """Core sanitization logic (wrapped by sanitize_threads for exception safety)."""
    if config.sanitize_every <= 0:
        return state, False

    current_turn = state.meta.turn
    if current_turn == 0:
        _log.debug("thread_sanitizer: skipping turn %d", current_turn)
        return state, False

    if current_turn % config.sanitize_every != 0:
        return state, False

    recent_turns = load_last_narration(save_dir, 5)
    prior_history = list(state.meta.prior_history or [])
    turn_no = state.meta.turn

    env = _build_jinja_env(str(Path(__file__).parent.parent / "prompts"))
    messages = _build_messages(env, state, recent_turns, prior_history, turn_no, current_turn, sanitize_every=config.sanitize_every)

    t_sanitize = asyncio.get_running_loop().time()
    try:
        resp = await llm_chat(
            config,
            messages,
            temperature=config.sanitize_temperature,
            timeout=float(config.request_timeout_s),
            num_ctx=config.num_ctx,
            enable_thinking=False,
            reasoning_effort="none",
            thinking_budget=0,
        )
        response_text = resp.content
    except Exception as exc:
        _log.warning("thread_sanitizer: LLM call failed, skipping: %s", exc)
        return state, False

    parsed = _parse_response(response_text)
    if not parsed:
        _log.warning(
            "thread_sanitizer: LLM returned empty/invalid response at turn %d, skipping",
            current_turn,
        )
        return state, False

    state, changes_made, changes_detail = _apply_sanitization(state, parsed, current_turn)

    if not changes_made:
        _log.warning(
            "thread_sanitizer: LLM returned no changes at turn %d, skipping",
            current_turn,
        )
        return state, False

    elapsed_ms = (asyncio.get_running_loop().time() - t_sanitize) * 1000
    usage = resp.usage

    cd = changes_detail
    record = {
        "kind": "sanitizer",
        "turn": current_turn,
        "trace_id": trace_id,
        "ms": round(elapsed_ms, 1),
        "tokens_in": int(usage.get("prompt_tokens", 0)),
        "tokens_out": int(usage.get("completion_tokens", 0)),
        "threads_updated": list(cd.get("updated_ids") or []),
        "threads_resolved": list(cd.get("resolved_ids") or []),
        "goal_changed": cd.get("goal_before") != cd.get("goal_after"),
        "changes_detail": {
            "updated": dict(cd.get("updates_dict") or {}),
            "resolved": [dict(r) for r in cd.get("resolved_list") or []],
            "added": [dict(t) for t in cd.get("added_list") or []],
            "goal": {
                "before": cd.get("goal_before"),
                "after": cd.get("goal_after"),
            },
        },
    }

    try:
        append_event(save_dir, record)
    except Exception as exc:
        _log.warning("thread_sanitizer: failed to write event record: %s", exc)

    return state, True


def _build_messages(
    env: Environment,
    state: WorldState,
    recent_turns: list[dict[str, Any]],
    prior_history: list[str],
    turn_no: int,
    current_turn: int,
    sanitize_every: int = 1,
) -> list[dict[str, str]]:
    """Build system + user messages for the sanitizer LLM call."""
    arc = state.long_term_objective

    system_prompt = env.get_template("sanitize_thread.j2").render()

    long_term_objective = arc.long_term_objective or ""
    resolution = arc.resolution
    threads = [{**t.model_dump(), "last_updated_turn": t.last_updated_turn, "progress": [p.text for p in (t.major_updates or [])]} for t in (arc.threads or [])]
    completed_threads = [{**ct.model_dump(), "last_updated_turn": ct.last_updated_turn, "progress": [p.text for p in (ct.major_updates or [])], "resolved_turn": ct.resolved_turn} for ct in (arc.completed_threads or [])]
    # TTL pass: drop candidates older than sanitize_every * 2 turns
    # Prevents accumulation when sanitizer is disabled or skipped
    raw_candidates = list(state.world_state_candidates or [])
    ttl_cutoff = current_turn - (sanitize_every * 2)
    world_state_candidates = [c for c in raw_candidates if c.get("resolved_turn", 0) >= ttl_cutoff]
    current_world_state = list(state.scene.world_state)

    user_prompt = env.get_template("sanitize_thread.j2").render(
        long_term_objective=long_term_objective,
        resolution=resolution,
        threads=threads,
        completed_threads=completed_threads,
        turn_no=turn_no,
        recent_turns=recent_turns,
        prior_history=prior_history,
        world_state_candidates=world_state_candidates,
        current_world_state=current_world_state,
        current_turn=current_turn,
    )

    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]


def _parse_response(response_text: str) -> dict[str, Any] | None:
    """Extract and validate JSON from LLM response.

    Looks for <sanitize>...</sanitize> tags first, then falls back to
    brace matching via _find_json. Validates sub-objects against existing
    Pydantic models (ThreadUpdate, ThreadResolution, ArcThread).
    Skips entries with unknown thread IDs.
    """
    text = response_text.strip()

    # Try extracting from <sanitize> tags first
    sanitize_match = re.search(
        r"<sanitize>(.*?)</sanitize>", text, re.DOTALL
    )
    if sanitize_match:
        inner = sanitize_match.group(1).strip()
        parsed = _try_parse_json(inner)
        if parsed is not None:
            return _validate_parsed(parsed)

    # Fallback to general JSON extraction (handles markdown blocks, brace matching)
    parsed = _find_json(text)
    if parsed is not None:
        return _validate_parsed(parsed)

    _log.warning("thread_sanitizer: could not extract JSON from LLM response")
    return None


def _try_parse_json(text: str) -> dict[str, Any] | None:
    """Try parsing text as a JSON dict."""
    try:
        result = json.loads(text)
        if isinstance(result, dict):
            return result
    except (json.JSONDecodeError, ValueError):
        _log.debug("JSON parse failed for sanitization data")
    return None


def _validate_parsed(raw: dict[str, Any]) -> dict[str, Any] | None:
    """Validate parsed JSON against expected schema.

    Validates sub-objects using existing Pydantic models. Skips entries
    with unknown thread IDs (logs warning). Returns validated dict or None.
    """
    if not isinstance(raw, dict):
        return None

    result: dict[str, Any] = {}

    # goal_update — optional, must have long_term_objective if present
    gu = raw.get("goal_update")
    if gu is not None:
        if isinstance(gu, dict) and gu.get("long_term_objective"):
            result["goal_update"] = {
                "long_term_objective": str(gu["long_term_objective"]),
            }

    # thread_updates — validate each against ThreadUpdate model (with progress coercion)
    tu_list = raw.get("thread_updates", [])
    validated_tus: list[dict[str, Any]] = []
    for _tu in tu_list or []:
        if not isinstance(_tu, dict):
            continue
        try:
            tu_copy = dict(_tu)
            prog = tu_copy.get("progress")
            if prog is not None and isinstance(prog, list):
                tu_copy["progress"] = str(prog[0]) if prog else None

            # Coerce unknown major_update_signal values to "advancement"
            pk = tu_copy.get("major_update_signal")
            if pk is not None and pk not in ("advancement", "setback"):
                tu_copy["major_update_signal"] = "advancement"

            # Coerce unknown urgency values to "normal"
            urg = tu_copy.get("urgency")
            if urg is not None and urg not in ("background", "normal", "urgent"):
                tu_copy["urgency"] = "normal"

            # Coerce unknown type values to None (omitted from output)
            tp = tu_copy.get("type")
            if tp is not None and tp not in ("threat", "opportunity", "complication", "revelation"):
                tu_copy["type"] = None

            validated_tu = ThreadUpdate.model_validate(tu_copy)
            result_dict = validated_tu.model_dump(exclude_none=True)
            # Re-add original progress array for apply phase (we need full replacement list)
            if isinstance(prog, list):
                result_dict["progress"] = [str(p) for p in prog]

            validated_tus.append(result_dict)
        except Exception as exc:
            _log.warning("thread_sanitizer: skipping invalid thread_update %s: %s", _tu.get("id"), exc, exc_info=True)

    if validated_tus:
        result["thread_updates"] = validated_tus

    # resolved_threads — validate against ThreadResolution model
    rt_list = raw.get("resolved_threads", [])
    validated_rts: list[dict[str, Any]] = []
    for _rt in rt_list or []:
        if not isinstance(_rt, dict):
            continue
        try:
            rt_copy = dict(_rt)
            # Coerce unknown resolution_state values to "resolved"
            rs = rt_copy.get("resolution_state")
            if rs is not None and rs not in ("resolved", "failed", "abandoned"):
                rt_copy["resolution_state"] = "resolved"
            validated_rt = ThreadResolution.model_validate(rt_copy)
            validated_rts.append(validated_rt.model_dump())
        except Exception as exc:
            _log.warning("thread_sanitizer: skipping invalid resolved_thread %s: %s", _rt.get("id"), exc, exc_info=True)

    if validated_rts:
        result["resolved_threads"] = validated_rts

    # _checklist — must be dict[str, str]
    checklist = raw.get("_checklist")
    if isinstance(checklist, dict):
        result["_checklist"] = {k: str(v) for k, v in checklist.items() if isinstance(k, str)}

    # world_state — complete replacement list, validate each entry against SanitizedWorldStateFact
    ws_list = raw.get("world_state", [])
    validated_ws: list[dict[str, Any]] = []
    for _ws in ws_list or []:
        if not isinstance(_ws, dict):
            continue
        try:
            ws_copy = dict(_ws)
            # Coerce unknown tier values to "global"
            tier = ws_copy.get("tier")
            if tier is not None and tier not in ("global", "local"):
                ws_copy["tier"] = "global"
            # Coerce unknown valence values to "neutral"
            valence = ws_copy.get("valence")
            if valence is not None and valence not in ("threat", "complication", "neutral", "boon"):
                ws_copy["valence"] = "neutral"
            validated_ws_fact = SanitizedWorldStateFact.model_validate(ws_copy)
            validated_ws.append(validated_ws_fact.model_dump(exclude_none=True))
        except Exception as exc:
            _log.warning("thread_sanitizer: skipping invalid world_state entry %s: %s", _ws.get("id"), exc, exc_info=True)

    if validated_ws:
        result["world_state"] = validated_ws

    return result


def _apply_sanitization(
    state: WorldState,
    parsed: dict[str, Any],
    current_turn: int,
    ) -> tuple[WorldState, bool, dict[str, Any]]:
    """Apply sanitization changes to arc state.

    1. goal_update: replace long_term_objective if non-null
    2. thread_updates: find by ID in threads[], apply non-null fields
    3. resolved_threads: move from threads[] to completed_threads[]
    Returns (state, has_changes, changes_detail).
    """
    arc = state.long_term_objective

    changes_detail: dict[str, Any] = {
        "updated": {},
        "updated_ids": [],
        "updates_dict": {},
        "resolved": [],
        "resolved_ids": [],
        "resolved_list": [],
        "added": [],
        "added_list": [],
        "goal": {"before": None, "after": None},
        "goal_before": None,
        "goal_after": None,
    }
    updated_ids: list[str] = []
    resolved_ids: list[str] = []

    # 1. goal_update
    gu = parsed.get("goal_update")
    if gu and isinstance(gu, dict) and gu.get("long_term_objective"):
        new_goal = str(gu["long_term_objective"])
        if new_goal != arc.long_term_objective:
            changes_detail["goal_before"] = changes_detail["goal"]["before"] = arc.long_term_objective or None
            changes_detail["goal_after"] = changes_detail["goal"]["after"] = new_goal
            arc = arc.model_copy(update={"long_term_objective": new_goal})

    # Build lookup maps for thread resolution by ID
    threads_by_id: dict[str, int] = {}
    for i, t in enumerate(arc.threads):
        threads_by_id[t.id] = i

    # 2. thread_updates — only apply to active (non-resolved) threads
    for _tu in parsed.get("thread_updates") or []:
        tid = _tu.get("id", "")
        if not tid:
            continue

        found_idx = threads_by_id.get(tid)
        if found_idx is None:
            _log.warning(
                "thread_sanitizer: thread_update references unknown id=%s — skipping",
                tid,
            )
            continue

        updates_dict: dict[str, Any] = {}
        delta: dict[str, Any] = {"fields": [], "progress": None}

        for field in ("dormant", "urgency", "type"):
            val = _tu.get(field)
            if val is not None and val != getattr(arc.threads[found_idx], field):
                updates_dict[field] = val
                delta["fields"].append({
                    "field": field,
                    "before": getattr(arc.threads[found_idx], field),
                    "after": val,
                })

        # Progress: full replacement list from LLM (array of strings)
        # Only record if the list actually differs from current state to avoid
        # duplicate-progress entries wasting output tokens in diffs.
        prog_list = _tu.get("progress")
        if isinstance(prog_list, list) and prog_list:
            kind = _tu.get("major_update_signal", "advancement") or "advancement"
            old_progress = [p.text for p in arc.threads[found_idx].major_updates]
            if prog_list != old_progress:
                new_entries = [ProgressEntry(text=str(p), kind=kind) for p in prog_list]
                updates_dict["major_updates"] = new_entries
                delta["progress"] = {
                    "before": old_progress,
                    "after": prog_list,
                }

        # Enforce invariant: dormant threads cannot be urgent
        if updates_dict.get("dormant") is True:
            final_urgency = updates_dict.get("urgency", getattr(arc.threads[found_idx], "urgency", "normal"))
            if final_urgency == "urgent":
                updates_dict["urgency"] = "background"
                updates_dict["urgency_set_turn"] = current_turn

        if updates_dict:
            arc = arc.model_copy(update={"threads": [
                t.model_copy(update=updates_dict) if i == found_idx else t
                for i, t in enumerate(arc.threads)
            ]})
            updated_ids.append(tid)
            changes_detail["updated"][tid] = delta

    changes_detail["updated_ids"] = updated_ids
    changes_detail["updates_dict"] = changes_detail["updated"]

    # 3. resolved_threads — move from threads[] to completed_threads[]
    for _rt in parsed.get("resolved_threads") or []:
        tid = _rt.get("id", "")
        if not tid:
            continue

        found_idx = threads_by_id.get(tid)
        if found_idx is None:
            _log.warning(
                "thread_sanitizer: resolved_thread references unknown id=%s — skipping",
                tid,
            )
            continue

        thread = arc.threads[found_idx]
        resolution_state = _rt.get("resolution_state", "resolved")
        outcome = str(_rt.get("outcome", ""))

        completed_entry = ArcThread(
            **{**thread.model_dump(), "dormant": True, "resolution_state": resolution_state,
               "outcome": outcome, "resolved_turn": current_turn},
        )

        # Remove from threads[], add to completed_threads[] (dedup by id)
        new_threads = [t for t in arc.threads if t.id != tid]
        existing_completed_idx: int | None = None
        for i, ct in enumerate(arc.completed_threads):
            if ct.id == tid:
                existing_completed_idx = i
                break

        if existing_completed_idx is not None:
            new_completed = list(arc.completed_threads)
            new_completed[existing_completed_idx] = completed_entry
        else:
            new_completed = list(arc.completed_threads) + [completed_entry]

        arc = arc.model_copy(update={"threads": new_threads, "completed_threads": new_completed})

        resolved_ids.append(tid)
        entry = {"id": tid, "resolution_state": resolution_state, "outcome": outcome}
        changes_detail["resolved"].append(entry)

    changes_detail["resolved_ids"] = resolved_ids
    changes_detail["resolved_list"] = changes_detail["resolved"]

    # Set last_thread_created_turn if any threads were added
    if changes_detail["added"] and arc.threads:
        arc = arc.model_copy(update={"last_thread_created_turn": current_turn})

    # 6. world_state — atomic swap: replace entire world_state array
    new_world_state = parsed.get("world_state")
    if new_world_state is not None:
        state = state.set_world_state(
            [SanitizedWorldStateFact(**ws).model_dump(exclude_none=True) for ws in new_world_state]
        )
        state = state.model_copy(update={"world_state_candidates": []})

    # Write back mutated arc (only if something changed)
    has_changes = bool(updated_ids or resolved_ids or changes_detail["goal"]["before"] != changes_detail["goal"]["after"])

    if has_changes:
        state = state.model_copy(update={"long_term_objective": arc})

    return state, has_changes, changes_detail


def _dump_arc(arc: LongTermObjective) -> dict[str, Any]:
    """Dump LongTermObjective to plain dict."""
    return {**arc.model_dump(exclude={"threads", "completed_threads"})}
