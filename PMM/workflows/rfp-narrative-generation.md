# RFP Narrative Generation Workflow

## Overview

Produces a competitor-agnostic, outcome-led sales-pitch narrative from an RFP or an RFP positioning digest, grounded in the company's messaging foundation and capability baseline. The core narrative is built from the buyer's stated goals and our outcomes with no competitor in view. Competitor intelligence is a secondary, optional input, layered in only when the competitor is actually known, and absent otherwise. The narrative is never structured as a competitive rebuttal.

Every run produces two files: a buyer-facing narrative and a separate internal verify-before-sending checklist. The narrative follows the section order in Step 7 for any RFP. Once a finished narrative has earned it, `PMM/examples/` holds it as the reference example and quality bar, and this workflow names it here; until then, Step 7 and the Step 8 guardrails are the bar.

## Trigger

User supplies an RFP or an RFP positioning digest (a file path or pasted text) and asks for a sales narrative, a pitch story, or a "narrative that wins the room." Also triggered by the `rfp-narrative` skill.

## Agent

`enablement-writer`

## Inputs (closed load manifest, no workspace search)

This workflow operates on an explicit allowlist and never greps or browses the wider workspace. Anything not named here is out of scope by construction, and a fact the manifest cannot supply becomes a checklist flag rather than a trigger to go looking. An allowlist is used deliberately: a "do not load" blocklist would only be as strong as the model's compliance, whereas files that are never named cannot be read.

**Core set, loaded every run:**

1. The RFP or positioning digest named in the request or `$ARGUMENTS`.
2. The messaging framework in `Context/messaging/`: value props, per-persona messaging, proof principles, and the "what we don't claim" guardrails.
3. The proof library in `Context/messaging/`: the proof registry, which marks approval per row.
4. The use cases in `Context/customers/`: persona and maturity tagged; the outcome-to-capability mapping.
5. The platform overview in `Context/product/`: capability areas with generally-available (GA) versus roadmap markers.
6. `System/writing-standard/writing-guide.md`: read before writing anything.
7. The reference example in `PMM/examples/`, if one is named in the Overview.

**Conditional single-file loads, resolved by name (never by search):**

- The competitive landscape in `Context/market/`: only if a competitor is named.
- The per-competitor file in `Context/market/` for the named competitor: only if one exists for that competitor.

Each conditional load is one specific path chosen by a lookup on the competitor name, not an exploration.

**Never loaded, never searched:** everything else, including the rest of `Context/`, and all of `Projects/`.

**Proof rule (the teeth on the closed manifest):** every proof point must resolve to an approved row in the loaded proof library. A claim that does not resolve there is dropped. The workflow does not search elsewhere to substantiate a claim. This enforces no-invented-proof and keeps the context closed with a single rule.

## Steps

### Step 1 - Intake and parse

Read the RFP or digest. Extract into a structured working note held in context, not written to a file:

- The buyer's stated objectives.
- Current limitations, meaning what the buyer is moving away from.
- The requirement or scoring tables, with IDs, priority weights (High/Medium), and which items are Yes/No scored.
- Explicit constraints: security bar, data residency, any AI addendum, commercial or contractual mechanics.
- The personas in the room: the functional leaders who will use it, procurement, the executive sponsor.

If the input is a raw RFP rather than a digest, note that no positioning pre-work exists, do the objective extraction directly, and mark the intake as best-effort so the situation-read checkpoint (CP1) carries extra weight. If the input is too thin to position confidently, say so and ask the user for more before proceeding.

### Step 2 - Classify the situation

Determine and record:

- Deal shape: new-logo versus expansion, and consolidate versus complement (read the buyer's stack signals; if the buyer intends to keep an incumbent tool alongside, this is a complement).
- Industry segment and what the messaging framework says about it.
- The primary persona to write toward.

Produce a one-paragraph situation read that later steps and CP1 use.

### Step 3 - Map outcomes

Convert each buyer objective into an outcome using this pattern: what determines success (in the buyer's terms), what the buyer gets, and the proof. Draw outcomes from the messaging-framework value props and the use cases. Substantiate capability from the platform overview, respecting GA-versus-roadmap markers.

Lead with the outcome and state the capability once, confidently. Do not coach the reader to avoid feature talk, and do not repeat warnings against feature comparison; the narrative earns the outcome frame by being outcome-led, not by narrating that it is.

### Step 4 - Match proof and references

For each outcome, pull proof that resolves to an approved row in the proof library. Prioritize on the two axes the buyer's evaluation uses: industry or domain relevance, and structural analog (for example, a multi-division enterprise rollout). Drop any proof point that does not resolve, and do not search elsewhere to substantiate it.

Tag every named reference for the verify checklist with two flags: "confirm naming permission" (permission to name is rarely tracked in the data, so it is always flagged), and "flag if the reference competes with the buyer," which routes to the owner for a decision on whether to name it, anonymize it, or drop it.

### Step 5 - Optional competitor layer (secondary, skippable)

Run this step only if a competitor is named in the request or clearly identified in the RFP. The default path has no competitor, and the narrative stands on its own without one.

When a competitor is present, resolve it three ways:

1. The competitor has its own file in `Context/market/`: load it and use its battle card material.
2. The competitor appears only in the competitive landscape: use its where-we-win, where-we-lose, and objection handlers.
3. The competitor is unknown: fall back to category-level positioning from the landscape and flag the gap in the checklist ("no per-competitor intelligence on file; positioned at category level").

This step produces only reserve material for the "answering the hard questions" section and any internal handling notes. It never rewrites the core narrative from Steps 3 and 4.

### Step 6 - Exposure and readiness scan

Cross-reference the RFP's scored requirements against the capability baseline and the messaging framework's "what we don't claim" guardrails. Produce the "before you walk in" content:

- Scored-requirement risks: Yes/No items that must be a truthful Yes; roadmap-versus-GA items; items no vendor has natively.
- Run-the-deal process notes: executive sponsor reach, widening the buying group, procurement and security timeline.

Reactive gap disclosure only. Gaps go into this internal readiness section and the checklist, never into the buyer-facing outcome narrative unprompted. If an RFP scores a roadmap item as a High requirement, escalate it here rather than narrating around it.

### Step 7 - Assemble the narrative

Compose the buyer-facing narrative in this section order:

1. Header block: Prepared / For / What this is / Grounded in / Deal shape.
2. The through-line, including the one sentence to say out loud.
3. What the buyer is building: their transformation, and the shape of the buy named plainly.
4. The narrative arc for the room: numbered beats.
5. The outcomes the buyer cares about: each as what determines success, what the buyer gets, and proof.
6. The partnership and services outcome.
7. Proof the buyer can check, led by the industry-relevant reference.
8. What the first ninety days look like.
9. Answering the hard questions: the buyer's tough questions on trust, price, gaps, and references, grounded in our own position. Competitor-specific reserve material appears here only if Step 5 ran.
10. Before you walk in: scored-requirement risks and run-the-deal notes.
11. The close.
12. Sources.

Apply `System/writing-standard/writing-guide.md` throughout: no em dashes anywhere, confident voice, no invented data.

### Step 8 - Guardrail QA gate and deliver

Run the guardrail check as a pass/fail table, one line of evidence each. Any fail routes the relevant section back to its step.

| # | Guardrail | Score | Evidence |
|---|---|---|---|
| G1 | Competitor-agnostic core (outcomes name no competitor; competitor material only in section 9 and only if supplied) | | |
| G2 | Outcome-led, confident capability voice (no repeated warnings to avoid feature talk) | | |
| G3 | Reactive gap disclosure (no gap of ours in buyer-facing outcome content unprompted) | | |
| G4 | No invented proof (every metric and named customer resolves to an approved proof library row) | | |
| G5 | Reference permission (every named customer flagged in the checklist; competitor-of-buyer handled) | | |
| G6 | GA-vs-roadmap honesty (no roadmap capability presented as GA) | | |

When all pass, write the two output files and present CP4 (verify-before-sending). If the output folder already exists, confirm before overwriting.

## Checkpoints (human gates)

| # | Gate | After step | What the human confirms |
|---|---|---|---|
| CP1 | Situation read | Step 2 | Deal shape, segment, motion, and target persona are right before drafting. Carries extra weight when the input was a raw RFP. |
| CP2 | Competitor scope | Step 5 or its skip | Whether to run the competitor layer and against whom; confirms the unknown-competitor fallback is acceptable. |
| CP3 | Pre-write plan | Step 6 | Outcome map, proof matches, and exposure list approved before assembly. |
| CP4 | Verify before sending | Step 8 delivery | The human owns confirming every metric, every named reference's permission, every scored-requirement answer, and GA-vs-roadmap accuracy. The workflow produces the checklist; the human ratifies it. |

CP1 and CP3 are lightweight (the model states, the user nods). CP4 is non-negotiable.

## Outputs

| Artifact | Path | Audience |
|---|---|---|
| Sales-pitch narrative | `Projects/competitive/<slug>-rfp/sales-narrative.md` | Buyer-facing story, for rep and executive use |
| Verify-before-sending checklist | `Projects/competitive/<slug>-rfp/verify-checklist.md` | Internal only: every metric, every named reference plus permission flag, every scored-requirement answer, every GA-vs-roadmap claim |

The `<slug>` is the buyer name in kebab-case, lowercase words joined by hyphens. Neither file holds deal amounts, stages, or quotes attributed to a named person; those belong under `POS_DATA`, per `System/definitions.md`.

## Quality checks

- The situation read (CP1) is explicit before drafting; no proceeding on assumption.
- Step 8 scores every guardrail individually; the decision to deliver is derived from the scores, not asserted.
- The competitor-agnostic core holds: with no competitor supplied, Step 5 is skipped and no competitor is named anywhere in the output.
- Every proof point resolves to an approved proof library row; unresolved claims are dropped, not softened.
- The buyer-facing narrative contains no em dashes and no roadmap capability presented as GA.
- The verify checklist lists every named customer with a permission flag and every scored-requirement answer to confirm.

## Pipeline Transition

The narrative feeds the late, commercial stages of the sales process. Exposure findings may spawn engineering escalations for scored gaps.

## Known limits

- A quote is usable in a narrative only when its proof library row reads `Approved`; every other quote is dropped, not flagged.
- Deep per-competitor battle cards (using `PMM/templates/Battle_Card.md`) are worth building only for competitors that show up in RFPs often.
- Raw-RFP parsing on long documents is best-effort. If reps routinely feed raw RFPs and quality suffers, add a digest pre-pass.
