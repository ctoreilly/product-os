# PMM

The product marketing method: templates and workflows for positioning, launches, competitive response, and RFP narratives. Used by the `pmm-strategist`, `enablement-writer`, and `competitive-analyst` agents, and by anyone producing GTM material by hand.

- `examples/`: finished work products a PMM method names as its reference example, one entry per pointer. Ships empty. See `PMM/examples/CLAUDE.md`.
- `templates/`: the required structure for a battle card, content brief, demo script, launch tier matrix, messaging framework, release note, use case sheet, or vertical one-pager.
- `workflows/`: `README.md` is the key, one row per PMM motion with trigger, agent, inputs, and output; one row has a full procedure file beside it (RFP narrative).

## Load for

- Producing GTM material for a feature launch: the Feature launch row in `workflows/README.md` and `templates/Launch_Tier_Matrix.md`.
- Building or updating a battle card: the Competitive response row in `workflows/README.md` and `templates/Battle_Card.md`.
- Writing an RFP sales narrative: `workflows/rfp-narrative-generation.md`.
- Product, customer, market, or strategy grounding for any of the above: `Context/CLAUDE.md`, or the `org-context` skill.

## Do not load by default

- `examples/` files: load one only through the method that names it.
