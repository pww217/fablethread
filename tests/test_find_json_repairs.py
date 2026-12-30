"""Regression: prepare_seed responses from gemma-4-26b-a4b-it-abliterated-i1
misplace the key closing quote before a quoted value ("id: "value" /
"id : "value"). 2 of 2 attempts of the 2026-12-30 zombie-survival baseline run
died with "No JSON found in prepare_seed response" because _find_json's repair
passes did not cover this shape."""

from fablethread.engine.config import _find_json


def test_missing_key_close_quote_before_quoted_value() -> None:
    j = _find_json('{"threads": [{"id: "hidden_cache", "summary": "x"}]}')
    assert j is not None
    assert j["threads"][0]["id"] == "hidden_cache"


def test_spaced_key_close_quote_before_quoted_value() -> None:
    j = _find_json('{"threads": [{"id : "mycelium_patterns", "summary": "x"}]}')
    assert j is not None
    assert j["threads"][0]["id"] == "mycelium_patterns"


def test_fenced_response_with_defect() -> None:
    raw = '```json\n{"id: "hidden_cache", "summary": "rumors"}\n```'
    j = _find_json(raw)
    assert j is not None
    assert j["id"] == "hidden_cache"


def test_valid_json_with_colon_ending_string_value_not_corrupted() -> None:
    raw = '{"note": "see appendix: ", "id": "x"}'
    j = _find_json(raw)
    assert j == {"note": "see appendix: ", "id": "x"}
