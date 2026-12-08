# PM

The product discovery-to-delivery pipeline: opportunity trees, PRDs, and the templates and workflows that produce them. Used by the `strategist`, `prd-writer`, `prototyper`, and reviewer agents that run pipeline steps, and by anyone doing PM work by hand.

- `osts/`: which opportunity trees exist and what problem space each one maps. See `PM/osts/CLAUDE.md`.
- `templates/`: the required structure for a project `SPEC.md`, an intent, a PRD, OST, PRFAQ, epic and stories, or project `STATE.md`.
- `workflows/`: how each pipeline step runs, including trigger, agent, inputs, and checkpoints. See `PM/workflows/CLAUDE.md`.

## Load for

- Writing a project's spec: `templates/SPEC.md`, through `/pos:new-project`.
- Starting or extending an opportunity tree: `osts/CLAUDE.md` to check for overlap, then the matching `osts/<slug>.md`.
- Capturing a new idea before it has an OST or PRD: `templates/Intent.md`.
- Drafting a PRD: `templates/PRD.md` and `workflows/ost-to-prd.md`.
- Reviewing a PRD before handoff: `workflows/prd-review.md`.
- Generating Jira-ready artifacts: `templates/Epic_and_Stories.md` and `workflows/prd-to-artifacts.md`.
- Checking a project's status or roadmap: `templates/Project_State.md` for the shape, then the project's own `STATE.md`.

## Do not load by default

- `workflows/backlog-triage.md` and `workflows/project-reporting.md`: optional scheduled automations, not set up by default; load only to set one up or run it.
- `workflows/pipeline-orchestrator.md`: the optional coordination layer across projects; load only when running or building the orchestrator.
- A `Projects/<slug>/` tree other than the one the task names.
