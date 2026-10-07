# Workflow: PRD to Prototype

> Build a browser-loadable prototype from a PRD through phased construction with review at each stage.

---

## Trigger

- **File glob:** `**/prototype/**`
- **Keywords:** "build prototype," "prototype this PRD"
- **Manual:** User invokes after PRD is drafted or reviewed

## Agents (Personas)

| Persona | Role | Phase |
|---------|------|-------|
| **Prototyper** (`prototyper` agent) | Primary - plans, builds, and iterates on the prototype | All steps |

## Project Structure

Prototypes live inside **initiatives**, alongside the PRD they demonstrate:

```
PM/osts/
  <ost-slug>.md                       ← shared OST (outlives any project)

Projects/<slug>/
  STATE.md                            ← program-level state (includes ost_ref)
  initiatives/
    <initiative>/
      prd.md                          ← primary spec
      prototype/                      ← this workflow's output
```

## Inputs (Context Budget)

**Always load:**

- `Projects/<slug>/initiatives/<initiative>/prd.md` - primary spec. Call out ambiguities instead of inventing product truth.
- `Projects/<slug>/STATE.md` - scope and decisions.
- Nearby prototype files in the same initiative folder for consistency.

**Design inputs (user-directed):**

- Screenshots or exports the user provides (paste or file reference).
- Figma files via `System/Integrations/figma.md` when in scope.

**Product grounding (sparingly):**

- `System/writing-standard/writing-guide.md`: for UI copy tone.
- the glossary in `Context/product/` - for correct feature naming in the UI.
- `Context/product/` - only when the prototype must reflect real platform surfaces, limits, or naming.

---

## Steps

### Step 1: Parse PRD for Prototypable Scope

1. Read the PRD's product scope, use cases, and milestones.
2. Identify which features/flows are prototypable vs. too abstract.
3. Propose a prototype scope: which screens, flows, and interactions to build.

### Step 2: Propose Prototype Plan

Present a build plan:

- **Pages/screens** to create
- **Key interactions** (navigation, form flows, state changes)
- **Phasing** - for complex prototypes, break into phases (e.g., Phase 1: core flow, Phase 2: edge cases, Phase 3: polish)
- **Tech stack** - HTML/CSS/JS by default. Note if the user requests something different.
- **What's mocked vs. functional** - clarify what's real interaction vs. static

> **Checkpoint:** User approves the plan before any code is written.

### Step 3: Build Phase by Phase

For each phase:

1. Create HTML/CSS/JS files under `Projects/<slug>/initiatives/<initiative>/prototype/`.
2. Use semantic HTML and sufficient contrast even in throwaway demos.
3. Keep files self-contained and browser-loadable (no build step required).
4. Label experimental patterns in comments or a `prototype/README.md`.

> **Checkpoint:** User reviews each phase before proceeding to the next.

### Step 4: Iterate

- Incorporate user feedback per phase.
- For small changes, proceed within `prototype/` without a formal checkpoint.
- For direction changes, return to Step 2 and re-plan.

### Step 5: Finalize

1. Ensure all screens are navigable.
2. Add a `prototype/README.md` noting what's mocked, known limitations, and how to open the prototype.
3. Update `Projects/<slug>/STATE.md` with initiative prototype status.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 2** | User approves prototype plan and phasing. |
| **Step 3** (each phase) | User reviews build output before next phase. |

## Outputs

| File | Content |
|------|---------|
| `Projects/<slug>/initiatives/<initiative>/prototype/*.html` | Browser-loadable prototype screens |
| `Projects/<slug>/initiatives/<initiative>/prototype/*.css` | Styles |
| `Projects/<slug>/initiatives/<initiative>/prototype/*.js` | Interactions |
| `Projects/<slug>/initiatives/<initiative>/prototype/README.md` | What's mocked, how to use, known limitations |

## State Update

Update `Projects/<slug>/STATE.md`:
- Record initiative prototype status (planned / in progress / complete).
- Note which PRD sections are covered by the prototype.
- List known limitations or deferred interactions.
- Set next action for this initiative: "Ready for stakeholder demo," "Iterate on [area]," or "Proceed to artifacts."

---

## Handoff to Next Workflows

After prototype is reviewed:

- **Artifacts:** `PM/workflows/prd-to-artifacts.md` - generate epics and stories
- **Review:** `PM/workflows/prd-review.md` - if prototype reveals PRD gaps, loop back

All downstream workflows operate within the same initiative folder.

## Future Evolution

- **Phase 1 (current):** HTML/CSS/JS, standalone, browser-loadable.
- **Future goal 1:** Match production design system (with flexibility to break it for experiments).
- **Future goal 2:** Production-ready PRs for engineering review.

The workflow is abstracted from tech stack. When the prototype approach evolves, update this file without restructuring the project layout.

---

## Pipeline Transition

<!-- Read by the pipeline orchestrator to determine automatic state advances. -->

| Output condition | New position | Tier |
|---|---|---|
| PM approves prototype plan | `prototype_phase_1` | Decision Gate |
| PM approves phase N (not final) | `prototype_phase_N+1` | Decision Gate |
| PM approves final phase | `prototype_complete` | Autonomous |
