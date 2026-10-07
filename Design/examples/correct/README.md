# Correct examples

Assets that are on brand and that you would ship again unchanged.

## Files

- Finished assets, three to six to start, across the types you produce most: `<asset-type>-<subject>.<ext>`, for example `one-pager-scheduling-launch.pdf` or `deck-quarterly-review.pptx`.
- `one-pager-template.html`: an HTML one-pager built only from token variables, which the `brand-assets` skill starts from when making a one-pager. Ask Claude to build it from your best one-pager once `tokens/` is filled, then run `scripts/validate.py` on it until it is clean.
- A section for each file in `../reference-notes.md` saying what to emulate.

Binary files are produced assets, not reference documents; the notes are what Claude reads. Remove customer names and figures from any example that has not been published.
