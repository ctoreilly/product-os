# System

Shared infrastructure for the whole workspace: the rules for where things live, laptop setup, integration notes, and the writing standard. Used by anyone setting up a laptop, checking whether an integration is connected, handling a customer-data guard refusal, or citing the writing standard.

- `definitions.md`: the four layers and the three customer-data tiers, canonical; the pre-commit guard enforces them.
- `incident-runbook.md`: what to do when the customer-data guard fires or data reaches the remote repo.
- `setup/`: one-time laptop setup. `setup.sh` creates the local customer-data store and turns on the guard, `doctor.sh` checks the laptop, `build-account-names.py` writes the name list the guard reads, `pos-data-README.md` is copied into the store.
- `Integrations/`: one note per connected service (Jira, Figma, Slack, and optionally CRM and call recording), saying what each enables, whether it is on, and the owner's project keys, files, and channels. `Integrations/README.md` lists them.
- `writing-standard/`: the writing standard. `writing-guide.md` is the full guide, read in full at the write gate; `core.md` is the rule list the lint cites; `card.md` is the per-turn card; `message-gate-card.md` is the card the message gate shows.
- `copy-guide.md`: the owner's copy style for customer-facing copy in any format, read in full before drafting copy. It sits beside the writing guide and does not change how Claude writes to the owner.

Call transcript syncing is not here. It is the optional call-sync module in the `pos` plugin, enabled per tool listed in `transcript_sources` in `pos.config.json`.

## Load for

- Deciding whether something belongs in the repo: `definitions.md`.
- A refused commit or a failed guard check on a pull request: `incident-runbook.md`.
- Setting up or checking a laptop: `setup/`, starting with `doctor.sh`.
- Checking whether an integration can be used yet: the matching file in `Integrations/`.
- Citing or updating the writing standard: `writing-standard/core.md` for the rule, `writing-standard/writing-guide.md` for the reasoning behind it.
- Writing or reviewing customer-facing copy: `copy-guide.md`, in full.

## Do not load by default

- An `Integrations/` file for a service the task does not touch; each is self-contained per service.
- `setup/` scripts outside a setup or guard task.

## A note on rules

A rule in `.claude/rules/` scopes itself with a `paths:` frontmatter key. Without one, Claude Code treats the rule as unconditional and loads it every session. This workspace routes context by folder through the `CLAUDE.md` tree instead, so it needs none.
