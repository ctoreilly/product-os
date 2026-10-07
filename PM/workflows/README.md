# Workflows

Orchestration specs for the discovery-to-delivery pipeline. Each workflow defines trigger, personas, inputs (context budget), steps, checkpoints, outputs, and state updates. The **pipeline orchestrator** chains these workflows automatically with tiered human checkpoints.

## Pipeline

```
[Pipeline Orchestrator manages all transitions - PM/workflows/pipeline-orchestrator.md]

Discovery (continuous) → OST Matching (CLAUDE.md check) → OST (living, in PM/osts/) →
  [PM DECIDES solution] → PRD (auto) → Review (auto) → [PM REVIEWS] →
  Prototype (collaborative, per-phase gates) → Artifacts (auto) → [PM APPROVES] → Jira Push
```

### Checkpoint Tiers

| Tier | Agent behavior | PM action |
|------|---------------|-----------|
| **Autonomous** | Proceeds without stopping | Sees results in briefing |
| **Async Review** | Continues, flags output | Reviews at convenience |
| **Decision Gate** | Stops, adds to Decision Queue | Must decide before pipeline advances |

## Pipeline Orchestrator

| Workflow | File | Purpose | Trigger |
|----------|------|---------|---------|
| **Pipeline Orchestrator** | `pipeline-orchestrator.md` | Scan state, evaluate transitions, dispatch workflows, queue decisions | "advance pipeline," "check pipeline," "brief me" |

The orchestrator reads all active `STATE.md` files and `PM/osts/CLAUDE.md`, evaluates each initiative against the transition rules table, dispatches autonomous workflows, and surfaces Decision Gate items in each project's Decision Queue. Each workflow it dispatches runs in its own context (subagent). See `pipeline-orchestrator.md` for the full transition table and dispatch mapping.

## Manual Workflows (Human-Initiated)

| Workflow | File | Purpose | Agent |
|----------|------|---------|-------------|
| **Discovery Synthesis** | `discovery-synthesis.md` | Raw inputs → structured insights | `researcher` |
| **Insights to OST** | `insights-to-ost.md` | Insights → Opportunity Solution Tree | `strategist` |
| **OST to PRD** | `ost-to-prd.md` | Validated opportunity → PRD (interactive, phased) | `prd-writer` |
| **PRD Review** | `prd-review.md` | Multi-persona parallel review (Eng, Design, Customer, GTM) | four `reviewer-*` agents |
| **PRD to Prototype** | `prd-to-prototype.md` | PRD → browser-loadable HTML/CSS/JS prototype | `prototyper` |
| **PRD to Artifacts** | `prd-to-artifacts.md` | PRD → PRFAQ, epic, stories for Jira | *(task-oriented)* |

Each manual workflow includes a **Pipeline Transition** table at the end. The orchestrator reads these tables to determine when automatic state advances are valid.

## Automated Workflows (Weekly, Delta-Aware, Optional)

Neither is scheduled by default. Each becomes an operation under `Operations/<slug>/` with its own `RUNBOOK.md` when you set it up.

| Workflow | File | Purpose | Cadence |
|----------|------|---------|---------|
| **Backlog Triage** | `backlog-triage.md` | Classify, score, cluster new Jira ideas against `PM/backlog-taxonomy.md` | Weekly (Mon), optional |
| **Project Reporting** | `project-reporting.md` | Status across all projects, from project STATE files + Jira | Weekly (Fri), optional |

## Workflow Contract

Every workflow file follows the same structure:

1. **Trigger** - what starts it (file glob, keyword, schedule)
2. **Agents** - which agents (personas) participate and in what order
3. **Inputs** - exact files to load (context budget)
4. **Steps** - numbered sequence with parallel/sequential designation
5. **Checkpoints** - where human review is required
6. **Outputs** - what gets produced and where it's saved
7. **State update**: what gets written to STATE.md
8. **Pipeline Transition**: output conditions that trigger automatic state advances (read by the orchestrator)
