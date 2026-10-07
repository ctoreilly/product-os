# AI defaults

What Claude applies when a brief says nothing. Each file holds one decision so that two assets made from the same thin brief come out consistent, and so Claude does not ask the requester questions the system already answers.

## Files

- `accent-selection.md`: which secondary colour to use when none is specified, and when to choose a different one.
- `surface-ratios.md`: how much of a page or slide may carry colour, as a rough share for neutral background, secondary accent, and primary colour, plus what to do when asked to "add more colour" and which background to use per format.
- `font-loading.md`: how to load the brand fonts in HTML (the link or `@font-face` to use) and what to do in PowerPoint when the font is not installed.
- `motif-defaults.md`: only if `rules/motif-usage.md` exists. The default motif placement per asset type.

## How to fill it

Fill this after `rules/`. Look at the choices your designers make without being told and write those down. Each file should end with the one sentence Claude states in its output to say which default it applied, so the requester can override it.
