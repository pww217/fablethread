"""B-56 regression: base-URL normalization must map both trailing-slash and
clean address shapes to one canonical ``/v1`` URL. The old inverted check
produced ``http://host:1234//v1`` for a trailing-slash input."""

from fablethread.llm_client import _normalize_base_url


def test_base_url_both_shapes_normalize_to_single_v1() -> None:
    assert _normalize_base_url("http://host:1234") == "http://host:1234/v1"
    assert _normalize_base_url("http://host:1234/") == "http://host:1234/v1"
