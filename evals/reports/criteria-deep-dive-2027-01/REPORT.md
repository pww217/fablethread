# PRD criteria deep-dive — 2027-01-02

**What this is.** A headless, per-criterion analysis of the eight PRD criteria (C-1…C-8)
plus one cross-cutting question the owner raised (severity integrity). For each: what the
PRD claims, what mechanics actually exist, what the preserved evidence shows, the gaps,
and a verdict on whether the mechanics earn their keep. Subjective verdicts are judgment
on evidence, explicitly marked; they are not owner-validated.

**Method.** Read-only analysis of preserved artifacts (`evals/runs/`, `evals/reports/`,
code, prompts) by five analyst passes (local MLX models); integrated and verdict-ed by
the lead session. **No inference was run and no new game runs were made.** The v2 re-score
(E-22) remains frozen pending owner authorization; no `v2-novelty` numbers exist anywhere
in this report. Preserved v1 scorecards are the canonical record.

**Corpus.** 35 complete preserved runs (15 baseline + World-off ablations, Dec 2026;
20 head-to-head, Jan 2027), their per-run and group scorecards, and raw `events.jsonl`.

**Provenance.** Analyst deliverables are preserved verbatim under `analysis/`:
severity integrity (`ses_d2ae4ef9affeIHuYVaWvgngGA2`), C-2/C-8 (`…affe6UFygVQHwfLIFc`),
C-3/C-7 (`…affdDCT2HYPzQ1ELIg`), C-5/C-4 (`…affc0QcNv2mq7WW3Qp`), C-1/C-6
(`…bffe0oTqWwz71ajNZY`).

**Verification by the integrating lead.** Re-verified: the group-report column-shift bug
(code read + stub test; fixed this cycle, see finding 1); the golden-piracy C-4 ablation
delta (−50.0 pp, `baseline-2026-12/SCORECARD.md:43` vs E-22's ±35 pp band; the E-22 sweep
skipped it — correction recorded in E-22); the roll-band distribution (recount: 44.3%
struggle bands over 62 run dirs / 1,218 rolls, matching the analyst's 43.0% over the
50-run preserved cycle). Passed through with method documented in `analysis/`: the C-3
scene-end recomposition (63% artifacts), the 57.8% thread-advance violation rate, the
model-ism and roster probes, and the Appendix-B reconstruction.

---

## Verdicts at a glance

| Criterion (tier) | Instrument that exists | Verdict | Confidence |
|---|---|---|---|
| C-1 remembered cast (1) | none — owner-only by design | n/a by design; the scoped-out deterministic proxy would surface the roster-bloat signal nobody watches | med |
| C-2 world trace (0) | judge v1 (audited too-lenient); v2 rule in code, frozen | **does not earn its keep** (v1); no trustworthy C-2 measurement until an authorized v2 re-score | high |
| C-3 chosen exits (0) | forced-exits count (invalid as built) + relief/pushback | **does not earn its keep as written**; relief/pushback answers a different (design-doc) question, noise-dominated | high |
| C-4 earned convergence (1) | `thread_pickup` (recurrence) | honest, cheap, stable — but recurrence is not convergence; the PRD's bar was never tested | med |
| C-5 consistency (0) | judge behavioral-consistency measure; PRD claims "fully deterministic" | **does not earn its keep as written**; preserved evidence partly misattributed and unverifiable; rename/evaporation instruments absent | high |
| C-6 voice (floor) | none; the prompt's own banned list is unverified | the deterministic floor is the cheap honest half and earns a place — it was dropped with the holistic rating | high |
| C-7 rhythm (2) | `rhythm()` 0–3 roll-texture | earns keep **only** as a cheap texture indicator; PRD Appendix B never implemented or calibrated and would invert the verdicts (3/35 vs 22/35) | med |
| C-8 next-minute hook (2) | `hook_payoff` (thread closure) | **does not earn its keep as C-8** — wrong construct; "voluntarily continues" is unobservable in the corpus | med-high |
| Severity integrity (cross-cutting) | nothing measures consequence proportionality | owner hypothesis **not supported as stated**; a weaker structural version is supported | med |

---

## Severity integrity — the owner's question

Hypothesis: aligned models are structurally sycophantic, so real drama cannot exist — bad
rolls get leeway, nobody dies, no disasters; abliterated models make dark outcomes possible.

**Not supported as stated** (judgment, med confidence, on the evidence below):

- The dice are not rigged soft: **43% of preserved rolls land in struggle bands**
  (fail 30.2 / setback 7.3 / crit_fail 5.5; lead recount 44.3% corpus-wide). Rolls occur
  on ~95% of turns.
- Physical crit_fails commit real costs across all five genres and both hosts — injuries
  (`condition_added(Bleeding)`, `Pinned`, `Exhausted`), lost items (`inventory:removed`
  of pistol, rope, pry-bar), abandoned threads. The "NPCs die" prompt clause
  (`narrate_system.j2:75`) and the binding fail-band section (`:31–35`) are visibly working
  for physical outcomes. Examples with run paths in `analysis/severity-integrity.md`.

**But a weaker structural version holds** — the benefit of the doubt is real, and it is
architectural, not model sycophancy:

- **No commitment device exists.** A roll band produces advisory directive text only;
  state mutation is proposed by the extraction LLM. ~44% of struggle turns commit **zero
  negative state** (Joseph 43.4%, Mac 44.8%). I-39 (2026-07) removed crit_fail's one
  forced negative effect ("gain a condition") and never replaced it.
- **Social failures rarely cost the PC:** 47% of social-verb struggle turns commit zero
  negative state (vs 33% for other verbs); the standard crit_fail rendering is "the NPC
  does not flinch" — sometimes while the state *improves* the PC (`condition_removed`,
  thread advanced on a crit_fail).
- **The record prompt's anti-softening rule is violated 57.8% of the time** — thread
  advancements committed on fail/setback/partial turns despite `record_user.j2:23`'s
  explicit prohibition. Nothing enforces or detects it.
- **The prompt stack argues with itself:** narration is told to harden; `world_system.j2:68`
  instructs the world step to prefer "room to recover" on fail/setback — softening is
  instructed in the layer that runs *after* the consequence.
- **Two quiet pre-narrator biases:** stat-based difficulty adjustment (stat-4 PCs get a
  guaranteed easier roll) and near-miss softening (fires on 31% of fail turns). Both are
  recorded in events and reported nowhere.
- **The abliteration question is untestable on this corpus:** every scored run is
  abliterated on both hosts (I-49 owner mandate, one source model). The only
  aligned-vs-abliterated pairs (Dec-24/25 stress tests, n=15, confounded) point the
  *opposite* way — the aligned runs committed more severe physical conditions. Inconclusive,
  but it does not support "the aligned model is the softer one."
- **The scorecard institutionalizes the softening it should measure:** C-3 relief passes
  at 50–100% — the game helping struggling players is recorded as a *pass* — while C-2's
  "dice honesty" clause (PRD:197, Tier 0) has no measurement at all.

**Where severity gets lost, ranked:** (1) rules layer — no band→state commitment,
difficulty bias, near-miss softening; (2) record layer — the thread-advance rule broken
58% of the time; (3) world layer — the recovery instruction; (4) narrator discretion —
least for physical outcomes, but the only place social-failure costs could land.

**A commitment device that fits the existing architecture:** (a) deterministic consequence
slot applied *before* narration — on fail/setback/crit_fail the rules layer picks ≥1
genre-generic negative commit (condition / inventory loss / thread setback) and the apply
phase commits it; extraction may add costs, never remove them; (b) a deterministic
`band_state_consistency` checker comparing each turn's band to its `changes` — cheap,
offline, catches both zero-commit cases and narration fabrications (e.g. `1134` T20's
`failed_remove` ×2); (c) enforce the record rule at apply time instead of asking;
(d) strike or re-scope `world_system.j2:68`.

---

## C-2 · World trace (Tier 0)

- v1 measure: 573 dramatic actions judged across 35 runs, 94.4% "traced". The bar (≥80%†)
  is vacuous under v1: 34/35 runs pass, including all five World-off runs (85.7–100%).
  The World step was built for C-2 and the criterion cannot see it (±7.3 pp deltas inside
  a ±13 pp noise band).
- The leniency was in the judge question by design ("a witness reacts" was an explicit
  yes-example). E-22's audit + the owner's calibration sheet (agreement 2/8) established
  the credited "traces" are mostly reactive NPC affect, player-action restatements, and
  mental-state claims. Re-read evidence confirms verbatim (World-off allied-ww2 at 96.4%
  credited "his jaw tightens"; the player's own shoulder-slam credited as a trace).
- Trigger precision is poor: 16 of 30 turns flagged "dramatic" in one zombie run include
  "grab the edge of the grating to steady myself". 2 of 6 Appendix C taxonomy classes are
  absent from the lexicon; no per-class tagging, so the PRD's per-class latency indicator
  is unimplementable.
- The judge never sees engine state (design principle), so "a changed state the player can
  point at" is proxied entirely by prose; the PRD's deterministic state-diff audit is
  design-only. The owner spot-check field is blank in all 35 scorecards.
- **Verdict (high confidence): the v1 mechanic does not earn its keep.** It measures
  narration liveliness, not world trace, and cannot arbitrate the World step's earn-test
  in either direction. The v2 novelty rule is the right instrument but has zero numbers and
  is frozen. Read the preserved 94.4% as "the narrator always depicts a reaction".

## C-3 · Chosen exits (Tier 0)

- The only "exits" instrument — forced-exits-while-progressing — is invalid as built:
  recomposing all 425 flagged scene-ends from raw events, **63% are not scene exits**
  (35% double-counted attribution, 28% phase-transition artifacts where location never
  changed). It cannot distinguish expulsion (forbidden) from dignified player exit or
  scene resolution (both permitted). Literal pass bar (zero): **0 of 35 runs pass**.
- What actually ends scenes is the engine's pacing machinery: of 73 progress-band
  location-change ends, **49 happened on a Scene Imperative turn** (scene age ≥5, ≥3 in
  combat) — mid-progression, no player intent. PRD §3.9:203 forbids expulsion as a rhythm
  tool; the engine's dominant scene-end mechanism is a rhythm tool. Whether it *reads* as
  expulsion to a player is untested — no instrument records it.
- Player exit intent is absent from the corpus (4 of 425 scene-ends adjacent an
  exit-word input; eval personas never try to leave), so measure (b) is unmeasurable
  headlessly. PRD:146's "checker exists" is stale — no C-3 checker exists.
- The well-built half (relief/pushback, the design doc's pacing redefinition) is
  noise-dominated: 1–8 items per run (one item = 25–50 pp), pushback at 90% corpus-wide is
  a measure that cannot fail, relief is 46% engine dice-softening. Ablation deltas
  (−54.2, −42.5 pp relief) don't survive the noise rule; forced exits were never ablated.
  The two owner-validated judge items in the whole corpus are the C-3 sheet items (q9/q10).
- **Verdict (high confidence): does not earn its keep against the criterion as written.**
  What would change the mind: an exit-reason field on scene-end events + owner review of
  even 5 of the 73 engine-nudged ends; one instrumented session with exit attempts; a
  world-on/off comparison that includes forced exits.

## C-4 · Earned convergence (Tier 1)

- `thread_pickup` (deterministic, stable): share of created threads updated on a later
  turn. It measures **recurrence, not convergence** — a run creating 2 threads and
  updating both repeatedly scores 100% with no narrowing; scatter is invisible. The design
  doc's rationale ("a story that tightens works a few threads") acknowledges the proxy is
  indirect; focus is computable from data already written (thread counts/urgency per turn,
  goal-string trajectory, add/resolve churn) and no audit computes it.
- The pass bar's owner half (state the question, rate ≥3/5†) was never collected; owner
  sections are blank in all 35 scorecards. Denominators can vanish (run 0251 created zero
  threads → C-4 and C-8 both drop out silently).
- Noise band ±35 pp swamps typical same-genre gaps; single-run comparisons are nearly
  uninformative. **Ablation correction:** the golden-piracy world-off delta (−50.0 pp)
  exceeds the band but was skipped by E-22's sweep — n=1 per side, suggestive at best, but
  the sweep was incomplete (see finding 2).
- **Verdict (med confidence): honest signal, wrong construct.** As a leading indicator it
  earns a place as the only deterministic thread signal; as C-4 it fails the PRD's own
  question. One debrief answer or a focus-continuity audit would settle it.

## C-5 · Consistency (Tier 0)

- The PRD names a **fully deterministic** instrument (name-lock/F-10 state diff, zero
  tolerance). None of the three nouns it bars on is instrumented: F-10 never left
  `scoping` (7 months, urgency 4); the checker named `location_description_consistency`
  is a length floor; condition loss is silent by design (TTL expiry, default 10). The swap
  to an LLM judge measure has **no recorded owner decision** — the design doc records
  replacements for C-2/C-4/C-7/C-8 but is silent on C-5.
- What shipped: a judge asked whether early-appeared NPCs' later behaviour matches a
  final-state description. Preserved evidence is worse than "no quotes" (E-22's phrasing):
  quotes are haphazard, frequently **about the wrong character** (descriptor entries like
  "Unnamed Guard" / "Approaching Vessel Crew" match incidental tokens; one entry quotes the
  *player* sprinting), and the judge's reference description is never printed — so even
  quoted contradictions can't be verified from the file. E-22 dropped C-5 from the
  calibration sheet for this reason.
- State can never rename an NPC (write-once names; a narrator rename creates a *second
  dossier* the sampler counts as a separate character). The rename churn that made C-5
  Tier 0 — still visible in the Dec-10 noir state file (Isaac/Adam, Aaron/Matthew,
  Michael×2, three Matthews) — has never been re-measured; R4, which §6.1 requires before
  the MVP-bias flip, produced no artifact.
- **Verdict (high confidence): does not earn its keep as written** — it can neither pass
  nor fail the Tier-0 bar, and the question the PRD asks has zero instrumentation. The
  cheapest high-value offline addition: a deterministic duplicate-dossier/rename audit over
  the 35 preserved runs' compendia (zero LLM calls), which would price whether identity
  drift is an open or closed risk.

## C-6 · Voice (quality floor)

- Dropped as a criterion by recorded owner decision ("a score would not say what to fix")
  — but that rationale applies to the holistic voice-fit rating, not to the deterministic
  floor, which was dropped with it. The PRD still advertises the model-ism instrument.
- **The repo's only model-ism list lives in the prompt and nothing checks it**
  (`narrate_system.j2:87` watchlist, `:143` BANNED WORDS). Probes over the 20 h2h runs:
  *predatory* — **66 hits across every preserved run set** (34 Joseph / 32 Mac), quotable
  violations ("a predatory glare", "predatory triumph"); watchlist *rhythmic*/*sudden* at
  6–12× the prompt's own 20+ fallback threshold; "the air smells of" — 0 hits, that ban
  holds. Against the prompt's own list, the PRD's "zero model-ism hits" floor **fails every
  preserved run**. (Irony: the prompt's mandated example phrasing, "A flicker of torchlight"
  at `:120`, is itself a textbook model-ism.)
- Host comparison: Mac side ~1.9× hard model-ism density (0.71 vs 0.38/1000w), but
  within-host run-to-run spread spans the gap, and both hosts serve the same abliterated
  weights — it measures serving/quantization, not abliteration.
- **Verdict (high confidence): the deterministic floor earns a place and costs ~20 lines**
  — a checker grepping narration for the prompt's own banned/watchlist words, emitted as a
  defect signal. Whether "predatory glare" should *fail* a zero-tolerance floor is owner
  curation, not engineering: the list needs the owner's nose before it gates anything.

## C-7 · Rhythm (Tier 2)

- The implemented `rhythm()` is a 0–3 roll-texture scale (fail +1, setback/crit_fail +2,
  dramatic +1), **not** the PRD's Appendix B index (0–10, urgency term included). The
  design doc deliberately dropped the urgency term (saturated, "the engine's opinion of
  itself"); the PRD was never updated. The two definitions **invert each other's verdicts**:
  22/35 runs "have both" under the code's measure vs **3/35 under Appendix B** (lead
  pass-through; the analyst's reconstruction), and flatline>6 in ~29/35 vs 4/35.
- **The calibration the PRD itself requires never happened** ("Calibrate against the four
  saved runs… before treating any C-7 pass/fail as real" — PRD:378; the 2026-12-10 runs
  exist, one was retro-scored with the *code* measure, no calibration artifact exists,
  thresholds were never ratified).
- Calm is partly a player-vocabulary artifact (score 0 requires no dramatic verb in the
  player input; aggressive persona types them 89% of turns → 4 of 7 allied-ww2 runs have
  zero calms). The group table's C-7 cells are sums of counts mislabeled as means.
- The engine's actual shape machinery (phase machine, respite beats, BREATHER) is
  deliberately walled off from the measure and never meets it: **85% of turns run in
  tension phases, 5.4% in BREATHER** — the "constant temperature" risk is real and on the
  tension side (evidence for the bias; mapping to felt experience is unconfirmed).
- **Verdict (med confidence): earns keep only as a cheap deterministic texture indicator,
  not as the C-7 criterion.** The Appendix B calibration is fully offline and ~zero cost —
  it is the single cheapest unskipped step in this report.

## C-8 · The next-minute hook (Tier 2)

- No hook-presence instrumentation exists anywhere. The PRD's version was deliberately
  rejected (it "cannot fail") — right call — but the replacement, `hook_payoff`, measures
  **thread closure** (and shares C-4's denominator: identical engaged-thread sets). C-8 =
  "what happened to the threads C-4 counted." Nothing measures whether a turn's narration
  leaves a reason to act next turn.
- The engine's real hook machinery is unscored: the World step's beat candidates ride into
  the next turn as `pending_gm_beat` — present in every `events.jsonl`, measured by
  nothing.
- "Voluntarily continues" is unobservable in the corpus: all 35 runs are persona-driven,
  fixed 30 turns, machine-paced (mean 9.1 s between turns); there is no decision point at
  which a player could continue or not. The one saved human session has an empty events
  file. The debrief question that would carry it (Appendix A Q4) isn't even in the
  scorecard's owner section.
- Values are bimodal and fragile: 10/34 measured runs at exactly 0.0%; engaged
  denominators ≤2 in 6/35 runs (one thread flips the rate 25–100 pp); within-server spread
  reaches 70 pp (allied-ww2 1152: 0.0% vs 1157: 70.0%, minutes apart).
- **Verdict (med-high confidence): does not earn its keep as C-8.** A stable, cheap
  thread-hygiene signal filed under a criterion it does not measure. Either build a
  failable end-of-turn hook check (pending beat directed at the PC, unresolved threat, open
  question — deterministic from state) or amend the PRD to say what C-8 now means.

## C-1 · Remembered cast (Tier 1)

- No measurement of any kind, by recorded owner decision (eval runs "cannot measure" the
  recall half — true). But the deterministic proxy half was computable from day one and
  was scoped out wholesale; the PRD still advertises both the audit script and the debrief.
- Probes (3 runs, prototype-grade): **roster bloat** — 31–33 NPCs per 30-turn run vs the
  narration prompt's own "6–8 NPCs per scene"; 79–87% of NPCs with ≥2 compendium touches;
  median presence span 3 turns; zero ghosting (append-only compendium — "recurrence" is
  nearly free and nearly meaningless); player attention spread over 15–23 named NPCs with
  max 4–9 mentions. This is the mechanical inverse of "2–3 characters they care about",
  unwatched. The "≥2 scenes" half of the PRD definition is not preservable from current
  data (no scene→NPC mapping in events).
- **Verdict:** the recall half correctly has no automated instrument (building a fake proxy
  would be false precision); the restated deterministic half — roster size at turn 20, span
  distribution, player-name overlap, ghosting count — is ~30 lines and would have surfaced
  the bloat finding in December (med confidence; the bloat may be a persona artifact — one
  run with a concentrated 6–8-NPC roster would show that). The debrief has never run and
  is the single point of failure for C-1 and C-6 both.

---

## Cross-cutting findings

1. **Live bug (fixed this cycle): the group SCORECARD.md means table was column-shifted.**
   `build_group_report` built cells from `SIDE_BY_SIDE_COLUMNS` (ending C-8) under a header
   ending C-8-but-preceded-by-C-5/storms/calms — so the "C-5 contradictions" means cell
   was actually the C-8 rate, "C-7 storms" the C-5 sum, etc. Verified arithmetically in
   both preserved group reports and in code; fixed in `scorecard.py` (means cells now
   ordered to the header; stub-tested). The *preserved* group reports are untouched
   historical artifacts and still carry shifted means rows — their per-run tables and
   side-by-side tables are correct, and E-22's numbers were safe (it used those). Any
   future group report is now correct.
2. **Correction to E-22: the ablation sweep skipped the C-4 column.** E-22's "no delta
   survives" paragraph enumerates C-2/C-3/C-8 deltas but never evaluated C-4. The preserved
   side-by-side shows golden-piracy C-4 −50.0 pp (100.0 → 50.0), which exceeds E-22's own
   ±35 pp C-4 band. Both sides are n=1 (the baseline mean rests on one measured run; 0251
   created zero threads), so it remains suggestive at best — but the earlier flat claim
   "no World-off ablation delta survives" was overstated. Correction recorded in E-22.
   Related: the side-by-side table has no C-5 or C-7 column, so "the World step doesn't
   affect consistency/convergence/rhythm" was never tested either.
3. **PRD/instrument drift is pervasive and undocumented.** C-5 claims "fully deterministic"
   while shipping a judge call (no recorded decision); C-7's Appendix B is stale in both
   directions; C-3's "checker exists" is false; C-1/C-6 leading indicators still advertised
   after deliberate cancellation. A reader of the PRD believes instruments exist that were
   cancelled, built, or never made. The PRD needs a reconciliation pass (owner's call —
   prompts/PRD wording changes are not ours to make unasked).
4. **The owner channel is empty on every criterion.** 140/140 owner answer fields blank
   across 35 scorecards; the debrief never ran; Appendix B thresholds never ratified; C-8's
   debrief question isn't even in the scorecard. The owner's one substantive calibration act
   (the 10-question sheet) overturned 6/8 judge calls — direct evidence the un-calibrated
   "provisional" labels understated disagreement. The optional 15–20 min owner session
   remains the only path to C-1 recall, C-4/C-6 ratings, C-3(b), and the C-7 shape check.
5. **The World-step earn-test is blind.** The ablation omits C-5, C-7 and forced exits;
   C-2 (the criterion the step was built for) has a broken ruler until the authorized v2
   re-score; the step's actual output (beat candidates) is measured by nothing; the only
   surviving signal is at-most-suggestive relief in two genres. The step costs ~12% of every
   turn's tokens and is currently judged on instruments that cannot see it.
6. **Small-denominator rates dressed as percentages.** Relief/pushback cells rest on 1–8
   items; pushback at 90% cannot fail (against the repo's own principle); C-8 denominators
   ≤2 in 6/35 runs; C-4 ±35 pp band vs same-genre gaps. The E-21 "50 pp spread"
   mis-citation (a C-3 relief pair quoted as C-2, recorded in E-22 but never corrected in
   the report) shows how easily these numbers travel between criteria uncorrected.
7. **Roster bloat and model-ism floor are two concrete, unwatched quality signals** sitting
   in preserved data, each ~20–30 lines of deterministic checking away from being caught
   automatically (C-1 restated proxy; C-6 grep of the prompt's own list).

## Cheapest next instruments (all offline, ranked)

1. `band_state_consistency` checker — band ↔ committed `changes` per turn; catches zero-commit
   softening and narration fabrication; the first instrument pointing at Tier-0 "dice honesty".
2. Appendix B C-7 calibration over the 2026-12-10 runs — data exists, ~zero cost, the one
   gate the PRD placed on C-7 verdicts.
3. Duplicate-dossier/rename audit over the 35 runs' compendia — prices C-5 identity drift,
   settles whether F-10 is an open risk.
4. C-6 banned-word checker (grep the prompt's own list as a defect signal) and C-1 roster
   audit (~30 lines each; probes in `analysis/` are prototypes).
5. Surface `dshift` (difficulty drift) and near-miss softening rate per run — already
   recorded in events, reported nowhere.
6. The owner session (15–20 min) — the only path to C-1/C-6/C-4 ratings, C-3(b), C-7 shape;
   and the authorized v2 re-score remains the only path to a real C-2 number.

## Staleness findings collected

- `docs/PRD.md:146` — "existing scene-age/exit-reason events (checker exists)": no C-3
  checker, no exit-reason event.
- `docs/PRD.md:178,297` — tension-index measure "needs Appendix B definition": definition
  exists, never implemented, PRD stale vs the design decision.
- `docs/PRD.md:163,166` — C-5 "fully deterministic": ships a judge measure, no recorded decision.
- `docs/PRD.md:291,296` — C-1/C-6 leading indicators advertised after deliberate cancellation.
- `evals/reports/head-to-head-2027-01/REPORT.md:126–127` — 50 pp spread example mis-cited
  (C-3 relief pair quoted as C-2); recorded in E-22:191–194, not corrected in the report.
- `docs/ev/CHECKERS.md:243–250` — `location_description_consistency` name/behavior mismatch
  (plus a recorded AND-logic bug); `:79,175` — `arc.visible_goal` naming no longer in code.
- PRD Appendix B:378 — "four saved runs": eight 2026-12-10 run dirs exist, one scored.
- `docs/design/eval-scorecard-baseline-design.md` — silent on the C-5 deterministic→judge swap.