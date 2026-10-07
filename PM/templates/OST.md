# Opportunity Solution Tree

> **What this is:** A living Opportunity Solution Tree following Teresa Torres' Continuous Discovery framework. This document visualizes the path from a desired outcome to validated solutions, grounded in customer evidence. Update it after every discovery cycle - interviews, test results, new synthesis.
>
> **Where it lives:** `PM/osts/<ost-slug>.md` - OSTs are shared strategic artifacts that outlive projects. Register every OST in `PM/osts/CLAUDE.md`. Projects reference this file via `ost_ref` in their STATE.md.
>
> **How to read it:** Start with the Outcome (the "why"), then the User's World (the "who"). Scan the Tree Structure for the landscape of user problems. The Target Opportunity is where active work is focused. Solutions and assumption tests live below the target.
>
> **Writing principle:** Everything here is written from the user's perspective. If a sentence wouldn't make sense to the person it's about, it needs rewriting.
>
> **Workflow:** `PM/workflows/insights-to-ost.md`

---

## Outcome: [Single plain sentence the user would nod along to]

**User in Focus:** [Role and brief context - who is this person?]

**Core User Need:** [What they need to accomplish, in their own language.]

**Strategic Theme Alignment:** [OKR or strategic bet from the strategy and vision file in `Context/company/`]

**Date Generated:** [YYYY-MM-DD]

---

## The User's World

**Who they are:** [One to two sentences. Role, experience level, relationship to the product. Conversational.]

**What pressures they face:** [External forces pushing on them - deadlines, budgets, org expectations, skill gaps.]

**What success looks like to them:** [In their words, not our metrics. What would make them feel this is working?]

**What keeps them up at night:** [Fears, risks, embarrassments. The emotional dimension of the problem space.]

---

## Tree Structure

<!-- 
  ASCII tree format. Renders universally - markdown, Slack, email, print.
  
  Naming test for every node:
  - Outcome: A single plain sentence a user would nod along to.
  - Opportunities: "[Users/Persona] [verb describing struggle] [what they struggle with]"
  - Solutions: "[User benefit] through [approach]"
  
  If a label reads like a feature tag or architecture term, reframe it.
  Mark the target opportunity with 🎯.
-->

```
OUTCOME: [Conversational outcome statement]
├── OPPORTUNITY 1: [Users struggle with X]
│   ├── Solution 1.1: [User benefit through approach]
│   ├── Solution 1.2: [User benefit through approach]
│   └── Solution 1.3: [User benefit through approach]
│
├── OPPORTUNITY 2: [Users can't do Y effectively]
│   ├── Solution 2.1: [User benefit through approach]
│   ├── Solution 2.2: [User benefit through approach]
│   └── Solution 2.3: [User benefit through approach]
│
├── 🎯 OPPORTUNITY 3: [Users experience Z problem - TARGET]
│   ├── Solution 3.1: [User benefit through approach]
│   └── Solution 3.2: [User benefit through approach]
│
├── OPPORTUNITY 4: [Users are blocked by W]
│   ├── Solution 4.1: [User benefit through approach]
│   └── Solution 4.2: [User benefit through approach]
│
└── OPPORTUNITY 5: [Users lack confidence in V]
    ├── Solution 5.1: [User benefit through approach]
    └── Solution 5.2: [User benefit through approach]
```

---

## Detailed Breakdown

<!-- 
  For each opportunity in the tree, write a rich user-centric breakdown.
  Use real quotes where available; mark synthetic quotes clearly.
  Focus on opportunities actively being explored - don't exhaustively 
  document the whole tree until it matters.
-->

### Opportunity 1: [Same label as in tree - users struggle with X]

**The User's Experience:**
> "[Real customer quote]"
> - [Source] (from [data source])

> "[Synthetic quote representing the persona's voice]"
> - Voice of [Persona name]

**What this costs the user:**
- **Time:** [Hours/days lost, delays, rework]
- **Credibility:** [How it makes them look to peers, leadership, stakeholders]
- **Stress:** [Emotional burden, anxiety, frustration]
- **Outcome:** [What ultimately happens or doesn't happen because of this]

**Frequency:** [How often - reference evidence]

**Which users feel this most:**
- [ ] [Persona 1] - [Why this hits them hardest]
- [ ] [Persona 2] - [Why this hits them]

**Solutions:**

| Solution | User Benefit | How It Helps | User Impact |
|----------|--------------|--------------|-------------|
| [1.1 Name] | [What changes for the user] | [Concrete scenario or example] | High / Med / Low |
| [1.2 Name] | [What changes for the user] | [Concrete scenario or example] | High / Med / Low |
| [1.3 Name] | [What changes for the user] | [Concrete scenario or example] | High / Med / Low |

**User Validation Question:** "[Ready-to-use interview question that tests whether this opportunity resonates]"

<!-- Repeat the above structure for each opportunity. -->

---

## User Impact Summary

<!-- Quick-reference table connecting opportunities to user voice and outcomes. -->

| Opportunity | What Users Said | Best Solution for User | Expected User Outcome |
|-------------|-----------------|------------------------|----------------------|
| [1. Short label] | [Key quote or paraphrase] | [Solution name] | [What improves for the user] |
| [2. Short label] | [Key quote or paraphrase] | [Solution name] | [What improves for the user] |

---

## Target Opportunity

**Selected:** [Opportunity statement - a need, pain point, or desire, NOT a solution. Written in the user's language.]

**Rationale:** [Why this was chosen over alternatives - reference four-factor assessment]

**Status:** Exploring solutions / Testing assumptions / Validated - ready for PRD

### Assessment (at time of selection)

| Factor | Score | Notes |
|--------|-------|-------|
| Opportunity sizing | [H/M/L] | [How many customers? How often?] |
| Market factors | [H/M/L] | [Competitive position impact?] |
| Company factors | [H/M/L] | [Strategic alignment?] |
| Customer factors | [H/M/L] | [Importance vs. satisfaction with current solutions?] |

---

## Solutions

<!-- Only brainstorm solutions for the TARGET opportunity. Keep them small and focused. Name them by user benefit, not system capability. -->

| # | Solution | Status | Notes |
|---|----------|--------|-------|
| 1 | [Solution A - what changes for the user] | brainstormed / testing / validated / invalidated | [Key insight or constraint] |
| 2 | [Solution B - what changes for the user] | brainstormed / testing / validated / invalidated | [Key insight or constraint] |
| 3 | [Solution C - what changes for the user] | brainstormed / testing / validated / invalidated | [Key insight or constraint] |

---

## Assumption Map

<!-- For each solution under active consideration, list the assumptions that must hold true. Prioritize by risk - test the riskiest first. -->

| Solution | Assumption | Category | Risk | Test method | Result |
|----------|------------|----------|------|-------------|--------|
| [A] | [What we believe] | Desirability / Viability / Feasibility / Usability | High / Med / Low | [How we'll test] | [Pending / Validated / Invalidated] |

---

## Learning Log

<!-- Record every assumption test result and the decision it drove. This is the history of how the tree evolved and why. -->

| Date | What we tested | How | What we learned | Decision | Next action |
|------|---------------|-----|-----------------|----------|-------------|
| [YYYY-MM-DD] | [Assumption] | [Method] | [Result] | Pursue / Pivot / Shift / Expand / Reframe | [What happened next] |

---

## Change History

<!-- Brief log of structural changes to the tree - when branches were added, targets shifted, or the outcome was reframed. -->

| Date | Change | Reason |
|------|--------|--------|
| [YYYY-MM-DD] | Created initial tree from discovery synthesis | Bootstrap |

---

## Next Steps: User Validation

<!-- Ready-to-use interview questions for validating these opportunities with real users. -->

1. "[Question that explores the broadest opportunity area]"
2. "[Question that tests the target opportunity specifically]"
3. "[Question about current workarounds]"
4. "[Question about what success would look like]"
5. "[Question about confidence and trust]"

---

*This is a living document. The tree is always growing. Update after every discovery cycle.*
