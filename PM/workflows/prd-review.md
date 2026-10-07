# Workflow: PRD Review

> Run a multi-persona parallel review of a PRD to surface risks, gaps, and conflicts from engineering, design, customer, and GTM perspectives before handoff.

---

## Trigger

- **Keywords:** "review PRD," "multi-persona review," "checkpoint before handoff"
- **File glob:** `**/reviews/**`
- **Manual:** User invokes after PRD is drafted

## Agents (Personas)

| Persona | Role | Execution |
|---------|------|-----------|
| **Reviewer_Engineering** (`reviewer-engineering` agent) | Feasibility, technical debt, architecture risk, dependency concerns | **Parallel** |
| **Reviewer_Design** (`reviewer-design` agent) | UX coherence, accessibility, design system alignment, interaction gaps | **Parallel** |
| **Reviewer_Customer** (`reviewer-customer` agent) | Customer value, persona fit, evidence strength, adoption risk | **Parallel** |
| **Reviewer_GTM** (`reviewer-gtm` agent) | Market positioning, messaging clarity, pricing/packaging, competitive response | **Parallel** |

All four personas run simultaneously as Claude Code subagents (the Agent tool), then results are consolidated.

## Project Structure

Reviews live inside **initiatives**, alongside the PRD they review:

```
PM/osts/
  <ost-slug>.md                       ← shared OST (outlives any project)

Projects/<slug>/
  discovery/                          ← shared context (project level)
  STATE.md                            ← program-level state (includes ost_ref)
  initiatives/
    <initiative>/
      prd.md                          ← the artifact under review
      reviews/                        ← this workflow's output
```

## Inputs (Context Budget)

Context is split between the **orchestrator** (parent agent) and the **reviewer subagents**. The orchestrator stays lean; subagents pull their own context via file reads.

### Orchestrator reads (parent agent only)

- **This workflow file** - to understand process and dispatch instructions.
- `Projects/<slug>/STATE.md` - to know initiative status, key decisions, and which files exist.
- `Projects/<slug>/initiatives/<initiative>/prd.md` - skim for open questions and section structure. Needed for consolidation, but do **not** inline into subagent prompts.

The orchestrator does **not** pre-read personas, strategy files, product docs, OST, synthesis, use cases, or customer personas. Those are subagent responsibilities.

### Subagent reads (each reviewer loads its own context)

**All reviewers** read these files themselves (via the Read tool inside the subagent):

- `Projects/<slug>/initiatives/<initiative>/prd.md` - the artifact under review.
- `Projects/<slug>/STATE.md` - program decisions and initiative status.
- the strategy and vision file in `Context/company/` - for strategic fit and prioritization claims.
- the glossary in `Context/product/` - for terminology accuracy.
- Their own agent definition (`reviewer-engineering`, `reviewer-design`, `reviewer-customer`, or `reviewer-gtm`), which the subagent carries.

**Per-reviewer additional reads:**

| Reviewer | Additional files to read |
|----------|------------------------|
| Engineering | the platform overview in `Context/product/` (its architecture sections) |
| Design | the use cases in `Context/customers/` |
| Customer | the personas in `Context/customers/`, `PM/osts/<ost-slug>.md` (follow `ost_ref` from STATE.md), `Projects/<slug>/discovery/synthesis.md` |
| GTM | `PM/osts/<ost-slug>.md` (follow `ost_ref` from STATE.md), `Projects/<slug>/discovery/synthesis.md` |

**Search-only (any reviewer, on demand):**

- the jobs and use cases in `Context/customers/` - search for relevant jobs when validating problem framing.

---

## Steps

### Step 1: Prepare Review Context

1. Read STATE.md and skim the PRD to understand initiative status and open questions.
2. Identify the file paths each reviewer subagent will need (using the table above).
3. Note any flagged open questions from the PRD author to include in subagent prompts.

**Do not** read all reviewer context files into the parent - subagents read their own.

### Step 2: Spawn Parallel Reviews (via subagents)

Launch four subagents simultaneously, one per reviewer persona.

**Subagent prompt structure:** Each prompt should contain:
- The reviewer's role and behavioral guidelines (brief - 3-5 sentences, not the full persona file).
- **File paths** for the subagent to read (PRD, STATE, persona, strategy, and per-reviewer files from the table above). Do **not** inline file contents - tell the subagent to `Read` each file.
- The required output format (see table below).
- Any open questions from the PRD author that are relevant to this reviewer's lens.

**Critical:** Do not copy-paste PRD content, persona files, or context documents into the subagent prompt. Provide file paths and let the subagent read them. This prevents quadruplicating large files in the parent's context window.

**Each reviewer produces:**

| Section | Content |
|---------|---------|
| **Summary verdict** | Pass / Pass with concerns / Needs revision |
| **Strengths** | What's well-defined and ready |
| **Risks & gaps** | Issues from this reviewer's lens (severity: Blocking / Important / Minor) |
| **Questions** | Unresolved items needing PM or stakeholder input |
| **Recommendations** | Specific changes with rationale |

**Reviewer focus areas:**

| Persona | Primary lens |
|---------|-------------|
| Engineering | Can we build this? Technical feasibility, architecture fit, dependencies, effort estimation gaps, technical debt risk |
| Design | Will this be usable? UX coherence, accessibility, design system alignment, interaction edge cases, information architecture |
| Customer | Will customers want this? Problem-evidence strength, persona fit, adoption barriers, value clarity, success metric validity |
| GTM | Can we sell/position this? Market messaging, competitive differentiation, pricing/packaging implications, launch readiness |

### Step 3: Consolidate Review

Each subagent returns its review as its final report. The orchestrator merges the four reviews into a single document:

1. **Overall assessment** - summary of all four verdicts.
2. **Blocking issues** - anything that must be resolved before proceeding (from any reviewer).
3. **Important concerns** - significant but non-blocking (grouped by reviewer).
4. **Minor suggestions** - polish items.
5. **Decisions needed** - questions requiring PM or stakeholder resolution.
6. **Recommended next actions** - prioritized list of what to address.

**Context efficiency:** Consolidation should synthesize and deduplicate - not repeat each review verbatim. Where multiple reviewers flag the same issue (e.g., both Engineering and Design flag accessibility), merge into a single entry citing both sources. Keep the consolidated review concise; the individual reviews are preserved in the subagent reports if detail is needed later.

### Step 4: Present to User

- Do **not** auto-rewrite the PRD as the default outcome.
- Present review findings as structured feedback.
- Let the user decide what to address, defer, or reject.

> **Checkpoint:** User reviews consolidated findings and decides which items to act on.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 3** | User reviews consolidated review before acting on feedback. |
| **Post-revision** | If the user revises the PRD, offer a focused re-review of changed sections only. |

## Outputs

| File | Content |
|------|---------|
| `Projects/<slug>/initiatives/<initiative>/reviews/review-{YYYY-MM-DD}.md` | Consolidated multi-persona review |

## State Update

Update `Projects/<slug>/STATE.md`:
- Record review date and overall verdict for this initiative.
- List blocking issues and their resolution status.
- Note decisions made during review.
- Set next action for this initiative: "Revise PRD," "Ready for prototype," "Ready for artifacts," or "Needs stakeholder input."

---

## Handoff to Next Workflows

After review issues are resolved:

- **Prototype:** `PM/workflows/prd-to-prototype.md`
- **Artifacts:** `PM/workflows/prd-to-artifacts.md`
- **Re-review:** Re-run this workflow on revised sections only if major changes were made.

All downstream workflows operate within the same initiative folder.

---

## Pipeline Transition

<!-- Read by the pipeline orchestrator to determine automatic state advances. -->

| Output condition | New position | Tier |
|---|---|---|
| All reviewers pass; no blocking issues | `prd_review_complete` | Async Review |
| Any blocking issue found | `prd_revision` | Decision Gate |
