# Design system load order

The full contract for producing a marketing asset lives in the `brand-assets` skill. This file says which files in `Design/` that skill, or anyone producing an asset by hand, loads for each task. Read `design.md` first in every case, then the files for the task, in order.

| Task | Load, in order |
|---|---|
| Deck | `design.md`, `templates/deck.md`, the `recipes/*.md` file for each slide, `examples/correct/` notes for decks |
| One-pager | `design.md`, `templates/one-pager.md`, `examples/correct/` notes and template for one-pagers |
| Product release | `design.md`, `templates/product-release.md` |
| Branded material | `design.md`, `templates/branded-material.md` |
| Website page | `design.md`, `templates/website-page.md` |
| Voice review | `voice/attributes.md`, `voice/word-rules.md`, `voice/examples.md`, `voice/terminology.json` |
| Token lookup or theme creation | `tokens/colors.json`, `tokens/typography.json`, `tokens/spacing.json`, `tokens/motion.json`, or `tokens/theme.py` |
| Fixed-structure template fill | `workflows/fill-template.md`, then the template it names |

For broader judgement as needed: `rules/*.md` for prose constraints, `ai-defaults/*.md` for what to apply when the brief is silent, `assets/*/usage.md` before placing a logo, icon, photo, or motif.

## Rules that hold whatever the brand

- Never retype a value from prose. Colours, fonts, weights, spacing, and durations come from `tokens/`, by token name.
- Run `scripts/validate.py` on any HTML or PowerPoint output before delivering it, and fix every violation or name why it stands.
- When a file in the load order is missing or still holds only guidance, say so. Do not fill the gap with invented brand rules. See `CLAUDE.md`, "When a folder is still empty".
- When an output is wrong, fix the layer that caused it (`tokens/`, `rules/`, `voice/`, a template) so the next one is right, and tell the owner which file changed.
