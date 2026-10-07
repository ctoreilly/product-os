# Templates

One contract per asset type. A template says what the asset is for, which structural patterns it comes in, the order and length of its sections, and the checks to run before generating. It does not hold layout values; those come from `tokens/` and `rules/`.

## Files

- `deck.md`: structural patterns (for example sales pitch, customer review, internal decision deck, event talk), each with slide count and order; slide-level rules (one job per slide, headlines not labels, density limits, chart and data slides); a checklist to run before generating.
- `one-pager.md`: when a one-pager is the right format, its patterns (product, customer story, executive brief, point of view), reusable components, and background and emphasis choices per pattern.
- `product-release.md`: the core release write-up as the source, then channel variants derived from it (blog, release notes, in-app message, customer email, sales note, social post), with word counts.
- `branded-material.md`: social graphics, banners, event signage, handouts, merchandise, with a decision framework for recognition versus communication.
- `website-page.md`: page archetypes (product, solution, campaign landing, customer story, company), hero rules, and a checklist.

Delete the templates for asset types your team does not produce, and add any it does.

## How to fill it

Give Claude three recent examples of the asset type that your team considers good and ask it to draft the template from what they share. Start with the asset type you produce most often. A template is done when Claude can produce a first draft from a one-paragraph brief that needs only content edits, not structural ones.
