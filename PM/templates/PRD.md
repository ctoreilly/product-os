# **PRD Template**

> **Note:** For detailed AI instructions on how to write each section, see `PM/workflows/ost-to-prd.md` and the `prd-writer` agent. All structural requirements in this Template are mandatory and must be preserved even when condensing the PRD.

---

## **Customer Facing Name**

* Provide a clear, user-friendly name for the feature that captures both the capability AND the user benefit
* The name should be self-describing so anyone reading it will know what the feature is
* Consider names that describe the experience, not just the technology (e.g., "Self-Serve Shift Swaps with Manager Approval" vs. "Shift Rules Engine")

## **Customer Message**

**Audience:** Sales, PMM, and customer-facing teams. This is the pitch - written for the buyer in plain language. It lives at the top so non-technical stakeholders can get the story without reading the full PRD.

**Distinct from:** Problem Statement (which is the detailed, evidence-backed version for product, design, and engineering). Customer Message is the compressed, buyer-facing version. Do not duplicate the depth of Problem Statement here - keep it concise and outcome-focused.

### **Problem Narrative**

* Write 2-3 sentences describing the core problem from the buyer/operator's perspective
* Frame as the need or gap, not as a product deficiency - this should read as a problem worth solving regardless of the implementation approach
* Use "you" and "your" to address the buyer directly
* Focus on frustration and business impact, not technical details

### **How You Benefit**

* List 3-4 buyer-facing benefits in plain, non-technical language
* Frame benefits as outcomes the buyer achieves (e.g., "Your customers will..." or "Your team can...")
* Each bullet should use **bold** for the benefit name followed by explanatory text
* Focus on outcomes, not features

### **What We Built**

* Write 1-2 sentences describing the solution in sales-friendly terms
* Explain the approach without jargon
* Tie back to the buyer's benefit - what does this give their business or their users?

## **Executive Summary**

**Audience:** Anyone who reads one section and nothing else. This is the "if you only have 30 seconds" version of the entire PRD.

**Distinct from:** Every other section - this is a compression of the whole document, not a repetition of any single section. It should cover the problem, the approach, and the experience in ~2 short paragraphs. If someone reads only this, they should understand what we're building and why.

* **Objective:** Write a concise statement that includes:
  * The specific problem being solved (1 sentence, not the full Problem Statement)
  * The solution approach (name the method or design direction)
  * The primary user segments who benefit

* **Vision:** Describe the **experiential outcome** for users, not just the capability:
  * What will it *feel like* to use this?
  * What specific friction is being eliminated?
  * Do NOT simply quote the Product Vision - apply it to this specific initiative

## **Problem Statement**

**Audience:** Product, design, and engineering. This is where the detailed evidence lives. It should be thorough enough that someone who wasn't in the discovery conversations can understand the problem space and the constraints.

**Distinct from:** Customer Message (which covers the same topic but as a pitch, not as analysis). Problem Statement includes evidence, quotes, frequency, impact, and strategic alignment. Customer Message does not.

* **Customer Problem:** Describe the customer pain points in detail
* Use the **personas and use cases in `Context/customers/`** (search within a long file; do not load it in full) to ground the problem in the user's experience and need
* Include the frequency and impact of the problem
* Reference persona pain points where applicable

* **Goals:** List high-level goals with the following structure:
  * Use **bold goal names** as mini-headers followed by explanatory text
  * Include at least one **specific example** where relevant
  * Include at least one **direct quote from the strategy and vision file in `Context/company/` (the current product strategy and outcomes)** to show strategic alignment
  * Each goal should address how the initiative solves the problems described above
  * Provide a maximum of 5 goals

## **Use Cases**

**Audience:** Design and prototyping. This section feeds downstream workflows - prototypes, user testing, and design review.

**Distinct from:** Product Scope (which describes what the system does). Use Cases describe what the user does - the scenario, the context, the experience. A use case answers "when would someone use this and what happens?" Product Scope answers "what does the system need to do?"

* Provide 3-5 specific scenarios illustrating how a user will utilize the feature and the benefit received
* For each scenario: a single sentence describing the context, followed by 3 bullet points on how the feature benefits the user in this circumstance
* Describe what the user wants to achieve and the experience they have

## **Target Audience**

**Audience:** Everyone - especially design (for persona-appropriate UX) and PMM (for positioning).

* **User Personas:** Identify Primary, Secondary, and (if relevant) Tertiary personas
* For each persona, briefly explain WHY this initiative matters to them
* Be explicit about which persona the design is optimized for vs. who benefits indirectly

## **Product Scope**

**Audience:** Engineering and technical design. This is the requirements section - what the system needs to do.

**Distinct from:** Use Cases (which describe user scenarios). Product Scope describes system behavior. The Feature Table is the source of truth for what's being built. Use Cases provide the *why* and *context*; Product Scope provides the *what*.

### **Key Features & Functionality**

Present the key features in a **table format** with the following columns:

| Feature | Description | Alignment/Value |
| :---- | :---- | :---- |
| **Feature Name** | What it does (user-facing language) | Why this matters (ties to problem/use case) |

* Organize features by similar themes or phases where possible
* Use "The system shall..." format in descriptions when specifying requirements
* Include edge case handling (e.g., no results, errors)

## **Milestones**

**Audience:** Product, engineering, and leadership - for planning and sequencing.

* List out the iterations of functionality that can deliver value to the customer at each stage
* This should focus only on the **features and functionality that are in scope**
* Outline the iterative phases (e.g., Phase 0: Discovery Research; Phase 1: Core functionality/MVP; Phase 2: Advanced features)
* Add an additional section for **Future Considerations** that will benefit the vision for this initiative but are not committed scope
