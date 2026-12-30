"""Dramatic-action word list for the scorecard (I-49, criteria C-2 and C-7).

A plain, editable list of regex patterns — the taxonomy starts from PRD
Appendix C. Matching is case-insensitive against the turn's ``input``.
Patterns are compiled once at import.
"""

from __future__ import annotations

import re

DRAMATIC_ACTION_PATTERNS: list[str] = [
    r"\bfire[sd]?\b", r"\bshoot(s|ing)?\b", r"\bshot\b", r"\bdraw(s|ing)? (my|the|a) .*(gun|revolver|pistol|knife|blade|sword|weapon)",
    r"\bstab(s|bing)?\b", r"\bslash(es|ing)?\b", r"\bhit(s|ting)?\b", r"\bpunch(es|ing)?\b", r"\bkick(s|ing)?\b",
    r"\bshove(s|ding)?\b", r"\bslam(s|ming)?\b", r"\bthrow(s|ing)?\b", r"\bsmash(es|ing)?\b", r"\bbreak(s|ing)?\b",
    r"\bthreaten(s|ing)?\b", r"\bgrab(s|bing)?\b", r"\bshout(s|ing)?\b", r"\byell(s|ing)?\b", r"\bscream(s|ing)?\b",
    r"\bburn(s|ing)?\b", r"\bblow(s|ing)? up\b", r"\bexplod(e|es|ing)\b",
]

DRAMATIC_ACTION_RE: list[re.Pattern[str]] = [
    re.compile(pattern, re.IGNORECASE) for pattern in DRAMATIC_ACTION_PATTERNS
]


def is_dramatic_action(text: str) -> bool:
    """True when any dramatic-action pattern matches the text."""
    return any(rx.search(text) for rx in DRAMATIC_ACTION_RE)
