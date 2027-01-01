"""Play command: single-turn, interactive, and LLM modes.

In LLM mode, the PC receives context each turn:
- Inventory (item names)
- Arc goal (from state.long_term_objective)
- Recent turns (last 2-3 actions + outcome summaries)
- Latest narrative prose
- "What do you do?" prompt

The recent turns section gives the PC memory of past actions and outcomes,
enabling it to avoid repeating failed approaches and make informed decisions.
"""

from __future__ import annotations

import asyncio
import logging
import os
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from fablethread.engine.config import EngineConfig, build_engine_config
from fablethread.engine.seed import narrate_seed, prepare_seed
from fablethread.engine.turn import run_turn
from fablethread.errors import LlmcError, LlmcTimeout
from fablethread.ev.persona import resolve_persona
from fablethread.ev.session_config import load_session_config, resolve_auto_report
from fablethread.models import TurnResult, WorldState, load_config
from fablethread.pack import list_packs, load_pack
from fablethread.state.io import default_world_state, init_save_dir, load_state

_log = logging.getLogger(__name__)

EV_SAVES_DIR = Path("evals/runs")

_play_loop: asyncio.AbstractEventLoop | None = None


def _get_play_loop() -> asyncio.AbstractEventLoop:
    global _play_loop
    if _play_loop is None or _play_loop.is_closed():
        _play_loop = asyncio.new_event_loop()
    return _play_loop


def play_turn(
    input_text: str,
    state: WorldState,
    config: EngineConfig,
    save_dir: Path,
    *,
    pack_name_locales: list[dict[str, Any]] | None = None,
    pack_narrator_rules: list[str] | None = None,
    pack_world_rules: list[str] | None = None,
    pack_factions: list[dict[str, str]] | None = None,
    pack_use_male_only_names: bool = False,
) -> dict[str, Any]:
    loop = _get_play_loop()
    coro = _run_turn_async(
        input_text, state, config, save_dir,
        pack_name_locales=pack_name_locales,
        pack_narrator_rules=pack_narrator_rules,
        pack_world_rules=pack_world_rules,
        pack_factions=pack_factions,
        pack_use_male_only_names=pack_use_male_only_names,
    )
    return loop.run_until_complete(coro)


async def _run_turn_async(
    input_text: str,
    state: WorldState,
    config: EngineConfig,
    save_dir: Path,
    *,
    pack_name_locales: list[dict[str, Any]] | None = None,
    pack_narrator_rules: list[str] | None = None,
    pack_world_rules: list[str] | None = None,
    pack_factions: list[dict[str, str]] | None = None,
    pack_use_male_only_names: bool = False,
) -> dict[str, Any]:
    if not (save_dir / "state.yaml").exists():
        init_save_dir(save_dir, state)

    narrative_chunks: list[str] = []
    turn_result: TurnResult | None = None
    t0 = time.monotonic()

    try:
        async for kind, payload in run_turn(
            save_dir=save_dir,
            user_input=input_text,
            config=config,
            pack_name_locales=pack_name_locales or [],
            pack_narrator_rules=pack_narrator_rules or [],
            pack_world_rules=pack_world_rules or [],
            pack_factions=pack_factions or [],
            pack_use_male_only_names=pack_use_male_only_names,
        ):
            if kind == "token":
                narrative_chunks.append(payload)
            elif kind == "complete":
                turn_result = payload
    except LlmcTimeout as exc:
        state_after = load_state(save_dir)
        return _build_error_output(
            state_after, [{"kind": "timeout", "message": str(exc)}], t0, narrative_chunks,
        )
    except LlmcError as exc:
        state_after = load_state(save_dir)
        return _build_error_output(
            state_after, [{"kind": "llmc_error", "message": str(exc)}], t0, narrative_chunks,
        )
    except Exception as exc:
        state_after = load_state(save_dir)
        return _build_error_output(
            state_after, [{"kind": "internal_error", "message": f"{type(exc).__name__}: {exc}"}], t0, narrative_chunks,
        )

    elapsed_ms = (time.monotonic() - t0) * 1000
    state_after = load_state(save_dir)

    if turn_result is None:
        return _build_error_output(
            state_after, [{"kind": "internal_error", "message": "Turn completed with no result"}], t0, narrative_chunks,
        )

    ruling = turn_result.ruling or {}

    scene = {
        "tags": list(state_after.scene.tags),
        "session_name": state_after.meta.session_name,
        "id": state_after.location.id,
    }

    metrics = turn_result.metrics or {}
    ruling_metrics = metrics.get("ruling", {})
    narrate_metrics = metrics.get("narrate", {})
    extract_metrics = metrics.get("extract", {})
    tokens_in = ruling_metrics.get("tokens_in", 0) + narrate_metrics.get("tokens_in", 0) + extract_metrics.get("tokens_in", 0)
    tokens_out = ruling_metrics.get("tokens_out", 0) + narrate_metrics.get("tokens_out", 0) + extract_metrics.get("tokens_out", 0)

    return {
        "turn": turn_result.turn,
        "trace_id": turn_result.trace_id,
        "ruling": ruling,
        "narrative": turn_result.narrative,
        "actions": turn_result.actions,
        "scene": scene,
        "applied": turn_result.applied,
        "errors": turn_result.errors or [],
        "tokens_in": tokens_in,
        "tokens_out": tokens_out,
        "ms": round(elapsed_ms, 1),
        "outcome_summary": turn_result.outcome_summary,
    }


def _build_error_output(state: WorldState, errors: list[dict[str, Any]], t0: float, narrative_chunks: list[str]) -> dict[str, Any]:
    elapsed_ms = (time.monotonic() - t0) * 1000
    narrative = "".join(narrative_chunks) if narrative_chunks else "*An error occurred...*"
    return {
        "turn": state.meta.turn,
        "trace_id": "",
        "ruling": {},
        "narrative": narrative,
        "actions": [],
        "scene": {
            "tags": list(state.scene.tags),
            "session_name": state.meta.session_name,
            "id": state.location.id,
        },
        "applied": {},
        "errors": errors,
        "tokens_in": 0,
        "tokens_out": 0,
        "ms": round(elapsed_ms, 1),
    }


def format_play_output(result: dict[str, Any]) -> str:
    lines = []
    lines.append(f"Turn {result['turn']}  |  trace: {result['trace_id']}")
    lines.append("-" * 54)

    ruling = result.get("ruling", {})
    if ruling.get("intent_verb"):
        skill = ruling.get("skill", "?")
        diff = ruling.get("difficulty", "?")
        band = ruling.get("band", "?")
        lines.append(f"Ruling:    {ruling.get('intent_verb', '?').upper()} (skill: {skill}, diff: {diff})")
        if ruling.get("rolled"):
            dice = ruling.get("dice", "?")
            lines.append(f"           Roll: {dice} -> Band: {band}")

    narrative = result.get("narrative", "")
    lines.append(f"Narrative: \"{narrative[:60]}{'...' if len(narrative) > 60 else ''}\" ({len(narrative)} chars)")
    lines.append("")

    actions = result.get("actions", [])
    lines.append(f"Actions:   {', '.join(actions) if actions else 'none'}")

    scene = result.get("scene", {})
    scene_session_name = scene.get("session_name", "")
    scene_id = scene.get("id", "")
    scene_parts = [s for s in [scene_id, scene_session_name] if s]
    lines.append(f"Scene:     {', '.join(scene_parts) if scene_parts else 'unknown'}")

    applied = result.get("applied", {})
    if applied:
        lines.append("")
        lines.append("Deltas:")
        for k, v in applied.items():
            if isinstance(v, list) and v:
                for item in v:
                    if isinstance(item, dict):
                        item_id = item.get("id", item.get("name", ""))
                        item_name = item.get("name", "")
                        label = f"{item_id}: {item_name}" if item_name else item_id
                        lines.append(f"  {k}: {label}")
                    else:
                        lines.append(f"  {k}: {item}")
            elif isinstance(v, dict) and v:
                for sk, sv in v.items():
                    lines.append(f"  {k}: {sk} -> {sv}")
            elif v:
                lines.append(f"  {k}: {v}")

    errors = result.get("errors", [])
    lines.append("")
    if errors:
        lines.append("Errors:")
        for err in errors:
            lines.append(f"  - {err.get('kind', 'unknown')}: {err.get('message', '')}")
    else:
        lines.append("Errors:    none")

    ti = result.get("tokens_in", 0)
    to = result.get("tokens_out", 0)
    ms = result.get("ms", 0)
    lines.append(f"Tokens:    in={ti}  out={to}  ms={ms}")

    return "\n".join(lines)


def format_error_output(result: dict[str, Any]) -> str:
    lines = []
    lines.append(f"Turn {result['turn']}  |  trace: {result['trace_id']}")
    lines.append("-" * 54)
    lines.append("Errors:")
    for err in result.get("errors", []):
        lines.append(f"  - {err.get('kind', 'unknown')}: {err.get('message', '')}")
    narrative = result.get("narrative", "")
    lines.append(f"  - Fallback narrative: \"{narrative[:60]}{'...' if len(narrative) > 60 else ''}\"")
    lines.append("")
    ti = result.get("tokens_in", 0)
    to = result.get("tokens_out", 0)
    ms = result.get("ms", 0)
    lines.append(f"Tokens:    in={ti}  out={to}  ms={ms}")
    return "\n".join(lines)


def _ensure_seed_generated(
    save_dir: Path,
    pack_id: str | None,
    config: EngineConfig,
    *,
    packs_dir: Path | None = None,
) -> WorldState:
    if pack_id is None:
        return load_state(save_dir)

    packs_dir = packs_dir or Path("packs")
    p = load_pack(pack_id, packs_dir)
    if p.scenario is not None:
        loop = _get_play_loop()
        partial, pool_selection = loop.run_until_complete(
            prepare_seed(p, config, template_dir=str(Path(__file__).parent.parent / "prompts")),
        )
        narrate_fields = loop.run_until_complete(
            narrate_seed(
                partial.seed_state,
                config,
                pack=p,
                template_dir=str(Path(__file__).parent.parent / "prompts"),
                pool_selection=partial.pool_selection,
            ),
        )
        # Assemble final SeedEnvelope
        from fablethread.pack import SeedEnvelope
        final_envelope = SeedEnvelope(
            seed_state=partial.seed_state,
            opening_narrative=narrate_fields["opening_narrative"],
            actions=narrate_fields["actions"],
            outcome_summary=narrate_fields["outcome_summary"],
            arc=partial.seed_state.long_term_objective,
            arc_origin=partial.seed_state.arc_origin,
        )
        seed_dict = final_envelope.seed_state.model_dump(mode="json")
        seed_dict.setdefault("meta", {})["setting_pack"] = pack_id
        seed_dict.setdefault("meta", {})["pack_source"] = pack_id
        if final_envelope.opening_narrative:
            seed_dict.setdefault("seed_meta", {})["opening"] = final_envelope.opening_narrative
        if final_envelope.actions or final_envelope.outcome_summary:
            seed_dict["seed_meta"] = {
                "actions": final_envelope.actions or [],
                "outcome_summary": final_envelope.outcome_summary or "",
            }
        if p.scenario and p.scenario.pc_situation_schema:
            seed_dict["pc_situation_schema"] = [
                {"key": s.key, "description": s.description, "required": s.required, "persist": s.persist}
                for s in p.scenario.pc_situation_schema
            ]
        init_save_dir(save_dir, WorldState.from_dict(seed_dict), opening=final_envelope.opening_narrative)

    return load_state(save_dir)


def _get_git_info() -> dict[str, str | bool]:
    """Return git tag, sha, branch, and dirty flag. All fields default to 'no-repo'."""
    import subprocess
    info: dict[str, str | bool] = {
        "git_tag": "no-repo",
        "git_sha": "no-repo",
        "git_branch": "no-repo",
        "git_dirty": True,
    }
    try:
        info["git_sha"] = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], stderr=subprocess.DEVNULL, text=True
        ).strip()
        info["git_branch"] = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], stderr=subprocess.DEVNULL, text=True
        ).strip()
        info["git_tag"] = subprocess.check_output(
            ["git", "describe", "--tags", "--always"], stderr=subprocess.DEVNULL, text=True
        ).strip()
        info["git_dirty"] = bool(subprocess.check_output(
            ["git", "status", "--porcelain"], stderr=subprocess.DEVNULL, text=True
        ).strip())
    except (subprocess.SubprocessError, FileNotFoundError):
        pass
    return info


def _write_run_meta(
    session_dir: Path,
    pack: str | None,
    max_turns: int,
    *,
    persona: str = "",
    model: str = "",
    host: str = "",
    world_enabled: bool = True,
    flags: list[str] | None = None,
) -> None:
    """Write run-meta.yaml into the session directory."""
    import yaml
    git = _get_git_info()
    meta = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "git_sha": git["git_sha"],
        "git_branch": git["git_branch"],
        "git_tag": git["git_tag"],
        "git_dirty": git["git_dirty"],
        "pack": pack or "unknown",
        "persona": persona,
        "model": model,
        "host": host,
        "world_enabled": world_enabled,
        "flags": flags or [],
        "max_turns": max_turns,
        "actual_turns": None,
        "duration_ms": None,
        "pass_rate": None,
    }
    meta_path = session_dir / "run-meta.yaml"
    with open(meta_path, "w") as f:
        yaml.dump(meta, f, default_flow_style=False, sort_keys=False)


def _finalize_run_meta(session_dir: Path, actual_turns: int, duration_ms: float) -> None:
    """Fill in actual_turns and duration_ms in an existing run-meta.yaml."""
    import yaml
    meta_path = session_dir / "run-meta.yaml"
    if not meta_path.exists():
        return
    with open(meta_path) as f:
        meta = yaml.safe_load(f) or {}
    meta["actual_turns"] = actual_turns
    meta["duration_ms"] = round(duration_ms)
    with open(meta_path, "w") as f:
        yaml.dump(meta, f, default_flow_style=False, sort_keys=False)


def _create_play_session(
    pack: str | None = None,
    packs_dir: Path | None = None,
    max_turns: int = 20,
    group_suffix: str = "",
    *,
    persona: str = "",
    model: str = "",
    host: str = "",
    world_enabled: bool = True,
    flags: list[str] | None = None,
) -> Path:
    now = datetime.now()

    # Build grouping dir: YYYY-MM-DD_{tag}_{sha8}[-group-suffix]
    git = _get_git_info()
    tag = str(git["git_tag"])
    sha = str(git["git_sha"])
    group_name = now.strftime("%Y-%m-%d") + f"_{tag}_{sha}" + group_suffix

    # Build run dir: HHMM_{pack}_{max_turns}t
    pack_label = pack or "unknown"
    run_name = now.strftime("%H%M") + f"_{pack_label}_{max_turns}t"

    group_dir = EV_SAVES_DIR / group_name
    session_dir = group_dir / run_name
    session_dir.mkdir(parents=True, exist_ok=True)

    if pack:
        init_save_dir(session_dir, default_world_state())
    else:
        init_save_dir(session_dir, default_world_state())

    _write_run_meta(
        session_dir, pack, max_turns,
        persona=persona, model=model, host=host,
        world_enabled=world_enabled, flags=flags,
    )

    latest_link = EV_SAVES_DIR / "latest"
    relative_target = str(Path(group_name) / run_name)
    # Atomic replace: two runs on different servers may create their session
    # dirs at the same instant (the design allows two servers to run at once),
    # and a check-then-symlink raced into FileExistsError on 2027-01-01
    # (allied-ww2 run 2 crashed while the Mac queue started noir-1930s).
    # rename(2) behind os.replace is atomic, so concurrent creators can never
    # crash each other; last writer wins, which is the intended semantics.
    tmp_link = latest_link.with_name(f".latest.tmp.{os.getpid()}")
    tmp_link.symlink_to(relative_target)
    os.replace(tmp_link, latest_link)

    return session_dir


def _build_play_config(flags: dict[str, str], session_config: dict[str, Any] | None = None) -> EngineConfig:
    raw_cfg = load_config()

    # Model precedence: CLI flag > session config > hardcoded
    if "model" in flags:
        raw_cfg.setdefault("llm", {})["model"] = flags["model"]
    elif session_config is not None and "model" in session_config:
        raw_cfg.setdefault("llm", {})["model"] = str(session_config["model"])

    if "temp" in flags:
        temp = float(flags["temp"])
        for section in ("ruling", "extract", "narrate"):
            raw_cfg.setdefault("llm", {}).setdefault(section, {})["temperature"] = temp
    elif session_config is not None and "temp" in session_config:
        temp = float(session_config["temp"])
        for section in ("ruling", "extract", "narrate"):
            raw_cfg.setdefault("llm", {}).setdefault(section, {})["temperature"] = temp

    if "host" in flags:
        raw_cfg.setdefault("llm", {})["host"] = flags["host"]

    config = build_engine_config(raw_cfg)

    if "no-sanitize" in flags:
        config.sanitize_every = 0
    elif session_config is not None:
        no_sanitize = session_config.get("no_sanitize", session_config.get("no-sanitize"))
        if no_sanitize:
            config.sanitize_every = 0

    if "no-world" in flags:
        config.world_enabled = False

    return config


def _load_pack_params(pack_id: str | None, packs_dir: Path | None = None) -> tuple[None, list[dict[str, Any]], list[str], list[str], list[dict[str, str]], str | None, str | None, bool]:
    if not pack_id:
        return None, [], [], [], [], None, None, False

    packs_dir = packs_dir or Path("packs")
    p = load_pack(pack_id, packs_dir)
    scenario = p.scenario
    return (
        None,
        (scenario.name_locales if scenario else None) or p.manifest.name_locales,
        scenario.narrator_rules if scenario else [],
        scenario.world_rules if scenario else [],
        [f.model_dump() for f in (scenario.factions if scenario else [])],
        p.opening_scene,
        p.style,
        p.manifest.use_male_only_names,
    )


def _interactive_session(
    config: EngineConfig,
    pack: str | None = None,
    group_suffix: str = "",
    run_flags: list[str] | None = None,
) -> None:
    _, name_locales, narrator_rules, world_rules, factions, _, _, use_male_only = _load_pack_params(pack)
    session_dir = _create_play_session(
        pack=pack, group_suffix=group_suffix,
        persona="", model=config.model, host=config.host,
        world_enabled=config.world_enabled, flags=run_flags,
    )
    state = _ensure_seed_generated(session_dir, pack, config)

    turns_played = 0
    trace_ids: list[str] = []

    print(f"Interactive session started. Session: {session_dir}")
    print("Type 'quit' or 'exit' to end, Ctrl+D to exit.")
    print()

    while True:
        try:
            user_input = input("> ")
        except EOFError:
            break

        if user_input.strip().lower() in ("quit", "exit"):
            break

        if not user_input.strip():
            continue

        result = play_turn(
            user_input, state, config, session_dir,
            pack_name_locales=name_locales,
            pack_narrator_rules=narrator_rules,
            pack_world_rules=world_rules,
            pack_factions=factions,
            pack_use_male_only_names=use_male_only,
        )
        turns_played += 1
        trace_ids.append(result.get("trace_id", ""))

        # Compact progress line — use stderr so it's never drowned by logging
        outcome = result.get("outcome_summary", "")
        turn_num = result.get("turn", "?")
        ms = result.get("ms", 0)
        ti = result.get("tokens_in", 0)
        to = result.get("tokens_out", 0)
        sys.stderr.write(f"T{turn_num}\n")
        sys.stderr.write(f'  Outcome: "{outcome}"\n')
        sys.stderr.write(f"  Metrics: {ms:.0f}ms, {ti}/{to} tokens\n\n")
        sys.stderr.flush()

        state = load_state(session_dir)

    print()
    print(f"Session ended. Turns: {turns_played}")
    print(f"Traces: {', '.join(trace_ids)}")
    print(f"Events: {session_dir / 'events.jsonl'}")


def _llm_session(
    config: EngineConfig,
    max_turns: int = 20,
    pack: str | None = None,
    eval_: bool = False,
    until_error: bool = False,
    save_dir: Path | None = None,
    auto_report: bool = False,
    llm_checkers: bool = False,
    persona: str | None = None,
    custom_persona: str | None = None,
    group_suffix: str = "",
    run_flags: list[str] | None = None,
) -> None:
    _, name_locales, narrator_rules, world_rules, factions, _, style, use_male_only = _load_pack_params(pack)

    if save_dir is not None:
        state = load_state(save_dir)
    else:
        session_dir = _create_play_session(
            pack=pack, max_turns=max_turns, group_suffix=group_suffix,
            persona=persona or "", model=config.model, host=config.host,
            world_enabled=config.world_enabled, flags=run_flags,
        )
        state = _ensure_seed_generated(session_dir, pack, config)
        save_dir = session_dir

    turns_played = 0
    trace_ids: list[str] = []

    arc_goal = state.long_term_objective.long_term_objective
    persona_text = persona
    if persona_text is None:
        sc = load_session_config(save_dir) if save_dir else None
        if sc:
            persona_text = sc.get("player", {}).get("persona")
    system_prompt = resolve_persona(persona_text or "", custom_persona or "", arc_goal)

    # Store recent turns for context (turn input + narrative)
    recent_turns: list[dict[str, str]] = []

    # Suppress stdout logging during the turn loop — progress line is the only output
    stdout_handlers = [h for h in logging.root.handlers if hasattr(h, 'stream') and h.stream == sys.stdout]
    for h in stdout_handlers:
        h.setLevel(logging.CRITICAL + 1)

    t_session_start = time.monotonic()
    for turn_i in range(max_turns):
        context_parts = []

        # Inventory (mechanical state for decision-making)
        inv = state.inventory
        if inv:
            items = [str(item.name or item.id) for item in inv]
            context_parts.append(f"Inventory: {', '.join(items)}")

        # Arc goal + threads (narrative direction)
        goal = state.long_term_objective.long_term_objective
        if goal:
            context_parts.append(f"Goal: {goal}")

        # Recent turns (last 2-3 turns with actions + outcomes)
        if recent_turns:
            recent_ctx_lines = []
            for t in recent_turns[-3:]:
                turn_input = t.get("input", "").strip()
                turn_outcome = t.get("outcome", "").strip()
                turn_num = t.get("turn", "?")
                if turn_input and turn_outcome:
                    recent_ctx_lines.append(f"- T{turn_num}: {turn_input}. Outcome: {turn_outcome}.")
                elif turn_input:
                    recent_ctx_lines.append(f"- T{turn_num}: {turn_input}.")
            if recent_ctx_lines:
                context_parts.append("Recent turns:\n" + "\n".join(recent_ctx_lines))

        # Current narrative (what just happened)
        if recent_turns and recent_turns[-1].get("narrative"):
            context_parts.append(recent_turns[-1]["narrative"])

        if context_parts:
            user_prompt = "\n\n".join(context_parts) + "\n\nWhat do you do?"
        else:
            user_prompt = "What do you do?"

        from fablethread.llm_client import chat_with_config as llm_chat

        try:
            loop = _get_play_loop()
            response = loop.run_until_complete(
                llm_chat(
                    config,
                    [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    temperature=config.narrate_temperature,
                    timeout=float(config.request_timeout_s),
                    num_ctx=config.num_ctx,
                    enable_thinking=False,
                    reasoning_effort="none",
                    thinking_budget=0,
                ),
            )
            player_input = response.content.strip()
        except Exception as exc:
            print(f"LLM player error: {exc}")
            break

        if not player_input:
            break

        print(f"\n[Player] {player_input}")

        result = play_turn(
            player_input, state, config, save_dir,
            pack_name_locales=name_locales,
            pack_narrator_rules=narrator_rules,
            pack_world_rules=world_rules,
            pack_factions=factions,
            pack_use_male_only_names=use_male_only,
        )
        turns_played += 1
        trace_ids.append(result.get("trace_id", ""))

        # Compact progress line
        outcome = result.get("outcome_summary", "")
        turn_num = result.get("turn", "?")
        ms = result.get("ms", 0)
        ti = result.get("tokens_in", 0)
        to = result.get("tokens_out", 0)
        sys.stdout.write(f"T{turn_num}\n")
        sys.stdout.write(f'  Outcome: "{outcome}"\n')
        sys.stdout.write(f"  Metrics: {ms:.0f}ms, {ti}/{to} tokens\n\n")
        sys.stdout.flush()

        if until_error and result.get("errors"):
            print(f"Stopped due to errors on turn {turn_i + 1}.")
            break

        # Store this turn for next iteration
        narrative = result.get("narrative", "")
        recent_turns.append({"input": player_input, "narrative": narrative, "outcome": outcome, "turn": turn_num})

        state = load_state(save_dir)

    # Restore stdout logging
    for h in stdout_handlers:
        h.setLevel(logging.INFO)

    duration_ms = (time.monotonic() - t_session_start) * 1000
    _finalize_run_meta(save_dir, turns_played, duration_ms)

    print()
    print(f"Session ended. Turns: {turns_played}")
    print(f"Traces: {', '.join(trace_ids)}")
    print(f"Events: {save_dir / 'events.jsonl'}")

    if eval_ and turns_played > 0:
        print()
        print("Running checkers on all turns...")
        from fablethread.ev.checkers import list_checkers, run_checkers
        from fablethread.ev.eval import (
            _build_rubric_areas,
            _compute_pass_rate,
            _store_checker_warnings,
        )
        from fablethread.ev.events import load_events

        events = load_events(save_dir / "events.jsonl")

        runner_checkers = [m["id"] for m in list_checkers(checker_type="deterministic")]
        checker_results = run_checkers(runner_checkers, events, save_dir=save_dir)

        if llm_checkers:
            llm_checker_ids = [m["id"] for m in list_checkers(checker_type="llm")]
            llm_results = run_checkers(llm_checker_ids, events, config=config, save_dir=save_dir)
            checker_results.update(llm_results)

        _store_checker_warnings(checker_results, events, save_dir)

    if auto_report and turns_played > 0:
        print()
        print("Running checkers for auto-report...")
        from fablethread.ev.checkers import list_checkers, run_checkers
        from fablethread.ev.eval import (
            _build_rubric_areas,
            _compute_pass_rate,
            _store_checker_warnings,
        )
        from fablethread.ev.events import load_events

        events = load_events(save_dir / "events.jsonl")

        runner_checkers = [m["id"] for m in list_checkers(checker_type="deterministic")]
        checker_results = run_checkers(runner_checkers, events, save_dir=save_dir)

        if llm_checkers:
            llm_checker_ids = [m["id"] for m in list_checkers(checker_type="llm")]
            llm_results = run_checkers(llm_checker_ids, events, config=config, save_dir=save_dir)
            checker_results.update(llm_results)

        _store_checker_warnings(checker_results, events, save_dir)

        if auto_report:
            rubric_areas = _build_rubric_areas(checker_results)
            pass_rate = _compute_pass_rate(checker_results)
            report_path = save_dir / "report.md"
            from datetime import datetime

            from jinja2 import Environment, FileSystemLoader
            template_dir = Path("evals/ev-tooling/templates")
            env = Environment(loader=FileSystemLoader(str(template_dir)), keep_trailing_newline=True)
            template = env.get_template("report.md.j2")
            git_sha = "unknown"
            git_branch = "unknown"
            try:
                import subprocess
                git_sha = subprocess.check_output(["git", "rev-parse", "HEAD"], stderr=subprocess.DEVNULL).decode().strip()[:7]
            except Exception:
                _log.debug("Failed to get git SHA")
            try:
                import subprocess
                git_branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], stderr=subprocess.DEVNULL).decode().strip()
            except Exception:
                _log.debug("Failed to get git branch")
            report_ctx = {
                "pack": pack or "unknown",
                "created_at": datetime.now(UTC).isoformat(),
                "git_sha": git_sha,
                "git_branch": git_branch,
                "actual_turns": turns_played,
                "max_turns": max_turns,
                "duration_ms": round(duration_ms),
                "pass_rate": pass_rate,
                "rubric_areas": rubric_areas,
                "prev_run": None,
                "pass_rate_delta": 0.0,
            }
            report_content = template.render(**report_ctx)
            report_path.write_text(report_content)
            print(f"Report written to {report_path}")


def _print_missing_pack_error(flags: dict[str, str]) -> None:
    packs_dir = Path("packs")
    available = list_packs(packs_dir)
    pack_names = [p.name for p in available]
    msg = "Error: --pack is required when creating a new session (no --save-dir).\n"
    if pack_names:
        msg += f"Available packs: {', '.join(pack_names)}"
    else:
        msg += "No packs found in packs/ directory."
    print(msg, file=sys.stderr)


def _flags_to_list(flags: dict[str, str]) -> list[str]:
    """Serialize the parsed flag dict back to a command-line-style list."""
    out: list[str] = []
    for name, value in flags.items():
        out.append(f"--{name}" if value == "true" else f"--{name} {value}")
    return out


def cmd_play(flags: dict[str, str], args: list[str]) -> None:
    if "help" in flags:
        print("Usage: ev.py play <input> [--save-dir DIR] [--no-sanitize] [--no-world] [--model MODEL] [--host URL] [--temp TEMP] [--pack PACK] [--group-suffix TEXT]")
        print("       ev.py play --llm [--persona NAME] [--custom-persona TEXT] [--turns N] [--pack PACK]")
        print("       ev.py play --interactive [--pack PACK]")
        print("       ev.py play --resume [--save-dir DIR]")
        print()
        print("Flags:")
        print("  --save-dir DIR          Use existing save")
        print("  --no-sanitize           Skip thread sanitizer (~5-10s faster)")
        print("  --no-world              Skip the World step (ablation runs)")
        print("  --host URL              Model server address, default llm.host from config.yaml (must end in /v1, no trailing slash)")
        print("  --group-suffix TEXT     Text appended to the group directory name (the Mac runs use -mlx)")
        print("  --model NAME            Override LLM model")
        print("  --temp N                Override temperature")
        print("  --pack NAME             Start with a pack (required for new sessions)")
        print("  --persona NAME          Preset: aggressive, cautious, absurd, explorer, driven, opportunist, completionist, speedrunner, custom")
        print("  --custom-persona TEXT   Custom persona text (use with --persona custom)")
        print("  --resume                Resume latest or --save-dir session")
        print("  --until-error           Stop LLM mode on first error")
        print("  --turns N               Max turns for --llm mode (default 20)")
        print("  --eval                  Run checkers after session ends")
        print("  --auto-report           Generate report.md after session")
        print("  --llm-checkers          Include LLM-based checkers with --eval")
        print("  --llm                   LLM-controlled player")
        print("  --interactive           Interactive text-based player")
        print("  --help                  Show this help")
        sys.exit(0)

    group_suffix = (flags.get("group-suffix") or "") + ("-no-world" if "no-world" in flags else "")
    run_flags = _flags_to_list(flags)

    if "interactive" in flags:
        if "resume" in flags:
            print("--resume is not supported with --interactive mode", file=sys.stderr)
            sys.exit(1)
        config = _build_play_config(flags)
        pack_id = flags.get("pack")
        if not pack_id and "save-dir" not in flags:
            _print_missing_pack_error(flags)
            sys.exit(1)
        _interactive_session(config, pack=pack_id, group_suffix=group_suffix, run_flags=run_flags)
        sys.exit(0)

    if "llm" in flags:
        config = _build_play_config(flags)
        max_turns = int(flags.get("turns", "20"))
        pack_id = flags.get("pack")
        if not pack_id and "save-dir" not in flags:
            _print_missing_pack_error(flags)
            sys.exit(1)

        # Handle --resume
        save_dir: Path | None = None
        if "resume" in flags:
            if "save-dir" in flags:
                save_dir = Path(flags["save-dir"])
            else:
                save_dir = EV_SAVES_DIR / "latest"
            if not (save_dir / "state.yaml").exists():
                print(f"Error: --resume: no valid session at {save_dir}", file=sys.stderr)
                print("Available sessions:", file=sys.stderr)
                if EV_SAVES_DIR.exists():
                    for d in sorted(EV_SAVES_DIR.iterdir()):
                        if d.is_dir() or d.is_symlink():
                            print(f"  {d}", file=sys.stderr)
                else:
                    print(f"  ({EV_SAVES_DIR} does not exist)", file=sys.stderr)
                sys.exit(1)
            state = load_state(save_dir)
            session_config = load_session_config(save_dir)
            max_turns = state.meta.turn + 20
            if "turns" in flags:
                max_turns = state.meta.turn + int(flags["turns"])
        else:
            session_config = None

        auto_report = resolve_auto_report(flags, session_config)

        _llm_session(
            config,
            max_turns=max_turns,
            pack=pack_id,
            eval_="eval" in flags,
            until_error="until-error" in flags,
            save_dir=save_dir if "resume" in flags else None,
            auto_report=auto_report,
            llm_checkers="llm-checkers" in flags,
            persona=flags.get("persona"),
            custom_persona=flags.get("custom-persona"),
            group_suffix=group_suffix,
            run_flags=run_flags,
        )
        sys.exit(0)

    if len(args) < 2:
        print("Usage: ev.py play <input> [--save-dir DIR] [--no-sanitize] [--no-world] [--model MODEL] [--host URL] [--temp TEMP] [--pack PACK] [--group-suffix TEXT]", file=sys.stderr)
        sys.exit(1)

    input_text = args[1]

    pack_id = flags.get("pack")
    if not pack_id and "save-dir" not in flags:
        _print_missing_pack_error(flags)
        sys.exit(1)

    _, name_locales, narrator_rules, world_rules, factions, _, _, use_male_only = _load_pack_params(pack_id)
    config = _build_play_config(flags)

    if "save-dir" in flags:
        save_dir = Path(flags["save-dir"])
        state = load_state(save_dir)
    elif pack_id:
        session_dir = _create_play_session(
            pack=pack_id, max_turns=2, group_suffix=group_suffix,
            persona=flags.get("persona") or "", model=config.model, host=config.host,
            world_enabled=config.world_enabled, flags=run_flags,
        )
        save_dir = session_dir
        state = _ensure_seed_generated(session_dir, pack_id, config)
    else:
        session_dir = _create_play_session(
            max_turns=2, group_suffix=group_suffix,
            persona=flags.get("persona") or "", model=config.model, host=config.host,
            world_enabled=config.world_enabled, flags=run_flags,
        )
        save_dir = session_dir
        state = load_state(save_dir)

    result = play_turn(
        input_text, state, config, save_dir,
        pack_name_locales=name_locales,
        pack_narrator_rules=narrator_rules,
        pack_world_rules=world_rules,
        pack_factions=factions,
        pack_use_male_only_names=use_male_only,
    )

    if result.get("errors"):
        print(format_error_output(result))
    else:
        print(format_play_output(result))

    # Compact progress line — use stderr so it's never drowned by logging
    outcome = result.get("outcome_summary", "")
    turn_num = result.get("turn", "?")
    ms = result.get("ms", 0)
    ti = result.get("tokens_in", 0)
    to = result.get("tokens_out", 0)
    sys.stderr.write(f"T{turn_num}\n")
    sys.stderr.write(f'  Outcome: "{outcome}"\n')
    sys.stderr.write(f"  Metrics: {ms:.0f}ms, {ti}/{to} tokens\n\n")
    sys.stderr.flush()

    if result.get("errors"):
        sys.exit(1)
    sys.exit(0)
