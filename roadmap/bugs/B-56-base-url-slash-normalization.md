---
title: "Base_Url Normalization: Inverted Trailing-Slash Check Produces Malformed /V1 Urls"
status: done
urgency: 3
size: medium
created: 2026-12-28
ticket_id: B-56
labels: []
design:
plan:
pr:
  url:
  branch:
---

## Description

`fablethread/llm_client.py::_get_client` normalizes the OpenAI-compatible
base URL with an inverted trailing-slash check:

```python
if not base_url.endswith("/"):
    base_url = base_url.rstrip("/")   # no-op when no trailing slash
if not base_url.endswith("/v1"):
    base_url = base_url + "/v1"
```

The guard is backwards: a clean URL like `http://host:1234` passes through
untouched, while a trailing-slash URL like `http://host:1234/` skips the
rstrip (because it *ends* with `/`) and then gets `/v1` appended to the
slash, producing `http://host:1234//v1`. Depending on how the provider
routes that, requests can 404 or silently hit the wrong path. The `/v1`
suffix check has the same shape (`endswith` → append rather than join).

Found via the strict-mypy pass while restoring `make typecheck`
(commit `536adcf9`); the surrounding code was touched but this logic was
left as-is because fixing it is a behavior change that wants a test net
(the repo's test layer is intentionally empty until a change demands a
test).

## Proposed fix

```python
base_url = base_url.rstrip("/")
if not base_url.endswith("/v1"):
    base_url = f"{base_url}/v1"
```

Plus a unit test pinning the two shapes (`host:port` and `host:port/`) to
one canonical result — the regression the fix names.

## Done when

- Normalization is correct for both trailing-slash and clean inputs.
- A test in `tests/` covers the shapes (this is the change that earns the
  first test beyond the placeholder).

## Context

- Found: 2026-12-28, signpost-refresh campaign follow-up.
- Related: commit `536adcf9` (typecheck restoration) in the same function.