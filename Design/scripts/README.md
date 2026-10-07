# Scripts

- `validate.py`: checks an HTML, CSS, SVG, or PowerPoint asset against the colours, fonts, and weights in `tokens/`. Run `python3 Design/scripts/validate.py <file>`; add `--strict` to exit non-zero on any violation. PowerPoint support needs `pip install python-pptx`. It carries no brand values, so it works as soon as `tokens/` is filled.

Add a script here when the brand needs generated code to repeat a construction exactly, for example python-pptx helpers that draw a motif. Such a script reads every value from `tokens/theme.py`.
