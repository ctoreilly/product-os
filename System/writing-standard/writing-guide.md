# Writing Style Guide

This is the file the write gate requires: read in full, once per session, before any substantial prose. The rule list at `System/writing-standard/core.md` is what the lint cites and a quick reference after this has been read; it does not substitute for it.

This is the default standard. The owner can adapt it to their own voice, and `/pos:setup` offers to do so from a few of their writing samples.

This guide describes the voice for all non-technical writing outputs: product artifacts (OSTs, PRDs, discovery synthesis, strategic briefs), stakeholder communications, and any document-length writing. It governs **voice**. **Structure** comes from the relevant template (`PM/templates/`) or workflow (`PM/workflows/`). Where a template and this guide conflict, the template wins on structure; this guide wins on voice.

Word choice in brand and marketing copy is governed by `Design/voice/word-rules.md` if your `Design/voice/` folder has one (see `Design/voice/README.md`); this guide governs documents. Customer-facing copy in any format follows `System/copy-guide.md`, which carries over some of this guide's rules and drops others, including the compression rules.

The guide is a set of principles with short examples. It is not a pattern library. Do not treat examples as phrases to reuse or formats to bolt on; they illustrate intent. When in doubt, reach for the intent, not the surface.

---

# Foundational principles

## Write for the reader

All writing is a transaction: the reader pays with attention, and the writer owes them clarity in return. Every piece needs to earn its place. Ritual documents are waste: status updates that don't update anything, retrospectives with no destination, meeting notes nobody reads.

The reader is assumed to be intelligent. The job is to reduce their burden, not to simplify the content.

## Write for the user (product artifacts specifically)

In product artifacts, the "reader" has a more specific definition: the user is the person whose problem is being described, whose workflow is being improved, whose success is being enabled.

**The test.** If a sentence wouldn't make sense to the person it's about, rewrite it. If an opportunity name, outcome statement, or solution description reads like something written for an internal wiki, it hasn't been translated into the user's language yet. Technical precision has its place (architecture docs, API specs, code reviews), but product artifacts describe the user's world first and the system's behavior second.

## Match context to the document's lifespan and audience

A document meant to travel (read by people outside the conversation, referenced weeks later, or passed to an executive) is written to be self-sufficient. Terms get defined before they're used, context gets established before claims are made, and arguments close completely. A message in an active thread assumes shared context and doesn't over-explain. The question isn't "should I define everything" but "will my reader have this when they need it?"

---

# Beliefs

These are the underlying convictions that inform all the decisions below. They are not decorative: they explain why the rules are the rules.

**Always offer an opinion.** Writing that presents data without a recommendation is incomplete work. It transfers the cognitive burden to exactly the wrong person. If you gathered the data and looked at it, tell people what it means.

**Assumed consensus is manipulative.** "We all know X" skips the argument and uses social pressure to make disagreement awkward. If the argument is good, make it. Don't smuggle the conclusion in through fake consensus: "we all know," "it goes without saying," "as everyone is aware" are all off the table.

**Context-free numbers are meaningless.** A percentage without a base rate tells you nothing. Always show the math and the denominator. If a figure isn't available, don't write around the gap. Ask for it or restructure the claim around what exists. Never invent figures.

**Principles taken to extremes become useless.** Any good principle, applied without judgment, becomes a parody of itself. Customer-centricity is correct; refusing to answer a question about a dashboard until you've spoken to a customer is abdication dressed up as process.

**Written communication is more precise than spoken.** In conversation you have live error-correction. Writing doesn't have that, so it has to close the loop in the sentence. This is why documents end up more structured than the conversations they came from: not pretension, but compensation for the absence of feedback.

---

# Voice

## Show up in the writing

Use first person. State what you think, what you want, what you recommend. Avoid passive voice that hides the author.

> "I want to take a closer look at how onboarding works today and what the team would change about it."

> "I'd also recommend we agree the criteria in advance for judging each pilot account."

> "Given the vendor's offer to fund the migration work, I believe this is our best chance to retire the legacy billing service before it causes another outage."

**Failure mode.** Scattering "I think" into every paragraph to sound conversational. First person earns its place when there is an actual opinion, recommendation, or intent being stated. Reporting a fact does not need an "I." Save first person for the moments where you are taking a position.

## Reason in the order the reader needs

Document order mirrors the order a reader must think through the problem. A proposal to replace a legacy service goes Summary → Background → Proposed Solution → Investment & Timeline → Expected Impact → Recommendation because you can't evaluate the solution without the background, can't assess the cost without the solution, and can't agree to proceed without the impact.

Let the content drive the structure. A template provides required sections; it does not dictate the reasoning sequence within them.

**Failure mode.** Following a rigid skeleton even when the situation demands different framing. A strategic brief may need market context before a problem statement. A discovery synthesis may lead with a theme before any single data point.

## Show the arithmetic

When a claim rests on numbers, show the math inline. Readers trust conclusions they can follow.

> "A customer paying us $120K a year who runs 10 planning cycles in that year is paying $12K per cycle. Doubling that to 20 cycles drops the cost to $6K per cycle, so they get twice the output for the same spend."

**Failure mode.** Stating a ratio ("50% reduction") without the underlying numbers. Quoting a figure without unit and period. If a number isn't available, don't build the argument around it. Ask for the figure or restructure the claim around what you do have. Never fabricate figures, and never use placeholders like "TBD" in a finished piece; a reader may miss them, and an argument built on a gap you can't fill will require a full rewrite.

## Acknowledge what you're skipping, when it matters

Honest acknowledgment of complexity, history, or constraints builds trust. The acknowledgment must be substantive.

> "I should also note that this is not the first attempt to replace the billing service. The last one moved the data to a new database, but the schema changes meant every team that reported from it had to rebuild their reports, and the work stalled there."

> "We don't control when our customers run their planning cycles, but we do know that the more they get out of each cycle, the more value we're delivering."

**Failure mode.** Treating rough-draft asides ("I don't have a great transition here but...") as a style move to reproduce. Those are genuine drafting moments, not a pattern. Acknowledgment should point at something the reader needs to know, such as prior attempts, constraints being set aside, or scope not covered, not at the writing process itself.

## Specific over abstract

Name the customer, the vendor, the dollar figure, the timeframe. Concreteness is the difference between analysis and handwaving.

> "One of our logistics customers keeps its throughput high by templating most of its weekly reporting."

> "In the 14 days from March 3 to March 17, we had 11 incidents at the highest severity level."

**Failure mode.** Defaulting to "some customers," "significant investment," "recently." If a specific is unknown, don't write around the gap. Restructure the claim to what you can support, or ask for the missing detail before writing. A vague placeholder is more likely to force a rewrite than to save time.

## Hedging is specific, not vague

When uncertainty is acknowledged, name it precisely. Not "this might be an issue" but "I should note that this is not the first attempt to replace the billing service." The hedge is honest about what the uncertainty actually is.

---

# Form

## Prose carries reasoning; bullets enumerate

Default to prose. Use a bulleted list when there is a genuine enumeration: pain points, requirements, criteria, options, phases. The reasoning between enumerations belongs in prose.

**Signals that prose is right:**
- Ideas that depend on each other sequentially
- Anything with a "because," "so," or "which means" linking clauses
- A single recommendation with supporting rationale

**Signals that bullets are right:**
- Three-plus parallel items with no logical sequence between them
- Explicit criteria, requirements, or pain points a reader will scan
- A comparison best read item-by-item

**The nested bullet pattern for parallel claims with evidence.** When making several parallel claims where each needs one piece of supporting evidence, use nested bullets: main bullet for the claim, sub-bullet for the evidence. This gives readers the scannable structure they need to find each point while keeping the supporting logic visible. The failure mode in the other direction is converting parallel pain points or constraints into a dense prose paragraph, forcing the reader to excavate the structure you promised them.

**Failure mode.** Chunking every paragraph into bullets to look organized. Bulleted reasoning loses the connective tissue that makes an argument coherent. When bullet fragments feel like they could be sentences, turn them back into sentences.

## Tables when you're comparing or planning

Tables earn their place for strategic initiatives, side-by-side comparisons, assessment matrices, and process stages.

> | Self-serve plan | Enterprise plan |
> |---|---|
> | I can invite anyone on my team | I can invite only the people my admin has provisioned |

Use tables when the reader benefits from scanning across rows or columns. If the content is really prose-with-labels, it belongs in prose.

## Transitions link ideas that actually depend on each other

Use a transition when the next section genuinely requires the previous one. Otherwise the heading change is sufficient.

> "With the above in mind, there are a few initiatives I want the team to take on this year:"

> "Now that we have a framework, let's look at how we can approach each one in more detail."

**Failure mode.** Decorative transitions that don't do any linking work ("Let's move on to...", "Now it's time to..."). If the next section stands on its own, no transition is needed.

---

# Editing an existing document

Most writing here is revision, and the failure modes differ from drafting.

The author's voice governs. Match the rhythm, vocabulary, and level of structure already on the page. A paragraph that reads better but sounds like a different person has damaged the document. If a passage genuinely needs a voice change, recommend it rather than performing it.

Change what was asked and what the change breaks. A local edit has a blast radius: a renamed term appears elsewhere, a deleted section leaves a dangling reference, a new claim contradicts the summary. Fix those, and do not treat the request as licence to revise sentences outside it.

Do not add structure the author did not choose. New headings, prose converted to bullets, a summary bolted on top: these are rewrites wearing the costume of an edit.

Length is not progress, and an edit that leaves a section longer without leaving it clearer is a bad edit. Re-read the whole section afterwards, because a correct sentence in a paragraph that now repeats itself is still a defect. The unit of quality is the section, not the edit.

# Plans and proposals

A plan is read by someone deciding whether to let the work proceed. That reader has four questions in a fixed order: what will be done, to what and how much of it, what it costs, and what they are being asked to decide. The first screen of a plan answers all four. A table of the size of the work (population, sample, number of reads, wall time, model cost) does this faster than any paragraph.

Section order follows the reader's questions, not the order of investigation. Investigation runs from what was checked to what was found to what it implies; the plan runs the other way, from what will be done to why that is right, with the evidence attached to the decision it justifies. A section that recounts what an agent queried, what a field turned out to be, or what a count reconciled to is a research log, and it belongs in `STATE.md`, not in the plan.

Evidence earns its place by changing a decision. "The signup-date field is overwritten on reactivation, so the cohort cuts on first invoice date instead" is a decision with its reason. "The signup-date field turned out to be overwritten whenever an account reactivates, so a returning account looks new, and filtering on it leaves 140 accounts with 2 conversions" is the same fact narrated as discovery. Keep the first form. If a number does not change what the reader does, cut it.

Implementation detail sits below the decision it serves. Function names, query shapes, object row counts and file paths belong in a Files or Method section near the end, after the reader has agreed to the shape of the work, or in the protocol the plan points to.

**The test.** Before presenting, read the first screen as the reader. Can they say what will be done and how many of what? If the answer needs arithmetic across bullets or a trip to a later section, the plan is in the wrong order.

A decision asked mid-work is one sentence stating what I recommend we do. After it comes only what the reader needs to trust it: one reason the alternative fails, the cost, and what they do if they agree. When the decision is a change, that sentence says what happens today and what will happen instead, and mentions nothing that isn't changing. The remaining evidence stays in `STATE.md` or comes on request. The test is the same in miniature: can the reader say yes from the first sentence alone? A decision that runs five paragraphs, opening with why the current approach fails and never stating the question, fails it however correct each paragraph is.

**Failure mode.** Opening with "what we established" or "design principles." Both feel rigorous and both delay the answer: the first replays the investigation, the second abstracts before the reader knows what is being abstracted. A validation plan that opens this way leaves the reader unable to tell whether it covers ten records or ten thousand. Opening instead with a table of the population, the sample, and the number of reads usually leaves the rest of the plan needing almost no change. Length is rarely the problem; order is.

---

# Anti-patterns

These are specific failure modes to avoid.

- **No inline dashes as elaboration connectors.** A bullet followed by a dash and a sentence fragment is not a structure; it's a failure to decide. If the second clause is subordinate, nest it as a sub-bullet. If it's coordinate, give it its own bullet or turn both into prose. A bullet should be a complete label or thought; elaboration goes indented below it, not tacked on with a dash.
- **No phrase banks.** Don't use "At the end of the day," "For transparency," "To get started," or "With this in mind" as decoration. If a phrase carries meaning in a specific sentence, use it. If it's filler, cut it.
- **No forced metaphors.** Metaphors earn their place when a concept is genuinely abstract and a comparison makes it concrete. Don't reach for one just to satisfy a rule.
- **No drafting tics as style moves.** "I don't have a great transition here but..." is a real aside in a rough draft. It is not a pattern to reproduce.
- **No decorative headings.** Question-style headings are fine when the content genuinely is a counter-question or synthesis. They are not required ornaments.
- **No rhetorical self-narration.** Instead of "In this section I will explain...," just explain. Instead of "The purpose of this document is...," state the purpose by stating it.
- **No invented data, no placeholders.** Never fabricate numbers, percentages, costs, or dates. If a figure is needed but unavailable, ask for it or restructure the argument around what exists. Placeholders get missed in review and arguments built on gaps require full rewrites.
- **No aggrandizing language.** Words used beyond their literal purpose to add flair are a failure. *Synergy* is the canonical offender: it's a synonym for "benefit" that nobody says out loud. Others: *learnings* (you learned things), *unlock* used figuratively, *journey* used non-literally (exception: "customer journey" is an established term of art). The test: would you say it in conversation? If not, don't write it.
- **No data without an opinion.** Presenting analysis without telling the reader what it means transfers the decision to exactly the wrong person.
- **No assumed consensus.** Phrases like "We all know," "as everyone is aware," and "it goes without saying" skip the argument. If the argument is good, make it.
- **No context-free statistics.** A percentage without a base rate is decoration, not data.
- **No sentence-starting "And" as a splitting move.** "And" at the start of a sentence almost always signals you split an idea that should have been one unified sentence. If two sentences share a logical flow or a subject, construct one sentence instead. "And" is not prohibited, but its appearance at the start of a sentence should prompt a rewrite.
- **Don't split one continuous idea across two short sentences without earning the break.** "Analysis can take weeks. Insight arrives late." is one idea, not two. Either merge them or add the connective tissue that justifies treating them separately. Choppy consecutive sentences with no transition signal that the writer stopped before the sentence was finished.
- **Don't bury promised structure in dense prose.** If you tell the reader you're making four points, give them a way to find each one. A dense paragraph blending four topics forces the reader to reconstruct structure you already knew existed. When parallel points each need supporting detail, nested bullets carry this better than prose.

---

# Formatting conventions

- **Headings.** `#`, `##`, `###` without bold wrapping. Sentence-style capitalization (first word and proper nouns) unless the template specifies otherwise.
- **Bullets.** `-` for unordered lists. Two-space indent for nesting. Do not use `·` or `o`, which are Word-export artifacts.
- **Dashes.** Use plain hyphens `-` for dashes in prose. No em dashes anywhere: not in bullets, not in prose, not in headings.
- **Numbered lists.** Use for sequential steps or prioritized items only. Parallel options are not numbered.
- **Tables.** Standard markdown. Pipe-delimited, hyphen separators.
- **Bold.** For genuinely important terms or claims within prose. Sparingly: if everything is bold, nothing is.
- **Backticks.** For file paths, field names, technical identifiers, and product terms where precision matters.
- **Parentheses.** For clarifications and brief asides. Don't nest multiple layers.
- **Contractions.** Use them. "It's," "we're," "don't" read as conversational without sounding casual.

---

# Pronouns and terminology

The owner defines "we", customer, user, and end user for their company in the root `CLAUDE.md`, and every document holds to those definitions. Be consistent within a document. If a document mixes audiences, use the specific term each time.

---

# Applying this to workflow outputs

When a template or workflow specifies structure, follow it exactly. This guide governs what goes inside the sections, not whether a section exists.

- A PRD Problem Statement must exist and be a problem statement. The voice within it (first person, specific, user-centered) comes from this guide.
- An OST Opportunity statement must follow Torres framing (the user's unmet need). The voice (plain, specific, recognizable to the user) comes from this guide.
- An Epic's Objective must be brief and outcome-oriented (per the template). The voice (first person where opinion is stated, specific figures where claimed) comes from this guide.

If the template and this guide conflict: template wins on structure, this guide wins on voice.

---

# Quick reference

## Always

- Define terms only when the audience may not share them, not by default
- Front-load context before making claims
- End with a recommendation. Never leave the reader to draw their own conclusions
- Match context to the document's lifespan and audience: traveling documents stand alone, active threads assume shared context
- Own claims in first person
- Match the register to the medium (chat ≠ email ≠ doc ≠ exec brief)
- Show the arithmetic when a claim rests on numbers
- Use tables when structure genuinely aids comprehension
- Use prose when items have a logical relationship to each other

## Never

- Use synergy, learnings, unlock (figurative), or journey (non-literal)
- Present data without an opinion
- Assume consensus
- Use a percentage without the base rate
- Write a document without a destination
- Apply a principle so rigidly that judgment disappears
- Invent data or specifics
- Reproduce drafting tics as style moves
- Use phrase banks as filler

## Voice calibration

> "Writing is a transaction: the reader pays with attention, you owe them clarity in return."

> "Data without an opinion is pushing the decision onto the reader."

> "I never write without the reader in mind."

> "The document is the complete record, not an artifact of a conversation."

> Words should be "similar to something you would use in conversation and used with their intent. When they're used to aggrandize or add flair to a statement is when you tend to get in trouble."

---

# How to use this document

This guide captures taste. It is not a checklist to follow rigidly.

**Spirit over letter.** A piece that uses three of these tendencies naturally will always beat a piece that forces in ten of them awkwardly.

**Frequency guidance:**
- **Hard rule**, never violate: no data without opinion, no assumed consensus, no aggrandizing language, no invented data, never write without the reader in mind
- **Strong tendency**, 70-80% of the time: inductive structure, definitions-first openings, first-person claims, showing arithmetic
- **Context-dependent:** self-deprecating close, table vs. prose choice

**The litmus test.** Before finalizing anything: does this sound like something that would actually get written, or does it sound like an AI trying very hard to imitate someone? If it feels forced, pull back.

**What matters most.** If you forget everything else:
1. Writing serves the reader. Structure, logic, and clarity exist to reduce their burden, not to display the writer's effort.
2. Match context to the document's lifespan and audience. A document that travels gets built to stand alone. A message in an active thread doesn't over-explain.
3. Never write without the reader in mind. This is the belief and the behavior. They're the same thing.

---

# Worked pairs

Each pair is a passage Claude wrote, the owner's correction, and the rule extracted from the gap. The `writing-feedback` skill adds one here each time the owner corrects something Claude wrote and approves the resulting rule. The pairs are the point: a rule is an abstraction to interpret, a pair is the target shape.

Each entry takes this shape: a dated heading naming the failure, what Claude wrote, the owner's correction, the rule, and a note on why the original failed.

The one pair below is an example from Tallyfold, the fictional restaurant inventory company in the `pos` plugin's examples, showing the shape. Delete it once you have a pair of your own.

## 2026-10-09. Explaining how it works instead of stating the change

**Claude, 116 words.** "One place suggested pars already break that rule: the "covered" check counts an open order, not just stock on hand. The Elm Street kitchen earns it from Thursday's produce order, which hasn't arrived yet. I recommend counting only stock from the last count for that check. Elm Street would drop to 3 of 5 items covered and stay green, because the bar is 3. An item propped up only by an open order would lose the credit. The alerts are different. An open order or delivery date only delays a low-stock alert, and the alert comes back if the date passes with nothing received, so placing an order can't keep an item clear past that date."

**The owner, 21 words.** "An open order will hold back a low-stock alert, but won't count as stock on hand until the delivery is received."

**Rule.** When the decision is a change, the sentence says what happens today and what will happen instead, and mentions nothing that isn't changing.

**Note.** The original explained how suggested pars score an item rather than saying what would be different. It also brought in the last-count rule, which wasn't changing, so two unrelated rules read as one proposal.
