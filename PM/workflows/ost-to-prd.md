# Workflow: OST to PRD

> Transform a validated opportunity and solution direction into a complete Product Requirements Document through an interactive, phased process.

---

## Trigger

- **Keywords:** "create PRD," "build PRD," "write PRD"
- **File glob:** `**/prd.md`
- **Manual:** User invokes after OST target opportunity is selected (or with an ad-hoc idea)

## Agents (Personas)

| Persona | Role | Phase |
|---------|------|-------|
| **PRD_Writer** (`prd-writer` agent) | Primary - drives problem framing, hypothesis formation, and PRD generation | All steps |

## Project Structure

PRDs live inside **initiatives**, not at the project root:

```
PM/osts/
  <ost-slug>.md                       ← shared OST (outlives any project)

Projects/<slug>/
  discovery/                          ← shared (project level)
  STATE.md                            ← program-level state (includes ost_ref)
  initiatives/
    <initiative>/
      prd.md                          ← this workflow's output
      prototype/
      reviews/
      artifacts/
```

When the user says "create a PRD," determine the initiative:
- If the user names an initiative folder, use it.
- If the user references an OST target opportunity, map it to the corresponding initiative in `STATE.md`.
- If no initiative folder exists yet, ask the user to confirm the initiative name before creating one.

## Inputs (Context Budget)

**Always load:**

- `Projects/<slug>/STATE.md` - program status, decisions, initiative mapping, roadmap. Contains `ost_ref` pointing to the project's OST.
- `PM/osts/<ost-slug>.md` - target opportunity, solutions, evidence, user's world. Follow `ost_ref` from STATE.md. (Skip if user provides an ad-hoc idea instead.)
- `Projects/<slug>/discovery/synthesis.md` - when PRD sections depend on discovery evidence.

**Templates:**

- `PM/templates/PRD.md` - structure and section contract. Every PRD must follow this.

**Strategy:**

- the strategy and vision file in `Context/company/` - for goals, bets, and OKR alignment.
- the glossary in `Context/product/` - for correct feature names and platform terminology.
- the personas in `Context/customers/` - when mapping target audience.

**Product reference (on demand):**

- `System/writing-standard/writing-guide.md`: for voice, formatting, and clarity.
- the use cases in `Context/customers/` - when the initiative maps to a known use case.
- the platform overview and glossary in `Context/product/` - for feasibility, scope boundaries, or naming.

**Search-only:**

- the jobs and use cases in `Context/customers/` - targeted search for relevant jobs.

**Help center (optional):**

- `Context/help-center/` - when the PRD should cite help center articles. It names the help center URL and how to fetch an article.

---

## Steps

### Step 0: Research Current State (before any user questions)

Build a working understanding of the product area before engaging the user. The user's time is for direction and judgment, not describing what the product already does.

1. Load product docs relevant to the opportunity's product surface: `Context/product/` (platform overview and glossary), and the relevant articles via `Context/help-center/` if you have one.
2. Cross-reference with discovery synthesis and OST evidence to identify what's broken or missing vs. what exists but is underperforming.
3. Produce a **current-state summary** (internal - not necessarily shown to the user unless useful) covering: what capabilities exist today, what content/interaction types are supported, known gaps from tickets/FRs, and where the documentation confirms or contradicts the OST framing.

**Rule:** If a clarifying question can be answered from workspace documentation, answer it yourself. Only ask the user questions that require their judgment, product direction, or information not available in the workspace.

### Step 1: Problem Discovery (~5 min)

Frame the problem before proposing solutions.

1. If coming from OST: pull the target opportunity statement, "The User's World" section, evidence, and parent opportunities for context. The user-centric framing from the OST should carry directly into the PRD problem statement.
2. If ad-hoc: ask the user to describe the idea or problem.
3. Gather supporting evidence from discovery synthesis and the use cases in `Context/customers/` (search).
4. Frame the problem using:
   - **Pain:** What frustration does the user experience?
   - **Consequence:** What happens if this isn't solved?
   - **Value:** What improves if we solve this?

**Output:** Problem Statement draft.

> **Checkpoint:** User reviews problem framing before proceeding.

### Step 2: Workflow Analysis (~10 min)

Understand the current state and identify improvement opportunities.

1. Check if existing platform workflows address this problem (consult `Context/product/`). Much of this should already be done in Step 0 - extend, don't repeat.
2. Map **current state** vs. **desired state** - steps, friction points, gaps.
3. Identify dependencies on other platform surfaces.

**Output:** Current vs. desired state analysis.

> **Checkpoint:** User confirms current state accuracy and desired state feasibility.

### Step 3: Hypothesis Formation (~10 min)

Propose a solution approach.

1. Based on problem + workflow analysis, propose:
   - Solution approach (how we'll solve this)
   - Key capabilities needed
   - Scope boundaries (what's in / explicitly out)
2. Check competitive positioning: how do competitors handle this?
3. Validate against platform constraints (`Context/product/`).

**Output:** Solution hypothesis with scope definition.

> **Checkpoint:** User evaluates approach viability, scope appropriateness, and differentiation.

### Step 4: Interactive Refinement (~5-15 min)

Iterate until the user approves the foundation.

1. Adjust problem framing per user feedback.
2. Refine workflow analysis.
3. Modify solution hypothesis.
4. Update scope boundaries.

**Approval checklist:**
- [ ] Problem statement
- [ ] Workflow analysis
- [ ] Solution hypothesis
- [ ] Scope definition

> **Checkpoint:** User signs off on direction before full PRD generation.

### Step 5: PRD Generation (~15 min)

Produce the complete document following `PM/templates/PRD.md`.

1. Load the template for structure and section contract.
2. Check strategic alignment with the strategy and vision file in `Context/company/`.
3. Load `System/writing-standard/writing-guide.md` before writing.
4. Generate each section, tying features to problems and use cases.
5. Ensure every section matches the template headings and intent.

**PRD sections** (per template):
1. Customer Facing Name
2. Customer Message (Problem Narrative, How You Benefit, What We Built) - *buyer/sales audience*
3. Executive Summary (Objective, Vision) - *the 30-second version of the whole PRD*
4. Problem Statement (Customer Problem, Goals) - *detailed evidence for product/design/engineering*
5. Use Cases (3-5 specific scenarios) - *user scenarios for design and prototyping*
6. Target Audience (primary/secondary/tertiary personas)
7. Product Scope (feature table) - *system requirements for engineering*
8. Milestones (phased delivery plan + future considerations)

Each section serves a distinct audience and purpose. Do not repeat the same content across sections - see the template for "Distinct from" guidance on each section.

**Output:** `Projects/<slug>/initiatives/<initiative>/prd.md`

> **Checkpoint:** User reviews complete PRD. Flag anything that needs stakeholder sign-off before the next workflow step.

### Step 6: Post-Generation

- State **assumptions**, **non-goals**, and **open questions** explicitly.
- Update `Projects/<slug>/STATE.md` with initiative PRD status.
- Recommend next step: multi-persona review (`prd-review`) or direct to prototype/artifacts if scope is small.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 1** | User confirms problem framing. |
| **Step 2** | User confirms current/desired state. |
| **Step 3** | User approves solution hypothesis and scope. |
| **Step 4** | User signs off on direction. |
| **Step 5** | User reviews complete PRD. |

## Outputs

| File | Content |
|------|---------|
| `Projects/<slug>/initiatives/<initiative>/prd.md` | Complete PRD following template |

## State Update

Update `Projects/<slug>/STATE.md`:
- Record initiative PRD status (draft / in review / approved).
- Capture key decisions made during refinement.
- Note open questions and assumptions.
- Set next action for this initiative: "Ready for review," "Ready for prototype," or "Needs stakeholder input."

---

## Handoff to Next Workflows

After PRD is complete, the user can invoke:

- **Multi-persona review:** `PM/workflows/prd-review.md` - "Review this PRD"
- **Prototype:** `PM/workflows/prd-to-prototype.md` - "Build a prototype from this PRD"
- **Artifacts:** `PM/workflows/prd-to-artifacts.md` - "Generate an epic from this PRD"

All downstream workflows operate within the same initiative folder.

## Starting Without an OST

If the user has a validated problem/idea but no formal OST, the workflow still works - skip the OST inputs and begin at Step 1 with the user's description. The interactive phases will surface the same information through conversation. In this case, the initiative folder may be the only folder under the project (single-initiative project).

---

## Pipeline Transition

<!-- Read by the pipeline orchestrator to determine automatic state advances. -->

| Output condition | New position | Tier |
|---|---|---|
| `prd.md` created and follows template | `prd_review` | Autonomous |
| `prd.md` created with flagged open questions | `prd_review` | Autonomous |
