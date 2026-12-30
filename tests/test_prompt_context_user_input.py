"""B-57 regression: the prompt-eval re-render path must carry the turn's player
input into the rendered context. ``build_prompt_context`` used to hardcode
``user_input: ""`` in the ruling and narrate branches, so re-rendered prompts
had an empty ``=== PLAYER INPUT ===`` block even though the turn event carries
the real input."""

from fablethread.ev.prompt_context import build_prompt_context

_INPUT = "I draw the Smith and Wesson Model 10 and fire a warning shot."


def _events() -> list[dict]:
    return [{"turn": 11, "type": "turn", "input": _INPUT}]


def test_ruling_context_contains_turn_input() -> None:
    ctx = build_prompt_context(_events(), 11, "ruling")
    assert ctx["user_input"] == _INPUT


def test_narrate_context_contains_turn_input() -> None:
    ctx = build_prompt_context(_events(), 11, "narrate")
    assert ctx["user_input"] == _INPUT
