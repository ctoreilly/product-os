# Voice

How the brand sounds in marketing copy. This layer governs word choice in assets; the writing standard in `System/writing-standard/` governs documents.

## Files

- `attributes.md`: three to five voice attributes. For each, what it means in practice, what it does not mean, and one sentence that shows it.
- `tone-by-context.md`: how the voice shifts by context, as a table of context (sales asset, release note, social post, executive brief, support content) against tone and what changes.
- `word-rules.md`: word-level rules in two lists, Use and Avoid, each entry with a short reason.
- `examples.md`: pairs of off-brand and on-brand copy for the same message, so the difference is visible.
- `terminology.json`: preferred terms. Each entry is `{ "use": "<preferred term>", "avoid": ["<deprecated term>"], "note": "<context, optional>" }`, inside a top-level `"terms"` array. Product and feature names go here with their exact capitalization.

## How to fill it

Ask Claude to draft these from any existing voice guide, your website copy, and two or three pieces your team considers the best of what it has published. Drafting `examples.md` from your own published copy, rewritten off brand, is the quickest way to check the attributes are real: if the off-brand version is hard to write, the attribute is too vague.
