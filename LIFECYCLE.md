# Lifecycle

Every body of work in this workspace sits at one of four stages, and the stage decides where it lives, what spine file it carries, and what has to be true before it moves. A future session, or a teammate, should be able to place new work or promote existing work from this document alone, without asking the owner first.

## The four stages

| Stage | Folder | What lives there | Spine |
|---|---|---|---|
| Output | `Deliverables/` | A standalone document or prototype, finished when it is written | None; the writing standard applies |
| Build | `Projects/<slug>/` | An active effort with evolving scope: scripts, drafts, analysis, plans | `SPEC.md`, and `STATE.md` with a Grounding section |
| Operate | `Operations/<slug>/` | A promoted process that runs on a schedule and is maintained | `RUNBOOK.md` |
| Retire | `Archive/<slug>/` | Build material that fell away, and finished projects that never became operations; local only, never pushed | None |

A deliverable needs no spine because nothing about it changes after it ships. A strategy narrative, a one-off analysis, or a prototype built to make an argument goes straight to `Deliverables/` and stays there. A deliverable a project produces lives in that project's folder instead, so the work and what it produced are found in one place.

A build carries `SPEC.md`, which says what the work is for and how anyone can tell it is done, approved by the owner before any build work starts. It follows `PM/templates/SPEC.md`: what and why, users and scenarios, testable requirements, success criteria, the systems it touches and the limits it must respect there, out of scope, the inputs the owner gave and what each is for, and open questions. It never says how; that goes in a plan. The build runs in a fresh session that starts from the spec, finished work is reviewed against it, and a change to it needs the owner's approval rather than drifting in during the work.

A build also carries `STATE.md`, which records status, settled decisions so they are not reopened, open questions, and the single clearest next action, ready to paste into a new session. Its `## Grounding` section names the two to four `Context/` files a session needs to reason about the work correctly, so grounding is pulled deliberately rather than rediscovered each time.

When two or more builds serve the same user and hand work to each other, they sit under a parent at `Projects/<parent>/`, each child in `initiatives/<child>/`. The parent's `STATE.md` holds only what spans the children: the interface between them, meaning what one hands the next and in what form, and the decisions that bind more than one. Analysis comparing them goes in the parent's `notes/`. Each child keeps its own `STATE.md` and Grounding and is promoted on its own, and a child's decision moves up to the parent only when changing it would force a change in a sibling. The parent retires when its last child is promoted or archived.

An operation carries `RUNBOOK.md`, which must name four things: the operator accountable when it breaks, the machine and scheduler it runs under, the cycle covering how often it runs and what each stage does in order, and the diagnostic skill to invoke by name when a run fails. A runbook missing any of the four is incomplete, because the test is whether someone other than its author can handle a failure.

## Data and state

Two subfolders appear inside builds and operations, and neither is ever committed.

- `data/` holds anything derived from transcripts, tickets, or CRM records.
- `state/` holds runtime state: what the last run processed, what is pending, what the last output was. When that state names customer accounts, it lives under `POS_DATA` instead and the in-tree folder is absent; the convention holds, the location moves.

Both are gitignored everywhere and at every depth, so a new project inherits the protection automatically.

The boundary test is content rather than provenance: whether a file contains transcript text, ticket text, or CRM records, not whether it is raw. A derived bundle that quotes a call is data even though a script produced it, while a scoring result or synthesis carrying no quoted source material belongs in the project tree.

Corpora themselves live outside the workspace at `~/POS-Data/`, reached through the `POS_DATA` variable with `~/POS-Data` as the fallback. Nothing is deleted and the files stay on the laptop; what moves is the line between versioned method and unversioned material.

## Promotion

A project is promoted when it runs end to end without intervention. That is the whole test: not when it looks finished, but when a full cycle completes without someone stepping in to correct it.

Promotion is a triage rather than a move, and every file gets one of four destinations.

- Runtime pieces, being the scripts, the runbook, and the state the schedule depends on, go to `Operations/<slug>/`. A tool each person runs on their own machine, rather than a process with runs, goes to `System/<slug>/` with the same runbook, as the work board does.
- Reusable method, being a template, workflow, skill, or agent other work will use, goes to `PM/`, `PMM/`, `Design/`, `System/`, or the repo's own `.claude/` folder.
- Durable findings about the company that a later question will want as grounding go to `Context/`.
- Everything else goes to `Archive/<slug>-build/`.

The triage produces a one-page manifest, saved in the new operation folder, with one shape:

| File | Destination | Reason |
|---|---|---|

One row per file. The reason column is what makes the manifest worth writing, because why something was dropped is the one judgement a later reader cannot reconstruct from the file tree.

## Plans

Plans live in `Projects/<slug>/plans/` and are saved whole. They are never summarised and never left in an ephemeral plans directory the next session cannot reach. A build's first plan names the first sample, the one unit the build stops at for the owner's review before it does the rest. A plan carries the reasoning behind decisions that `STATE.md` records only the outcome of, so a later session extending the work builds on the plan instead of re-deriving it.

## Folder indexes

Every folder holding more than a handful of files carries a `CLAUDE.md` of under 300 words with four parts, in this order:

1. What this folder is.
2. One line per file or subfolder saying what question it answers.
3. What to load for which kind of task.
4. What not to load by default.

The content lives in the files and the index points at them. An index that explains what it should point at has become a document, leaving the folder with two sources of truth.

## Working through GitHub

The repo holds only the tracked layers: Context, method, operations code, and the system itself. `Projects/`, `Deliverables/`, and `Archive/` stay on each laptop, so a build and its output are never pushed. What reaches the repo from a project is what promotion sends to a tracked folder.

Every change to `main` should arrive as a pull request, so each change to the system is reviewable on its own. Ask Claude to branch, commit, and open the PR; the conventions below are what it should follow.

- One PR per change a reviewer can judge on its own. A new battle card and a fix to a PM template are two PRs, because they have different readers.
- Small enough to read in one sitting. If the description needs headings, split the PR.
- The description says what changed and why, in a sentence or two, and names anything a reviewer should check against Context.
- A PR that changes code (scripts, hooks, workflow files) adds a plain-language section for a reviewer who does not read code: what each changed file does, what it can read or change, and how to check it works.
- Merge with "Squash and merge", so `main` carries one commit per change.
- Pull `main` at the start of every session, so work begins from what the team last agreed.

The customer-data guard runs on every commit and again on every pull request, and blocks on a hit. The owner reviews every PR while the team is starting out, and `.github/CODEOWNERS` routes them to the owner once their handle is added. When functional leads own their folders, review moves to them and the owner keeps the core files: `System/`, `CLAUDE.md`, `LIFECYCLE.md`, `PM/templates/`, and `PM/workflows/`.

If the guard fires, `System/definitions.md` says what counts as customer data and where it belongs instead, and `System/incident-runbook.md` says what to do if data has already reached GitHub.
