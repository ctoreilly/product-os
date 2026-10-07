# Incorrect examples

Deliberately off-brand assets used as teaching cases. Each one shows one specific failure so reviewers and future generations recognize it.

## Files

`<recipe-or-template>-<failure>.<ext>` for the asset, with a sibling `.md` of the same stem. For example `stat-callout-two-emphasis-colours.pptx` and `stat-callout-two-emphasis-colours.md`.

Each `.md` holds:

- **In scope:** the recipe or template that should have governed the asset
- **What is wrong:** the specific token, ratio, or placement violation
- **Why it is wrong:** the line in `rules/`, `recipes/`, or `tokens/` the asset breaks
- **What the corrected version does:** one sentence

## How to fill it

Add one whenever a review catches a failure worth not repeating. Ask Claude to write the `.md` from the review comment.
