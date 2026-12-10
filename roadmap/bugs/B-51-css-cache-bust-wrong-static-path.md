---
title: "CSS cache-bust version always zero from wrong static path"
status: new
urgency: 3
size: small
created: 2026-12-10
ticket_id: B-51
labels: [frontend, server]
design:
plan:
pr:
  url:
  branch:
---

## Description

The stylesheet cache-buster never fires: every page render emits
`<link rel="stylesheet" href="/static/app.css?v=0">` even when `app.css` exists, so
after a `make css` rebuild browsers holding the cached `?v=0` response keep serving
stale CSS until a hard refresh.

### Root cause

`app.css` is a gitignored Tailwind build artifact (`.gitignore:18`), produced by
`make css` from `fablethread/static/app.src.css`. Three call sites in
`fablethread/server/routes.py` (lines ~204, ~227, ~783) compute the version with:

```python
css_path = _app_mod.BASE_DIR / "static" / "app.css"
ctx["css_v"] = int(css_path.stat().st_mtime) if css_path.exists() else 0
```

but `BASE_DIR` is `fablethread/server` (`app.py:24`), while the static mount serves
from `BASE_DIR.parent / "static"` = `fablethread/static` (`app.py:250`). The stat
target `fablethread/server/static/app.css` never exists, so `css_v` is always `0`.

### Evidence (verified 2026-12-10)

- After building `app.css` (88,238 bytes, serving 200 `text/css`), the rendered page
  still emitted `app.css?v=0`.
- `ls fablethread/server/static` → no such directory; static assets live in
  `fablethread/static/`.

### Suggested fix

Point the three `css_path` computations at the mounted directory
(`_app_mod.BASE_DIR.parent / "static" / "app.css"`), or better, reference a single
shared constant so mount and cache-bust can't diverge again.

### Notes

- Companion to B-50 (both surfaced while bringing the LAN server up with a built
  stylesheet). The missing-file 404 that made styling disappear entirely was fixed by
  running `make css`; this ticket is the latent cache-busting bug underneath it.