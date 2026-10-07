# [Project Name] - STATE.md

> **Last updated:** [YYYY-MM-DD]
> **Last orchestrator run:** [YYYY-MM-DD HH:MM]
> **Slug:** `[project-slug]`
> **Status:** [Discovery / OST / PRD Draft / In Review / Prototype / Artifacts / Shipped / Parked]

---

## Summary

[2-3 sentences: what this project is, what outcome it targets, and where it stands right now.]

---

## Key Paths (Program Level)

| Artifact | Path | Status |
|----------|------|--------|
| Discovery synthesis | `discovery/synthesis.md` | [Not started / In progress / Complete] |
| OST | `PM/osts/<ost-slug>.md` | [Not started / Active / Parked] |

> **ost_ref:** `PM/osts/<ost-slug>.md`

---

## Initiatives

<!-- Each initiative maps to one or more opportunities from the OST. A single-initiative project still uses this table - just one row. -->

| Initiative | Folder | OST Opportunities | Status |
|-----------|--------|-------------------|--------|
| [Initiative name] | `initiatives/[slug]/` | [Opportunity numbers from OST] | [Scoping / PRD draft / In review / Prototype / Artifacts / Shipped / Parked] |
| [Initiative name] | `initiatives/[slug]/` | [Opportunity numbers] | [Status] |

### Initiative Status Detail

| Initiative | PRD | Review | Prototype | Artifacts |
|-----------|-----|--------|-----------|-----------|
| [Name] | [Not started / Draft / In review / Approved] | [None / review-YYYY-MM-DD] | [Not started / In progress / Complete] | [None / PRFAQ / Epic / Stories] |

---

## Pipeline State

<!-- Maintained by the pipeline orchestrator. Each initiative tracks its own position. See PM/workflows/pipeline-orchestrator.md for position definitions and transition rules. -->

| Initiative | Position | Tier | Since | Blocked on |
|---|---|---|---|---|
| [name] | [position from state machine] | [Autonomous / Async Review / Decision Gate] | [YYYY-MM-DD] | [blank or description] |

---

## Decision Queue

<!-- Items added by the orchestrator when a Decision Gate or Async Review is reached. Remove items when the PM decides. Record the decision in the Decisions section. -->

| Initiative | Decision needed | Context | Queued | Priority |
|---|---|---|---|---|
<!-- Empty when no decisions are pending -->

---

## Roadmap

<!-- Strategic sequencing across initiatives. What comes first, what depends on what, and why. -->

| Phase | Initiative | Depends on | Rationale |
|-------|-----------|------------|-----------|
| 1 | [Initiative] | - | [Why this goes first] |
| 2 | [Initiative] | Phase 1 [what specifically] | [Why this follows] |

---

## Decisions

<!-- Decisions the next session (or the next person) must not re-litigate. Be specific. -->

- [Decision 1: what was decided and why]
- [Decision 2: what was decided and why]

---

## Open Questions

<!-- Unresolved items that need input, investigation, or a stakeholder call. -->

- [Question 1]
- [Question 2]

---

## Next

<!-- The single clearest next action. Imperative, copy-pasteable as a prompt. -->

1. [Next action - specific enough to start immediately]
2. [Follow-up action if known]

---

*Single source of truth for this project. Update at end of every focused session.*
