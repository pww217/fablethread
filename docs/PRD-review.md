# PM Review — Fablethread PRD

> **What this is:** a critical product-management review of `docs/PRD.md`, commissioned by the owner 2026-12-10 ("review this document very critically, crushing assumptions"). It is a diagnosis document, not the spec itself. The spec lives in `docs/PRD.md`; this file records why it was restructured and what the second pass found.
> **Stance:** extreme skepticism. A senior PM's default is disbelief — every claim is a hypothesis until the document shows its work.
> **Status:** first pass complete → PRD restructured to v3 → second pass appended below.

---

## Part 1 — The review instrument

The owner's instruction was: *take the role of an extremely experienced product manager, review the document very critically, crush assumptions, expand the prompt in detail, then begin.* Expanded, that instruction is an instrument with a defined stance, method, and output contract.

### 1.1 The stance

Not "is this well-written?" but "will this survive contact with reality?" — a real player, a real model, a real hardware budget, and a build/break/build history that has already burned this project several times. The reviewer's default posture is **disbelief**: every claim is a hypothesis until the document shows its work.

### 1.2 What "crush assumptions" means operationally

For every load-bearing claim, four questions:

1. **Is this stated as fact but is actually an assumption?** (The doc's voice often blurs the two.)
2. **What is the actual evidence**, and is it sufficient — or is it n=1, confounded, or self-reported?
3. **What breaks if it's false?** (An assumption whose failure is catastrophic *and* undetected is the dangerous kind.)
4. **Is the claim doing work the evidence cannot support?** (This is where the PRD fails most often.)

### 1.3 The lenses

- **Evidence-to-claim ratio** — does the doc conclude more than it shows?
- **Sequencing** — does it commit to conclusions *before* the research that would test them?
- **Falsifiability** — can each criterion actually fail, and who measures it?
- **Internal coherence** — do the principles fight each other, and does the doc notice?
- **Feasibility pricing** — is the vision costed against the fixed frame, or declared for free?
- **Scope boundedness** — does the doc say what it will *not* do, and what ships first?
- **Ownership/voice** — whose requirements are these, and is the author's hand hidden?

### 1.4 What the review does *not* do

It does not nitpick prose. It does not re-litigate settled tradeoffs (the pacing harshness, the 6-call pipeline, the hardware frame are accepted — the review attacks how the PRD *uses* them, not the decisions themselves). It does not silently rewrite the spec; diagnosis first, restructure only on owner direction.

### 1.5 Output contract

A blunt verdict, a section-by-section takedown grounded in the doc's own words, a ledger of the crushed assumptions, what survives, and a recommended restructure.

---

## Part 2 — First-pass review of PRD v2

### 2.1 The verdict, up front

**This is a strong manifesto and a weak product spec.** The vision — *"a living world you step into — not a story generator that runs at you"* — is the right north star and the best sentence in the document. But a spec is defined by what it *excludes*, how it's *measured*, and what it *costs*, and v2 defines none of those.

Worse, its single most important move — diagnosing that "the failures are the **shape of the product**" (§2.4) — is committed **before** the research that would confirm or refute it has run, on evidence the document itself elsewhere admits is confounded. That is not a product spec; that is a conclusion looking for its premise.

The deepest problem, stated plainly: **the PRD's central diagnosis is circular.** §2.4 concludes the product shape is wrong. §6.3 then schedules research (R4) to find out whether the *model* is the problem. If R4 comes back and says "the model is the problem," §2.4's through-line is false and the entire §6.2 systems critique is aimed at the wrong target. The document has pre-committed to an answer its own research plan exists to question.

### 2.2 The load-bearing assumption, crushed

> §2.4: *"the failures above are not broken plumbing (mostly). They are the shape of the product: a system that generates content **at** the player instead of a world that **includes** the player."*

**Stated as:** a diagnosis of product shape.
**Actually:** a mixture of three different things, collapsed into one to make the thesis land:

- **Model-capability failures.** The mid-scene renames (Isaac Jackson → Adam Monroe) are, per the project's own notes, *suspected to be the model* — the first gemma-4 run on this stack. The fenced-JSON seed failures are model/harness. The band non-realization (t19 crit_fail that still succeeds) is instruction-following. None of these are evidence about *product shape*; they are evidence about *this model on this stack*.
- **Deliberate historical tradeoffs.** The pacing expulsion is something §2.4 itself admits is *deliberate* ("The harshness is deliberate — historically players could not get out of a situation"). You cannot list a known, chosen tradeoff as evidence that the product's shape is broken. That re-litigates a settled decision under the flag of "anti-pattern."
- **Genuine product-shape questions.** Whether arrivals ever become characters (F-15), whether the world reacts (F-16) — *these* might be shape problems. But they are a minority of the list.

So the "through-line" is built on a stack where two of the three bricks are the wrong kind of brick. **You cannot diagnose "the product shape is wrong" until R4 has ruled out "the model is wrong."** The document knows this — it calls R4 "more important" — and then §2.4 commits anyway. That ordering is the flaw.

### 2.3 Section by section

**§1 Vision.** The thesis is good. The problem is §1.3, *"the smallest system that carries the promise."* This is asserted as harmony but it is an **unreconciled tension with the vision itself.** The owner wants a world that reacts to itself, memorable characters, twists, lived-in continuity — which typically require *more* machinery: persistent memory, relationship tracking, world simulation, reputation. "Prefer fewer systems that work beautifully" is an aesthetic that can directly fight "a richer, more reactive world." The PRD never prices this. There is also no cost model — what does "complexity" cost? Tokens? Latency? Maintenance? Owner attention? Failure modes? Without that, "every system must earn its place" has no earn-test, and "smallest" is a vibe, not a principle.

**§2 The Customer.** §2.1 claims *"we have perfect customer access. That is a strength."* It is a strength for **reach**, not for **signal**. The owner is simultaneously the customer, the author of this doc's interpretation, the reviewer, and the stakeholder. Every "what the player wants" is "what the owner told the agent he wants, filtered through the agent's elaboration." The tell is in §2.4: the owner's past sessions felt like too *few* characters, and the current run has too *many* arrivals — the PRD resolves this contradiction by asserting *both are true*. That is a plausible synthesis, but it is the agent's synthesis, presented as customer truth, with no mechanism to detect the case where the owner's *stated* wants and his *revealed* wants in actual play diverge. With n=1 and no independent signal, that divergence is invisible until it is expensive.

Also §2.2: *"In the owner's words, expanded and grounded."* The expansion is the agent's. Bullets like "Art. The prose has quality and a point of view" are elaboration, not dictation. Risk: the agent puts words in the owner's mouth, then the team later "discovers" the owner wanted something he never said. These eight wants need to be marked as owner-signed vs. agent-elaborated.

**§2.3 The four loops.** Presented as the mechanism of compulsion, but they are an **unvalidated authorial construct** — the PRD defers all theory to R1–R3, meaning the customer section's central model is itself a hypothesis awaiting research. Two specific failures: (1) the loops **cannot arbitrate the one tension the PRD itself raises** — rhythm wants a storm, agency says the player is winning a calm scene (the F-07/E-6 case in §2.4). The framework names the conflict and offers no rule for it. (2) *"A minute is compelling when it advances at least one loop"* is **near-unfalsifiable** — under a generous reading almost any minute advances some loop, so the rule can't fail and therefore can't guide a build decision.

**§3 The criteria.** Labeled *"operational success signals"* and *"the bar."* **None are operational.** There is no measurement, no instrument, no pass threshold, no rater for any of C-1…C-8.
- C-1 ("name 2–3 characters they care about") is measured by the owner, subjectively, after the fact.
- C-6 ("the player could not tell the narration was generated by a general-purpose LLM") is **unfalsifiable by construction** — the owner knows it's LLM-generated, so he can never be fooled; the criterion can only ever fail, which makes it useless as a bar.
- C-7 ("a felt shape") — felt by whom, measured how?

Calling these "operational" is a category error. They are aspirations with no ruler. And there is **no priority ordering**: when C-7 (rhythm) fights C-3 (chosen exits), or C-5 (consistency) fights C-8's "the story could still surprise them," which wins? The closing rule — *"'simpler' only counts if it moves a criterion"* — has no direction with eight equal-weight criteria and no tiebreaker.

**§4 Principles.** Principle 7 / D2 (the major/minor/ambiguous decision rule) is the **best-formed thing in the document** — it is a real decision procedure with a fallback ("when in doubt, treat it as major"). Keep it verbatim. The rest are slogans without the cost models or tiebreakers to make them operational (see §1.3, §3 above). Principle 3, *"the world reacts to itself,"* is the most expensive promise in the doc and is never priced against the fixed frame (see feasibility below).

**Feasibility — the blank no PM leaves blank.** The PRD declares the hardware frame fixed (single local model, ~1-min turn, offline) but **never does a feasibility pass against the vision.** "The world reacts to itself" (principle 3) is a simulation requirement. On this model, at this latency, with the observed capability limits (JSON failures, identity drift), is that achievable — or is it a promise that will make the product *feel broken* when it can't deliver? The document leaves this unpriced, which means the vision is currently **free**, and free visions are how build/break histories happen.

**§6 The pending sections / research.** R1–R3 are "reading." R4 is empirical but has **no method, no sample, no success criteria, no decision rule.** R4's stated output — *"which responsibilities belong to the LLM and which to the deterministic layer"* — is arguably the single biggest architectural decision in the product, and the PRD routes it through "research" without saying **who decides, on what evidence threshold, or how it interacts with D2** (major changes need owner input). Research informs; it does not decide. The most consequential open question is left to drift.

### 2.4 Structural gaps a spec cannot ship without

1. **No scope, no MVP, no "what ships first."** The doc jumps vision → criteria → "pending sections." There is no smallest shippable increment that moves a criterion, no baseline-vs-target. For a project whose documented history is *build too much, break it down*, a PRD that doesn't bound scope is repeat history.
2. **No leading indicators.** C-1…C-8 are all turn-20 / end-of-session outcomes. There is nothing per-turn or per-session to instrument and course-correct on. The only feedback is "did the owner enjoy it" — slow, noisy, n=1.
3. **No risk register.** For a solo product the largest risk is owner abandonment/boredom, and the PRD doesn't address retention beyond the compulsion loops.
4. **No "why this over the alternative."** The alternatives are: keep playing tabletop, read books, play AI Dungeon, or stop. The PRD never frames why this is worth the owner's continued investment.
5. **Hidden authorship.** "Author: product (PM hand) + owner direction" is honest, but the criteria, loops, and "expanded" wants are the agent's synthesis. That should be surfaced so nobody later mistakes the agent's interpretation for owner requirement.

### 2.5 What survives (a critic who only destroys is useless)

- **The vision sentence** (§1) is correct and should survive untouched. It is the one thing every future decision can be measured against.
- **§1.2 is/is-not** is genuinely useful and defensible.
- **D2 / principle 7's decision rule** is well-formed and operational. Keep verbatim.
- **The willingness to cut** (§1.3, principle 8) and the honesty about the build/break history are real strengths — they are just not yet backed by a scope bound.
- **Making R4 the most important strand** is correct judgment. The instinct is right; the method and decision path are missing.
- **The §2.4 observations** (the warning shot, the renames, the scene-age-8 expulsion) are specific and well-documented. The *observations* are good; the *diagnosis built on them* is what overreaches.

### 2.6 Recommended restructure

The document needs to stop being a manifesto and start being a spec. Five additions and one reordering:

1. **Move the §2.4 "through-line" diagnosis to a hypothesis**, explicitly gated on R4. Don't let §6.2 critique the product shape until R4 has priced the model.
2. **Give every criterion C-1…C-8 a ruler**: measurement, instrument, rater, pass bar, and a priority order / tiebreaker for when they conflict.
3. **Price the vision against the fixed frame** — a feasibility statement per principle, especially "the world reacts to itself."
4. **Bound scope** — name the MVP (the smallest increment that moves one criterion) and the non-goals.
5. **Add leading indicators** so the product can course-correct between sessions, not just be judged at turn 20.

### 2.7 Assumption ledger (first pass)

| # | Assumption | Evidence status | Verdict |
|---|------------|-----------------|---------|
| A1 | The failures are the product's shape, not broken plumbing | n=1 run; confounded (model-suspect renames, deliberate tradeoffs) | **Overreach** — diagnosis precedes the R4 evidence that would test it |
| A2 | Perfect customer access (owner = player) | true for reach | **Signal uncontrolled** — owner is also author, reviewer, stakeholder |
| A3 | C-1…C-8 are "operational success signals" | none measurable; no rater, no bar, no tiebreak | **Aspirations, not criteria** |
| A4 | The four loops explain compulsion | author's construct; theory deferred to R1–R3 | **Hypothesis stated as framework**; can't arbitrate rhythm vs agency |
| A5 | Smallest system serves the richest experience | asserted, unreconciled | **Tension with the vision**; no cost model, no earn-test |
| A6 | The vision is feasible in the fixed frame | never tested | **Unpriced** — "world reacts to itself" may exceed the frame |
| A7 | Research will settle the LLM/Python boundary | no method, threshold, or decision-maker | **Research informs**; the decision path is unmodeled |
| A8 | This is a product spec | vision + criteria + deliberate gaps | **It's a manifesto** — no scope, no MVP, no measurement |

---