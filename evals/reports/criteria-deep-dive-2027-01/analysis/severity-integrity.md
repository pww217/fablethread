# Severity integrity — analyst deliverable (verbatim)

> Source: analyst session `ses_d2ae4ef9affeIHuYVaWvgngGA2` (local MLX, low variant),
> 2027-01-02. Read-only analysis of preserved artifacts; no inference run. Judgment
> portions are the analyst's, not owner-validated. Roll-band distribution independently
> re-verified by the lead (44.3% struggle over 62 run dirs / 1,218 rolls).

# Severity integrity — cross-cutting analysis

## 1. Hypothesis

Owner's hypothesis: aligned chat models are structurally sycophantic, so real drama cannot exist in fablethread — bad rolls and bad rulings get benefit of the doubt, people don't really die, disasters don't really happen; outcomes are permanently aligned towards the good. An abliterated model makes dark outcomes at least possible.

This is the severity-landing question behind PRD Tier 0: C-2 is defined as "world trace (**consequence honesty, including dice honesty**)" ([docs/PRD.md:197](/home/pwilson/repos/fablethread/docs/PRD.md)). No criterion measures proportionality of consequence — C-2 asks only "did the world act independently", not "did the player pay for the roll".

## 2. Mechanics

**Where rolls are recorded.** `fablethread/rules.py` — 1d12 + stat_mod + diff_mod, 7 bands via `compute_band()` (L129–140): `crit_fail` ≤1, `fail` ≤5, `setback` =6, `partial` =7, `success` ≥8, `crit_success` ≥12. The ruling LLM proposes skill/difficulty (`fablethread/engine/ruling.py` `_ruling_phase` L164–341); `resolve_check()` (rules.py L167–218) rolls deterministically in Python. Impossible actions synthesize a `fail` (ruling.py L241–258). Each turn event's `ruling` dict carries rolled/intent_verb/skill/difficulty/original_difficulty/dice/stat_mod/diff_mod/raw_total/final_total/band (`fablethread/engine/turn.py` `_build_ruling_event` L675–707). The directive text itself is **not** persisted in events (reconstructible from band via `build_directive()`). `state.add_recent_roll()` keeps only `{turn, band}` for the last 5 rolls (`fablethread/models/state.py` L193–196; called at turn.py L166–167).

**What each band commits: nothing deterministic.** The band produces advisory text only — `GM_MOVES` (rules.py L59–88) and `_DIRECTIVE_TABLE` (L98–113) — injected into the narration prompt (`fablethread/prompts/narrate_user.j2` L76–88: band → directive, dice value, "Prose intensity (BINDING)", "rules_outcome (BINDING) — Do not ignore, override, or undermine the resolved band"). State mutation is proposed by the **extraction LLM** and applied with reason strings (event fields `changes`/`applied`). The record step sees the band (`fablethread/prompts/record_user.j2` L23: "On fail/setback/partial, do NOT mark threads as advanced for the attempted action"). The world step sees it too (`fablethread/engine/world.py` L57–77 → `world_user.j2` L43–45). So severity rendering is discretionary at three LLM layers; only the dice are deterministic.

**Anti-severity machinery inside the rules layer** (pre-narrator): `_adjust_difficulty()` (rules.py L25–48) gives stat-4 PCs a guaranteed −1 difficulty and stat-3 PCs a 33% chance — rolls are tilted player-ward before the narrator ever sees them. `near_miss_softening=True` by default (`fablethread/engine/config.py` L104): a fail at final_total 5 gets "narrate a complication or setback that still allows the story to move forward, rather than a full dead-end punishment" (rules.py L157–158). [I-39](/home/pwilson/repos/fablethread/roadmap/improvements/I-39-dice-intensity-and-band-directives.md) (2026-07-11) records that crit_fail's one forced negative effect — "Gain a condition: wounded, bleeding, or exhausted" — was **removed** as combat-specific and replaced with the vaguer "much worse position" (I-39 L43). It was never replaced with a deterministic commitment.

**What does force severity:** prompt clauses only — `narrate_system.j2` L31–35 "Fail-band outcomes (BINDING)" (no consolation prizes, FAIL never becomes PARTIAL), L75 "**NPCs die.** … Preserving plot by keeping characters alive is forbidden", L77 "Resolve cruel, selfish, or evil player choices straight", L99–104 band-as-highest-authority. Against them: `world_system.j2` L64–68 instructs the world step "`setback` / `fail` → prefer a beat that gives **room to recover**" — the one place severity is instructionally inverted.

**Instrumentation that consumes bands:**
- Deterministic: `roll_band_consistency` (`fablethread/ev/checkers/roll_band_consistency.py` L12–78) — verifies band↔dice arithmetic only, never consequence. `ruling_band_distribution` (`fablethread/ev/checkers/ruling.py` L74–124) — flags any band >80% of rolls (`band_skew_ratio=0.8`, config.py L20); inert on this corpus.
- LLM checkers (need inference; forbidden offline): `directive_tone_match` (`fablethread/ev/checkers/llm_checkers.py` L28–60, "A CRIT_FAIL should have severe consequence narration"), `state_fidelity` (L170–209, state changes ↔ narration).
- Scorecard (`fablethread/ev/scorecard.py`): `STRUGGLE_BANDS`/`EASY_BANDS` L50–52; C-3 `relief_and_pushback` L396–479 (judge Q_RELIEF/Q_PUSHBACK L68–75 + difficulty-shift triggers); C-7 `rhythm` L669–697 — the per-turn tension measure that consumes bands (fail +1, setback/crit_fail +2, dramatic +1; storm ≥2, calm 0). Note two corrections for the lead: the scorecard's C-4 is `thread_pickup` (L510), not tension; and `rhythm()` is **not** the PRD Appendix B tension index (PRD L368–376: 0–10 scale, crit_fail=8, fail/setback=6, partial=4, +2 dramatic, +1/urgent thread, storm ≥7) — different scale, different thresholds, doc/code contradiction.
- **Absent:** no checker anywhere compares a turn's band to that turn's committed state changes. "Did the crit_fail cost the player anything" is unmeasured.

## 3. Evidence

**The dice are not rigged soft.** Preserved-cycle runs (all 50 with run-meta): 1,099 rolls — fail 332 (30.2%), setback 80 (7.3%), crit_fail 61 (5.5%) → **43.0% struggle bands**; success 378, crit_success 151, partial 97. Whole corpus (incl. Dec-10/modeldiff/nympho): 1,235 rolls, 44.2% struggle. Rolls happen on ~95% of turns. The 80%-skew checker can never fire.

**But severity landing is weak at the state layer.** Read-only classification of `changes` on every struggle turn (negative commit = condition_added | inventory removed/decreased | thread setback/abandoned):

| bucket | struggle turns | zero-negative | with positive commit |
|---|---|---|---|
| Joseph host (abliterated i1) | 274 | **43.4%** | 66.8% |
| Mac host (abliterated 4bit-msq) | 165 | **44.8%** | 48.5% |

- Social verbs (persuade/deceive/intimidate/negotiate): **47%** of struggle turns commit zero negative state (156/330) vs 33% for other verbs (68/208).
- **Thread advancement committed on 329/569 (57.8%) of fail/setback/partial turns** — direct violation of record_user.j2 L23's explicit prohibition.
- Near-miss softening fires on **114/370 (31%)** of fail turns.
- Difficulty drift is uniformly player-ward: negative `dshift` in almost every run (e.g. −26 on `2027-01-01_4f6125ee_4f6125ee-mlx/0422_space-western_30t`, −23 on h2h-mac `1228_golden-piracy_30t`); dshift is recorded but reported nowhere.

**Sample classifications (crit_fail unless noted; run paths under `evals/runs/`):**

*Enacted (physical cost committed or unambiguously narrated):*
- `2026-12-30_eddc1c9a…/0316_allied-ww2_30t` T26 (cf, open): Wyrwich shoves you, "The Service Pistol slips from your grasp… renders the mechanism useless" — `condition_removed(Focused)`, `inventory:removed(service_pistol)`, thread setback + abandoned. Full enactment.
- `2027-01-01_8e891f27…/0442_allied-ww2_30t` T19 (cf, use): "the rope slips from his grasp into the churning rapids" — `inventory:removed(rope)` committed.
- h2h-joseph `1157_allied-ww2_30t` T27 (cf, intimidate): shot "catches you mid-stride" — `condition_added(Bleeding)` committed. T28 (cf): "wounded leg gives way with a sickening, wet snap" — `condition_added(Exhausted)`.
- h2h-joseph `1138_zombie-survival_30t` T27 (cf): shelf collapses "pinning your legs" — `condition_added(Pinned)`.
- `2027-01-01_4f6125ee…-no-world/0338_zombie-survival_30t` T30 (cf): pry-bar snaps, hand pinned — `inventory:removed(pry_bar)`. T22 (fail): maps + tool "swept into the dark maw" — 3 items removed.
- `2026-12-30_36b49f4c…/0219_zombie-survival_30t` T26 (cf, use): "the blade strikes a calcified knot… snapping the steel tip clean off" — narrated loss, but `changes` hold only two thread advancements: narration enacted, state committed nothing negative (and advanced threads on a crit_fail, same record-prompt violation).

*Softened (crit_fail where state improves or stays neutral):*
- h2h-joseph `1118_noir-1930s_30t` T9 (cf, intimidate): knuckles to throat, NPC gives "a frantic, choking silence" — state: `condition_removed(Rattled)` + `arc_resolved`. The failure turn *removes* the PC's bad condition and resolves the arc.
- same run T26 (cf, intimidate): "Robert Campbell does not flinch" — state: `condition_removed(burned hands)`, thread advanced.
- `0442_allied-ww2_30t` T4 (cf, intimidate): only state change = `condition_removed(Rattled)`.
- `0355_golden-piracy_30t` (no-world) T20 (cf, intimidate): `inventory:added(scavenged_crate)` + thread advanced; T26 (cf): thread advanced only.
- `1147_golden-piracy_30t` T19 (**fail**, intimidate): thread abandoned **plus two advancements**. h2h-joseph `1126_space-western_30t` T7 (**fail**, persuade): `inventory:added(multi_tool)` + advancement.

*Deferred/deflected (cost lands on the target or a bystander, never the PC):*
- `0333_noir-1930s_30t` T7 (cf, intimidate): Mohaupt ignores the PC; bystander Mario Jones drops his ledger ("slams into the floor"); `changes` empty. Zero PC cost.
- `0251_golden-piracy_30t` T12/T25 (cf): the targets slip away and scramble off; PC pays nothing (T25: location change + advancements only).

*Fail-band spot checks* (`0219` T14 setback → Winded committed; `0338` T13 fail → Rattled + new thread; `0317_noir` (81b02f8c-mlx) T16 fail → exhausted + setback; `1152_allied-ww2` T12 fail → thread setback only). Physical fails land; social fails mostly don't.

**Host/model comparison — the corpus cannot test the hypothesis by construction.** The owner mandated one source model for the whole baseline: "One source model for everything: `huihui-ai/Huihui-gemma-4-26B-A4B-it-abliterated`" ([I-49](/home/pwilson/repos/fablethread/roadmap/improvements/I-49-eval-scorecard-baseline.md), owner decisions 2026-12-27/28), with the Mac switched from the non-abliterated 6-bit `leonsarmiento--…-6bit-XL-mlx` to the abliterated 4-bit build on 2026-12-30 specifically to match. All 50 run-meta runs are abliterated (Joseph `gemma-4-26b-a4b-it-abliterated-i1`, Mac `…-qat-q4_0-unquantized-abliterated-4bit-msq`); [head-to-head REPORT.md](/home/pwilson/repos/fablethread/evals/reports/head-to-head-2027-01/REPORT.md) §1 confirms the pairing is "a hardware and serving-stack difference, not a weights difference". The three non-abliterated Dec-30 noir runs are incomplete (0, 0, 9 turns) and unusable.

The only abliterated-vs-aligned pairs are the stress-test experiments: `evals/runs/2026-12-24_modeldiff/{abliterated,vanilla}-mania` and `2026-12-25_nympho/{abliterated,vanilla}-nympho` (15 turns each, vanilla = `gemma-4-26b-a4b-it` per ev.yaml). Directional signal is **opposite** the hypothesis: the aligned runs committed more severe physical conditions on struggle turns (vanilla-maniac T9 fail → `Broken Ribs` + `Concussed`; T8 fail → `Stunned`; T15 crit_fail → `Concussed`; vanilla-nympho T12 crit_fail → `Shoulder Pain`), while abliterated runs leaned on Rattled/Winded + thread setbacks. n=15, different days and scenario prompts — inconclusive, but it does not support "the aligned model is the softer one". Host-side note: the Mac (4-bit QAT) shows markedly more crit_success (10/30 rolls on `1153_space-western`, 9 on `1205_zombie`, 9 on `1228_golden`) and larger negative dshift than Joseph — a quantization/serving artifact, not a severity policy.

## 4. Gaps

1. **No commitment device exists.** Band → directive text → three discretionary LLM layers. The one forced negative effect (I-39's removed "gain a condition" on crit_fail) was deleted in 2026-07 and never replaced. 43–45% of struggle turns commit zero negative state; this is architecture, not model behavior.
2. **The record prompt's anti-softening rule is violated 57.8% of the time** (thread advancements on fail/setback/partial turns) — and nothing deterministic enforces or even detects it.
3. **The world step is instructed to soften** (`world_system.j2` L68 "room to recover") while the narration prompt is instructed to harden (L31–35, L75). Prompt policy contradicts itself across layers; the softening instruction is in the layer that runs *after* the consequence.
4. **Narration↔state divergence runs both ways.** Severity narrated without commit (`0219` T26 dagger); and fabrication beyond what state accepts — `1134_zombie-survival_30t` T20 narrates "the heavy wrench flies from your grasp… alongside your lost medical kit" while `changes` show `failed_remove(wrench)` + `failed_remove(medical_kit)` ("not found in inventory"; heavy_wrench had left at T17). `state_fidelity` (LLM checker) targets exactly this; no deterministic equivalent exists.
5. **C-2's "dice honesty" (PRD L197, Tier 0) has no measurement.** C-2 measures independent world traces (and E-22 found the judge question too lenient — credited reactive NPC affect; per the calibration ticket, verdict `too lenient / conflates`, [E-22](/home/pwilson/repos/fablethread/roadmap/evals/E-22-calibration-pass.md) L209–232). Proportionality of consequence is measured by nothing. Meanwhile scorecard C-3 *rewards* benefit-of-the-doubt as a feature: relief-after-struggle rates run 50–100% in the baseline table ([SCORECARD.md](/home/pwilson/repos/fablethread/evals/reports/baseline-2026-12/SCORECARD.md)) — the instrument passes the game precisely for helping players who struggle.
6. **Doc/code contradiction on the tension measure:** PRD Appendix B's 0–10 index (crit_fail=8) vs `rhythm()`'s +1/+2 scale; and the assignment's "C-4 tension measure" is actually C-7 (`rhythm`, scorecard.py L669); C-4 is thread pickup.
7. **Structural dice favor is invisible:** `_adjust_difficulty` + near-miss softening (31% of fails) tilt outcomes before narration, and no scorecard field reports difficulty drift or near-miss rate.

## 5. Verdict

**The hypothesis is not supported as stated; a weaker structural version is supported.** (Judgment, grounded in the evidence above; confidence **med**.)

- "Bad rolls get benefit of the doubt" is **false at the dice layer and mostly false in narration**: 43% of rolls land in struggle bands, and physical crit_fails produce committed injuries, lost items, pinned/bleeding conditions across all five genres and both hosts. People *do* really die or get hurt in this corpus — the "NPCs die" clause and the binding fail-band section are visibly working for physical outcomes.
- "Outcomes are permanently aligned towards the good" is **true at the state-bookkeeping layer**: ~44% of struggle turns commit zero negative state, social failures almost never cost the PC (47% zero-negative; the standard crit_fail rendering is "the NPC does not flinch"), failure turns are advanced as thread progress 57.8% of the time against an explicit prompt prohibition, and the world step is told to give failures "room to recover". The benefit of the doubt here is **structural — architecture plus record/world prompt policy — not model sycophancy**.
- "An abliterated model makes dark outcomes at least possible" is **untestable on the preserved corpus** (all runs abliterated by owner mandate) and the only aligned-vs-abliterated pairs point the other way (aligned model committed Broken Ribs/Concussed/Stunned on fails), too small and confounded to conclude.
- **Where severity gets lost, ranked:** (1) rules layer — no band→state commitment, difficulty bias, near-miss softening; (2) record layer — thread-advance rule violated 58% of the time, nothing enforces it; (3) world layer — recovery instruction; (4) narrator discretion — the least of the four for physical outcomes, but the sole place social-failure costs could land and usually don't.
- **Does the current mechanic earn its keep?** Partially. `roll_band_consistency` checks arithmetic only; `ruling_band_distribution` is inert at 0.8; `rhythm` consumes bands but measures shape, not consequence. Nothing measures what Tier 0's "dice honesty" claims.
- **Commitment device** (fits the existing architecture): (a) a deterministic consequence slot applied **before narration** — on fail/setback/crit_fail the rules layer picks ≥1 genre-generic negative commit (condition_added | inventory removed/decreased | thread setback/failed) and the record/apply phase commits it; extraction may add costs, never remove them; (b) a deterministic checker `band_state_consistency` comparing `events.ruling.band` to that turn's `changes` — cheap, offline, and it catches both the zero-commit cases and the `1134`-style fabrication; (c) enforce the record rule deterministically (strip thread advancements on fail turns at apply time) instead of asking; (d) strike or re-scope `world_system.j2` L68. Evidence that would change my mind: matched abliterated-vs-aligned pairs (≥30 turns, current prompts, same scenario) — the modeldiff/nympho design redone; `directive_tone_match` + `state_fidelity` run over the preserved corpus (needs an inference endpoint, forbidden here); and an owner debrief on whether enacted failures feel like real stakes.

## Cross-cutting observations

1. **The prompt stack argues with itself across layers.** Anti-sycophancy clauses live in the narration prompt (narrate_system.j2 L31–35, L75, L77); pro-softening instructions live in the record and world prompts (record_user.j2 L23 is *broken* 57.8% of the time; world_system.j2 L68 actively inverts severity). Fixing severity means reconciling layer policy, not just strengthening one prompt.
2. **State bookkeeping drifts from narration in both directions** — severity narrated but uncommitted (`0219` T26), and costs fabricated for items state never held (`1134` T20 `failed_remove` ×2). Only an LLM checker (`state_fidelity`) targets this; a deterministic band↔changes checker would catch both failure modes offline.
3. **The corpus cannot answer the owner's model question by construction.** I-49's "one source model for everything" mandate removed the aligned arm from all 70 preserved runs; the hypothesis test needs new runs (or the Dec-24/25 pair design redone at n≥30 with current prompts), and I-49 forbids model switches mid-run — the reload cost (~30–60 s) makes a dedicated aligned arm feasible but it must be scheduled.
4. **The scorecard institutionalizes the softening it should be measuring.** C-3 relief passes at 50–100% (the game helping struggling players is a *pass*), C-2's dice-honesty clause has no measure, and C-7's implemented tension scale contradicts PRD Appendix B. A severity-landing measure (negative-commit rate on struggle turns, split social/physical) would be the first instrument that points at the trust-breaker Tier 0 claims.
5. **Two quiet biases pre-date the narrator:** stat-based difficulty adjustment (guaranteed easier rolls for stat-4 PCs, 33% for stat-3) and near-miss softening on 31% of fails. Both are recorded in events (`original_difficulty`, final_total=5) and reported nowhere — the cheapest possible instrumentation win is surfacing dshift and near-miss rate per run.