# Workflow: PRD to Artifacts

> Generate delivery-facing artifacts from a PRD: PRFAQ, epics, and stories ready for Jira handoff.

---

## Trigger

- **File glob:** `**/artifacts/**`
- **Keywords:** "generate epic," "create stories," "draft PRFAQ," "prepare for Jira"
- **Manual:** User invokes after PRD is reviewed and approved

## Agents (Personas)

| Persona | Role | Phase |
|---------|------|-------|
| *(No dedicated persona - task-oriented generation)* | Follows templates and PRD structure | All steps |

## Project Structure

Artifacts live inside **initiatives**, alongside the PRD they derive from:

```
PM/osts/
  <ost-slug>.md                       ← shared OST (outlives any project)

Projects/<slug>/
  discovery/                          ← shared context (project level)
  STATE.md                            ← program-level state (includes ost_ref)
  initiatives/
    <initiative>/
      prd.md                          ← source of truth
      artifacts/                      ← this workflow's output
        prfaq.md
        epic.md (or epic-<name>.md for multiple)
        stories/
```

## Inputs (Context Budget)

**Always load:**

- `Projects/<slug>/initiatives/<initiative>/prd.md` - source of truth for scope and requirements.
- `Projects/<slug>/STATE.md` - program status and decisions that affect ticket breakdown.
- Matching templates under `PM/templates/` for the artifact type being generated.

**Supporting:**

- The project's OST at `PM/osts/<ost-slug>.md` (follow `ost_ref` from STATE.md) or `discovery/synthesis.md` - for traceability notes in epic descriptions (project level; optional, user-directed).
- the strategy and vision file in `Context/company/` - when prioritization or narrative must match strategy docs.
- the glossary in `Context/product/` - for correct feature names in epic/story text and acceptance criteria.

**Search-only:**

- the jobs and use cases in `Context/customers/` - search for job labels to enrich story context.

**Integrations (when set up):**

- `System/Integrations/jira.md` - for field conventions, linking, and team norms.

---

## Steps

### Step 1: Determine Artifact Scope

1. Confirm which artifacts the user wants: PRFAQ, epic, stories, or all.
2. Parse the PRD's product scope and milestones to determine epic/story boundaries.
3. Check if the PRD has open questions that would block clean ticket breakdown - surface these before generating.

### Step 2: Generate PRFAQ (if requested)

Using `PM/templates/PRFAQ.md`:

1. Draft a press release / FAQ from the PRD's customer message, problem statement, value proposition, and market messaging.
2. Frame from the customer's perspective - what's changing for them.
3. Include internal FAQ: why now, what's out of scope, key risks.

> **Checkpoint:** User reviews PRFAQ before epic generation.

### Step 3: Generate Epic(s)

Using `PM/templates/Epic_and_Stories.md` (Epic template):

1. Create one epic per initiative by default. If the PRD scope is large enough to warrant multiple epics (e.g., distinct milestones that ship independently), propose the split and let the user decide.
2. Fill **References** with paths to the initiative's `prd.md`, the project-level `ost.md`, `discovery/synthesis.md`, `prototype/`, and Figma or other design links when they exist.
3. Write **Objective** from the PRD executive summary / milestones.
4. Write **Problem → solution** so engineering sees the user problem and how the epic addresses it (not only a feature list).
5. Write **Context** from PRD background, current state, and linked planning docs.
6. Split **Scope** into Included / Not included (mirror PRD non-goals and phased scope).
7. Derive **Success criteria** from PRD use cases, product scope table, and milestones.
8. List **Risks and dependencies** from PRD constraints, open questions, and platform dependencies.
9. Add **Other information** (rollout, analytics, compliance) as needed.
10. Document splitting rationale if multiple epics are needed.

### Step 4: Break Into Stories

Using `PM/templates/Epic_and_Stories.md` (Story template):

1. Decompose the epic into stories, one per shippable increment.
2. Each story includes:
   - **Story title** - imperative, outcome-focused.
   - **Testable outcome** - clear statement of what QA can verify as "done."
   - **User story** - As a / I want / so that (persona-aligned with PRD).
   - **Acceptance criteria** - numbered, testable, tied to PRD language.
   - **NFRs** - apply the team's templatized NFR checklist (do not invent ad hoc NFR sections); note which areas apply and action or link.
   - **Highest priority quality risks** - table with mitigations.
   - **Acceptance tests** - Given / When / Then table for QA execution.
3. Optional: **Story points estimate** - rough sizing (S/M/L) if the user requests.
4. Group stories by milestone/phase from the PRD.
5. Flag stories that depend on other stories.

**Do not:**
- Over-split stories without acceptance criteria tied to PRD language.
- Invent delivery commitments (dates, team assignments) not present in STATE or user input.

> **Checkpoint:** User reviews epic + story breakdown before any Jira operations.

### Step 5: Finalize for Handoff

1. Save artifacts under `Projects/<slug>/initiatives/<initiative>/artifacts/`.
2. If a Jira integration is configured, prepare for push - otherwise, output as markdown files ready for manual Jira entry.
3. Update program STATE.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 1** | User confirms which artifacts to generate and flags open PRD questions. |
| **Step 2** | User reviews PRFAQ (if requested). |
| **Step 4** | User reviews epic + story breakdown before Jira handoff. |

## Outputs

| File | Content |
|------|---------|
| `Projects/<slug>/initiatives/<initiative>/artifacts/prfaq.md` | Press release / FAQ (if requested) |
| `Projects/<slug>/initiatives/<initiative>/artifacts/epic.md` | Epic definition (or `epic-<name>.md` for multiple) |
| `Projects/<slug>/initiatives/<initiative>/artifacts/stories/` | Individual story files or single stories.md |

## State Update

Update `Projects/<slug>/STATE.md`:
- Record artifact generation status for this initiative.
- Note epic/story count and any open questions surfaced during breakdown.
- Set next action for this initiative: "Ready for Jira," "Needs PRD revision on [section]," or "Pending stakeholder decision."

---

## Handoff

- **Jira push:** When a Jira integration is configured per `System/Integrations/jira.md`, artifacts can be pushed to Jira via MCP.
- **PRD revision loop:** If artifact generation reveals PRD gaps, loop back to `PM/workflows/ost-to-prd.md` for targeted updates within the same initiative folder.

---

## Pipeline Transition

<!-- Read by the pipeline orchestrator to determine automatic state advances. -->

| Output condition | New position | Tier |
|---|---|---|
| Artifact files generated (epic + stories) | `artifacts_review` | Async Review |
| Artifact breakdown reveals PRD scope issues | `prd_writing` | Autonomous (backward) |
