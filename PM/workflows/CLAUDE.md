# PM workflows

Orchestration specs for the discovery-to-delivery pipeline. Each file names a trigger, the agent that runs it, its inputs, checkpoints, and outputs. Used by the pipeline orchestrator and by anyone invoking a pipeline step by hand.

- `README.md`: the pipeline map, stage by stage, and the three checkpoint tiers.
- `discovery-synthesis.md`: turns raw inputs into structured insight. Triggers on `Discovery/**` or `discovery/**`; runs `researcher`.
- `insights-to-ost.md`: builds or evolves an opportunity tree. Triggers on "create OST" or "update OST"; runs `strategist`.
- `ost-to-prd.md`: turns a validated opportunity into a PRD. Triggers on "create PRD"; runs `prd-writer`.
- `prd-review.md`: runs a parallel multi-persona PRD review. Triggers on "review PRD"; runs `reviewer-engineering`, `reviewer-design`, `reviewer-customer`, and `reviewer-gtm` together.
- `prd-to-artifacts.md`: generates PRFAQ, epics, and stories for Jira. Triggers on "generate epic"; template-driven, no dedicated agent.
- `prd-to-prototype.md`: builds a browser prototype from a PRD. Triggers on "build prototype"; runs `prototyper`.
- `backlog-triage.md`: weekly Jira idea triage against `PM/backlog-taxonomy.md`. Optional scheduled automation, not set up by default; no agent.
- `project-reporting.md`: weekly portfolio status. Optional scheduled automation, not set up by default; no agent.
- `pipeline-orchestrator.md`: the scan-evaluate-dispatch loop across all project `STATE.md` files. Optional, run on demand; mechanical dispatch, no agent.

## Load for

- Running one pipeline step by hand: that step's own file only.
- Checking what stage comes next or how a checkpoint tier behaves: `README.md`.
- Reviewing a drafted PRD: `prd-review.md`.

## Do not load by default

- `backlog-triage.md` and `project-reporting.md`: optional automations; load only to set one up or run it.
- `pipeline-orchestrator.md`: load only when running or building the orchestrator.
- Any workflow file for a pipeline stage other than the one the task is in.
