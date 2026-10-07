# Operations

This is the Operate stage of the workspace lifecycle (see `LIFECYCLE.md`): the home for promoted work, meaning a project that ran end to end without intervention and now runs on a schedule and gets maintained rather than developed. It starts empty.

## What goes here

- One subfolder per operation, `Operations/<slug>/`, added when a build in `Projects/` is promoted.
- Each operation carries a `RUNBOOK.md` naming four things: the operator accountable when it breaks, the machine and scheduler it runs under, the cycle covering how often it runs and what each stage does in order, and the diagnostic skill to invoke by name when a run fails. A runbook missing any of the four is incomplete.
- Each operation also keeps the promotion manifest that `LIFECYCLE.md` describes.
- Runtime `data/` and `state/` are never committed; state that names customer accounts lives under `POS_DATA` instead.

## Load for

- Understanding what Operations is and how something gets promoted into it: this file plus `LIFECYCLE.md`.
- Anything about one operation: its `RUNBOOK.md`.
- Checking whether a build is ready to promote: the target project's `STATE.md` plus `LIFECYCLE.md`'s Promotion section.

## Do not load by default

- An operation's folder beyond its `RUNBOOK.md`, unless the task is about that operation.
