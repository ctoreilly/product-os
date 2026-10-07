# Tokens

The only place a raw value lives. Every colour, font, spacing step, and duration an asset uses is a named token here; rules, templates, recipes, and generated code refer to tokens by name and never retype the value.

## Files

- `colors.json`: every approved colour, grouped (primary, neutrals, secondary accents, tints, neutral ramp, semantic roles), each with a hex value and a one-line use.
- `typography.json`: font family stacks by role, approved families (including PowerPoint fallbacks), approved weights, and named type scales for slides and web.
- `spacing.json`: the spacing scale and slide-level measurements (canvas, safe area, logo and page-number offsets).
- `motion.json`: durations and easing curves for web and digital assets.
- `theme.py`: loads all four into one Python namespace for generated code and for `scripts/validate.py`. Works as shipped.

Each JSON file holds its schema in keys that start with an underscore, including an `_example` block showing the shape with placeholder values. Those keys are ignored by `theme.py` and the validator. Fill the real groups and leave the notes or delete them.

## How to fill it

Ask Claude to read your brand guidelines and your website's CSS and fill all four files against the schema, listing any value it had to infer. Then check the colours against the guidelines yourself, because a website often carries colours the brand book never approved. Run `python3 Design/scripts/validate.py` on a page you know is on brand; anything it flags is either a missing token or an off-brand colour on that page.
