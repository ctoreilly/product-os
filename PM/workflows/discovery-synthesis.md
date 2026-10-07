# Workflow: Discovery Synthesis

> Transform raw inputs (transcripts, feedback, backlog items) into structured insights ready for OST construction.

---

## Trigger

- **File glob:** `Discovery/**`, `Projects/<slug>/discovery/**`
- **Keywords:** "analyze transcripts," "synthesize feedback," "extract insights," "cluster feedback"

## Agents (Personas)

| Persona | Role | Phase |
|---------|------|-------|
| **Researcher** (`researcher` agent) | Primary - drives analysis, extraction, and synthesis | All steps |

## Inputs (Context Budget)

**Always load:**

- The raw files the user names or that sit in the active discovery folder.
- `Projects/<slug>/STATE.md` when work maps to a project.

**On demand:**

- the strategy and vision file in `Context/company/` - for strategic alignment scoring.
- the glossary in `Context/product/` - for correct product terminology in outputs.
- the use cases in `Context/customers/` - when tying insights to user workflows.
- `Context/product/` - when grounding insights in platform feasibility.

**Search-only:**

- the jobs and use cases in `Context/customers/` - grep for relevant jobs; never load in full.

**Do not load:**

- Other projects' discovery trees.
- Entire `Context/` unless the task requires it.

---

## Steps

### Step 1: Define Scope

- Confirm input source type: **transcripts** (call recordings from the sources in `transcript_sources` in `pos.config.json`), **feedback** (support tickets, feature requests), **backlog** (Jira idea exports), or a mix.
- Set timeframe, customer segment, and product area focus (if any).
- Check `Projects/<slug>/STATE.md` for prior synthesis that should be extended, not duplicated.

### Step 2: Load and Parse Raw Inputs

- Read the specified files from `$POS_DATA/corpora/` or a project's `discovery/` folder.
- For transcripts: extract speaker, timestamp, and full quote context.
- For feedback/tickets: capture ID, account, summary, description, product area.
- For Jira ideas: capture key, summary, description, product area, status.

### Step 3: Extract Insights

For each raw input, identify and capture:

| Field | Description |
|-------|-------------|
| **Type** | Pain Point · Feature Request · Opportunity · Competitive Intel |
| **Summary** | 1-2 sentence description |
| **Direct Quote / Evidence** | Exact customer words or ticket text |
| **Source** | Speaker + company, ticket ID, or Jira key |
| **Context** | What prompted this (conversation topic, workflow step, etc.) |
| **Product Area** | One of the product areas in `PM/backlog-taxonomy.md`, or the glossary in `Context/product/` if you keep no taxonomy |
| **Severity** | High · Medium · Low (see scoring criteria below) |

**Severity scoring:**

| Level | Indicators |
|-------|------------|
| **High** | Strong emotional language, business impact mentioned, blocker to core workflow, multiple sources |
| **Medium** | Moderate frustration, workaround exists but painful, single source with detail |
| **Low** | Nice-to-have language, no business impact mentioned, vague or brief mention |

### Step 4: Cluster Themes

Group extracted insights into themes:

- **Pain Point Themes** - recurring frustrations
- **Feature Request Themes** - common asks
- **Opportunity Themes** - unmet needs patterns
- **Competitive Themes** - competitor mentions and comparisons

For each cluster, capture:
- Cluster name (descriptive)
- Item count and unique source count
- Representative examples (2-3)
- Common thread / root cause hypothesis

### Step 5: Score and Prioritize

Score each theme using:

| Factor | Weight | Scoring basis |
|--------|--------|---------------|
| **Frequency** | 30% | Number of mentions / unique sources |
| **Severity** | 25% | Business impact level |
| **Strategic alignment** | 20% | Alignment with the strategy and vision file in `Context/company/` OKRs |
| **Customer tier** | 15% | Enterprise > Mid-Market > SMB |
| **Effort estimate** | 10% | Inverse of complexity (rough) |

### Step 6: Generate Synthesis Document

Produce `Projects/<slug>/discovery/synthesis.md` with:

1. **Scope** - sources analyzed, timeframe, filters
2. **Executive summary** - top findings and recommendations
3. **Ranked themes** - scored and sorted, with supporting evidence
4. **Individual insights** - full extraction table for traceability
5. **Recommended next steps** - which themes warrant OST construction, which need more data
6. **Related Existing OSTs**: scan `PM/osts/CLAUDE.md` and note any existing OSTs whose problem space overlaps with the synthesis themes. For each match, note the OST name, file path, and which synthesis themes map to existing opportunities. This primes the downstream `insights-to-ost.md` workflow to run Path C (match check) before bootstrapping a new tree.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Step 1** | User confirms scope before analysis begins. |
| **Step 6** | User reviews synthesis before handoff to OST. Flag open questions, confidence levels, and data gaps. |

## Outputs

| File | Content |
|------|---------|
| `Projects/<slug>/discovery/synthesis.md` | Structured synthesis document |

## State Update

Update `Projects/<slug>/STATE.md`:
- Record that discovery synthesis is complete (or in progress).
- List sources analyzed and date range.
- Note any open questions or data gaps.
- Set next action: "Ready for OST construction" or "Needs additional discovery."

---

## Handoff to Next Workflow

When synthesis is approved, the user can invoke **insights-to-ost** (`PM/workflows/insights-to-ost.md`):

> "Create an OST from the synthesis in `Projects/<slug>/discovery/synthesis.md`."

The Strategist persona picks up from the ranked themes and constructs an Opportunity Solution Tree at `PM/osts/<ost-slug>.md`. Before creating a new OST, the workflow checks `PM/osts/CLAUDE.md` to prevent duplication (see Path C in insights-to-ost.md).

---

## Pipeline Transition

<!-- Read by the pipeline orchestrator to determine automatic state advances. -->

| Output condition | New position | Tier |
|---|---|---|
| `synthesis.md` complete, related OSTs identified | `ost_matching` | Autonomous |
| `synthesis.md` complete, no related OSTs | `ost_matching` | Autonomous |
