---
name: product-critique
description: Critique a product idea, PRD, or spec through an experienced product manager's lens. Ground the critique in research, customer personas, and competitive comparison; crush assumptions with the four evidence questions and the review lenses; deliver a verdict, an assumption ledger, what survives, and restructure recommendations. Use when asked to review a product doc or direction, pressure-test a vision, or do a product-manager critique.
---

# Product Manager Critique

Critique a product — an idea, a PRD, a spec, or a direction — the way an extremely experienced PM would: with skeptical rigor, grounded in evidence about real customers and real competitors, and honest about what the document *proves* versus what it *assumes*.

## When to use

- Reviewing or pressure-testing a PRD, product spec, vision doc, or product direction.
- Deciding whether a product idea is worth building, or how to shape it.
- Any "review this as a PM" / "what's wrong with this product plan" request.

Not for: code review (`review-code`), design-doc-vs-source review (`review-design`), plan correctness (`review-plan`). Those check a doc against *source*; this checks a product against *reality*.

## The stance

- **Disbelief is the default.** Every claim is a hypothesis until the document shows its work. "Is this well-written?" is the wrong question; "will this survive contact with real customers, real constraints, and real history?" is the right one.
- **Harsh but grounded.** Every attack cites a specific quote or structural fact. Precision over volume. A critic who only destroys is useless.
- **Diagnosis before prescription.** Find the flaws first; restructure only on explicit direction. Never silently rewrite the author's work.

## Phase 1 — Ground the critique (do the work before the takedown)

A critique without an evidence base is just an opinion with confidence. Build the base first:

1. **Research.** Research what the product claims to serve: the domain's theory (what makes this kind of product work), relevant user-behavior findings, and prior art. Research must *inform the verdict*, not decorate it — say what you learned and how it changes the conclusion.
2. **Customer personas & profiles.** Build **at least one** persona from real evidence (actual users, usage data, the stakeholder's own history) — not invented. Capture goals, pain points, context of use, and jobs-to-be-done. Build **multiple** when the audience genuinely varies.
   - *n=1 caveat:* if the stakeholder **is** the customer, still write the persona explicitly. It surfaces assumptions about them that wouldn't otherwise be examined, and it flags when stated wants may diverge from revealed behavior. Direct access to a customer is a strength for *reach*, not for *signal* — the signal is uncontrolled when the customer is also the author/reviewer/stakeholder.
3. **Competitive & alternative comparison.** Compare against **at least one** competing or similar product, plus the honest alternatives (do nothing, manual workaround, a general-purpose tool). For each: what it solves well, where it fails, and where this product fits. This grounds "why this over the alternative" — the question every product must answer.
4. **The product's own evidence.** Usage data, prior versions, the build/break history, real sessions or tests. Keep *observed* facts separate from *concluded* claims.

## Phase 2 — The critique (apply the method)

**The four assumption-crushing questions.** For every load-bearing claim:

1. Is this stated as fact but actually an assumption?
2. What is the actual evidence — and is it sufficient (sample size, confounds, self-report)?
3. What breaks if it's false? (Catastrophic *and* undetected is the dangerous kind.)
4. Is it doing work the evidence cannot support?

**The lenses.** Run the document through each:

- **Evidence-to-claim ratio** — does it conclude more than it shows?
- **Sequencing** — does it commit to conclusions before the evidence/research that would test them?
- **Falsifiability** — can each success criterion actually fail, and who measures it?
- **Internal coherence** — do the stated principles fight each other, and does the doc notice?
- **Feasibility pricing** — is the vision costed against real constraints, or declared free?
- **Scope boundedness** — does it say what it will *not* do, and what ships first?
- **Ownership & voice** — whose requirements are these? Is the author's hand hidden behind "the customer wants"?

**Recurring failure patterns to hunt for:**

- **Circular diagnosis** — concluding the cause before the test that would confirm it has run.
- **False precision** — invented numbers ("≥80%") presented as measurement; worse than honest vagueness because it *feels* rigorous and suppresses "how do we know?"
- **Manifesto vs spec** — all vision, no scope, no measurement, no cost.
- **Unfalsifiable criteria** — success bars that can only ever fail, or can never be checked.
- **Unpriced vision** — ambitious goals never weighed against constraints.
- **Uncontrolled signal** — n=1 or self-reported evidence treated as objective truth.
- **Hidden authorship** — the author's interpretation passed off as customer requirement.

## Phase 3 — The output

Deliver, in this order:

1. **Verdict up front** — blunt, one paragraph. Is this a spec, a manifesto, a draft? What is the single biggest problem?
2. **Section-by-section takedown** — grounded in the document's own words (quote them).
3. **Assumption ledger** — a table: `assumption | evidence status | verdict`.
4. **What survives** — name the genuinely good parts; a critique that destroys everything is worthless.
5. **Restructure recommendations** — direction, not a silent rewrite. Mark what is **decided** vs **proposed** vs **open for the author**, so they know exactly which decisions are theirs.
6. **The routine PM toolkit** (where relevant): success metrics *with rulers, not moods*; a risk register; scope/MVP bound; prioritization & tiebreakers when criteria conflict; a decision log; roadmap implications.

## Rules

- **Ground in reality.** Don't critique the doc in a vacuum; check it against users, competitors, constraints, and the product's own evidence.
- **Cite, don't assert.** Every flaw points at a quote or a structural fact.
- **Don't re-litigate settled tradeoffs.** Attack how the doc *uses* a decision, not the decision itself.
- **Separate observation from diagnosis.** "We saw X" is evidence; "therefore Y" is a claim that needs its own support.
- **Mark decided vs proposed vs open.** The author must know what needs their sign-off.
- **Iterate on request.** A second pass should catch what the first missed — e.g., false precision introduced while fixing vagueness, or a sequencing error repeated at smaller scale.

## Done when

The author has a blunt verdict, an assumption ledger, a list of what to keep, and a clear set of recommendations — and knows precisely which decisions are theirs to make.