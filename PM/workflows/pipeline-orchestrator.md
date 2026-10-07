# Workflow: Pipeline Orchestrator

> Scan active projects, evaluate pipeline transitions, dispatch autonomous work, and surface decisions to PMs. This is the coordination layer that turns independent workflows into a single autonomous system.

---

## Trigger

- **Keywords:** "advance pipeline," "check pipeline," "what needs attention," "brief me"
- **Integration:** Can be called as the first step of a daily briefing, if you set one up

## Agents

No persona - mechanical dispatch logic. The orchestrator reads state, evaluates conditions, dispatches workflows (which bring their own personas), and writes state.

## Inputs (Context Budget)

**Always load:**

- All active project `STATE.md` files (scan `Projects/*/STATE.md`, skip `Projects/_archive/`)
- `PM/osts/CLAUDE.md`: OST registry for matching and status tracking
- This workflow file - for the transition table

**On demand (per dispatched workflow):**

- Individual workflow files from `PM/workflows/` - loaded only when dispatching
- Initiative-level files (PRDs, reviews, artifacts) - loaded only by dispatched subagents

**Do not load:**

- Discovery raw inputs, personas, templates, platform docs - these belong to the workflows being dispatched, not to the orchestrator itself

---

## Checkpoint Tiers

Three tiers govern whether the agent stops, continues, or proceeds silently.

| Tier | Agent behavior | PM action |
|------|---------------|-----------|
| **Autonomous** | Proceeds without stopping | Sees results in briefing; corrective feedback if needed |
| **Async Review** | Continues to next workflow, flags output | Reviews at convenience; can request revisions |
| **Decision Gate** | Stops, adds to Decision Queue | Must decide before pipeline advances |

---

## Pipeline Positions

Each initiative tracks a `pipeline_position` using these values:

| Position | Tier | Agent behavior |
|---|---|---|
| `discovery` | Autonomous | Continuous processing, no gates |
| `ost_matching` | Autonomous | Check `CLAUDE.md` for existing OSTs; route accordingly |
| `ost_active` | Autonomous | Living document in `PM/osts/`, auto-updated with evidence |
| `solution_selection` | **Decision Gate** | Agent surfaces candidates with scores; PM must pick |
| `prd_writing` | Autonomous | Agent writes full PRD without stopping |
| `prd_review` | Autonomous | 4 reviewers run in parallel, consolidate |
| `prd_review_complete` | **Async Review** | Agent continues toward prototype readiness; PM reviews findings at convenience |
| `prd_revision` | **Decision Gate** | Only if blocking issues found; PM directs what to address |
| `prototype_planning` | **Decision Gate** | PM approves plan and phasing before build |
| `prototype_phase_N` | **Decision Gate** | PM reviews each phase before next (collaborative) |
| `prototype_complete` | Autonomous | Agent auto-advances to artifacts |
| `artifacts_generating` | Autonomous | PRFAQ + epic + stories generated without stopping |
| `artifacts_review` | **Async Review** | PM reviews before Jira push |
| `jira_push_ready` | **Decision Gate** | PM confirms before writing to external system |
| `delivered` | Terminal | Initiative exits pipeline |
| `parked` | Terminal | Initiative paused, preserves state |

---

## Steps

### Step 1: Scan

Read all active project STATE files and build an initiative map.

1. Glob `Projects/*/STATE.md` (skip `_archive/`).
2. For each project, read the `Pipeline State` table to get each initiative's `pipeline_position`, tier, and any blockers.
3. Read `PM/osts/CLAUDE.md` to get OST statuses and linked projects.
4. Build a working list: `[project, initiative, position, tier, blocked_on]`.

### Step 2: Evaluate Transitions

For each initiative, check whether the current position's exit conditions are met.

Use the **Transition Rules Table** below. For each initiative:

1. Look up the current `pipeline_position` in the "From" column.
2. Check whether the condition in the "Condition" column is satisfied (by reading the relevant files - e.g., checking if `synthesis.md` exists, if `prd.md` follows template, if review has no blockers).
3. If a condition is met, note the target position and tier.
4. If multiple transitions are valid (e.g., review could go to `prd_review_complete` or `prd_revision`), evaluate all conditions and pick the one that matches.

### Step 3: Dispatch Autonomous Work

For initiatives at **Autonomous** tier whose exit conditions are met:

1. Advance the `pipeline_position` in STATE.md.
2. Dispatch the next workflow via the Agent tool (subagent).
3. Use parallel dispatch for independent initiatives across projects.

**Dispatch mapping:**

| New position | Workflow to dispatch |
|---|---|
| `ost_matching` | `insights-to-ost.md` (Path C check first) |
| `ost_active` | `insights-to-ost.md` (Path A or B) |
| `prd_writing` | `ost-to-prd.md` |
| `prd_review` | `prd-review.md` |
| `prototype_complete` → `artifacts_generating` | `prd-to-artifacts.md` |

Each dispatched workflow runs in its own context. The orchestrator does not inline file contents - it passes file paths and lets the subagent load its own context per the workflow's Inputs section.

### Step 4: Queue Decisions

For initiatives at **Decision Gate** tier:

1. Add an entry to the project's Decision Queue in STATE.md.
2. Include: initiative name, decision needed, supporting context (file path or summary), date queued, and priority.
3. Do not dispatch any workflow - the pipeline is blocked until the PM decides.

When a PM makes a decision (e.g., "proceed with Phase 2," "focus on Solution 1.2"):

1. Record the decision in the project's Decisions section with date.
2. Remove the item from the Decision Queue.
3. Advance the pipeline to the next position.
4. Dispatch the next workflow if the new position is Autonomous.

### Step 5: Flag Async Reviews

For initiatives at **Async Review** tier:

1. Note the output is ready for PM review in the Decision Queue (marked as "Review" not "Decision").
2. Continue evaluating whether downstream positions can be reached.
3. The pipeline does not block - but the PM sees the review item in their next briefing.

### Step 6: Update State

After all evaluations and dispatches:

1. Write updated `pipeline_position` for each initiative that transitioned.
2. Update Decision Queue entries (add new, remove resolved).
3. Set `last_orchestrator_run` timestamp in each touched STATE.md.
4. Update `PM/osts/CLAUDE.md` if any OST status changed (e.g., new OST created, project linked).
5. Report a summary: what advanced, what's blocked, what decisions are pending.

---

## Transition Rules Table

Every valid forward transition in the pipeline:

| From | To | Condition | Tier |
|---|---|---|---|
| `discovery` | `ost_matching` | `synthesis.md` exists and is non-empty | Autonomous |
| `ost_matching` | `ost_active` (new) | No existing OST overlap found in `CLAUDE.md` | Autonomous |
| `ost_matching` | `ost_active` (existing) | Partial match - evidence routed to existing OST | Autonomous |
| `ost_matching` | `ost_matching` (blocked) | Strong match found - PM decides merge vs. separate | Decision Gate |
| `ost_active` | `solution_selection` | At least one solution has key assumptions validated; learning log shows "pursue" decision | Decision Gate |
| `solution_selection` | `prd_writing` | PM selected a solution (decision recorded) | Autonomous |
| `prd_writing` | `prd_review` | `prd.md` exists and follows template contract | Autonomous |
| `prd_review` | `prd_review_complete` | `reviews/review-*.md` exists with consolidated findings; no blocking issues | Async Review |
| `prd_review` | `prd_revision` | Review contains any "Blocking" severity items | Decision Gate |
| `prd_revision` | `prd_writing` | PM directed revisions (decision recorded) | Autonomous |
| `prd_review_complete` | `prototype_planning` | PM initiates prototype (or auto if no blocking issues) | Decision Gate |
| `prototype_planning` | `prototype_phase_1` | PM approves prototype plan | Decision Gate |
| `prototype_phase_N` | `prototype_phase_N+1` | PM approves current phase | Decision Gate |
| `prototype_phase_N` | `prototype_complete` | Final phase approved | Autonomous |
| `prototype_complete` | `artifacts_generating` | Auto-advance | Autonomous |
| `artifacts_generating` | `artifacts_review` | Artifact files generated | Async Review |
| `artifacts_review` | `jira_push_ready` | PM approves artifacts | Decision Gate |
| `jira_push_ready` | `delivered` | PM confirms push; Jira integration executes | Terminal |

### Backward / Loop Transitions

| From | To | Condition |
|---|---|---|
| `prd_review_complete` | `prd_writing` | PM requests revisions after async review |
| `prototype_phase_N` | `prd_revision` | Prototype reveals PRD gaps |
| `artifacts_review` | `prd_writing` | Artifact breakdown reveals scope issues |
| Any non-terminal | `parked` | PM parks the initiative |

---

## Orchestrator Scope and Resumability

The orchestrator does **not** attempt to run all workflows in a single Claude Code session. Context windows are finite.

- The orchestrator **scans and dispatches one transition at a time** (or parallelizes independent initiatives via subagents).
- Each dispatched workflow runs in its own context (subagent or sequential session).
- The orchestrator updates STATE.md after each transition so the next invocation picks up where it left off.
- This makes the system **resumable** - if a session ends mid-pipeline, the next "advance pipeline" or "brief me" picks up from the last recorded position.

---

## Integration with Briefing

A daily briefing, if you build one, reads the orchestrator's output:

- **Decision Queue** sections across all active projects → "Decisions Needed" block
- `PM/osts/CLAUDE.md` → "Discovery Signals" block
- `pipeline_position` per initiative → status summary
- `last_orchestrator_run` → freshness indicator

The briefing aggregates, formats, and delivers wherever the owner reads it (chat, email, or a Slack message). It does not modify state - only the orchestrator writes pipeline state.

## Integration with Existing Automation

The two automated workflows (backlog triage, project reporting) remain independent:

- **Backlog triage** can feed discovery: when triage identifies a high-priority cluster, it can suggest creating a new project or updating an existing OST. The matching step checks `PM/osts/CLAUDE.md` to route triage insights to the right OST.
- **Project reporting** reads pipeline state: the `pipeline_position` field gives reporting richer status data than free-text. Reporting also maintains `PM/osts/CLAUDE.md`, updating linked projects and status when projects change.

---

## Outputs

| Output | Location |
|---|---|
| Updated initiative positions | `Projects/<slug>/STATE.md` Pipeline State table |
| Decision queue entries | `Projects/<slug>/STATE.md` Decision Queue section |
| OST registry updates | `PM/osts/CLAUDE.md` |
| Run summary | Returned in chat (or written to briefing) |

## State Update

After each run, update every touched `Projects/<slug>/STATE.md`:
- `last_orchestrator_run` timestamp
- `pipeline_position` changes in Pipeline State table
- Decision Queue additions/removals
- Any decisions recorded

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 4** | PM reviews Decision Queue items and makes decisions before pipeline advances past gates. |

---

## Future: Team Deployment

When multiple PMs use the system:

- Add `orchestrator_lock` field to STATE.md (timestamp-based with 10-minute expiry).
- First writer wins; second writer sees "orchestrator in progress, try again shortly."
- Decision Queue items include `assigned_to` field for per-PM routing.
- Briefing delivers each PM's Decision Queue to that PM directly; the portfolio summary goes to a shared channel.
