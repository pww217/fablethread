---
name: ticket
description: Create, update, validate, and audit fablethread roadmap tickets. A delta over the global ticket skill — fablethread's roadmap/ generation, new-ticket.py, ticket-ID assignment, and eval-ticket discipline.
---

Fablethread roadmap tickets. The core conventions — frontmatter schema, status lifecycles, ticket IDs (`F`/`B`/`I`/`E`-N), type prefixes — live in the global `ticket` skill and in `roadmap/README.md`, which is this repo's authoritative schema. Read `roadmap/README.md` before acting. This skill covers only the fablethread-specific parts.

## Create

1. Infer the type (bug / feature / improvement / eval); if ambiguous, ask with the `question` tool (recommended option first).
2. Run `scripts/new-ticket.py <type> "<summary>" [--slug SLUG] [--status STATUS]` — it handles ID assignment, slug, template loading, frontmatter, and placement. (It is also the manual fallback for interactive use outside agent sessions.)
3. Run `make roadmap` to regenerate the index files.

## Ticket IDs

Fablethread assigns the next available number per type, and never fills gaps:

```bash
ls roadmap/<type>s/ | grep -oE '(F|B|I|E)-[0-9]+' | sort -t- -k2 -n | tail -1
```

IDs are used in commit prefixes (`[<slug>] [B-42]`), PR titles, and the `design` / `plan` / `pr` frontmatter cross-links.

## Update & audit

- Validate status transitions against the lifecycles in `roadmap/README.md`; reject an invalid one with a clear error. `canceled` is allowed from any status.
- Every roadmap file needs YAML frontmatter — the generator skips files without it.
- Update the cross-link fields when a design or PR is created.
- Run `make roadmap` after editing.

## Eval-ticket discipline (ev-run / ev-review)

The eval system is fablethread's behavioral layer, and eval findings become `E-` tickets.

1. **Fill the ticket completely before starting** — scope, phases, expectations, and initial state in the body before the session begins, not a skeleton.
2. **Record progress after every phase** — a timestamped entry: what was observed, what changed, what the next phase targets.
3. **The ticket is long-term memory between compactions** — specific observations, turn numbers, mechanical details, and reasoning. Vague notes are as bad as no notes.

`ev-run` creates one `E-` ticket per eval session (eval group path, phase report links, all findings). `ev-review` creates one per session when new issues warrant tracking; its report lives within the eval ticket.

## Done when

The ticket is created, updated, or audited with valid frontmatter, correct type, valid status, unique ID, correct placement, and the index regenerated via `make roadmap`.