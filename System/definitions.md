# Definitions

Two definitions decide where anything in this workspace lives. The owner sets them, `.githooks/pre-commit` enforces them where a machine can judge, and review enforces them where it cannot.

## The four layers

| Layer | What it is | Tracked in git |
|---|---|---|
| Context | Durable knowledge about the company: product, customers, ICP, competitive position, messaging, use cases, personas, strategy | Yes |
| Method | The reusable instruction for producing work: templates, workflows, skills, agents, the design system | Yes |
| Operation | A method that runs on a schedule, carrying a `RUNBOOK.md` and an accountable operator | Yes |
| Work product | The output of doing the job once: a PRD, an analysis, a deck, an account review | No |

The repo holds Context, Method, and Operations. It holds a work product only when a method names it as that method's reference example, and the naming lives in the method file so the dependency is visible from the method side.

What follows from that:

- `Projects/` is the workspace where work product is produced, so it is not tracked. Session continuity comes from each project's `STATE.md` on disk.
- `Deliverables/` is work product, so it is not tracked either, apart from anything a method names as its example.
- A project becomes an Operation when it runs end to end without intervention, which is the promotion test written in `LIFECYCLE.md`.
- Method that sits inside a project folder belongs in the Method layer. If a skill reads method out of `Projects/`, extract that method before relying on it, because `Projects/` is untracked and a teammate's clone will not have it.

## Customer data, three tiers

Tier A and Tier B never live in this repo, whatever their value. Tier C is allowed and is most of what makes the context library worth loading.

The tiers apply to the tracked layers: Context, Method, and Operations, including everything an Operation writes. They do not apply to work product in `Projects/` or `Deliverables/`, which is local by the four-layer rule above and is compliant by location. A work product meets the tiers at promotion, when the `LIFECYCLE.md` triage manifest decides what enters the repo, and the manifest carries a tier column for that reason. Reviewing untracked work product against the tiers before promotion is over-reach.

- **Tier A, the live commercial record.** A customer account tied to a deal amount, a pipeline stage, a close date, or an owning rep. Account briefs, a pipeline dashboard, a deal registry, and an index matching calls to deals are all Tier A.
- **Tier B, call content, internal account facts, and named individuals.** Verbatim transcript text, any quote attributed to a named person, and anything learned internally about a named account: win or loss reasons, churn causes, contract terms, renewal status, what was said on a call. For a consumer product, a support email's text, a reviewer's name, and an order or user ID tied to a person are Tier B too; an order record with its amount is Tier A. Internal evidence stays in a Context or Method file only as a pattern with the account removed: "a logistics prospect lost on timing", never "<account> lost on timing". A short call quote is allowed once it is anonymized through its attribution: credit it to a role and a broad segment ("operations manager, logistics company"), never to an account or person, and drop any quote whose words identify the account.
- **Tier C, allowed.** A customer named from a published case study, meaning an entry in the proof library under `Context/messaging/` that points to a public source, carrying only its published facts and with no individual named unless the source names them. A published review, rating, press piece, or award is Tier C on the same terms, with its link and date, and a review is credited to its site, never to the reviewer. "<customer> cut onboarding time by half, per their published case study" stays, provided the case study says so.

Market and industry figures are not Tier A. Revenue bands in an ICP file and competitor pricing in a competitor file are public or analyst material about a market, not a record of a deal.

## What the guard checks, and at what threshold

Each threshold is set so that method files describing these records pass and the records themselves do not. They are starting points. If the guard refuses a legitimate method file in your tree, tune the constant at the top of `.githooks/pre-commit` and record the change and its reason here.

- A data path, by directory or file name: `data/`, `state/`, `corpora/`, `crm/`, `accounts/`, bundle folders, transcript files, and ticket, feature-request, CRM, or account-name exports.
- An external email address. Addresses at the domains in `company.internal_email_domains` in `pos.config.json` are allowed, as are RFC placeholder domains such as `example.com` and tool no-reply addresses.
- Two or more populated CRM record keys in one file (account name, amount, stage, close date, owner), which catches an exported deal record while a script that reads one field passes.
- A customer account name within 200 characters of a comma-formatted currency amount. The window matters: wide enough to catch a table row or a dashboard card, narrow enough that a file mentioning an account and a price in unrelated places passes.
- A transcript source label, such as `<tool>_transcript` or `<tool>_summary` for each tool in `transcript_sources`, appearing eight or more times. An account brief citing its calls runs well past eight; a rubric that defines the labels carries a handful.
- A document that titles itself as one account's record, or that names an account in its opening lines and then carries an evidence record of call counts. Such a document is Tier A for being one account's call history even when it carries no figures at all.
- A quoted passage of 25 characters or more followed by a personal name and a title, or a name and title followed by such a quote, in straight or curly quotes. This is the de-attribution rule in mechanical form. Table rows whose Status cell reads `Approved` in `Context/messaging/proof-library.md` are exempt, since an Approved row records the publication or permission behind the quote; the same quote anywhere else, or in an `Internal` row, is refused.
- An absolute path into a home folder (`/Users/<name>/`, `/home/<name>/`, `C:\Users\<name>\`), which names a person's laptop and means nothing on anyone else's. Cite a source by title and date, or by a path relative to the repo or the source folder.
- The text inside `.pptx`, `.docx` and `.xlsx` files, slides and speaker notes included, is scanned against every check above rather than skipped as binary.
- Transcript markers: timestamps in `[hh:mm:ss]` form, or speaker labels at the start of a line.

The account names the guard matches against are read from the local store at commit time (`$POS_DATA/crm/account-names.txt` and the folder names under `$POS_DATA/accounts/`) and are never stored in the repo, because a tracked list of your customers would itself be Tier A. With the store absent the guard keeps every other check and says in its output that the name check did not run. The pull-request check on GitHub runs without the name list for the same reason.

## What the guard cannot check

It cannot tell durable knowledge from a research artefact, a finished document from a reference example, or a method trapped in a project folder from the project around it. Those are judgement calls, settled in review against these definitions.
