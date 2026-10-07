# Context

The shared context library: what the company is and where it is going, what the product does, who buys it and why, who competes, and what the company says. Every agent and skill that needs a fact about the company reads it from here through the `org-context` skill. The library ships as templates; each file says what it answers and how to fill it.

## Subfolders

- `company/`: what the company is (`overview.md`) and where it is going (`strategy.md`: vision, north star, current objectives).
- `product/`: what the product can do and how its parts relate (`platform-overview.md`), and what a product term means (`glossary.md`).
- `customers/`: who is in the ideal customer profile and who is out (`icp.md`), who uses and buys the product (`personas.md`), and what problems customers hire it for (`use-cases.md`).
- `market/`: what else a customer considers and how to position against it (`competitive-landscape.md`), with one file per key competitor copied from `competitor-template.md`.
- `messaging/`: what the company says and to which persona (`messaging-framework.md`), and what proof backs it (`proof-library.md`): customer stories, reviews and ratings, press, awards, usage figures, and analyst reports.
- `help-center/`: optional. Where the help center, documentation site, or FAQ page lives and how to fetch an article, or where exported articles are kept (`help-center.md`).

## Load for

- A product term or feature name: `product/glossary.md`.
- Product behaviour: `product/platform-overview.md`; for anything not in it, the help center per `help-center/help-center.md`. Never describe product behaviour from assumption.
- What the company is, in a sentence or a paragraph: the summary atop `company/overview.md`.
- Strategy, vision, or current objectives: `company/strategy.md`.
- Whether a customer, prospect, or segment is in profile: the summary atop `customers/icp.md`; for a go or no-go, add its signs of fit and signs of poor fit sections.
- A persona: the matching section of `customers/personas.md`.
- A customer problem or use case: the overview table of `customers/use-cases.md`, then the one entry needed.
- Messaging copy: the quick reference atop `messaging/messaging-framework.md`, then the persona section needed.
- Proof: `messaging/proof-library.md`, by ID. Other files cite proof by its ID rather than restating it.
- Competitor positioning: `market/competitive-landscape.md`; a deal or comparison against a named competitor adds `market/<competitor>.md`, which overrides the landscape where they differ.

## Not a Context question

A request to produce work, such as a PRD, an opportunity tree, a launch plan, or a design, is method: load the template or workflow from `PM/templates/`, `PM/workflows/`, `PMM/`, or `Design/` per the root `CLAUDE.md`, then come back here only for the facts it needs (a persona section, the platform overview).

## How to load a section

- Every file opens with a summary paragraph that is enough for most tasks. Read that first and go further only if the task needs it.
- Map a file with `grep -n '^## ' <file>`, then read one range with `sed -n`. Load a section, not a file.
- Help center or FAQ: follow `help-center/help-center.md`. Use `curl -sL` when fetching, since help center URLs commonly redirect and a fetch without `-L` returns nothing.

## Do not load by default

- Any whole file at once.
- More than three files for one task. If a task seems to need more, the question is probably two questions.

## When a file is still a template

A file that still opens with a "Template" note has not been filled. It is not grounding: do not describe the company, product, customers, or market from it, and do not fill the gap from general knowledge. Say which file is empty, answer from what is filled, and offer to draft the missing file from sources the owner can point to (website, pitch deck, strategy document, help center or FAQ, app store or marketplace listing, review pages).

## Rules that apply to every file here

- A customer quote or a named customer result may appear in customer-facing output only when its row in `messaging/proof-library.md` reads `Approved`. Every other piece of proof is internal only.
- Customer data does not live in this folder. A deal amount, stage, close date, owning rep, transcript text, or a quote attributed to a named person belongs in the local data store (`POS_DATA`, default `~/POS-Data`); for a consumer product, so does an order record, a support email, a reviewer's name, or a user ID. A fact learned about a named account or customer (a win or loss reason, a churn cause, a return reason) is recorded here only as a pattern with the name removed.
- Never infer, estimate, or back out a figure that is not stated. If it is not written down, it is unknown.
- Sources are cited by title and date, or by a path relative to the repo or to the source folder the owner named, never by an absolute path on a laptop.
- Writing standard: `System/writing-standard/writing-guide.md`, read in full at the write gate; `System/writing-standard/core.md` is the rule list.
