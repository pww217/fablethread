"""Performance extraction for eval runs.

Reads the timing and token counters that the engine already records in each
run's ``events.jsonl`` and turns them into per-run and per-genre reports:
tokens/sec by stage, time-to-first-token distribution, slowest turns, and
wall-clock time per run.

The measurement fields this module consumes:

``narrate.total_ms`` / ``narrate.tokens_in`` / ``narrate.tokens_out``
    Narration stage, plus ``narrate.first_token_ms`` (time to first token).
``ruling.total_ms`` / ``ruling.tokens_in`` / ``ruling.tokens_out``
    Rules adjudication stage.
``extract.total_ms`` / ``extract.tokens_in`` / ``extract.tokens_out``
    Extraction stage, with per-stream detail under ``extract.streams``
    (``scene``, ``state``, ``record``).

``total_ms`` is client-measured: it bundles network, server queueing,
prefill and decode. Time to first token exists for narration only, so the
prefill/decode split cannot be isolated for the other stages.

The turn event also carries top-level ``record`` and ``scene`` keys, but those
mirror the extract sub-streams (identical milliseconds) and must not be
counted twice.
"""

from __future__ import annotations

import statistics
import sys
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from fablethread.ev.events import load_events
from fablethread.ev.scorecard import repeated_flag_values

# Stages that make one model call each.
CALL_STAGES = ("narrate", "ruling", "extract")

# Extract sub-streams, reported separately but never added to the stage total.
EXTRACT_STREAMS = ("scene", "state", "record")

# Host -> short display name. Anything else falls back to the URL host.
HOST_LABELS = {
    "10.75.100.51": "Joseph",
    "10.75.100.50": "Mac",
}


@dataclass
class StageStat:
    """Aggregated timing and token counters for one stage of one run."""

    ms: float = 0.0
    tokens_in: int = 0
    tokens_out: int = 0

    @property
    def tok_per_s(self) -> float:
        """Output tokens per second across the whole stage."""
        if self.ms <= 0:
            return 0.0
        return self.tokens_out / (self.ms / 1000.0)

    def merge(self, other: StageStat) -> None:
        self.ms += other.ms
        self.tokens_in += other.tokens_in
        self.tokens_out += other.tokens_out


@dataclass
class RunPerf:
    """Performance summary of a single eval run."""

    path: Path
    genre: str
    label: str
    host: str
    model: str
    turns: int = 0
    wall_ms: float = 0.0
    stages: dict[str, StageStat] = field(default_factory=dict)
    streams: dict[str, StageStat] = field(default_factory=dict)
    ttft_ms: list[float] = field(default_factory=list)
    turn_ms: list[tuple[int, float]] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def llm_ms(self) -> float:
        return sum(self.stages.get(s, StageStat()).ms for s in CALL_STAGES)

    @property
    def tokens_out(self) -> int:
        return sum(self.stages.get(s, StageStat()).tokens_out for s in CALL_STAGES)

    @property
    def tokens_in(self) -> int:
        return sum(self.stages.get(s, StageStat()).tokens_in for s in CALL_STAGES)

    @property
    def combined_tok_per_s(self) -> float:
        if self.llm_ms <= 0:
            return 0.0
        return self.tokens_out / (self.llm_ms / 1000.0)

    @property
    def ttft_median(self) -> float:
        return statistics.median(self.ttft_ms) if self.ttft_ms else 0.0

    @property
    def ttft_max(self) -> float:
        return max(self.ttft_ms) if self.ttft_ms else 0.0

    @property
    def slowest_turns(self) -> list[tuple[int, float]]:
        return sorted(self.turn_ms, key=lambda t: -t[1])[:3]

    @property
    def residual_ms(self) -> float:
        """Wall time not attributed to a measured LLM stage."""
        return max(0.0, self.wall_ms - self.llm_ms)


def _host_label(host: str) -> str:
    """Short label for a host URL, e.g. ``http://10.75.100.51:1234/v1``."""
    if not host:
        return "unknown"
    bare = host.split("//", 1)[-1].split("/", 1)[0]
    ip = bare.split(":")[0]
    return HOST_LABELS.get(ip, ip or bare)


def _genre_from_dir(run_dir: Path) -> str:
    """Pack name from a run directory name like ``0317_noir-1930s_30t``."""
    parts = run_dir.name.split("_")
    if len(parts) >= 2:
        return parts[1]
    return run_dir.name


def _read_meta(run_dir: Path) -> dict[str, Any]:
    """Read ``run-meta.yaml`` if present; empty dict otherwise."""
    import yaml

    meta_path = run_dir / "run-meta.yaml"
    if not meta_path.is_file():
        return {}
    try:
        loaded = yaml.safe_load(meta_path.read_text())
    except Exception as exc:  # pragma: no cover - malformed meta is reported
        return {"_meta_error": str(exc)}
    return loaded if isinstance(loaded, dict) else {}


def _stage_from(payload: dict[str, Any]) -> StageStat:
    return StageStat(
        ms=float(payload.get("total_ms") or 0.0),
        tokens_in=int(payload.get("tokens_in") or 0),
        tokens_out=int(payload.get("tokens_out") or 0),
    )


def collect_run(run_dir: Path) -> RunPerf:
    """Collect performance data for one run directory."""
    meta = _read_meta(run_dir)
    perf = RunPerf(
        path=run_dir,
        genre=str(meta.get("pack") or _genre_from_dir(run_dir)),
        label=run_dir.name,
        host=str(meta.get("host") or ""),
        model=str(meta.get("model") or ""),
        wall_ms=float(meta.get("duration_ms") or 0.0),
    )
    if perf.genre == "unknown":
        perf.genre = _genre_from_dir(run_dir)

    events = load_events(run_dir / "events.jsonl")
    for ev in events:
        if ev.get("type") != "turn":
            continue
        perf.turns += 1
        turn_ms = 0.0
        for stage in CALL_STAGES:
            payload = ev.get(stage)
            if not isinstance(payload, dict):
                continue
            stat = _stage_from(payload)
            perf.stages.setdefault(stage, StageStat()).merge(stat)
            turn_ms += stat.ms
            if stage == "narrate":
                ttft = payload.get("first_token_ms")
                if isinstance(ttft, (int, float)):
                    perf.ttft_ms.append(float(ttft))
        extract = ev.get("extract")
        if isinstance(extract, dict):
            streams = extract.get("streams")
            if isinstance(streams, dict):
                for name in EXTRACT_STREAMS:
                    payload = streams.get(name)
                    if isinstance(payload, dict):
                        perf.streams.setdefault(name, StageStat()).merge(
                            StageStat(
                                ms=float(payload.get("ms") or 0.0),
                                tokens_in=int(payload.get("tokens_in") or 0),
                                tokens_out=int(payload.get("tokens_out") or 0),
                            )
                        )
        turn_no = ev.get("turn")
        if isinstance(turn_no, int):
            perf.turn_ms.append((turn_no, turn_ms))

    if perf.turns == 0:
        perf.errors.append("no turn events")
    if not perf.llm_ms:
        perf.errors.append("no stage timings")
    return perf


def _fmt_ms(ms: float) -> str:
    return f"{ms / 1000.0:.1f}s"


def _fmt_tok(s_tok: float) -> str:
    return f"{s_tok:.1f}"


def _fmt_pct(value: float) -> str:
    return f"{value:.0f}%"


def render_run_table(runs: list[RunPerf]) -> list[str]:
    """Markdown table with one row per run."""
    lines = [
        (
            "| Run | Genre | Host | Turns | Wall | LLM | Combined tok/s | Narrate tok/s | "
            "Ruling tok/s | Extract tok/s | TTFT med | TTFT max | Slowest turn |"
        ),
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for run in sorted(runs, key=lambda r: (r.genre, r.label)):
        slowest = run.slowest_turns[0] if run.slowest_turns else (0, 0.0)
        lines.append(
            (
                "| {label} | {genre} | {host} | {turns} | {wall} | {llm} | {comb} | "
                "{narr} | {rul} | {ext} | {ttft_med} | {ttft_max} | T{n} {slow} |"
            ).format(
                label=run.label,
                genre=run.genre,
                host=_host_label(run.host),
                turns=run.turns,
                wall=_fmt_ms(run.wall_ms),
                llm=_fmt_ms(run.llm_ms),
                comb=_fmt_tok(run.combined_tok_per_s),
                narr=_fmt_tok(run.stages["narrate"].tok_per_s if "narrate" in run.stages else 0.0),
                rul=_fmt_tok(run.stages["ruling"].tok_per_s if "ruling" in run.stages else 0.0),
                ext=_fmt_tok(run.stages["extract"].tok_per_s if "extract" in run.stages else 0.0),
                ttft_med=f"{run.ttft_median:.0f}ms",
                ttft_max=f"{run.ttft_max:.0f}ms",
                n=slowest[0],
                slow=_fmt_ms(slowest[1]),
            )
        )
    return lines


def render_stage_table(runs: list[RunPerf]) -> list[str]:
    """Markdown table of per-stage time share, averaged per host."""
    by_host: dict[str, list[RunPerf]] = defaultdict(list)
    for run in runs:
        if run.turns > 0:
            by_host[_host_label(run.host)].append(run)

    lines = [
        (
            "| Host | Runs | Narrate | Ruling | Extract | Extract: scene | Extract: state | "
            "Extract: record | Prompt tokens | Completion tokens |"
        ),
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for host, host_runs in sorted(by_host.items()):
        agg = {s: StageStat() for s in CALL_STAGES}
        stream_agg = {s: StageStat() for s in EXTRACT_STREAMS}
        total_llm = 0.0
        for run in host_runs:
            for stage in CALL_STAGES:
                if stage in run.stages:
                    agg[stage].merge(run.stages[stage])
                    total_llm += run.stages[stage].ms
            for stream in EXTRACT_STREAMS:
                if stream in run.streams:
                    stream_agg[stream].merge(run.streams[stream])

        def share(stat: StageStat, total: float = total_llm) -> str:
            if total <= 0:
                return "-"
            return _fmt_pct(stat.ms / total * 100.0)

        lines.append(
            (
                "| {host} | {n} | {narr} | {rul} | {ext} | {scene} | {state} | {record} | "
                "{tin} | {tout} |"
            ).format(
                host=host,
                n=len(host_runs),
                narr=share(agg["narrate"]),
                rul=share(agg["ruling"]),
                ext=share(agg["extract"]),
                scene=share(stream_agg["scene"]),
                state=share(stream_agg["state"]),
                record=share(stream_agg["record"]),
                tin=f"{sum(r.tokens_in for r in host_runs):,}",
                tout=f"{sum(r.tokens_out for r in host_runs):,}",
            )
        )
    return lines


def render_genre_comparison(runs: list[RunPerf]) -> list[str]:
    """Per-genre side-by-side of hosts, one row per genre and metric.

    Only complete runs (all 30 turns) contribute to the aggregates; a partial
    run has no stage timings and would distort the throughput figures.
    """
    usable = [r for r in runs if r.turns > 0]
    by_genre: dict[str, dict[str, list[RunPerf]]] = defaultdict(lambda: defaultdict(list))
    for run in usable:
        by_genre[run.genre][_host_label(run.host)].append(run)

    hosts = sorted({_host_label(r.host) for r in usable})
    lines = [
        "| Genre | Metric | " + " | ".join(hosts) + " |",
        "|---|---|" + "---|" * len(hosts),
    ]
    for genre in sorted(by_genre):
        per_host = by_genre[genre]

        def cell(host: str, fn: Callable[[list[RunPerf]], str],
                 runs_by_host: dict[str, list[RunPerf]] = per_host) -> str:
            host_runs = runs_by_host.get(host)
            if not host_runs:
                return "—"
            return fn(host_runs)

        metrics: list[tuple[str, Callable[[list[RunPerf]], str]]] = [
            ("runs", lambda rs: str(sum(1 for r in rs if r.turns > 0))),
            ("turns", lambda rs: str(sum(r.turns for r in rs))),
            ("wall per run", lambda rs: _fmt_ms(
                sum(r.wall_ms for r in rs) / len(rs) if rs else 0.0)),
            ("LLM per run", lambda rs: _fmt_ms(
                sum(r.llm_ms for r in rs) / len(rs) if rs else 0.0)),
            ("combined tok/s", lambda rs: _fmt_tok(
                sum(r.tokens_out for r in rs) / (sum(r.llm_ms for r in rs) / 1000.0)
                if rs and sum(r.llm_ms for r in rs) > 0 else 0.0)),
            ("narrate tok/s", lambda rs: _fmt_tok(_stage_tok_per_s(rs, "narrate"))),
            ("ruling tok/s", lambda rs: _fmt_tok(_stage_tok_per_s(rs, "ruling"))),
            ("extract tok/s", lambda rs: _fmt_tok(_stage_tok_per_s(rs, "extract"))),
            ("TTFT median", lambda rs: f"{_median([t for r in rs for t in r.ttft_ms]):.0f}ms"),
            ("TTFT max", lambda rs: f"{max([t for r in rs for t in r.ttft_ms], default=0.0):.0f}ms"),
            ("slowest turn", lambda rs: _fmt_ms(
                max((s[1] for r in rs for s in r.turn_ms), default=0.0))),
            ("completion tokens", lambda rs: f"{sum(r.tokens_out for r in rs):,}"),
        ]
        for metric_name, fn in metrics:
            cells = [cell(h, fn) for h in hosts]
            lines.append(f"| {genre} | {metric_name} | " + " | ".join(cells) + " |")
    return lines


def _stage_tok_per_s(runs: list[RunPerf], stage: str) -> float:
    ms = sum(r.stages[stage].ms for r in runs if stage in r.stages)
    tokens = sum(r.stages[stage].tokens_out for r in runs if stage in r.stages)
    if ms <= 0:
        return 0.0
    return tokens / (ms / 1000.0)


def _median(values: list[float]) -> float:
    return statistics.median(values) if values else 0.0


def build_report(runs: list[RunPerf], title: str) -> str:
    """Full markdown report for a set of runs."""
    hosts = sorted({_host_label(r.host) for r in runs})
    genres = sorted({r.genre for r in runs})
    complete = [r for r in runs if r.turns > 0]
    total_llm = sum(r.llm_ms for r in complete)
    total_out = sum(r.tokens_out for r in complete)

    lines = [
        f"# {title}",
        "",
        (
            f"Runs: {len(complete)} complete of {len(runs)} found | "
            f"Hosts: {', '.join(hosts)} | Genres: {', '.join(genres)}"
        ),
        "",
        (
            "All timings come from the `events.jsonl` files the engine already writes; "
            "`total_ms` is client-measured and bundles network, queueing, prefill and "
            "decode. Time to first token is recorded for narration only."
        ),
        "",
        "## 1. Per-genre comparison",
        "",
    ]
    lines.extend(render_genre_comparison(runs))
    lines.extend(["", "## 2. Per-host stage profile", ""])
    lines.extend(render_stage_table(runs))
    lines.extend(["", "## 3. Per-run detail", ""])
    lines.extend(render_run_table(runs))
    lines.extend([
        "",
        "## 4. Totals",
        "",
        f"- LLM time across all complete runs: {_fmt_ms(total_llm)}",
        f"- Completion tokens: {total_out:,}",
        f"- Prompt tokens: {sum(r.tokens_in for r in complete):,}",
        f"- Mean combined throughput: {_fmt_tok(total_out / (total_llm / 1000.0) if total_llm else 0.0)} tok/s",
    ])
    errors = [(r.label, e) for r in runs for e in r.errors]
    if errors:
        lines.extend(["", "## 5. Runs with incomplete data", ""])
        for label, err in errors:
            lines.append(f"- {label}: {err}")
    lines.append("")
    return "\n".join(lines)


def _collect_group_runs(group_dir: Path) -> list[Path]:
    """Run directories inside a group directory, sorted by name."""
    if not group_dir.is_dir():
        return []
    return sorted(p for p in group_dir.iterdir() if (p / "events.jsonl").is_file())


def cmd_perf(flags: dict[str, str], raw_args: list[str]) -> None:
    """ev.py perf — performance report for one or more runs or groups."""
    save_dir = flags.get("save-dir")
    group_dirs = [Path(g) for g in repeated_flag_values(raw_args, "group")]
    report_path = flags.get("report")
    title = flags.get("title") or "Performance report"

    usage = ("Usage: ev.py perf --save-dir DIR\n"
             "       ev.py perf --group DIR [--group DIR ...] [--report PATH] [--title TEXT]")

    run_dirs: list[Path] = []
    if save_dir:
        if group_dirs:
            print(f"Error: --save-dir cannot be combined with --group.\n{usage}",
                  file=sys.stderr)
            raise SystemExit(1)
        run_dirs = [Path(save_dir)]
    elif group_dirs:
        for group in group_dirs:
            run_dirs.extend(_collect_group_runs(group))
    else:
        print(usage, file=sys.stderr)
        raise SystemExit(1)

    if not run_dirs:
        print("Error: no runs with events.jsonl found.", file=sys.stderr)
        raise SystemExit(1)

    runs = [collect_run(d) for d in run_dirs]
    report = build_report(runs, title)
    if report_path:
        out = Path(report_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report)
        print(f"Wrote {out}")
    else:
        print(report)
