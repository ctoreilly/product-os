# Projects

This is the Build stage of the workspace lifecycle (see `LIFECYCLE.md`): active efforts with evolving scope, such as scripts, drafts, analysis, and plans. Everything here except this file stays on the owner's laptop and is never pushed.

## What goes here

- One folder per build, `Projects/<slug>/`, with a `STATE.md` spine: status, settled decisions, open questions, and the single clearest next action.
- One row per build in the Projects table below, added when the build starts and kept current as its stage changes. The work board reads the table for each project's stage and purpose.
- `STATE.md` carries a `## Grounding` section naming the two to four `Context/` files a session needs to reason about the work.
- Plans are saved whole in `Projects/<slug>/plans/`.
- Builds that serve the same user and hand work to each other sit under a parent, each child in `Projects/<parent>/initiatives/<child>/`.
- `data/` and `state/` folders are never committed, at any depth.

## Projects

| Project | Stage | Purpose |
|---|---|---|

Each row reads ``| `<slug>` | <stage> | <one sentence on what the build is for> |``, for example ``| `pricing-page-test` | Active, building | Tests two pricing page layouts with 40 trial accounts. |``.

## Load for

- Resuming a build: its `STATE.md`, then the Grounding files it names.
- Promoting a build: its `STATE.md` plus `LIFECYCLE.md`'s Promotion section.

## Do not load by default

- Any other project's folder, or a build's `data/`.
