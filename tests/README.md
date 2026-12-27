# Tests

The live test layer. Intentionally empty until a change demands a test.

A test earns its place by naming the regression it catches in one sentence — see the estate testing policy in the global AGENTS.md. Default is no new test; tests must be substantive, useful, non-duplicative, and aimed at fragile, deterministic logic. Expected values come from the requirement, never copied from the implementation.

For LLM behavior, the eval system (`evals/`, the `ev` skills) is the behavioral layer; keep this layer small and invariant-focused.

The old ccy a-era tests are archived in `archive/tests/` (they import a dead package and no longer run).