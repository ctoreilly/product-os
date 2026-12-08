# Intent Template

> **What this is:** A one-page statement of what someone wants changed, why, and under which constraints, written in their own words before any PRD exists. Anyone can write one: PM, customer success, sales, support, engineering. Claude interviews the author and drafts it, the author corrects it, and the product owner accepts or closes it. If it runs past one page, it has become a PRD.
>
> **Where it lives:** `Projects/[slug]/intent.md`, as the first file in the project.
>
> **What happens next:** An accepted intent either attaches to an opportunity in `PM/osts/` through `PM/workflows/insights-to-ost.md`, or goes straight to a PRD through `PM/workflows/ost-to-prd.md`, which drafts from it. A closed intent keeps a one-line reason next to its status.
>
> **Customer data:** The example in Problem describes a pattern with the account removed. Raw evidence stays under `POS_DATA`, and only its path goes in Evidence.

---

# Intent: [Short name, in the user's words, not a feature name]

**Author:** [Name, role] · **Status:** draft | accepted | closed · **Date:** [YYYY-MM-DD]

**Related opportunity:** [`PM/osts/[slug].md` and the opportunity label, or "none"]

## Problem

[Who struggles, doing what, today. One concrete example of it happening.]

- **Impact:** [A figure with its base, e.g. "raised by 4 of 11 kitchen managers on onboarding calls this quarter"]
- **Evidence:** [Path under `POS_DATA`, or ticket and idea IDs. No account names.]

## Outcome

[What is true for the user when this works. The user's situation, not a feature.]

- **Success signal:** [The observable change that says it worked, and roughly when]

## Affected users and systems

- **Users:** [Persona from `Context/customers/personas.md`]
- **Systems:** [Product areas touched]

## Constraints

[What must stay true: data and privacy, authentication, contract, timeline, cost.]

## Out of scope

[What a reader might assume is included but is not.]

## Open questions

- [Question] · **Owner:** [Who can answer it]
