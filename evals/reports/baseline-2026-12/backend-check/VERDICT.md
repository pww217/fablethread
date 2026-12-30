# Backend check verdict — 2026-12-30

**Verdict: `different`** — and the check could not be completed as designed, because the reference server (Joseph) also failed a test. Per Step 7b rule 5 ("If a Joseph reply fails a test, stop and tell the owner"), no baseline runs were started.

## Reasoning

The Mac failed tests 1, 2 and 3 on both scenarios (empty reply on ruling; the narrate call was rejected by the server with an error), which makes the verdict `different` under rule 6. But Joseph — the reference — failed test 1 on the narrate scenario with an empty reply, so under rule 5 the work stopped and the owner is told instead of proceeding. The `different` fallback (all 15 runs on Joseph) is also not runnable: Joseph's narrate call produces no content at all, so no run on either server could produce narration.

## The four replies

| File | Result | Test outcome |
|---|---|---|
| `joseph-narrate.txt` | **Empty reply.** The model spent the whole 16,384-token context on reasoning: 5,388 prompt tokens + 10,996 completion tokens (all `reasoning_content`), exactly `num_ctx=16384`. No content. | Fails 1 and 2 → stop rule (rule 5) |
| `joseph-ruling.txt` | A reply: one JSON object, `{"intent": "The player has not provided an input.", "impossible": false, "reason": "No action provided", "scene_motion": "hold"}` — grounded in its prompt (2,310 prompt tokens, 54 completion tokens, 1.2s). | Passes 1–3 |
| `mlx-narrate.txt` | **Error, not a reply.** oMLX prefill memory guard rejected the prompt: "Prefill would require ~55.44 GB peak (current 55.02 GB + KV+SDPA 425.68 MB) but the prefill limit is 55.21 GB". The Mac is near its Metal memory cap. | Fails 1 |
| `mlx-ruling.txt` | **Empty reply.** The model spent 32,768 completion tokens (OMLX's output cap) on reasoning over 693 seconds and produced no content. | Fails 1 and 2 → verdict `different` (rule 6) |

Quotes required by the design cannot be given for the three files with no reply; the only reply that exists is quoted in the table above.

## What the evidence shows

1. **Both chosen models are reasoning models.** A plain probe ("Say hello in one word.") returns `reasoning_content` plus `content` on both servers. The engine prompts were built for the non-reasoning default model (`gemma-4-26b-a4b-it`, the Dec 10 runs). On the engine's larger prompts the reasoning eats the whole output budget: Joseph hits `num_ctx=16384` (narrate: no content), the Mac hits OMLX's 32,768-token output cap (ruling: no content; `prepare_seed` in the Step 6 verification run: 32,768 tokens of non-JSON, twice).
2. **The Mac has no memory headroom.** Its prefill memory guard rejects prompts once ~55 GB is in use; fixing that would mean freeing memory or changing server config, which the design forbids during an eval ("Do not load, unload or switch models on either server").
3. **The re-rendered prompts are missing the player input** (pre-existing tooling bug, affects both servers equally): `build_prompt_context` in `fablethread/ev/prompt_context.py` hardcodes `"user_input": ""` for the ruling and narrate streams, so `prompt-eval call` without `--from-events` renders `=== PLAYER INPUT ===` empty. The original turn-11 engine prompts (in the run's `prompts.jsonl`) do contain the revolver input. So the four commands did not send the "same two real engine prompts" the design intends; a bug ticket records this.

## What is needed from the owner

The baseline cannot proceed with the current model choices and server settings. Every path forward changes something the design or the owner decisions fixed:

- Use a non-reasoning model on both servers (owner decision 2026-12-27: "nothing in an eval may request any other model").
- Raise `llm.num_ctx` for Joseph and the OMLX output cap / memory guard on the Mac (changes run conditions; also the Mac memory issue needs server-side action).
- Wait for servers/models whose reasoning fits the engine's prompts and budgets.

No run directories were kept; the two Step 6 verification runs were deleted as the design requires.
