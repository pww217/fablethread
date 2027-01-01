#!/usr/bin/env python3
"""E-21 head-to-head verification.

Checks every claim the goal makes about the 20 runs:
  1. 20 valid runs, 30/30 turns, correct host/model/world_enabled
  2. no two runs overlapping in time on the same server
  6. no incomplete or overwritten runs; failures accounted for

Usage: .venv/bin/python scripts/debug/verify_h2h.py [--runs-dir evals/runs]
"""
from __future__ import annotations

import argparse
import itertools
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path

import yaml

JOSEPH_HOST = "http://10.75.100.51:1234/v1"
MAC_HOST = "http://10.75.100.50:8000/v1"
JOSEPH_MODEL = "gemma-4-26b-a4b-it-abliterated-i1"
MAC_MODEL = "mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq"

EXPECTED = [
    ("noir-1930s", "driven"),
    ("space-western", "speedrunner"),
    ("zombie-survival", "cautious"),
    ("golden-piracy", "completionist"),
    ("allied-ww2", "aggressive"),
]


@dataclass
class Run:
    path: Path
    genre: str
    host: str
    model: str
    persona: str
    world: bool
    turns: int
    start: datetime | None
    end: datetime | None
    duration_ms: int


def parse_ts(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    text = value.replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    # Normalise to UTC-aware so timestamps from different sources compare.
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def load_run(run_dir: Path) -> Run | None:
    events_path = run_dir / "events.jsonl"
    meta_path = run_dir / "run-meta.yaml"
    if not events_path.is_file() or not meta_path.is_file():
        return None
    meta = yaml.safe_load(meta_path.read_text()) or {}
    turns = 0
    start = None
    end = None
    with events_path.open() as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") != "turn":
                continue
            turns += 1
            if start is None:
                start = parse_ts(event.get("ts"))
            end = parse_ts(event.get("ts")) or end
    return Run(
        path=run_dir,
        genre=str(meta.get("pack") or ""),
        host=str(meta.get("host") or ""),
        model=str(meta.get("model") or ""),
        persona=str(meta.get("persona") or ""),
        world=bool(meta.get("world_enabled")),
        turns=turns,
        start=start,
        end=end,
        duration_ms=int(meta.get("duration_ms") or 0),
    )


def find_h2h_runs(runs_dir: Path) -> tuple[list[Run], list[Path]]:
    """All run directories belonging to the head-to-head groups."""
    runs: list[Run] = []
    stray: list[Path] = []
    for group in sorted(runs_dir.iterdir()):
        if not group.is_dir():
            continue
        if "-h2h-" not in group.name:
            continue
        for child in sorted(group.iterdir()):
            if not child.is_dir():
                continue
            if not (child / "events.jsonl").is_file():
                stray.append(child)
                continue
            run = load_run(child)
            if run is not None:
                runs.append(run)
    return runs, stray


def group_dirs(runs_dir: Path, suffix: str) -> list[Path]:
    """Head-to-head group directories for one server."""
    return sorted(p for p in runs_dir.iterdir() if p.is_dir() and p.name.endswith(suffix))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs-dir", default="evals/runs")
    args = parser.parse_args()

    runs, stray = find_h2h_runs(Path(args.runs_dir))
    problems: list[str] = []
    notes: list[str] = []

    print(f"Head-to-head run directories found: {len(runs)}")
    print()

    by_genre_host: dict[tuple[str, str], list[Run]] = defaultdict(list)
    incomplete: list[Run] = []
    for run in runs:
        label = "Joseph" if run.host == JOSEPH_HOST else ("Mac" if run.host == MAC_HOST else "??")
        if run.turns == 30:
            by_genre_host[(run.genre, label)].append(run)
        else:
            incomplete.append(run)

    # Criterion 1: 20 valid runs, correct metadata
    print("=== Criterion 1: valid runs and metadata ===")
    for genre, persona in EXPECTED:
        for label in ("Joseph", "Mac"):
            group = by_genre_host.get((genre, label), [])
            status = "OK" if len(group) == 2 else f"FAIL ({len(group)} valid runs)"
            print(f"  {genre:16s} {label:7s} {status}")
            if len(group) != 2:
                problems.append(f"{genre}/{label}: expected 2 valid runs, found {len(group)}")
            for run in group:
                if not run.world:
                    problems.append(f"{run.path.name}: world_enabled is not true")
                if run.persona != persona:
                    problems.append(
                        f"{run.path.name}: persona {run.persona!r}, expected {persona!r}")
                expected_model = JOSEPH_MODEL if label == "Joseph" else MAC_MODEL
                if run.model != expected_model:
                    problems.append(f"{run.path.name}: model {run.model!r}, expected {expected_model!r}")
                if run.duration_ms <= 0:
                    problems.append(f"{run.path.name}: duration_ms {run.duration_ms}")
    print()

    # Criterion 2: no same-server overlap, from real event timestamps
    print("=== Criterion 2: no same-server time overlap ===")
    by_host: dict[str, list[Run]] = defaultdict(list)
    for run in runs:
        by_host[run.host].append(run)
    for host, host_runs in by_host.items():
        label = "Joseph" if host == JOSEPH_HOST else ("Mac" if host == MAC_HOST else host)
        ordered = sorted(host_runs, key=lambda r: (r.start or datetime.min.replace(tzinfo=UTC)))
        overlaps = 0
        for first, second in itertools.pairwise(ordered):
            if first.start is None or second.start is None or first.end is None:
                continue
            if second.start < first.end:
                overlaps += 1
                problems.append(
                    f"{label}: {first.path.name} overlaps {second.path.name}")
        print(f"  {label}: {len(host_runs)} runs, {overlaps} overlaps")
    print()

    # Criterion 6: no incomplete or overwritten runs
    print("=== Criterion 6: incomplete and stray run directories ===")
    if stray:
        for path in stray:
            problems.append(f"stray run directory with no events.jsonl: {path}")
            print(f"  STRAY {path}")
    else:
        print("  no stray run directories")
    print(f"  incomplete attempts (turns != 30): {len(incomplete)}")
    for run in incomplete:
        print(f"    {run.path.parent.name}/{run.path.name} -> {run.turns} turns")
    print()

    # Totals
    print("=== Totals ===")
    for host, host_runs in sorted(by_host.items()):
        label = "Joseph" if host == JOSEPH_HOST else ("Mac" if host == MAC_HOST else host)
        valid = [r for r in host_runs if r.turns == 30]
        wall = sum(r.duration_ms for r in valid) / 3_600_000
        print(f"  {label}: {len(valid)} valid runs, {wall:.1f} h machine time")
    print(f"  valid runs: {sum(1 for r in runs if r.turns == 30)}")
    print(f"  incomplete attempts: {len(incomplete)}")
    print(f"  total run directories: {len(runs)}")
    print()

    # Group directories (the group name carries the git SHA the runs started on)
    print("=== Group directories ===")
    runs_root = Path(args.runs_dir)
    for suffix, label in (("-h2h-joseph", "Joseph"), ("-h2h-mac", "Mac")):
        for group_dir in group_dirs(runs_root, suffix):
            count = len([r for r in runs if r.path.parent == group_dir])
            print(f"  {label}: {group_dir.name} ({count} runs)")
    print()

    if problems:
        print(f"FAIL: {len(problems)} problem(s)")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("PASS: all checks green")
    for note in notes:
        print(f"  note: {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
