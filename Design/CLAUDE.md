# Design

The marketing design system: tokens, rules, recipes, voice, and assets behind every on-brand deck, one-pager, release note, and web page. It covers marketing surfaces only. Used by the `brand-assets` skill and the `frontend-designer` agent.

- `design.md`: the foundation, positioning in one line, audience, content principles, approval and exceptions.
- `tokens/`: colours, typography, spacing, motion as JSON, plus `theme.py` to load them. The only place a raw value lives.
- `voice/`: attributes, tone by context, word rules, terminology.
- `rules/`: prose constraints on colour, type, grid and layout, density, imagery, composition, motifs.
- `ai-defaults/`: what to apply when a brief is silent.
- `templates/`: one contract per asset type.
- `recipes/`: slide-level layouts, indexed by the decision tree in `recipes/README.md`.
- `assets/`: logos, icons, photography, motifs, each with a `usage.md`.
- `examples/`: correct and incorrect reference assets.
- `scripts/validate.py`: checks an HTML or PowerPoint asset against the tokens.
- `workflows/fill-template.md`: filling a fixed-structure template from inputs.
- `SKILL.md`: which files to load for which task.
- `README.md`: how to populate this folder. Read it when a folder is empty or the owner asks to set up the brand.

## Load for

- Producing or reviewing any marketing asset: the `brand-assets` skill first, which loads from here per `SKILL.md`.
- One value, a colour or a spacing step: the matching file in `tokens/`.
- A slide layout: the matching file in `recipes/`, checked against `rules/composition.md` and `rules/grid-and-layout.md`.
- Brand voice on a piece of copy: `voice/tone-by-context.md` and `voice/word-rules.md`.
- Setting up or extending the system: `README.md`.

## Do not load by default

- `examples/correct/` binaries (`.pptx`, `.pdf`): produced assets, not reference documents. Read the notes beside them instead.
- More than one template at a time.

## When a folder is still empty

A folder holding only its `README.md` has not been populated. Do not invent brand values, rules, or voice to fill the gap, and do not borrow them from another brand. Say which layer is missing, produce the asset with neutral defaults marked as such if the owner wants it now, and offer to draft the missing files from the owner's brand guidelines, website, or existing decks, following `README.md`.

## Not this folder

A mockup of the product's own interface is not a marketing surface. Using these tokens for a product screen is the most common way to get one wrong. Use the product UI system if one exists, or keep the prototype on a neutral palette.
