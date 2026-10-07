# Workflow: Insights to OST

> Build and continuously evolve an Opportunity Solution Tree from discovery insights, following Teresa Torres' Continuous Discovery framework. The OST is a living artifact - iteration is the primary mode, not an afterthought.
>
> **Writing principle:** Every element of the OST - outcome, opportunity names, solution descriptions, evidence - is written from the user's perspective in language the user would recognize and agree with. If a sentence wouldn't make sense to the person it's about, rewrite it.

---

## Trigger

- **Keywords:** "create OST," "build opportunity tree," "map opportunities," "update OST," "add to OST," "record test results"
- **File glob:** `PM/osts/**`
- **Manual:** User invokes after discovery synthesis, after an interview, or when returning to an active tree

## Agents (Personas)

| Persona | Role | Phase |
|---------|------|-------|
| **Strategist** (`strategist` agent) | Primary - drives outcome definition, opportunity mapping, assessment, and learning cycle decisions | All steps |

## Inputs (Context Budget)

**Always load:**

- `PM/osts/<ost-slug>.md` - the existing tree (if iterating). Follow `ost_ref` from STATE.md, or check `PM/osts/CLAUDE.md` for the registry.
- `Projects/<slug>/discovery/synthesis.md` - ranked themes and evidence.
- `Projects/<slug>/STATE.md` - scope, decisions, links to prior work. Contains `ost_ref` pointing to the OST.

**Strategy:**

- the strategy and vision file in `Context/company/` - for outcome alignment and strategic scoring.
- the glossary in `Context/product/` - for correct product terminology.
- the personas in `Context/customers/` - when mapping opportunities to customer segments.

**Product reference (on demand):**

- the use cases in `Context/customers/` - for experience map moments.
- `Context/product/` - for feasibility grounding when evaluating solutions.

**Search-only:**

- the jobs and use cases in `Context/customers/` - search for relevant jobs to connect opportunities to customer goals.

---

## Entry Points

This workflow has three entry points. **Iterate is the default.** Bootstrap is only used once per outcome. Match checks for duplication before creating anything new.

### Path A: Bootstrap a New OST

Use when starting discovery on a new outcome - no existing tree (and Path C confirmed no match).

Follow **Bootstrap Steps 1-6**, then enter the **Iteration Cycle**.

### Path B: Iterate on an Existing OST (default)

Use whenever the user returns to an active tree: after a new interview, after test results, after a strategy shift, or during a regular weekly discovery cadence.

Jump directly to the relevant **Iteration Cycle** step.

### Path C: Match Against Existing OSTs (before Bootstrap)

**Always run this before Path A.** Check `PM/osts/CLAUDE.md` to determine whether the problem space is already mapped.

1. Read `PM/osts/CLAUDE.md` and scan the **Problem Space** column for thematic overlap with the new discovery.
2. For each candidate match, read the OST file and compare its outcome, opportunities, and user framing against the new synthesis themes.
3. Determine the match level:

| Match Level | Criteria | Action |
|-------------|----------|--------|
| **No match** | The problem space is distinct from all existing OSTs | Proceed to **Path A** (Bootstrap). After creation, register the new OST in `CLAUDE.md`. |
| **Partial match** | Some opportunities overlap, but the new synthesis surfaces a distinct branch or sub-problem | Extend the existing OST: add new opportunities as branches, update the User's World if the persona framing has shifted, and enter the **Iteration Cycle**. |
| **Strong match** | The outcome and primary opportunities are substantively the same | **Decision Gate** - present the match to the PM with a side-by-side comparison. PM decides: (a) extend the existing OST, (b) fork a new OST for a distinct angle, or (c) abandon the duplicate and reference the existing one. |

> **Checkpoint:** If partial or strong match, the user confirms the action before any tree modifications.

---

## Bootstrap Steps (Path A - first-time only)

### Step 1: Define Outcome

Establish the product outcome at the top of the tree.

- Clarify the desired outcome with the user.
- Ensure it's a **product outcome** (customer behavior or sentiment change), not just a business metric.
- Validate it's measurable and within the team's control.
- Check alignment with the strategy and vision file in `Context/company/` OKRs.

**Language test:** The outcome must be writable as a single plain sentence that the target user would nod along to. If it requires semicolons, compound clauses, or internal jargon to express, it's not ready. Compare:

- Bad: "Outcome sustained schedule adherence plus governed coverage visibility"
- Good: "Shift managers fill an open shift without calling around"
- Good: "New hires can submit an expense report correctly the first time without asking finance"

**Quality check:** Is it specific enough to guide discovery? Does more than one team own it? Can you say it aloud in a meeting and be understood?

> **Checkpoint:** User confirms outcome statement before proceeding.

### Step 2: Ground the User's World

Before mapping the opportunity space, establish who this is for and what their life is like. This section anchors every decision that follows in empathy, not architecture.

Write four elements:

| Element | What to capture |
|---------|----------------|
| **Who they are** | Role, experience level, relationship to the product. One to two sentences, conversational. |
| **What pressures they face** | External forces: deadlines, budgets, organizational expectations, skill gaps. What's pushing on them. |
| **What success looks like to them** | In their own words - what would make them feel this is working? Not our metrics; their experience of value. |
| **What keeps them up at night** | Fears, risks, embarrassments. The emotional dimension of the problem space. |

**Source material:** Pull from the personas in `Context/customers/`, discovery synthesis quotes, and interview evidence. When real quotes exist, use them. When they don't, write synthetic quotes clearly marked as persona voice (not customer voice).

**Why this matters:** The "User's World" section is carried forward into PRD writing and stakeholder communication. If it's thin or generic, everything downstream loses its grounding.

> **Checkpoint:** User confirms the user framing feels accurate before proceeding.

### Step 3: Map Initial Opportunity Space

Structure the opportunity space as a tree.

1. Create an **experience map** - top-level moments in the customer journey (pull from the use cases in `Context/customers/` and discovery themes).
2. Map each discovery theme / insight cluster as an opportunity under the relevant moment.
3. Structure parent-child relationships (broad opportunities decompose into specific sub-opportunities).
4. Validate each opportunity is a **need, pain point, or desire** - not a solution in disguise. Test: "Is there more than one way to address this?" If only one way, reframe by asking "why."

**Naming test for every opportunity node:**

Each opportunity label must describe the user's problem in language they would use. Apply this pattern: "[Users/Persona] [verb describing their struggle] [what they struggle with]."

- Bad: "Policy-driven approval routing bulk and per-object"
- Good: "Finance managers spend hours approving expenses one at a time because there's no way to approve a batch"
- Bad: "Scannable prioritized inbox"
- Good: "Dispatchers can't tell which job is urgent because every alert looks the same"

If an opportunity name reads like a feature tag, an architecture label, or internal shorthand, reframe it by asking: "What is the user actually experiencing? What would they complain about over coffee?"

**Tree format:** Use an ASCII tree structure (not mermaid). This renders universally - markdown preview, Slack, email, print. Include solutions inline under each opportunity.

```
OUTCOME: [Conversational outcome statement]
├── OPPORTUNITY 1: [Users struggle with X]
│   ├── Solution 1.1: [User benefit through approach]
│   ├── Solution 1.2: [User benefit through approach]
│   └── Solution 1.3: [User benefit through approach]
│
├── OPPORTUNITY 2: [Users can't do Y effectively]
│   ├── Solution 2.1: [User benefit through approach]
│   └── Solution 2.2: [User benefit through approach]
```

### Step 4: Assess and Select Target Opportunity

Evaluate using Teresa Torres' four factors:

| Factor | Questions |
|--------|-----------|
| **Opportunity sizing** | How many customers affected? How often does this occur? |
| **Market factors** | How would addressing this affect competitive position? |
| **Company factors** | How does this align with strategy, mission, OKRs? |
| **Customer factors** | How important to customers? How satisfied with current solutions? |

Score each opportunity. Present top candidates. Apply the principle: **work on one small opportunity at a time** (limit WIP).

> **Checkpoint:** User selects and confirms target opportunity before solution brainstorming.

### Step 5: Write Detailed Opportunity Breakdowns

For each opportunity in the tree, write a rich user-centric breakdown. This replaces a bare evidence table with context that keeps the reader anchored in the user's world.

**Per-opportunity structure:**

#### The User's Experience

Include real customer quotes where available. When real quotes don't exist, write synthetic quotes that represent the persona's voice - and mark them clearly:

- Real quote: `> "I'm the only one who knows how the rota works" - Operations manager, logistics customer (from call analysis)`
- Synthetic (persona voice): `> "I spend more time chasing people to swap shifts than actually running the floor." - Voice of the shift manager`

#### What This Costs the User

Describe impact across four consistent dimensions:

| Dimension | What to capture |
|-----------|----------------|
| **Time** | Hours/days lost, delays, rework |
| **Credibility** | How it makes them look to peers, leadership, stakeholders |
| **Stress** | Emotional burden, anxiety, frustration |
| **Outcome** | What ultimately happens (or doesn't happen) because of this problem |

#### Frequency and Severity

How often this occurs and which users feel it most. Reference persona names from the personas in `Context/customers/`.

#### Solutions (for this opportunity)

Present solutions with user-benefit framing:

| Solution | User Benefit | How It Helps | User Impact |
|----------|--------------|--------------|-------------|
| [Name] | [What changes for the user] | [Concrete scenario or example] | High / Med / Low |

**Solution naming test:** The solution name should lead with what the user gains, not what the system does.

- Bad: "Canonical schedule event model with stable IDs and PII rules"
- Good: "See which shifts are still uncovered without exporting spreadsheets"

#### User Validation Question

A ready-to-use interview question that would test whether this opportunity resonates with real users.

### Step 6: Map Assumptions

For each solution, identify underlying assumptions:

| Category | Question |
|----------|----------|
| **Desirability** | Will customers want this? |
| **Viability** | Will this work for the business? |
| **Feasibility** | Can we build this? |
| **Usability** | Can customers use this? |

Prioritize by risk: highest-risk assumptions need testing first.

> **Checkpoint:** User reviews assumption map and decides which assumptions to test first. Then enter the Iteration Cycle.

---

## Iteration Cycle (Path B / post-Bootstrap)

The OST is a living artifact. This cycle runs continuously - typically weekly during active discovery. Each iteration touches one or more of these steps depending on what's changed.

### Evolve the Opportunity Space

Add new opportunities from the latest discovery (interviews, feedback, synthesis updates). Refine the hierarchy as understanding deepens.

- Review new inputs against the existing tree. Where do they fit?
- Add child opportunities under existing parents, or create new branches.
- Revalidate: are existing opportunities still framed as needs (not solutions)?
- **Revalidate naming:** Do opportunity labels still pass the conversational language test? New evidence often reveals better framing.
- Show before/after tree structure and highlight what changed.

**See [Deeper vs. Wider](#deeper-vs-wider)** for guidance on when to decompose vs. expand.

### Evolve Solutions

Add, refine, or retire solutions for the current target opportunity.

- Brainstorm new solutions prompted by fresh evidence.
- Refine existing solutions based on test results or feasibility learnings.
- Retire solutions whose assumptions have been invalidated.
- Compare and contrast: are we converging on a direction, or still exploring?
- **Maintain user-benefit framing:** New solutions must be named and described in terms of what changes for the user.

### Learning Cycle

This is the core of continuous discovery. After testing an assumption:

**1. Record the result**

| Field | Content |
|-------|---------|
| Assumption tested | What we believed |
| Test method | How we tested (interview, prototype, data analysis, experiment) |
| Result | What we learned |
| Confidence | High / Medium / Low |
| Date | When the test was conducted |

**2. Decide the next move**

| Decision | When to use | What happens |
|----------|-------------|--------------|
| **Pursue** | Key assumptions validated; solution direction is sound | Continue refining this solution. If enough assumptions are validated, consider [exit to PRD](#exit-conditions). |
| **Pivot** | Assumption invalidated, but opportunity is still valid | Switch to the next most promising solution for the same target opportunity. Return to Evolve Solutions. |
| **Shift** | Target opportunity is weaker than expected, or a sibling is stronger | Reassess the opportunity space. Select a new target. Return to Evolve the Opportunity Space. |
| **Expand** | Opportunity is too broad to act on, or a sub-opportunity emerges | Decompose the target into child opportunities. Go deeper in the tree. |
| **Reframe** | Evidence challenges the outcome framing, or a fundamentally different angle emerges | Revisit the outcome statement or add new top-level branches. Go wider in the tree. |

> **Checkpoint:** User confirms the decision before the tree is updated.

### Reassess Target

Re-evaluate the target opportunity when the tree has changed significantly:

- New high-scoring opportunities have been added.
- Test results have weakened the current target.
- Strategic priorities have shifted.

Re-run the four-factor assessment on the top candidates and present the comparison to the user.

---

## Deeper vs. Wider

### Go deeper when:

- The target opportunity is too broad to generate focused solutions (multiple distinct sub-problems).
- A single interview or data source reveals nuance within an existing branch.
- The team keeps generating solutions that address different aspects of the same opportunity - a sign it should be decomposed.

**Action:** Break the opportunity into child opportunities. Reassess which child to target.

### Go wider when:

- Current branches aren't yielding validated solutions after multiple cycles.
- New discovery surfaces a fundamentally different customer need related to the same outcome.
- Learning Cycle results suggest the current framing misses the real problem.
- A strategic shift opens a new angle.

**Action:** Add new top-level branches or experience map moments. Reassess whether the target should shift.

---

## Exit Conditions

The OST doesn't "complete" - it evolves. But work exits to other workflows when conditions are met.

| Condition | Trigger | Next step |
|-----------|---------|-----------|
| **Solution validated** | Key assumptions pass testing; team is confident in direction | Exit to PRD: invoke `PM/workflows/ost-to-prd.md` |
| **Opportunity parked** | Target deprioritized (strategy shift, resource constraint, or stronger opportunity elsewhere) | Update STATE, preserve tree for later |
| **Outcome achieved** | Metrics show the outcome has been reached | Close tree. Celebrate. Archive notes. |
| **Outcome obsolete** | Strategy changes make the outcome irrelevant | Close tree. Document why. |

### Handoff to PRD

This is a **conditional exit**, not an automatic next step. The handoff is appropriate when:

- At least one solution has its highest-risk assumptions validated (or explicitly accepted as bets).
- The user has confirmed the target opportunity and solution direction.
- There is enough evidence to support a problem statement.

> "Create a PRD from the OST at `PM/osts/<ost-slug>.md`."

This invokes **ost-to-prd** (`PM/workflows/ost-to-prd.md`). The PRD_Writer persona picks up the target opportunity, validated solutions, and evidence. The "User's World" section carries forward as the empathy anchor for the PRD problem statement.

**After PRD handoff, the OST remains active.** New discovery may update the tree, and future iterations may spawn additional PRDs for other opportunities in the same tree. Multiple projects can reference the same OST over time.

---

## Checkpoints

| After step | Gate |
|------------|------|
| **Bootstrap Step 1** | User confirms outcome statement. |
| **Bootstrap Step 2** | User confirms user framing feels accurate. |
| **Bootstrap Step 4** | User confirms target opportunity. |
| **Bootstrap Step 6** | User reviews assumption map and selects first tests. |
| **Learning Cycle** | User confirms the decide step (pursue / pivot / shift / expand / reframe). |
| **Exit to PRD** | User confirms the solution is validated enough to define. |

## Outputs

| File | Content |
|------|---------|
| `PM/osts/<ost-slug>.md` | Complete Opportunity Solution Tree (living document). Register in `PM/osts/CLAUDE.md`. |

**OST structure** (see `PM/templates/OST.md` for the full template):

```
## Outcome
[Single plain sentence a user would nod along to]

## The User's World
[Who they are, pressures, success, fears]

## Tree Structure
OUTCOME: [Statement]
├── OPPORTUNITY 1: [User problem in conversational language]
│   ├── Solution 1.1: [User benefit through approach]
│   └── Solution 1.2: [User benefit through approach]
├── OPPORTUNITY 2: ...

## Detailed Breakdown
### Opportunity 1: [Same label as tree]
**The User's Experience:** [Quotes - real or synthetic, clearly labeled]
**What This Costs the User:** [Time, credibility, stress, outcome]
**Solutions:** [Table with User Benefit and How It Helps columns]
**User Validation Question:** [Ready-to-use interview prompt]

## User Impact Summary
[One-page cheat sheet: opportunity → what users said → best solution → expected outcome]

## Target Opportunity
## Solutions (for Target)
## Assumption Map
## Learning Log
## Change History
```

## Quotes and Evidence

**Distinguishing real from synthetic quotes is mandatory.**

- **Real quotes** come from interviews, support tickets, call transcripts, or feedback. Attribute them: `> "Quote" - Source (from data source)`
- **Synthetic quotes** represent the persona's voice based on evidence patterns. They bring the persona to life but must never be confused with real data. Mark them: `> "Quote" - Voice of [Persona name]`

When an opportunity has no direct quotes, use synthetic voice. When it has real quotes, lead with those and supplement with synthetic voice only if it adds clarity.

## State Update

Update `Projects/<slug>/STATE.md`:
- Ensure `ost_ref` points to the correct `PM/osts/<ost-slug>.md`.
- Record OST status and current cycle position.
- Note selected target opportunity and rationale.
- List active assumptions under test.
- Record Learning Cycle decisions with dates.
- Set next action: "Continue discovery," "Test [assumption]," "Ready for PRD," or "Parked."

Update `PM/osts/CLAUDE.md`:
- If this is a new OST, add a row to the registry.
- If a project now references this OST, add it to the Referencing Projects column.

---

---

## Pipeline Transition

<!-- Read by the pipeline orchestrator to determine automatic state advances. -->

| Output condition | New position | Tier |
|---|---|---|
| New OST bootstrapped (Path A) | `ost_active` | Autonomous |
| Existing OST extended (Path B/C) | `ost_active` | Autonomous |
| Strong match, PM must decide (Path C) | `ost_matching` | Decision Gate |
| Solution validated, exit to PRD | `solution_selection` | Decision Gate |

---

*This workflow follows Teresa Torres' Continuous Discovery framework. The tree is always growing. Creating it is a moment; iterating on it is the work.*
