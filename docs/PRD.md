# Fablethread — Product Spec (PRD)

> **Status:** DRAFT v2 — vision + customer complete; owner decisions D1–D4 recorded (§5, 2026-12-10). Research direction set (§6.3) but **not started**. Pillars/tentpole map + systems assessment still pending (§6.1–6.2), after research.
> **Date:** 2026-12-10 · **Branch:** `main` · **Author:** product (PM hand) + owner direction
> **Purpose:** what we are building, for whom, and what "good" means — so that every system we keep, fix, consolidate, or scrap is measured against the player, not against the engine.

---

## 1. Vision

**Fablethread is a living world you step into — not a story generator that runs at you.**

The player does not consume turns. They inhabit a place and people that persist, react, remember, and surprise. The compulsion is not "what happens next?" as a slot-machine pull; it is *caring* — about characters who want things without the player, about a world bigger than the player's attention, about outcomes that the player's actions genuinely bend. And it is *rhythm*: the pulse of calm and storm, tension and release, that makes inhabiting the world feel like living inside a story rather than working a machine.

### 1.1 The experience, minute by minute

The player acts; the world answers **in kind** — not with a status report, but with consequence, character, and texture.

- A gunshot is heard. Someone reacts. Someone may call it in. The world does not forget.
- A character you wrong remembers it — in their dialogue, in what they do while you are not looking.
- A scene you are winning is not yanked out from under you; a scene you are losing does not drag on forever. Exit feels chosen.
- A name, once given, stays given. A place stays a place. A wound stays a wound.
- Every turn ends with a reason to act next turn — a hook, a question, a threat, a promise — and the player always believes the story could still surprise them.

### 1.2 What it is / what it is not

- **It is** an authored-feeling narrative the player co-authors; a cast worth remembering; prose and dialogue with a voice.
- **It is not** a character sheet with a story attached, a chatbot in a GM costume, or a simulation to optimize. Stats, dice, and state are scaffolding for the story — never the point.

### 1.3 The principle that governs everything: the smallest system that carries the promise

We deliver this with **as few systems as we can while still giving the player what they want.** We are willing to part with systems that don't work or that can be consolidated into others. The history of this project is build-many, break-down, build-more, break-down — many phases. We stop treating that as failure and start treating it as the method: complexity is a cost, and every system must earn its place by serving the promise above.

A **tentpole** is a system the whole story hangs on. A **support** is anything that helps a tentpole stand. Supports that don't earn their place get cut, consolidated, or replaced. (The tentpole map itself is deferred to the critique/research phase — §6. Candidates are named in §4 so the vision is coherent, not so they are decided.)

---

## 2. The Customer: The Player

> "A product manager's job is to listen to the customer, and the customer is the player."

### 2.1 Who the player is

The customer is **the owner — one person, today** ("right now the player is just me," 2026-12-10). That is a strength, not a limitation: we have perfect customer access. Every claim about what the player wants is grounded in direct evidence — his own play sessions, his history with the game, instrumented eval runs, and his immediate reactions to drafts like this one. We build for him first. If the product later appeals to others who run a local model like him, that is a bonus, not a design target; an "aspirational broader audience" is explicitly out of scope.

The player is **not** a stats-cruncher, a min-maxer, or a simulation enthusiast. They came for a story they inhabit. Any system that serves crunch serves the wrong customer.

### 2.2 What the player wants

In the owner's words, expanded and grounded:

- **Dynamic and interesting.** The story moves, surprises, and turns. It is not a treadmill of identical beats.
- **Memorable characters.** People the player remembers, wants for, and talks about after the session — not a queue of names.
- **Natural-sounding dialogue.** Characters speak like themselves, not like the model. Voice is craft, not decoration.
- **Sense and consistency.** It makes sense. Things stay coherent: names, places, relationships, consequences.
- **Art.** The prose has quality and a point of view. The game has a look and a feel, not just a function.
- **The loop, minute by minute.** What the player is *doing and feeling* in the next 60 seconds is compelling enough to keep them.
- **Twists and turns.** Genuine unpredictability that still feels earned.
- **Real highs and lows; calm and then a storm.** Emotional rhythm. Without it, everything is the same temperature and nothing lands.

### 2.3 What makes it compelling, minute by minute

Compulsion in this product is not a single hook; it is four interlocking loops the player experiences continuously:

1. **The agency loop** — *I act, the world answers in kind.* The player's intent is understood and met with consequence, not deflection. This is the core "one more turn" driver.
2. **The character loop** — *someone is over there wanting something.* Persistent characters with their own desires create pull independent of the player's current goal. The player returns to *relationships*, not just to plot.
3. **The world loop** — *things happen without me, and react to what I did.* A world that moves on its own and remembers the player's actions feels alive; a world that only reacts to the player feels like a carousel.
4. **The rhythm loop** — *tension builds, releases, and rebuilds.* Calm → storm → calm gives the session a shape the player feels, so a two-hour sitting has an arc instead of a flat line.

A minute is compelling when it advances at least one loop *and* leaves a reason to act next minute. The research phase (§5) targets exactly this: how do you design so these four loops are always turning?

### 2.4 What currently breaks it (the anti-patterns)

From instrumented play (noir-1930s / driven / 20 turns, save `0557_noir-1930s_20t`) and the owner's history. Each is a loop failure, mapped to the loop it breaks:

- **The cast rotates instead of deepening.** 15 NPC arrivals across two locations in 20 turns, and the session still reads as a rotating cast — the owner's *past* sessions felt like too *few* characters. Both are true because arrivals never become characters: no recurrence, no accumulated relationships, no pre-history independent of the player. *(breaks the character loop)* — F-15.
- **Characters are unmoored from themselves.** The narrator renames NPCs mid-scene (Isaac Jackson → Adam Monroe; Aaron Shaw → Matthew Martin; Michael Nguyen → Michael Glover); the state holds duplicate dossiers, three characters named Matthew. The player cannot tell a rename from a second guy. *(breaks consistency + character)* — F-09/F-10.
- **The world does not react.** A revolver warning shot is tracked in inventory and a thread entry, then never mentioned again — no police, no witnesses, no cost. Seed hooks evaporate (the brass casing is hidden at turn 1 and never returns; a "twenty-minute audit" clock is never paid off). Everything revolves around the player like a carousel. *(breaks the world loop)* — F-16, the owner's stated north star: **"the world reacts"** — to the player, to NPCs, and to itself.
- **Revelations don't converge; confessions are cheap.** Every pressed arrival yields a plot fragment on first engagement; the named culprit never becomes the focus. Progress feels like unlocking, not like a story tightening. *(breaks rhythm + agency)* — F-15.
- **The pacing counter expels the player from scenes they are winning.** Forced scene exits fired at scene-age 8 regardless of whether the player was succeeding. The harshness is *deliberate* — historically players could not get out of a situation and would grind a 20-turn unresolved fistfight, especially when losing — but the age counter is blind to winning, so progress gets punished with removal. *(breaks agency + rhythm)* — F-07, E-6.
- **The dice sometimes don't touch the action.** A critical failure that still accomplishes the player's goal teaches them the stakes are fake. *(breaks agency)* — F-14, I-25.

**The through-line:** the engine is, in the owner's assessment, *pretty solid* — the failures above are not broken plumbing (mostly). They are the shape of the product: a system that generates content *at* the player instead of a world that *includes* the player. That is a product problem, and it is what this PRD exists to solve.

---

## 3. What "compelling" means — design criteria

Operational success signals. The research phase (§5) asks *how do we design to hit these*; the critique phase asks *which systems already hit them, which can be fixed to, and which must go*.

- **C-1 · Remembered cast.** At turn 20, the player can name 2–3 characters they care about and what each wants — and those characters appeared, recurred, and changed across the session.
- **C-2 · World trace.** Any dramatic action (violence, injury, betrayal, a public act) leaves a visible world trace within 1–2 turns — an reaction, a consequence, or a changed state the player can point at.
- **C-3 · Chosen exits.** The player is never expelled from a scene they are progressing in; when they want out, leaving is cheap and dignified; when a scene is genuinely going nowhere, it resolves or ends on its own terms.
- **C-4 · Earned convergence.** Reveals tighten the story toward a focus instead of scattering it; the player can state the current question and feel the answer getting closer.
- **C-5 · Consistency.** A named thing stays named; a place stays a place; a condition stays until it heals. No silent renames, no evaporation.
- **C-6 · Voice.** Dialogue and prose sound like the character and the setting, not like the model. The player could not tell the narration was generated by a general-purpose LLM.
- **C-7 · Rhythm.** A two-hour session has a felt shape — at least one calm and one storm — rather than a constant temperature.
- **C-8 · The next-minute hook.** Every turn ends with a reason to act next turn, and the player voluntarily continues.

These are the bar. "Simpler" only counts if it moves a criterion; "more complex" only survives if it moves one nothing else can.

---

## 4. Product principles

1. **The player is the customer; the criteria (§3) are the contract.** Every decision is measured against C-1…C-8, not against engine elegance.
2. **Smallest system that carries the promise.** Prefer fewer systems that work beautifully over many that half-work. Complexity must earn its place.
3. **The world reacts.** North star (owner, 2026-12-10): the world reacts to the player, to NPCs, and to itself. Nothing revolves around the player alone.
4. **Consistency is a feature.** Coherence — names, places, consequences, state — is part of the art, not a constraint on it.
5. **Character before plot.** People the player cares about are the pull; plot is what happens to them.
6. **Rhythm is designed, not hoped for.** Calm and storm are deliberate; a flat line is a defect.
7. **Engineering is solid; the inventory is open — but major changes need the owner.** The owner's assessment: the engineering is pretty solid, but we will still critique — and part of that critique is *which systems simply are not working, and can they be fixed, or must they be scrapped, consolidated, or replaced?* Pipeline changes are on the table (the owner is open to them; the pipeline has changed many times), **but no major mechanical change or overhaul is planned or made without the owner's explicit input** (2026-12-10). The hardware realities — single local model, offline, ~1-minute turn feel — are the fixed frame.
   - *Decision rule:* **major** = pipeline call structure, adding/removing a system, player-facing mechanics, state-model changes. **minor** = prompt wording within existing behavior, tuning knobs, internal refactors, docs, bug fixes that don't change mechanics.
   - Minor → the agent decides. **Ambiguous → ask** (the owner: the major/minor boundary "is very ambiguous"). When in doubt, treat it as major.
8. **Tearing down is progress.** The build/break/build history is the method, not a failure. We cut what doesn't serve the promise without nostalgia.

---

## 5. Decisions recorded (owner, 2026-12-10)

- **D1 · Player.** The customer is the owner, one person — "right now the player is just me." Build for him first; broader audience out of scope. → §2.1.
- **D2 · Change governance.** Pipeline changes are open for discussion, but **no major mechanical change or overhaul is planned without the owner's input**. Minor changes the agent decides; ambiguous → ask. Hardware realities (single local model, ~1-min turn feel, offline) are fixed. → §4 principle 7.
- **D3 · Research direction.** Four strands (§6.3): narrative-RPG/game theory, story-writing theory, LLM × games, and — most important — **LLM capabilities as applied to our product** (empirical, on the actual local model). The owner is studying game + story theory in parallel; research is collaborative.
- **D4 · Critique lands in this PRD.** The fix/scrap/consolidate/replace assessment + tentpole/pillar map live in §6; the PRD is the single product spine.

**Next:** research (direction set, not started — awaiting go-ahead), then systems critique (§6.2), then pillar map (§6.1), then roadmap (§6.4).

---

## 6. Pending sections (intentionally blank)

To be filled after the research pause. Marked here so the structure is visible and the gaps are deliberate. §6.3 direction is set (§5 D3); §6.1, §6.2, §6.4 findings await research + critique.

- **§6.1 Tentpole / pillar map** — the systems the story hangs on, and how each serves the vision. *(candidates to validate, not decisions: persistent characters; world-reaction; the turn loop's rhythm; prose/dialogue craft; consistency.)*
- **§6.2 Systems assessment** — every current system rated working / fixable / scrap / consolidate / replace, against C-1…C-8.
- **§6.3 Research plan & findings** *(direction set 2026-12-10 per D3; not started)* — four strands, each producing design conclusions measured against C-1…C-8:
  - **R1 · Game theory** — the theory of this kind of game: what makes a narrative-RPG loop compelling minute-by-minute (agency, rhythm, hooks, flow).
  - **R2 · Story theory** — the theory of story itself / story-writing craft: dramatic structure, character arc, tension-and-release, how prose creates meaning and momentum.
  - **R3 · LLM × games** — LLM-native interactive fiction: what works and fails in products like AI Dungeon and successors; where the medium delivers and where it betrays.
  - **R4 · LLM capabilities as applied (owner: "more important")** — an empirical capability map of the actual local model (gemma-4-26B-A4B-oQ4e-mtp on oMLX): name/identity consistency, JSON reliability, instruction-following, prose voice, long-range recall, latency. Grounded in evidence already in hand (mid-scene renames; name-pool directives ignored since E-17/July; fenced-JSON seed failures; band non-realization). **Output: which responsibilities belong to the LLM and which to the deterministic layer** — feeding directly into the §6.2 systems critique and the LLM↔Python boundary question.
- **§6.4 Roadmap** — the build/cut plan that follows.

---

*Sources for §2.4 and §3: `docs/findings/core-gameplay-loop.md` (F-01…F-16, §4.2 live-session observations), roadmap addenda on B-33 / F-10 / E-6 / I-25 / F-35 / I-19, and instrumented run `evals/runs/2026-12-10_e998deae_e998deae/0557_noir-1930s_20t/`. Owner direction recorded 2026-12-10.*