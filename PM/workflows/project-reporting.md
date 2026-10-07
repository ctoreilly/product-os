# Workflow: Project Reporting [AUTOMATED]

Optional. This is a scheduled automation and is not set up by default. To run it, create `Operations/project-reporting/` with a `RUNBOOK.md` per `LIFECYCLE.md`.

> Generate portfolio-level status updates by scanning project STATE files and (optionally) Jira epic data. Delta-aware - only reports on changes since the last run.

---

## Trigger

- **Scheduled:** Weekly (recommended: Friday afternoon)
- **Manual:** "status update," "portfolio report," "weekly report"
- **File glob:** `Projects/PORTFOLIO.md`, `Operations/project-reporting/**`

## Agents (Personas)

| Persona | Role |
|---------|------|
| *(No dedicated persona - automated reporting)* | Scans project state, synthesizes status |

## Inputs (Context Budget)

**Always load:**

- `Operations/project-reporting/state.md` - last-run timestamp, project list, configuration.
- `Projects/PORTFOLIO.md` - current portfolio dashboard (to update, not replace).
- Each active project's `Projects/<slug>/STATE.md` - referenced from PORTFOLIO or state file.

**Optional (on demand):**

- `Projects/<slug>/prd.md` headlines - scope and milestones when summarizing delivery readiness.
- Jira epic status data (via Jira MCP when configured).

**Strategy (sparingly):**

- the strategy and vision file in `Context/company/` - when the report must tie work to OKRs or strategic bets.

**Do not load:**

- Full PRDs, discovery folders, or prototype code.
- Archived projects (`Projects/_archive/`) unless explicitly requested.

---

## Steps

### Step 1: Check State (Delta Awareness)

1. Read `Operations/project-reporting/state.md` for:
   - `last_run` - timestamp of previous execution.
   - `active_projects` - list of project slugs tracked.
   - `last_known_status` - per-project status snapshot from last run.
2. If no state file exists, treat as first run - scan all projects.

### Step 2: Scan Project STATE Files

For each active project:

1. Read `Projects/<slug>/STATE.md`.
2. Compare current status to `last_known_status` from state file.
3. Flag projects with changes since last run.
4. For unchanged projects, carry forward previous summary.

### Step 3: Pull Jira Data (Optional)

When Jira MCP is configured:

1. For each project with a linked Jira epic, fetch current epic status.
2. Capture: story completion %, blockers, recent activity.
3. Cross-reference with STATE.md for consistency.

### Step 4: Generate Per-Project Summaries

For each project with changes:

| Field | Content |
|-------|---------|
| **Project** | Name and slug |
| **Phase** | Current phase (Discovery / OST / PRD / Review / Prototype / Delivery) |
| **Status** | On track / At risk / Blocked |
| **Key update** | What changed since last report (1-2 sentences) |
| **Blockers** | Open blockers or decisions needed |
| **Next milestone** | What's coming next and when |

### Step 5: Update PORTFOLIO.md

Refresh `Projects/PORTFOLIO.md` with:

1. **As-of date** and data sources (STATE files, Jira, manual).
2. **Active projects table** - one row per project with phase, status, and key update.
3. **Attention items** - blocked or at-risk projects called out.
4. **Completed since last report** - projects moved to `_archive/` this period.

Keep PORTFOLIO **scannable**: bullets, links to `Projects/<slug>/STATE.md`, no duplicate long prose.

### Step 6: Generate Detailed Report

Produce `Operations/project-reporting/latest-output.md`:

1. **Run metadata** - date, projects scanned, data sources.
2. **Executive summary** - portfolio health, key changes, attention items.
3. **Per-project details** - full summaries for changed projects.
4. **Trend notes** - patterns across projects (common blockers, resource contention).

### Step 7: Update State

Write `Operations/project-reporting/state.md`:
- `last_run` - current timestamp.
- `active_projects` - current list (add new, note archived).
- `last_known_status` - per-project snapshot for next diff.
- `run_summary` - projects scanned, changes found.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 5** | Human reviews PORTFOLIO update and detailed report before sharing with stakeholders. |

## Outputs

| File | Content |
|------|---------|
| `Projects/PORTFOLIO.md` | Updated portfolio dashboard |
| `Operations/project-reporting/latest-output.md` | Detailed status report |
| `Operations/project-reporting/state.md` | Updated run state |

## State Update

`Operations/project-reporting/state.md` is self-updating (Step 7).

Individual project STATE files are **read-only** in this workflow - the reporting workflow never modifies project state, only reads it.

---

## Delta-Awareness Design

1. Read state → compare per-project snapshots → if no changes, log "no updates" and exit early.
2. Only generate new summaries for projects that changed.
3. Carry forward unchanged project summaries from previous report.
4. Label **as-of dates** and **data sources** so readers trust freshness.

## Report Consumers

- **Head of Product:** Full portfolio view, strategic alignment.
- **Engineering leads:** Delivery status, blockers, dependencies.
- **Product Design:** Phase progression, prototype readiness.
- **Product Marketing:** GTM readiness, launch timing.
- **Project Manager:** Resource allocation, timeline risks.
