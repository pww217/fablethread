# Archived tests (ccya era)

These are the June-2026 test files, moved here — not deleted — per the history-is-cold-storage rule.

They are zombies: every one imports the dead `ccya` package (the project was renamed to `fablethread`), so they fail at collection against the current API. They predate the rename and were never updated.

The live test layer is `tests/` at the repo root. It is intentionally empty until a change demands a test — see the estate testing policy in the global AGENTS.md (tests must be substantive, earn their place by naming the regression they catch, and aim at fragile deterministic logic). For LLM behavior, the eval system (`evals/`, the `ev` skills) is the behavioral layer.

If a test here is ever worth resurrecting, rewrite it against the current `fablethread` API and expected values from the requirement — do not un-archive it as-is.