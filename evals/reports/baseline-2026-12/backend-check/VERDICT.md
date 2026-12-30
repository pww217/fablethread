# Backend check verdict — 2026-12-30 (re-run #2, 4-bit Mac model)

**Verdict: `alike`** — continue with two servers as Step 7c describes.

This re-run replaces the first verdict as the operative one, because the Mac's model
changed between the two runs. The first check compared Joseph's
`gemma-4-26b-a4b-it-abliterated-i1` against the Mac's 6-bit
`leonsarmiento--Huihui-gemma-4-26B-A4B-it-6bit-XL-mlx`. The Mac now runs
`mlx-community--Huihui-gemma-4-26B-A4B-it-qat-q4_0-unquantized-abliterated-4bit-msq`
(15.91 GB, 4.30 bpw MLX Smart Quantize mixed precision, QAT-lattice-aligned,
abliterated, VLM engine, 16,000-token window, DFlash on with the
`z-lab/gemma-4-26B-A4B-it-DFlash` drafter at bf16). The first verdict's artifacts are
kept unchanged in `../backend-check/`; these are in `../backend-check-4bit/`.

## Reasoning

All four replies answer, hold the right shape, stay grounded in their prompts and read
as the same game. The two ruling replies are one JSON object each with **identical
keys** and the same values for `target`, `impossible`, `scene_motion`, `check` and
`selected_beat`; they differ only in prose wording of `intent`, `intent_verb` and
`reason`. The two narrate replies are vivid noir prose in the same voice covering the
same beats. The Mac reply is, if anything, marginally stronger than on the first check:
it now **includes** the mandated new character (Thomas Owens), which the 6-bit build
omitted — the one caveat from the first verdict is gone.

## The four replies

| File | Result |
|---|---|
| `joseph-narrate.txt` | Story prose, grounded (Smith and Wesson Model 10, Aaron Shaw, the ledger, Biagio Spallanzani, the morgue, Thomas Owens). Uses the mandated new-character name. |
| `joseph-ruling.txt` | One JSON object (markdown-fenced; the engine's `_find_json` parses fences). |
| `mlx-narrate.txt` | Story prose, grounded, same beats; introduces no new character beyond the mandated Thomas Owens. |
| `mlx-ruling.txt` | One JSON object, keys identical to Joseph's. |

Quotes, one from each reply:

- Joseph narrate: "The shot cracks against the brickwork above Aaron Shaw, spraying red dust that rains down on his soot-stained face."
- Mac narrate: "The shot rings out with surgical precision, a crack that echoes through the basement and sends a spray of red brick dust raining down onto Aaron Shaw's soot-stained shoulders."
- Joseph ruling: `"intent": "Christopher draws his revolver to intimidate Aaron Shaw and lunges to retrieve the ledger before Spallanzani."`
- Mac ruling: `"intent": "Christopher fires a warning shot and lunges to snatch the ledger before Spallanzani can reach it."`

## Tests 1–4

1. **Both answered** — all four files hold a reply, no error message. Exit code 0 on all
   four `prompt-eval call` commands.
2. **Right shape** — both narrate replies are story prose with no preamble, list or
   remark about the task; both ruling replies are one JSON object with the same eight
   keys (`intent, intent_verb, target, impossible, reason, scene_motion, check,
   selected_beat`), verified by parsing both replies and comparing sorted key lists.
3. **Grounded** — every reply uses the place, characters and situation of its prompt and
   contradicts none. Joseph is the reference server and passes every test, so the check
   continued (test 5).
4. **Alike in quality** — the rulings are equivalent; the narrates share voice, imagery
   and coverage of the same beats. A reader would accept either narrate as coming from
   the same game. Nothing is flat, generic, broken off or repetitive.

## Caveats

1. **The re-rendered prompts are an approximation of the original engine prompts**
   (known limitation of the re-render path, identical on both servers, so the comparison
   stays valid): the mandated new-character name is computed differently ("Thomas Owens"
   here vs "Matthew Martin" in the original turn-11 prompt), and `recent_turns` is empty.
   The B-57 fix put the turn-11 player input back into the prompts; both servers received
   the same prompts.
2. **The two servers are not the same weights.** Joseph runs a GGUF IQ4_XS build of the
   abliterated model and the Mac runs an MLX 4.30 bpw QAT-lattice-aligned build of the
   same abliteration. Their outputs will differ in wording, as the quotes show. The
   verdict is that they are *alike in quality and behaviour*, which is what Step 7b
   asks for — not that they are identical.

## What the verdict decides

`alike`: continue with two servers. Steps 7c–9 run as the design describes — noir-1930s
and space-western on the Mac, zombie-survival, golden-piracy and allied-ww2 on Joseph.
