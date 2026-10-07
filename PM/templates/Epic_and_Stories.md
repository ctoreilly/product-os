# Epic & Story Templates

> Use these sections when drafting Jira-ready delivery artifacts from a PRD. **Ignore Jira export noise** (status tables, reporter, sprint metadata) when pasting into Jira - copy only the narrative blocks below.
>
> **Primary inputs:** `Projects/<slug>/prd.md`, the project's OST at `PM/osts/<ost-slug>.md` (follow `ost_ref` from STATE.md), `Projects/<slug>/discovery/synthesis.md`, `Projects/<slug>/prototype/`, and design links (Figma, wiki pages) produced by this system.
>
> **Workflow:** `PM/workflows/prd-to-artifacts.md`

---

## Epic template

### Epic title

`[Short, implementation-oriented name - same spirit as Customer Facing Name in the PRD, but suitable for Jira]`

### References

| Source | Path or link |
|--------|----------------|
| PRD | `Projects/<slug>/prd.md` |
| OST | `PM/osts/<ost-slug>.md` (follow `ost_ref` from STATE.md) |
| Discovery synthesis | `Projects/<slug>/discovery/synthesis.md` (if applicable) |
| Prototype | `Projects/<slug>/prototype/` (if applicable) |
| Design (Figma) | [Figma link or file name] |
| Other | [Wiki specs, spikes, RFCs] |

### Objective

[One tight paragraph: what we are delivering and why it matters for the product. Tie to the PRD objective / milestones.]

### Problem → solution (for engineering)

**User / customer problem**

[What pain, gap, or job is unsatisfied today? Use evidence from the PRD problem statement and discovery. Be specific about who suffers and in what workflow.]

**Proposed solution (direction)**

[How this epic addresses that problem - capabilities and experience, not a ticket list. Connect “because users struggle with X, we will deliver Y.”]

### Context

[Background the team needs: current state, POC vs. production, prior work, constraints, links to planning docs. This is where wiki links belong when relevant.]

### Scope

**Included**

- [Bullet - shippable capability or theme]
- [Bullet]
- [Bullet]

**Not included (explicit exclusions)**

- [Bullet - deferrals, future phases, out-of-scope items called out in the PRD]
- [Bullet]

### Success criteria

- [Measurable or observable outcome - e.g. “Authors can …”]
- [Measurable or observable outcome]
- [Measurable or observable outcome]

[Align with PRD use cases, product scope table, and milestones where possible.]

### Risks and dependencies

- [Risk or dependency - e.g. upstream team, platform stability, reporting pipeline]
- [Risk or dependency]

### Other information

[Anything else engineering, QA, or design should know: feature flags, rollout, analytics, compliance notes.]

---

## Story template

### Story title

`[Imperative, outcome-focused - what becomes true when this is done]`

### Parent epic

`[Epic title or Jira key when known]`

### Testable outcome

[One or two sentences: the specific, verifiable outcome this story contributes to the epic objective. A QA reader should know what “done” means independently of the user story wording.]

Example: *Dispatchers can drag a job from one technician to another on the schedule board; the saved assignment and the board match the documented rules.*

### User story

As a **[persona / role]**,
I want **[capability or change]**,
so that **[benefit / job progress]**.

[Use the same personas and language as the PRD where possible.]

### Acceptance criteria

1. [Criterion - testable, unambiguous]
2. [Criterion]
3. [Criterion]

[Each criterion should be something QA can verify without guessing intent. Map to PRD scope rows or use cases when helpful.]

### Non-functional requirements (NFRs)

NFRs should be **standardized across epics and stories** by your team. Do not invent a custom NFR list here.

**Action:** Apply the team’s NFR template / checklist (e.g. an internal wiki page titled “Non-Functional Requirements”). For each applicable area, note **which NFRs apply** and the **action plan** (or link to where the plan lives).

| Applies? | NFR area | Action / link |
|----------|----------|----------------|
| Yes / No / N/A | [e.g. Accessibility, Browser compatibility, …] | [Brief plan or “See wiki section …”] |

*[Optional: paste the canonical checklist from your wiki once per story if your process requires it in Jira.]*

### Highest priority quality risks

| Risk | Mitigation(s) (test, design, monitoring, …) |
|------|-------------------------------------------|
| [Risk 1] | [Mitigation] |
| [Risk 2] | [Mitigation] |

### Acceptance tests (for QA)

Use **Given / When / Then** (or **Given / And / When / Then**) so tests are copy-paste friendly for test management tools.

| # | Given | When | Then | Result (QA) |
|---|-------|------|------|-------------|
| 1 | [Preconditions and context] | [Action] | [Expected behavior / state] | |
| 2 | … | … | … | |
| 3 | … | … | … | |

**Guidance**

- Cover happy path, important edge cases, and cross-browser / device expectations if the PRD requires them.
- Tie each test back to an acceptance criterion where possible (reference AC number in Given or Then).

---

## Saving artifacts in the repo

Suggested layout under the project:

| Artifact | Path |
|----------|------|
| Epic | `Projects/<slug>/artifacts/epic.md` |
| Stories | `Projects/<slug>/artifacts/stories/<story-slug>.md` or a single `stories.md` |

---

*Adjust field names to match your Jira project’s custom fields when pasting.*
