# Design system: how to populate it

This folder ships empty. It is the structure of a marketing design system, the place your brand's colours, type, layouts, voice, and reference assets live so that every deck, one-pager, release note, and web page Claude produces comes out on brand without being redesigned each time. The `brand-assets` skill and the `frontend-designer` agent read from it. Until a folder is filled, they have nothing to apply and will say so rather than guess.

You do not have to write any of this by hand. The fastest route is to give Claude your existing brand material and ask it to draft each file, then correct the draft. Good sources, in order of usefulness:

- A brand guidelines PDF or brand book
- Your public website (Claude can read the CSS for exact colours and fonts)
- Two or three recent decks or one-pagers your team considers on brand
- Any written voice or style guide, even an informal one

A typical request: "Read `~/Downloads/brand-guidelines.pdf` and our website, then draft `Design/tokens/colors.json` against the schema already in that file. List anything you had to guess."

## The order to fill it

Each layer depends on the one before it, so fill them in this order.

1. `tokens/`: the raw values. Colours, type, spacing, motion. Everything else refers to these by name, so nothing downstream works until they exist.
2. `voice/`: how the brand sounds. Attributes, tone by context, word rules, terminology. Independent of the visuals, and the layer that most improves plain written output.
3. `rules/`: how the tokens are used. Which colour carries emphasis, how type weights divide the work, grid and density limits, imagery.
4. `templates/`: one contract per asset type (deck, one-pager, release, web page, branded material), and `recipes/` for the slide-level layouts inside a deck.
5. `examples/`: finished assets that got it right, and deliberate failures with notes on what broke. Examples teach faster than rules, but only once the rules exist to explain them.

`assets/`, `ai-defaults/`, and `design.md` can be filled alongside whichever step they belong to: logos with tokens, defaults with rules, `design.md` first or last.

## What each folder holds

| Folder | Holds | A filled version looks like |
|---|---|---|
| `design.md` | The foundation: what the company is in one line, who the marketing talks to, content principles, who approves changes | One page. Short enough to read before every asset. |
| `tokens/` | Machine-readable values in four JSON files, plus `theme.py` to load them | Every colour as a named token with a hex value and a one-line use; one type family stack per role; a spacing scale; two or three motion durations |
| `voice/` | Voice attributes, tone shifts by context, word-level rules, preferred terminology | Three to five attributes, each with what it means and what it does not mean; a use and avoid list; a JSON list of preferred terms |
| `rules/` | Prose constraints on using the tokens | Seven short files, each a page or less: colour, type, grid, density, imagery, composition, and motif use if the brand has graphic motifs |
| `ai-defaults/` | What Claude applies when the brief says nothing | One decision per file: which accent to pick, how much of a surface may carry colour, how fonts load in HTML and in PowerPoint |
| `templates/` | One contract per asset type | Structural patterns for that asset, section order, length, density limits, and a checklist to run before generating |
| `recipes/` | Slide-level layout patterns | A decision tree in `README.md`, then one file per layout: purpose, allowed fields, target layout, do and don't |
| `assets/` | Logo files, icons, photography, motifs, each with a `usage.md` | The logo in each approved colour variant as SVG and PNG, with minimum size and clear space written down |
| `examples/` | Correct and incorrect reference assets | Three to six correct assets across types, and incorrect ones added as reviews find failures |
| `scripts/` | `validate.py`, which checks an asset against your tokens | Works as shipped once `tokens/` is filled |
| `workflows/` | `fill-template.md`, filling a fixed-structure template from inputs | Works as shipped; add a slot schema per template as you create them |

Each folder has its own `README.md` naming the files it expects. Replace a README's guidance with real content as you go, or leave the README and add the named files beside it.

## Checking your work

Once `tokens/` is filled, run the validator on any HTML or PowerPoint asset:

```
python3 Design/scripts/validate.py path/to/asset.html
```

It lists every colour and font in the asset that is not one of your tokens. A clean run on a known-good asset is the quickest test that the token files are complete.

## Keeping it current

When an asset comes out wrong, fix the layer that caused it (a token, a rule, a voice entry) rather than patching the asset, so the next one comes out right. Name one owner for this folder in `design.md`, and record any exception you grant there with its date and reason. If you grant the same exception twice, change the system instead.

## What this system is not

- Not a product UI design system. Marketing surfaces run at a different scale and often on a different palette from the product itself. If you build a product UI system, keep it in its own folder.
- Not a replacement for a designer on campaign visuals or custom illustration.
- Not a brand strategy. It makes an existing brand consistently producible.
