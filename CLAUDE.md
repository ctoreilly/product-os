# Product Operating System

<!--
Setup slots. /pos:setup fills the fields below from its interview and pos.config.json.
Claude: if any field below still reads "(not set)", tell the owner the system is not set up yet and offer to run /pos:setup before doing other work.
-->

The working system for (not set: company)'s product function. The owner is (not set: owner name), (not set: role), and owns (not set: functions the owner is responsible for, for example PM, design, product marketing, documentation). The company is (not set: one line on what the company sells and to whom). Assume strong domain knowledge. Every folder carries a `CLAUDE.md` saying what it holds and what to load. Start there and load only what the task needs.

## Team and channels

<!-- Filled by /pos:setup. One line per person: name, role, what they own. Then the channels where product work is discussed. -->

- Team: (not set)
- Key channels: (not set)

## Terminology

<!-- Filled by /pos:setup. Every document holds to these definitions. -->

- **We / our**: (not set: the company, its product, its team)
- **Customer**: (not set: the organization that pays)
- **User**: (not set: the person who uses the product day to day)
- **End user**: (not set: the user's own customer or audience, if the product serves one; otherwise remove this line)

## What is where

- When the work-board module is installed, the board at `http://127.0.0.1:8795` is where the owner starts: what each of their Claude sessions is waiting on them for. Its code and runbook are in `System/work-board/`.
- `Context/` answers questions about the company: product, customers, market, strategy, messaging, glossary. Read `Context/CLAUDE.md` first and load at most three files. Never describe product behaviour from assumption; when `Context/help-center/` is set up, fetch the article it points to.
- `PM/`, `PMM/`, `Design/` hold each function's method: templates, workflows, worked examples, the design system. A request to produce work (draft a PRD, build an opportunity tree, write a launch plan) loads its template from `PM/templates/` or its workflow from `PM/workflows/` (or the `PMM/` or `Design/` equivalent) first, then only the Context sections it needs.
- `Projects/` holds active builds, spines `SPEC.md` and `STATE.md`. `Operations/` holds scheduled processes, spine `RUNBOOK.md`. `Deliverables/` holds finished outputs. `LIFECYCLE.md` says how work moves.
- `System/` holds setup, the customer-data definitions, and the writing standard in `System/writing-standard/`.
- The agents, skills, and hooks come from the `pos` plugin. Invoke skills by name, as `/pos:<skill>`; auto-invocation is about 70% reliable.
- `pos.config.json` holds the owner's settings: company, internal email domains, data store location, transcript sources, help center URL, and enabled modules.

## Conventions

- Customer data never lives in this tree. A deal amount, stage, close date, owning rep, transcript text, or a quote attributed to a named person belongs under `POS_DATA` (default `~/POS-Data`), as does, for a consumer product, an order record, a support email, a reviewer's name, or a user ID. Internal facts about a named account (win or loss reasons, churn causes, call content) stay only as a pattern with the account removed. A customer may be named only from a published case study, with its published facts.
- The repo holds Context, Method, and Operations. Work product is untracked, so `Projects/` and `Deliverables/` are workspaces; a finished document enters only when a method names it as its example. Both rules in full in `System/definitions.md`, enforced by the customer-data guard.
- A change to a tracked file goes on a branch, one area per branch; `main` takes only merged pull requests. Before the first edit, pull `main` and switch to a new branch named for the area, carrying over any edits already made. Open the pull request when the topic is done. When told it merged, or when a session starts on a branch whose pull request has merged, switch to `main`, pull, and delete the branch. Work in `Projects/` and `Deliverables/` is untracked and stays on `main`. Until the repo is on GitHub (`/pos:setup` step 9), commit on `main` instead.
- The writing standard is enforced by hook. Read `System/writing-standard/writing-guide.md` in full when the gate asks; `System/writing-standard/core.md` is the rule list the lint cites, not a substitute for the read.
- Customer-facing copy in any format (one-pagers, web pages, release notes, emails, decks, launch content, in-product text) follows `System/copy-guide.md`, read in full before drafting. The writing guide's compression rules don't apply to copy. Documents and conversation with the owner stay on the writing guide.
- Delegate to subagents freely; deep research only on request. When one step fans out to more than 20 helpers, cut each helper's input to what it needs and hand over paths and pulled data so it doesn't search. Run gathering and extraction on Sonnet or Haiku and keep Opus for the judgement.
- If an answer only the owner can give would change what you produce, including which reading of the request is meant, ask that question alone and stop. Do not draft around a default. When the question needs your reasoning to make sense, give the reasoning first and the question last.
- When a session runs long, update the project's `STATE.md` and end with a one-line resume instruction.
- A plan proposed in plan mode is built in a new session, not the one that wrote it. Its last step is the handoff: on Accept, save the plan whole to the project's `plans/` folder (`LIFECYCLE.md`, Plans), or into the new session's brief when there is no project, then start a session with fresh context to build from it, or ask the owner to where Claude can't start one. Build in the planning session only when the owner says to.
