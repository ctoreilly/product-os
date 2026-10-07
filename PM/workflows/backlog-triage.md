# Workflow: Backlog Triage [AUTOMATED]

Optional. This is a scheduled automation and is not set up by default. To run it, create `Operations/backlog-triage/` with a `RUNBOOK.md` per `LIFECYCLE.md`, and keep your classification scheme in `PM/backlog-taxonomy.md`. For a single idea, or a one-off bulk pass, the `backlog-triage` skill applies the same taxonomy without a schedule.

> Classify, score, and cluster new Jira ideas on a weekly cadence. Delta-aware: only processes items changed since the last run.

---

## Trigger

- **Scheduled:** Weekly (recommended: Monday morning)
- **Manual:** "triage backlog," "classify new ideas"
- **File glob:** `Operations/backlog-triage/**`

## Agents (Personas)

| Persona | Role |
|---------|------|
| *(No dedicated persona - automated classification)* | Follows scoring framework and strategy alignment |

## Inputs (Context Budget)

**Always load:**

- `Operations/backlog-triage/state.md` - last-run timestamp, last-processed IDs, configuration.
- New/changed Jira ideas since last run (via Jira MCP when configured, or CSV drop in `$POS_DATA/corpora/backlog/`).

**Strategy:**

- the strategy and vision file in `Context/company/` - for strategic alignment scoring against OKRs.
- `PM/backlog-taxonomy.md` - your product areas, types, severities, and tags.
- the glossary in `Context/product/` - for terminology.

**Search-only:**

- the jobs and use cases in `Context/customers/` - search for job connections when enriching idea context.

**Do not load:**

- Full project trees or discovery folders.
- Platform reference docs (unless an idea requires feasibility checking - do that on demand).

---

## Steps

### Step 1: Check State (Delta Awareness)

1. Read `Operations/backlog-triage/state.md` for:
   - `last_run` - timestamp of previous execution.
   - `last_processed_ids` - list of Jira issue keys already processed.
   - `configuration` - scoring weights and filters (product areas come from `PM/backlog-taxonomy.md`).
2. If no state file exists, treat as first run - process all available ideas.

### Step 2: Fetch New Ideas

1. **Via Jira MCP (when configured):** Query for ideas created or updated since `last_run`.
2. **Via CSV drop (interim):** Read new CSV files in `$POS_DATA/corpora/backlog/` not in `last_processed_ids`.
3. Exclude already-processed IDs to avoid duplicate work.

### Step 3: Classify Each Idea

For each new idea, assign the values below. They are defaults; where `PM/backlog-taxonomy.md` defines its own types, severities, or tags, use those.

| Field | Values |
|-------|--------|
| **Product area** | One of the product areas in `PM/backlog-taxonomy.md` |
| **Type** | Bug · Feature Request · Enhancement · UX Friction · Infrastructure |
| **Severity** | Critical · High · Medium · Low · Enhancement |
| **Tags** | Blocker · Workaround Exists · Multiple Customers · Competitive Gap |

### Step 4: Score Against Strategy

Score each idea using:

| Factor | Weight | Scoring basis |
|--------|--------|---------------|
| **Strategic alignment** | 30% | Direct OKR connection (from the strategy and vision file in `Context/company/`) |
| **Customer frequency** | 25% | Number of requesting customers / mentions |
| **Severity** | 20% | Business impact level |
| **Customer tier** | 15% | Enterprise > Mid-Market > SMB |
| **Effort estimate** | 10% | Inverse of complexity (rough) |

### Step 5: Cluster Similar Ideas

Group scored ideas into themes:
- Merge duplicates or near-duplicates.
- Identify patterns across product areas.
- Name each cluster descriptively.

### Step 6: Generate Triage Output

Produce `Operations/backlog-triage/latest-output.md`:

1. **Run metadata** - date, number of ideas processed, source.
2. **Summary** - top themes, strategic alignment highlights, notable new patterns.
3. **Prioritized list** - all ideas ranked by composite score.
4. **Clusters** - grouped themes with item counts.
5. **Recommendations** - which clusters warrant discovery/OST work, which are quick wins, which to defer.

### Step 7: Update State

Write `Operations/backlog-triage/state.md`:
- `last_run` - current timestamp.
- `last_processed_ids` - append newly processed IDs.
- `run_summary` - item count, new clusters found.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 6** | Human reviews triage output before acting on recommendations. No Jira updates are made automatically. |

## Outputs

| File | Content |
|------|---------|
| `Operations/backlog-triage/latest-output.md` | Prioritized triage report |
| `Operations/backlog-triage/state.md` | Updated run state |

## State Update

`Operations/backlog-triage/state.md` is self-updating (Step 7).

No project STATE files are modified - triage informs project creation but doesn't belong to a project until a PM picks up an idea.

---

## Delta-Awareness Design

The workflow must be **cheap to run** when nothing has changed:

1. Read state → check for new IDs → if none, log "no new ideas" and exit.
2. Only invoke LLM classification for genuinely new or changed items.
3. Append to cumulative state rather than reprocessing the full backlog.

This prevents wasted compute and keeps the weekly cadence sustainable.
