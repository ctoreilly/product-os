# Product Operating System

A working system for a product function, run in Claude Code. It holds what you know about your company, how your team does product, marketing, and design work, and a writing standard, while the `pos` plugin supplies the agents, skills, and hooks that do the work with you. You work in it by asking Claude, not by browsing folders.

To see it in use first, open [the work board demo](https://ctoreilly.github.io/product-os-kernel/work-board-demo/), a made-up team's morning. [Start here](https://github.com/ctoreilly/product-os-kernel/blob/main/docs/index.md) walks through setup and shows four things built on the system, each with the steps to build your own.

## The one rule

**Customer data never goes in this repo.** No transcripts, deal amounts, order records, support emails, named people at customers, or anything learned internally about a named account or customer. It lives in a store on your own laptop (`~/POS-Data` by default), and the customer-data guard stops it at your commit and again at the pull request. The full rule is in [System/definitions.md](System/definitions.md); if data ever reaches GitHub, follow [System/incident-runbook.md](System/incident-runbook.md).

## Setup

You need Claude Code, git, `jq`, and Python 3. Setup checks for each and prints the command that installs anything missing. The last step puts your copy on a private GitHub repo and needs a GitHub account and the GitHub CLI (`gh`); you can do it later, and nothing before it uses them. No CRM, call recorder, or prior git experience is needed.

1. Clone this repo and open the folder in Claude Code.
2. Accept the prompt to install the `pos` plugin. It carries the agents, skills, and hooks, and updates centrally, so you never edit it.
3. Run `/pos:setup`. It interviews you one step at a time, asks for sources such as your website, help center or FAQ, store listings, and strategy documents rather than answers, and then:
   - checks your laptop
   - fills the setup slots in the root `CLAUDE.md` and writes `pos.config.json`
   - drafts every `Context/` file from your sources, each claim cited, and walks you through reviewing them
   - offers to adapt the writing standard to your own voice from a few writing samples
   - creates your local customer-data store, turns on the customer-data guard, and builds the customer-name list it checks against
   - connects the tools you use and installs the optional modules you pick
   - tests that questions about your company load the right `Context/` files
   - moves this clone off the public starter onto a private repo of your own, since `Context/` will hold internal strategy

Progress is saved in `.pos/setup-state.json`, so you can stop, skip a step, and come back with `/pos:setup <step>`. Until setup has run, Claude will offer to run it before anything else. `/pos:doctor` reports what is still missing at any time.

To see the shape of a finished setup, the plugin ships a fictional company, Tallyfold, at [plugins/pos/examples/tallyfold](https://github.com/ctoreilly/product-os-kernel/tree/main/plugins/pos/examples/tallyfold) in the kernel repo. Tallyfold sells to businesses; the templates carry a one-line variant wherever a consumer, marketplace, or internal-platform company differs, and setup follows those lines rather than copying Tallyfold's content.

## Getting updates

Run `/plugin update pos@product-os` to get new agents, skills, and hooks. They never touch your files.

Run `/pos:upgrade` to bring in changes to this starter's templates, workflows, and routers. It works on a new branch, takes files you never edited, merges the ones you did, and only offers changes to your own content (`Context/`, `pos.config.json`, your voice and design files), so you review the branch and merge it yourself.

Run `/pos:add-module` to list the optional modules and what each needs, and `/pos:add-module <name>` to install one or update it to the plugin's newer version.

## Working day to day

Ask for the work. Claude loads only the context the task needs. For example:

- "Who is our ideal customer, and does a 300-person logistics company with no executive sponsor fit?"
- "Draft a PRD for bulk shift swaps for operations managers."
- "Build an opportunity solution tree for the activation outcome."
- "Prototype the approval flow from this PRD and apply the design system."
- "Write a battle card for <competitor>."
- "Summarise my call from this morning."

Your drafts, analyses, and prototypes go in `Projects/` and `Deliverables/`, which stay on your laptop and are never pushed.

On a Mac with the Claude desktop app, start each day at the work board. Install it with `/pos:add-module work-board`, then run `/pos:work-board`: a page at `http://127.0.0.1:8795` and a count in the menu bar show what each of your Claude sessions is waiting on you for, grouped by project, process and deliverable, and one click opens the session.

## Improving the system

The system improves as you correct it. When Claude writes something you would not have, say so and run `/pos:writing-feedback`; it turns the correction into a rule and a worked pair in the writing standard. When you change how the work is done, such as a template, a workflow, or a design rule, ask Claude to put it on a branch and open a pull request so the change is reviewable. [LIFECYCLE.md](LIFECYCLE.md) covers how work moves from a project to a finished deliverable or a scheduled operation.

## Where things are

- `Context/`: what you know about your company, including the product, customers, market, and messaging.
- `PM/`, `PMM/`, `Design/`: each function's templates, workflows, and examples.
- `Projects/`: active builds, each with a `STATE.md`. Local only.
- `Deliverables/`: finished outputs. Local only.
- `Operations/`: processes that run on a schedule, each with a `RUNBOOK.md`.
- `System/`: setup, the customer-data definitions, and the writing standard.
- `pos.config.json`: your settings, written by setup.

Every folder has a `CLAUDE.md` explaining what it holds.

## Licence

MIT. See [LICENSE](LICENSE).
