---
title: "[State] ID vs name normalization"
status: scoping
urgency: 4
size: medium
created: 2026-06-14
ticket_id: F-10
labels:
  - Feature
  - Extraction
---

## Detail

Human-readable names vs camelCase IDs for state keys. Currently mixed usage creates confusion and inconsistency.

## Motivation

Consistent naming conventions improve readability and reduce errors. Human-readable names are more user-friendly; IDs are more machine-friendly.

## Scope

* **In scope:** Establish naming convention, update extraction to use consistent naming
* **Out of scope:** UI changes, prompt changes

## Systems Affected

* — state model
* — state extraction
* — state management

## Addendum (2026-12-10): live identity churn — narrator renames mid-scene

Run `0557_noir-1930s_20t`: the narrator introduces NPCs under one name and answers to another a turn later — Isaac Jackson enters (t3), the man self-identifies as Adam Monroe (t4); Aaron Shaw, soot-stained face + heavy wrench (t10), becomes Matthew Martin with the identical description (t11); Michael Nguyen (t19) → Michael Glover (t20). State holds duplicate dossiers: 19 NPC entries, three Matthews (Jones/Martin/Bentley), `pending_names_used: 19`.

Not a code regression: no engine/prompt commits since the 2026-09 ccya→fablethread rename (`git log` verified). Prime suspect is the model — this is the first run on gemma-4-26B-A4B-it-oQ4e-mtp via oMLX; older runs' state files are gone (only report.md survives), so direct comparison is impossible. Owner note: churn "not really been a problem in the past... seems to be somewhat new." Four follow-up eval runs (aggressive/cautious/explorer/completionist × four other packs) will show whether it is systematic to the model+prompt stack or noir/persona-specific.
