---
title: "Chronicle opening loader duplicates past turns in narrative panel"
status: new
urgency: 3
size: small
created: 2026-12-10
ticket_id: B-50
labels: [frontend, server, chronicle]
design:
plan:
pr:
  url:
  branch:
---

## Description

Every completed turn renders **twice** in the main narrative column: once inside the
opening block (heading + prose, no outcome) and once as its own history block
(quote + prose + outcome badge). `chronicle.md` on disk is clean — one copy per turn —
so the duplication is purely a render-path bug.

### Root cause

`_load_opening_from_chronicle()` in `fablethread/server/panels.py:173-187` locates the
`## Turn 0` header via `_TURN_HEADER` and then slices `text[m.end():]` — **to end of
file** — instead of stopping at the next turn header. The "opening" string therefore
contains the Turn 0 section *plus every later turn section*. The template renders that
blob into `#opening-block .narrative-text` (`fablethread/templates/index.html:176`), and
then the history loop (`index.html:193`, `{% for ev in history %}`) renders the same
turns again as quote + narrative + roll/outcome badge.

### Evidence (verified 2026-12-10, live server + eval save)

- Raw HTML of `/` with an active save: the line `## Turn 1 — <player action>` appears
  *inside* `#opening-block`'s `narrative-text` div, before the history loop's
  `<p class="narrative-input-echo">` for the same turn.
- Live DOM of `#narrative-panel` shows the sequence: opening paragraphs →
  `Turn 1 — ...` heading → 2 prose paragraphs → `> <player action>` quote → same
  2 prose paragraphs → outcome summary. One copy too many.
- Save used: `evals/runs/2026-12-10_f152a1ab_f152a1ab/0327_zombie-survival_1t/`
  (chronicle.md word counts per section: Turn 0 = 350, Turn 1 = 216 — no duplication
  on disk).

### Suggested fix

Bound the opening slice at the next match: iterate `_TURN_HEADER.finditer(text)`, and
for the Turn 0 match slice `text[m.end():next.start()]` (or `len(text)` when Turn 0 is
the last match). ~3 lines in `panels.py`.

### Notes

- Discovered while bringing up the game server on the LAN after the missing-`app.css`
  styling fix (see B-51 for the companion CSS bug).
- User-visible impact: chronicle column doubles after every turn; worst-looking on
  long sessions.