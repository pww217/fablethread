# Fablethread — Product Spec (PRD)

> **Status:** v3.1 — restructured 2026-12-10 per the PM review (`docs/PRD-review.md`), owner-directed ("execute it"); v3.1 applies the second-pass flesh-out (calibrated pass bars, explicit MVP sequencing, R4 gate trip-wires, aggregate success definition). Research (§10) not started. See §0 for how to read the marks; **Appendix D collects the open questions for the owner.**
> **Date:** 2026-12-10 · **Branch:** `main` · **Author:** product (PM hand) + owner direction
> **Purpose:** what we are building, for whom, what "good" means, what it costs, and what ships first — so every system we keep, fix, consolidate, or scrap is measured against the player, not against the engine.

---

## 0. How to read this spec

Two kinds of statements appear below, and the difference matters:

- **[DECIDED]** — owner-signed or settled by prior decision (D1–D4, §9). Not up for renegotiation without a new owner decision.
- **[PROPOSAL — owner confirm]** — the agent's recommendation, made to keep the work moving while the owner is away. Each is collected in Appendix D. None is binding; the owner can veto or amend any of them in the morning. Per D2, anything player-facing or architectural is major and needs owner input; these are flagged, not decided.

The governance rule that decides what needs asking is D2 / principle 7 (§4): **major** = pipeline call structure, adding/removing a system, player-facing mechanics, state-model changes → owner input first. **minor** = prompt wording, tuning knobs, internal refactors, docs, behavior-preserving bug fixes → agent decides. **Ambiguous → ask; when in doubt, treat as major.**

---

## 1. Vision

**Fablethread is a living world you step into — not a story generator that runs at you.** [DECIDED]

The player does not consume turns. They inhabit a place and people that persist, react, remember, and surprise. The compulsion is not "what happens next?" as a slot-machine pull; it is *caring* — about characters who want things without the player, about a world bigger than the player's attention, about outcomes that the player's actions genuinely bend. And it is *rhythm*: the pulse of calm and storm, tension and release, that makes inhabiting the world feel like living inside a story rather than working a machine.

### 1.1 The experience, minute by minute

The player acts; the world answers **in kind** — not with a status report, but with consequence, character, and texture.

- A gunshot is heard. Someone reacts. Someone may call it in. The world does not forget.
- A character you wrong remembers it — in their dialogue, in what they do while you are not looking.
- A scene you are winning is not yanked out from under you; a scene you are losing does not drag on forever. Exit feels chosen.
- A name, once given, stays given. A place stays a place. A wound stays a wound.
- Every turn ends with a reason to act next turn — a hook, a question, a threat, a promise — and the player always believes the story could still surprise them.

### 1.2 What it is / what it is not [DECIDED]

- **It is** an authored-feeling narrative the player co-authors; a cast worth remembering; prose and dialogue with a voice.
- **It is not** a character sheet with a story attached, a chatbot in a GM costume, or a simulation to optimize. Stats, dice, and state are scaffolding for the story — never the point.

### 1.3 The principle that governs everything: the smallest system that carries the promise

We deliver this with **as few systems as we can while still giving the player what they want.** We are willing to part with systems that don't work or that can be consolidated into others. The history of this project is build-many, break-down, build-more, break-down — many phases. We stop treating that as failure and start treating it as the method: complexity is a cost, and every system must earn its place by serving the promise above.

A **tentpole** is a system the whole story hangs on. A **support** is anything that helps a tentpole stand. Supports that don't earn their place get cut, consolidated, or replaced. (The tentpole map itself is deferred to the critique/research phase — §10.)

**The cost of complexity — what "earns its place" is measured against.** [PROPOSAL] A system is "complex" not in lines-of-code but in what it consumes and what it can break. Every candidate system is weighed against five costs:

1. **Token budget** — does it add LLM calls or context weight on the single local model?
2. **Latency** — does it push the ~1-minute turn feel further? (Deterministic work is nearly free; LLM calls are not.)
3. **Maintenance** — does it add state, prompts, or invariants that must be kept coherent?
4. **Owner attention** — does it create another thing to tune, debug, or babysit?
5. **Failure surface** — when it breaks, does it break the story (visible to the player) or degrade gracefully?

A system that moves a design criterion (C-1…C-8, §3) *and* is cheap on these five stays. One that is expensive on several and moves no criterion is cut, consolidated, or replaced. This is the earn-test the principle previously lacked.

**The unresolved tension, named honestly.** "Smallest system" and "richest reactive world" pull against each other: a world that reacts to itself, characters with pre-history, and accumulated relationships usually need *more* machinery (memory, relationship tracking, world simulation). The PRD does not pretend this away. The reconciliation is §5 (feasibility pricing) and §6 (scope): we buy reactivity only where it is affordable in the fixed frame and only where it moves a criterion, and we do not buy it by adding systems that fail the earn-test. Where the vision and the principle genuinely conflict, the owner decides (§5, §6 proposals).

---

## 2. The Customer

> "A product manager's job is to listen to the customer, and the customer is the player."

### 2.1 Who the player is

The customer is **the owner — one person, today** ("right now the player is just me," 2026-12-10). [DECIDED] We build for him first; an "aspirational broader audience" is explicitly out of scope.

**What n=1 gives us, and what it costs.** Direct access to the customer is real: his own play sessions, his history with the game, instrumented eval runs, and his immediate reactions to drafts are all available. But the owner is simultaneously the customer, the author of this spec's interpretation, the reviewer, and the stakeholder — so the signal is **direct but uncontrolled**. Every "what the player wants" below is "what the owner told us he wants, as interpreted by the agent." The risk is that his *stated* wants and his *revealed* wants in actual play diverge, and with no independent customer that divergence is invisible until it is expensive.

**Mitigation (built into this spec, not left to chance):** the session debrief protocol (Appendix A) and the divergence question it includes are the instrument that catches stated-vs-revealed drift. If the owner keeps saying one thing in the debrief and doing another in play, that is a signal the spec is wrong, and the spec gets corrected. n=1 is fine *if* the feedback loop is disciplined; it is dangerous if it is assumed to be self-evidently truthful.

The player is **not** a stats-cruncher, a min-maxer, or a simulation enthusiast. They came for a story they inhabit. Any system that serves crunch serves the wrong customer.

### 2.2 What the player wants

Each want is tagged **[owner]** for the part the owner actually said (source: pivot message, 2026-12-10) and **[gloss]** for the agent's elaboration. The glosses are interpretations, not dictation — they need owner confirmation (Appendix D, Q5).

- **Dynamic and interesting.** [owner] "dynamic and interesting." [gloss] The story moves, surprises, and turns; it is not a treadmill of identical beats.
- **Memorable characters.** [owner] "memorable characters." [gloss] People the player remembers, wants for, and talks about after the session — not a queue of names.
- **Natural-sounding dialogue.** [owner] "good, interesting, and natural-sounding dialogue." [gloss] Characters speak like themselves, not like the model. Voice is craft, not decoration.
- **Sense and consistency.** [owner] "make sense and be consistent." [gloss] Things stay coherent: names, places, relationships, consequences.
- **Art.** [owner] "it's the art of it." [gloss] The prose has quality and a point of view; the game has a look and a feel, not just a function.
- **The loop, minute by minute.** [owner] "the loop, what you're experiencing minute by minute." [gloss] What the player is doing and feeling in the next 60 seconds is compelling enough to keep them.
- **Twists and turns.** [owner] "twists and turns." [gloss] Genuine unpredictability that still feels earned.
- **Real highs and lows; calm and then a storm.** [owner] "genuine moments of high and low, calm and then a storm." [gloss] Emotional rhythm; without it everything is the same temperature and nothing lands.

### 2.3 What makes it compelling, minute by minute — a hypothesis, not yet a framework

**Status: hypothesis, pending research (R1–R2).** The four loops below are the agent's construct for how compulsion works in this product. They are presented as a *hypothesis to test*, not a validated framework — the theory research (§10, R1–R2) exists precisely to confirm, reshape, or replace them. Treating them as settled would repeat the mistake this spec is correcting.

1. **The agency loop** — *I act, the world answers in kind.* The player's intent is understood and met with consequence, not deflection. Candidate for the core "one more turn" driver.
2. **The character loop** — *someone is over there wanting something.* Persistent characters with their own desires create pull independent of the player's current goal.
3. **The world loop** — *things happen without me, and react to what I did.* A world that moves on its own and remembers feels alive; a world that only reacts to the player feels like a carousel.
4. **The rhythm loop** — *tension builds, releases, and rebuilds.* Calm → storm → calm gives the session an arc instead of a flat line.

**A known weakness, stated up front:** the loops cannot arbitrate their own conflicts. Rhythm wants a storm; agency says the player is winning a calm scene (the F-07/E-6 case). The framework names the conflict but offers no rule for it — the tiebreaker lives in §3.9, not here. (The loops are directional, not a per-minute test; the falsifiable tests are the criteria in §3.)

### 2.4 What currently breaks it (observations) — and three competing explanations

The observations below are specific, well-documented, and real. They come from instrumented play (noir-1930s / driven / 20 turns, save `0557_noir-1930s_20t`) and the owner's history. **What they mean is not yet settled** — that is the point of this section's rewrite.

- **The cast rotates instead of deepening.** 15 NPC arrivals across two locations in 20 turns, yet the session still reads as a rotating cast — while the owner's *past* sessions felt like too *few* characters. Arrivals never become characters: no recurrence, no accumulated relationships, no pre-history independent of the player. *(character loop)* — F-15.
- **Characters are unmoored from themselves.** The narrator renames NPCs mid-scene (Isaac Jackson → Adam Monroe; Aaron Shaw → Matthew Martin; Michael Nguyen → Michael Glover); the state holds duplicate dossiers, three characters named Matthew. The player cannot tell a rename from a second guy. *(consistency + character)* — F-09/F-10.
- **The world does not react.** A revolver warning shot is tracked in inventory and a thread entry, then never mentioned again — no police, no witnesses, no cost. Seed hooks evaporate (the brass casing hidden at turn 1 never returns; a "twenty-minute audit" clock is never paid off). *(world loop)* — F-16; the owner's north star **"the world reacts"** — to the player, to NPCs, and to itself.
- **Revelations don't converge; confessions are cheap.** Every pressed arrival yields a plot fragment on first engagement; the named culprit never becomes the focus. Progress feels like unlocking, not like a story tightening. *(rhythm + agency)* — F-15.
- **The pacing counter expels the player from scenes they are winning.** Forced scene exits fired at scene-age 8 regardless of whether the player was succeeding. *(agency + rhythm)* — F-07, E-6.
- **The dice sometimes don't touch the action.** A critical failure that still accomplishes the player's goal teaches the player the stakes are fake. *(agency)* — F-14, I-25.

**Three competing explanations for these observations — none yet chosen:**

- **H1 · Product shape.** The system generates content *at* the player instead of a world that *includes* the player. The failures are architectural: the shape of the pipeline and state model cannot produce recurrence, consequence, or convergence no matter how good the model is.
- **H2 · Model capability.** This is the first gemma-4 run on this stack. The renames, the JSON failures, and the band non-realization may be *this model's* limits, not the product's shape. If the model cannot hold names, follow outcome directives, or emit reliable JSON, then "the world reacts" and "consistent cast" are partly unaffordable *today* — and the fix is the deterministic layer or a better model, not a redesign.
- **H3 · Deliberate tradeoffs biting back.** Some "failures" are chosen costs now showing their price. The pacing harshness is *deliberate* (it historically prevented 20-turn fistfight lock-in); the scene-age-8 expulsion is the cost of that choice. These are not product-shape bugs; they are known tradeoffs whose balance is now wrong.

**The gate.** v2 of this spec concluded H1 ("the shape of the product") on this evidence. That was overreach: the evidence is confounded across all three. **The systems critique (§10) does not judge product shape until R4 has weighted H1 vs H2 vs H3.** What R4 must determine: how much of the observed failure is model capability (→ H2, fix the layer or the model) vs. architecture (→ H1, reshape the product) vs. tradeoff balance (→ H3, retune).

**What we do regardless of which hypothesis wins.** Some work is valuable under all three and is not blocked on R4: deterministic identity/consistency enforcement (helps whether the renames are model drift *or* architecture), and consequence *surfacing* (making tracked world facts reach the narration helps whether the gap is shape or model). These are safe to pursue; the *architectural* conclusions wait for R4.

---

## 3. What "compelling" means — design criteria, each with a ruler

These are the bar. A criterion without a measurement is a mood, so each one below carries: **how it is measured, the instrument, the rater, the pass bar, and a leading indicator** you can check before the session ends. Criteria are split into **deterministic** (checkable from `events.jsonl`/`state.yaml` without a human) and **subjective** (owner-rated; valid for an n=1 product but protocolized in Appendix A to prevent drift).

**Pass bars marked † are starting points to calibrate, not truths.** They are set from the first real sessions the same way Appendix B's tension thresholds are — the number is a placeholder for "roughly where we want to be," not a measurement. An uncalibrated bar is honest about being uncalibrated; a bare invented percentage is false precision.

- **C-1 · Remembered cast.** At turn 20 the player can name 2–3 characters they care about and what each wants — and those characters appeared, recurred, and changed across the session.
  - *Measure:* post-session free recall (no name list shown) + NPC recurrence rate.
  - *Instrument:* debrief Q1 (Appendix A); deterministic recurrence = arrivals appearing in ≥2 scenes or with ≥2 interaction entries.
  - *Rater:* owner (recall); agent audit (recurrence).
  - *Pass bar:* owner recalls ≥2 characters with a stated want; recurrence rate trending up session-over-session. † (a "trend" needs several sessions to mean anything — treat as directional until then)
  - *Leading indicator:* recurrence rate per session (deterministic, from state).
  - *Type:* subjective + deterministic proxy.

- **C-2 · World trace.** Any dramatic action (violence, injury, betrayal, a public act — taxonomy in Appendix C) leaves a visible world trace within 1–2 turns — a reaction, a consequence, or a changed state the player can point at.
  - *Measure:* for each flagged dramatic action, is there a traceable world change within 2 turns?
  - *Instrument:* `events.jsonl` + state-diff audit (deterministic: a state change traceable to the action); owner spot-check.
  - *Rater:* agent audit (primary); owner (spot-check).
  - *Pass bar:* ≥80%† of dramatic actions produce a trace within 2 turns.
  - *Leading indicator:* trace latency (turns from action to first trace), per action class.
  - *Type:* deterministic (given the taxonomy).

- **C-3 · Chosen exits.** The player is never expelled from a scene they are progressing in; when they want out, leaving is cheap and dignified; when a scene is genuinely going nowhere, it resolves or ends on its own terms.
  - *Measure:* (a) count of forced expels while the scene was progressing (success/partial band at the expel turn); (b) turns from owner exit-intent to exit.
  - *Instrument:* existing scene-age/exit-reason events (checker exists); owner debrief for (b).
  - *Rater:* agent audit (a); owner (b).
  - *Pass bar:* zero expels-during-progress; owner-requested exits honored within 1 turn.
  - *Leading indicator:* expels-during-progress count (deterministic, already partially checked).
  - *Type:* deterministic for (a).

- **C-4 · Earned convergence.** Reveals tighten the story toward a focus instead of scattering it; the player can state the current question and feel the answer getting closer.
  - *Measure:* owner states the current question at any turn ≥10 and rates tightening 1–5; deterministic proxy = active-thread focus continuity (does the live thread narrow, or scatter?).
  - *Instrument:* debrief Q2 (Appendix A); thread-focus continuity audit.
  - *Rater:* owner (question + rating); agent audit (continuity).
  - *Pass bar:* owner states the question and rates convergence ≥3/5.†
  - *Leading indicator:* thread-focus continuity per session.
  - *Type:* mixed.

- **C-5 · Consistency.** A named thing stays named; a place stays a place; a condition stays until it heals. No silent renames, no evaporation.
  - *Measure:* silent renames, place evaporation, and unexplained condition-loss per session.
  - *Instrument:* deterministic name/identity-stability check across turns (state diff); F-10 machinery.
  - *Rater:* agent audit (fully deterministic).
  - *Pass bar:* zero silent renames; zero unexplained identity/place/condition changes.
  - *Leading indicator:* identity-stability violations per turn.
  - *Type:* deterministic.

- **C-6 · Voice.** Dialogue and prose sound like the character and the setting, not like the model.
  - *Restructured from v2:* v2's "the player could not tell it was LLM-generated" is **unfalsifiable** — the owner knows it is generated, so it can only ever fail. Replaced with **voice-fit**: sampled passages rated for character/setting-appropriate diction, plus a zero-tolerance model-ism check.
  - *Measure:* owner rates 3 sampled passages per session 1–5 for voice-fit; deterministic scan for model-isms (a maintained list of tells).
  - *Instrument:* debrief Q3 (Appendix A) + model-ism grep.
  - *Rater:* owner (voice-fit); agent (model-isms).
  - *Pass bar:* mean voice-fit ≥4/5†; zero model-ism hits.
  - *Leading indicator:* model-ism count per session.
  - *Type:* subjective with a deterministic floor. (n=1 caveat: the owner is the only audience, so his rating *is* the bar — but it must be protocolized to avoid drift.)

- **C-7 · Rhythm.** A two-hour session has a felt shape — at least one calm and one storm — rather than a constant temperature.
  - *Measure:* a per-turn **tension index** (definition in Appendix B) derived from ruling bands, dramatic actions, and unresolved urgency; look for ≥1 calm segment and ≥1 storm, and no long flatline.
  - *Instrument:* tension-index curve from `events.jsonl` (deterministic); owner post-session shape rating.
  - *Rater:* agent (index); owner (confirmation).
  - *Pass bar:* ≥1 calm segment and ≥1 storm segment; no flatline longer than 6 turns. [thresholds PROPOSAL — Appendix B]
  - *Leading indicator:* current tension-index value and flatline length, per turn.
  - *Type:* deterministic index + subjective confirmation.

- **C-8 · The next-minute hook.** Every turn ends with a reason to act next turn, and the player voluntarily continues.
  - *Measure:* (a) does the turn end with an open hook (open thread / question / threat / promise)? (b) does the owner voluntarily continue in free play?
  - *Instrument:* end-of-turn hook-presence check (deterministic); continuation behavior in play sessions.
  - *Rater:* agent (a); owner (b).
  - *Pass bar:* hook presence ≥90%† of turns; owner-initiated continuation in free play.
  - *Leading indicator:* hook-presence rate per session.
  - *Type:* mostly deterministic.

### 3.9 Priority & tiebreakers [PROPOSAL — owner confirm, Appendix D Q1]

Eight equal-weight criteria cannot arbitrate a conflict, so they are tiered. **When two criteria conflict, the lower-numbered tier wins.**

- **Tier 0 — trust-breakers (these win every conflict):** C-5 consistency, C-3 chosen exits, C-2 world trace (consequence honesty, including dice honesty). If the world is incoherent, expels you while you're winning, or ignores what you did, nothing else matters — the player stops trusting the product.
- **Tier 1 — the promise:** C-1 remembered cast, C-4 earned convergence. This is what the player came for.
- **Tier 2 — shape & delight:** C-7 rhythm, C-8 hooks. These make a good session feel like an arc; they never override a Tier-0 break.
- **C-6 voice** is a quality floor, not a tier: it is never a reason to violate a higher criterion, but a voice violation is always a defect to fix.

**Resolved named conflicts (the ones §2.3 and §2.4 raised):**
- *Rhythm vs. chosen exits:* rhythm (C-7) may **never** be achieved by expelling a progressing scene (C-3). Expulsion is not a rhythm tool. A scene the player is winning stays until the player leaves or it resolves.
- *Consistency vs. surprise:* consistency (C-5) may **not** be traded for a twist (C-8's "could still surprise them"). A twist that breaks a name or a place is a defect, not a delight.
- *Simplicity vs. reactivity:* when "smallest system" (§1.3) conflicts with a criterion, the criterion wins — but only if the system also passes the §1.3 earn-test. Reactivity is bought, not given.

### 3.10 The aggregate — when is the product winning? [PROPOSAL]

Eight criteria are a checklist, not a goal; each can pass while the product still fails. So the spec needs one north-star measure. **A session counts as a success only when all four hold:**

1. **The player wanted to keep playing** — voluntary continuation (C-8), the retention signal.
2. **Someone was remembered** — at least one character recalled with a want attached (C-1).
3. **The world answered something** — at least one dramatic action left a visible trace (C-2).
4. **Nothing broke trust** — no silent renames, no expelled-on-progress scenes, no model-ism hits (C-5, C-3, C-6's floor).

In one sentence: **a good session is one where the player remembers someone, the world answered something, nothing broke trust, and they wanted to continue.** A missing element marks the session a partial success and points at the tier to work on. The dangerous failure mode is 1+4 without 2+3 — "polished but inert": it plays fine and delivers nothing, which is how a product dies quietly.

---

## 4. Product principles

1. **The player is the customer; the criteria (§3) are the contract.** Every decision is measured against C-1…C-8, not against engine elegance.
2. **Smallest system that carries the promise.** Prefer fewer systems that work beautifully over many that half-work. Complexity must earn its place — against the five costs in §1.3.
3. **The world reacts.** North star (owner, 2026-12-10): the world reacts to the player, to NPCs, and to itself. Nothing revolves around the player alone. *(Feasibility of each degree is priced in §5.)*
4. **Consistency is a feature.** Coherence — names, places, consequences, state — is part of the art, not a constraint on it.
5. **Character before plot.** People the player cares about are the pull; plot is what happens to them.
6. **Rhythm is designed, not hoped for.** Calm and storm are deliberate; a flat line is a defect.
7. **Engineering is solid; the inventory is open — but major changes need the owner.** The owner's assessment: the engineering is pretty solid, but we will still critique — and part of that critique is *which systems simply are not working, and can they be fixed, or must they be scrapped, consolidated, or replaced?* Pipeline changes are on the table (the owner is open to them; the pipeline has changed many times), **but no major mechanical change or overhaul is planned or made without the owner's explicit input** (2026-12-10). The hardware realities — single local model, offline, ~1-minute turn feel — are the fixed frame.
   - *Decision rule:* **major** = pipeline call structure, adding/removing a system, player-facing mechanics, state-model changes. **minor** = prompt wording within existing behavior, tuning knobs, internal refactors, docs, bug fixes that don't change mechanics.
   - Minor → the agent decides. **Ambiguous → ask** (the owner: the major/minor boundary "is very ambiguous"). When in doubt, treat it as major.
8. **Tearing down is progress.** The build/break/build history is the method, not a failure. We cut what doesn't serve the promise without nostalgia.

---

## 5. Feasibility against the fixed frame [NEW]

The vision is only a spec if it is priced. The **fixed frame** (D2): a single local model (gemma-4-26B-A4B-oQ4e-mtp on oMLX), offline, ~1-minute turn wall time, and a 6-call pipeline whose *call structure* is open to change but only with owner input. Deterministic Python work is nearly free against this frame; **LLM calls are the scarce resource.** Every ambitious claim is priced below.

| Claim (principle / §1.1) | Verdict | Why / cost |
|---|---|---|
| **World reacts to the player** (C-2) | **Affordable in-frame** | The engine already *tracks* consequences (inventory, threads). The gap is *surfacing* — making tracked world facts reach the narration — not simulation. Cost: prompt/narration work + a consequence-application step; achievable with **no new LLM calls** if folded into existing narration. |
| **World reacts to NPCs** (F-35, world loop) | **In-frame with scope** | NPC-vs-NPC agency as *queued ambient events* (world step), surfaced opportunistically — not live simulation. Cost: world-step budget; bounded, not open-ended. |
| **World reacts to itself** (principle 3) | **Only with a scoped definition** | Full world simulation is **out-of-frame** (latency + tokens). Affordable version: *ambient clock events* — the world already has a world step (F-35); extend it to generate scheduled/background events. "Reacts to itself" = ambient events + memory of the player, not a living simulation. |
| **~1-minute turn feel** | **Hard budget** | Any added LLM call fights this. Deterministic work (consistency checks, trace audits, tension index) is nearly free and should carry the load wherever possible. |
| **Consistent cast / no renames** (C-5) | **Depends on R4** | If renames are model drift (H2), deterministic name-locking in the state layer can enforce consistency cheaply. If they are architectural (H1), it costs more. R4 prices this (§10). |

**Latency-tolerance assumption.** [PROPOSAL — owner confirm, Appendix D Q3] This spec assumes ~1 minute per turn is acceptable to the owner *as-is*. If it is not, that is a **frame change** (D2), not a tuning knob, and it changes what is affordable above. Confirm or reject.

**The honest bottom line.** The north star — "the world reacts" — is *mostly affordable* in the fixed frame **if** "reacts to itself" is scoped to ambient events and consequence *surfacing* is prioritized over new simulation. The part that is genuinely at risk is anything that depends on the model holding many identities and following outcome directives reliably — which is exactly what R4 must measure. The vision is no longer free; it is priced, and the expensive parts are named.

---

## 6. Scope: MVP & non-goals [NEW]

A spec that doesn't bound scope repeats the build/break history. Two bounds:

### 6.1 The MVP [PROPOSAL — owner confirm, Appendix D Q2]

**The smallest shippable increment that moves one criterion and proves the core loop.**

**Sequencing discipline (the point of this subsection).** The MVP *choice* is informed by R4 (§10.3), because whether "the world reacts" is buildable depends on whether the model can hold identity and follow outcome directives. So the honest sequence is:

1. **Run R4** (model-capability probes) — cheap and fast; it weights H1/H2/H3 (§2.4).
2. **Owner picks the MVP** (Appendix D Q2), informed by R4.
3. **Build and ship that one increment**, then validate in-game against its ruler.

The recommendation below is a **starting bias, not a commitment.** The owner may waive the R4 wait and pick now, or pick after seeing R4. What this spec will *not* do is commit to a build order before either R4 or the owner has spoken — that would repeat the exact sequencing error this spec exists to fix.

> **Starting bias: MVP = C-2 world trace, for one action class (violence).** "A gunshot has a visible, pointed-at consequence within 2 turns." One action class, deterministic consequence tracking, forced surfacing in narration. This is the north star in its smallest testable form, it is mostly deterministic (cheap on the frame), and it directly attacks the single most-cited failure (the warning shot that was tracked and then ignored).

**The alternative, and what would flip to it.** C-5 identity-lock (trust-first) is the cheaper, more deterministic win — *but* if identities are unstable (the renames), a world that "reacts to Matthew Martin" is undermined when Matthew is also Michael. **If R4 shows the model cannot hold names, flip the bias: MVP = C-5 identity-lock, C-2 as fast-follow.** Otherwise hold the C-2-first bias.

Either way the MVP is **one criterion, one increment, measurable by its ruler** — not a platform.

### 6.2 Non-goals [PROPOSAL — owner confirm]

Out of scope, explicitly: a broader audience; multiplayer; stats/sim depth or crunch systems; full world simulation; cloud or multi-model backends; real-time play. The first follows from a decided principle (D1: no broader audience) and the third from §1.2 (not a sim/crunch); the rest are the agent's proposed bounds. If a proposal needs any of these, it is out.

### 6.3 What ships first is a *test*, not a feature

The MVP exists to answer "does the world visibly react, and can we measure it?" — not to ship a system. If the ruler says the trace lands ≥80%† of the time, the loop is real and we expand the action classes. If it doesn't, we learn *why* (model? surfacing? taxonomy?) before building more. This is the smallest unit of the build/break method, done deliberately.

---

## 7. Leading indicators & instrumentation [NEW]

Criteria C-1…C-8 are end-of-session outcomes; that is too slow to course-correct on. Each gets a **leading indicator** observable per-turn or per-session, most of them deterministic from data the harness already writes (`events.jsonl`, `state.yaml`).

| Criterion | Leading indicator | Source | Exists? |
|---|---|---|---|
| C-1 | NPC recurrence rate | state (scene/interaction history) | needs a small audit script |
| C-2 | trace latency per dramatic action | events + state diff | needs taxonomy (App. C) + audit |
| C-3 | expels-during-progress count | scene-age/exit events | partially checked; extend |
| C-4 | thread-focus continuity | thread state | needs an audit |
| C-5 | identity-stability violations/turn | state diff | needs a name-lock check (F-10) |
| C-6 | model-ism count | narration text grep | needs a model-ism list |
| C-7 | tension index + flatline length | events (bands, actions) | needs Appendix B definition |
| C-8 | hook-presence rate | end-of-turn state | needs a check |

**Principle:** prefer deterministic indicators (cheap, always-on) over subjective ones (slow, n=1). The subjective criteria (C-1 recall, C-4 rating, C-6 voice) are confirmed in the debrief (Appendix A), but their *leading* signals are the deterministic proxies above.

**Tension index (C-7).** [PROPOSAL — Appendix B] A per-turn scalar from ruling-band extremity, dramatic actions, and unresolved urgency. Calm = sustained low; storm = high; flatline = low variance over many turns. Definition and starting thresholds in Appendix B; **calibrate against the four saved runs before trusting it.**

**Debrief protocol (subjective criteria).** [PROPOSAL — Appendix A] A fixed question set run after each session so the subjective ratings are comparable across sessions and can catch stated-vs-revealed drift (§2.1).

---

## 8. Risks & alternatives [NEW]

### 8.1 Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| **Owner abandonment / boredom** (the real killer of a solo product) | med–high | fatal | No clean mitigation exists — the only real defense is that the loop is compelling enough to not need one. The debrief and fast MVP help *only while the owner is still showing up*; a bored owner stops doing the debrief, so disengagement cannot be detected by the very instrument meant to catch it. Accepted as the top risk, tracked by the owner's own initiative to play — not by a metric. |
| **Model capability ceiling** (H2) — renames, JSON, outcome-following | high | high | R4 prices it; deterministic layer absorbs what the model can't; MVP chosen to be model-tolerant where possible. |
| **Hardware limits** — latency, memory (the oMLX 507s) | med | med | Frame is fixed; deterministic work preferred over added calls; seed-failure robustness noted. |
| **Scope creep / rebuild-the-world again** | high | high | §6 bounds scope; §1.3 earn-test; MVP is one increment; D2 gates major changes. |
| **Diagnosis wrong** — we reshape the product when it was the model | med | high | §2.4 gate: no architectural conclusion before R4 weights H1/H2/H3. |
| **Criteria unfalsifiable in practice** — subjective bars drift | med | med | Appendix A protocol; deterministic proxies lead; n=1 caveat stated (§3, C-6). |

### 8.2 Why this over the alternative

The alternatives are: keep playing tabletop, read books, play AI Dungeon, or stop. This product's case is narrow and honest: it is the only option that gives **one** player a persistent, reactive world that remembers him, on his own hardware, offline, with a cast that accumulates instead of rotating. That is a real, if small, moat — and it is worth the owner's continued investment *only if* the loop is compelling minute-by-minute (§2.3) and the world visibly reacts (§5). If it stops being those things, the honest move is to stop, not to rebuild (§1.3, principle 8).

---

## 9. Decisions recorded (owner, 2026-12-10)

- **D1 · Player.** The customer is the owner, one person — "right now the player is just me." Build for him first; broader audience out of scope. → §2.1.
- **D2 · Change governance.** Pipeline changes are open for discussion, but **no major mechanical change or overhaul is planned without the owner's input**. Minor changes the agent decides; ambiguous → ask. Hardware realities (single local model, ~1-min turn feel, offline) are fixed. → §4 principle 7.
- **D3 · Research direction.** Four strands (§10): narrative-RPG/game theory, story-writing theory, LLM × games, and — most important — **LLM capabilities as applied to our product** (empirical, on the actual local model). The owner is studying game + story theory in parallel; research is collaborative.
- **D4 · Critique lands in this PRD.** The fix/scrap/consolidate/replace assessment + tentpole/pillar map live in §10; the PRD is the single product spine.

**Pending owner confirmation (agent proposals, made while owner was away — see Appendix D):** criteria tiebreakers (§3.9), MVP choice (§6.1), latency tolerance (§5), tension-index thresholds (App. B), and the §2.2 glosses. None is binding.

**Next:** owner reviews Appendix D → research starts (§10, R4 first) → systems critique gated on R4 (§10) → pillar map → roadmap.

---

## 10. Pending sections (research, critique, map, roadmap)

To be filled after research. §10.3 direction is set (§9 D3); the rest await research + the R4 gate.

- **§10.1 Tentpole / pillar map** — the systems the story hangs on, and how each serves the vision. *(candidates to validate, not decisions: persistent characters; world-reaction; the turn loop's rhythm; prose/dialogue craft; consistency.)*
- **§10.2 Systems assessment** — every current system rated working / fixable / scrap / consolidate / replace, against C-1…C-8. **Gated on R4:** this assessment may not conclude "product shape" (H1) until R4 has weighted H1 vs H2 vs H3 (§2.4).
- **§10.3 Research plan & findings** *(direction set 2026-12-10 per D3; not started)* — four strands, each producing design conclusions measured against C-1…C-8:
  - **R1 · Game theory** — what makes a narrative-RPG loop compelling minute-by-minute (agency, rhythm, hooks, flow). Tests the §2.3 loops.
  - **R2 · Story theory** — dramatic structure, character arc, tension-and-release, how prose creates meaning and momentum. Tests §2.2 "art" and C-4/C-7.
  - **R3 · LLM × games** — what works and fails in AI Dungeon and successors; where the medium delivers and betrays.
  - **R4 · LLM capabilities as applied (owner: "more important")** — an empirical capability map of the actual local model. **Method [PROPOSAL]:** a fixed probe suite run against gemma-4-26B-A4B-oQ4e-mtp on oMLX, scoring (a) name/identity consistency over N turns, (b) JSON reliability, (c) instruction-following (does a crit_fail actually fail?), (d) prose voice, (e) long-range recall, (f) latency. **Sample:** ≥3 sessions per probe, across the existing packs. **Decision rule (form fixed now, so the §2.4 gate has a pass-condition):** R4 scores each responsibility 0–100 for "can the model do this reliably in-session?" Pre-declared trip-wires: **<60** = not model-reliable → defaults to the deterministic layer (H2 dominates for that responsibility); **60–80** = model-possible but fragile → deterministic backstop + model; **>80** = model-reliable → the model may own it. The two responsibilities that decide the H1/H2 weighting for §2.4 are **identity-consistency** and **outcome-following**: if both score <60, H2 (model) dominates and "reshape the product" (H1) is off the table until the model/layer changes; if both score >80 and the failures persist, H1 (shape) is supported. Thresholds and the resulting boundary are ratified by the **owner** per D2 — research informs, the owner decides. **Output:** the H1/H2/H3 weighting (§2.4) and the LLM↔Python boundary.
- **§10.4 Roadmap** — the build/cut plan that follows, starting from the §6.1 MVP.

---

## Appendix A — Session debrief protocol [PROPOSAL]

Run after each session so subjective ratings are comparable and drift is caught. Fixed questions:

1. **(C-1)** Without looking at any list: name the characters you care about, and what each wanted.
2. **(C-4)** In one sentence, what question was the story asking? Did it feel like the answer was getting closer? (1–5)
3. **(C-6)** Read the 3 sampled passages aloud. Rate voice-fit 1–5 each. Note any model-isms you heard.
4. **(C-8)** Did you want to keep playing after the last turn? What made you stop / continue?
5. **(overall)** One thing that felt *alive*; one thing that felt *generated*.
6. **(divergence detector, §2.1)** Was there a moment where what you *wanted* differed from what the story gave you? What was it?

Question 6 is the stated-vs-revealed drift detector. If the answers consistently disagree with the spec's assumptions, the spec is wrong and gets corrected.

## Appendix B — Tension index (C-7) [PROPOSAL — calibrate before trusting]

A per-turn scalar, 0–10, from data the harness already writes:

- **Base from ruling band:** crit-fail / crit-success = 8 · fail / setback = 6 · partial = 4 · success = 3.
- **+2** if a dramatic action occurred this turn (Appendix C taxonomy).
- **+1** per unresolved high-urgency thread carried into the turn (cap +3).

**Segments:** *calm* = 3+ consecutive turns scoring ≤3. *storm* = any turn ≥7, or 2+ consecutive ≥6. *flatline* = index variance < 1.5 over 6+ turns.

**Starting thresholds are a proposal.** Calibrate against the four saved runs (`evals/runs/2026-12-10_*`) before treating any C-7 pass/fail as real. The index is a leading indicator, not the verdict — the owner's shape rating (debrief) confirms it.

## Appendix C — World-trace taxonomy (C-2) [PROPOSAL]

A "dramatic action" that must leave a trace within 2 turns belongs to one of these classes:

1. **Violence** — shots, attacks, harm done in view of others.
2. **Injury / harm** — to a character (PC or NPC), sustained or not.
3. **Betrayal / broken trust** — a promised or expected loyalty violated.
4. **Public act** — a speech, transaction, or declaration made where others can see/hear.
5. **Significant gift or theft** — a transfer of meaning or value.
6. **Declaration** — a stated intent that raises stakes (a threat, a vow, a refusal).

Each class implies expected trace types (a reaction, a consequence, a changed world fact, a memory an NPC carries). The MVP (§6.1) implements class 1 (violence) only.

## Appendix D — Open questions for the owner [PROPOSALS awaiting confirmation]

Made while the owner was away, per the overnight directive. None is binding; each can be vetoed or amended.

- **Q1 · Criteria tiebreakers (§3.9).** Approve the tiering (trust-breakers > promise > shape) and the two resolved conflicts (rhythm≠expulsion, consistency≠twist)?
- **Q2 · MVP choice (§6.1).** C-2 violence-trace first (recommended) or C-5 identity-lock first? Depends partly on R4 — but a starting order is needed to begin.
- **Q3 · Latency tolerance (§5).** Is ~1 minute per turn acceptable as-is, or is that a frame change we need to discuss?
- **Q4 · Tension-index thresholds (App. B).** Approve as a starting point to calibrate against the saved runs?
- **Q5 · The §2.2 glosses.** Do the agent-elaborated expansions of your eight wants actually match what you meant? Correct any that don't.

---

*Sources for §2.4 and §3: `docs/findings/core-gameplay-loop.md` (F-01…F-16, §4.2 live-session observations), roadmap addenda on B-33 / F-10 / E-6 / I-25 / F-35 / I-19, and instrumented run `evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t/`. Owner direction recorded 2026-12-10. Restructure per `docs/PRD-review.md`.*