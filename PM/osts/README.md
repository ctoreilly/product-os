# Strategy / OSTs

Opportunity Solution Trees (OSTs) are **shared strategic artifacts** that live at `PM/osts/`. They map problem spaces, not projects. This folder ships empty: the owner's OSTs go here, one file per outcome, each following `PM/templates/OST.md`.

## Why OSTs live here

An OST describes a user problem landscape - opportunities, solutions, assumptions, and what each test taught. That map outlives any single project. Multiple projects can reference the same OST over time: one project may tackle Opportunity 3, another may pick up Opportunity 1 a quarter later.

Projects are time-bound delivery vehicles. OSTs are the strategic map the vehicles navigate.

## Conventions

| Rule | Detail |
|------|--------|
| **One file per outcome** | `<ost-slug>.md` - a short, descriptive name for the outcome's problem space (e.g., `shift-coverage.md`) |
| **No numeric prefixes** | Consistent with the workspace naming conventions |
| **Registry** | Every OST must have an entry in `CLAUDE.md` |
| **Ownership** | The PM who created the OST owns it. Ownership can transfer via a dated entry in the Change History section |
| **Referencing** | Projects reference OSTs via `ost_ref: PM/osts/<ost-slug>.md` in their `STATE.md` |
| **Template** | New OSTs follow `PM/templates/OST.md` |

## Lifecycle

1. **Created** - bootstrapped from discovery synthesis via the `insights-to-ost.md` workflow, or matched to an existing OST via a `CLAUDE.md` check (Path C)
2. **Active** - opportunities are being explored, assumptions tested, solutions validated
3. **Stable** - the problem space is well-mapped; updates come from new discovery cycles or market shifts
4. **Archived** - the problem space is no longer strategically relevant; move to `PM/osts/_archive/` with a dated note

## Before creating a new OST

Always check `CLAUDE.md` first. The `insights-to-ost.md` workflow (Path C) handles this:

- **No match** → create a new OST and register it
- **Partial match** → extend the existing OST with new opportunities
- **Strong match** → Decision Gate - PM decides whether to extend or fork

This prevents duplicate OSTs mapping the same problem space from different angles.

## Related

- Registry: `PM/osts/CLAUDE.md`
- Template: `PM/templates/OST.md`
- Creation workflow: `PM/workflows/insights-to-ost.md`
- OST → PRD workflow: `PM/workflows/ost-to-prd.md`
