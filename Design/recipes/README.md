# Recipes

Slide-level layout patterns for decks. `templates/deck.md` sets the order of a deck; a recipe sets how one slide is built. Once recipes exist, replace the guidance below with the decision tree and keep the file name: the `brand-assets` skill reads this file to choose a recipe for each slide.

## Files

One file per layout your decks repeat. A common starter set:

- `cover.md`
- `section-divider.md`
- `stat-callout.md` (one large number with context and source)
- `quote.md` (one customer quote, nothing else)
- `product-screenshot.md`
- `two-column.md` (headline claim with evidence)
- `multi-zone.md` (three or more content zones)

Each recipe has the same sections: Purpose, Allowed content fields, Target layout (positions and sizes in tokens), where the emphasis colour goes, Do, Don't.

## Decision tree

| What is on the slide? | Recipe |
|---|---|
| <content description> | `<recipe>.md` |

Add limit reminders under the table: anything rationed per deck rather than per slide, and which layouts are the only ones allowed to centre-align.

## How to fill it

Ask Claude to read your deck template or two strong decks and propose a recipe for each distinct layout it finds, with the decision tree. Merge layouts that differ only in content.
