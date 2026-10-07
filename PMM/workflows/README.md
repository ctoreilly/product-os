# PMM workflows

The key to product-marketing work: when something happens, which agent acts, what it reads, and what it produces. One row has a full written procedure in this folder. The rest are routing cards: the method they lean on is the template named in the row.

## Foundation

| Workflow | Trigger | Agent | Reads | Produces | Procedure |
|---|---|---|---|---|---|
| Messaging and positioning refresh | Quarterly, or when win/loss patterns shift or a competitor moves | pmm-strategist | Win/loss evidence, the strategy and vision file in `Context/company/`, the proof library in `Context/messaging/`, `Context/market/` | The messaging framework in `Context/messaging/` | Full refresh quarterly; tactical update when win/loss patterns shift, a competitor moves, or a stronger proof point lands. Output feeds release messaging, enablement, CS talk tracks, and campaign and web copy. Shape: `PMM/templates/Messaging_Framework.md` |
| Competitive landscape review | A competitive signal, or quarterly | competitive-analyst | Analyst reports, review-site reviews, sales feedback, competitor announcements | The competitive landscape and per-competitor files in `Context/market/` | None written; keep the per-competitor structure the landscape already uses |
| Use case library refresh | A new customer story, or quarterly | pmm-strategist | Customer stories, the personas in `Context/customers/` | The use cases in `Context/customers/` | None written; each entry takes the shape of `PMM/templates/Use_Case_Sheet.md` |

## Execution

| Workflow | Trigger | Agent | Reads | Produces | Procedure |
|---|---|---|---|---|---|
| RFP narrative | An RFP or its positioning digest | rfp-narrative skill | Per the workflow | Buyer-facing narrative plus verify-before-sending checklist | `rfp-narrative-generation.md` |
| Feature launch enablement | A PM project reaches its artifacts stage | enablement-writer | The PRD, the messaging framework in `Context/messaging/`, `Context/market/`, `PMM/templates/Launch_Tier_Matrix.md` | Tiered: major gets release note, one-pager, deck, demo script, training outline, talk track; minor gets release note, brief, FAQ; maintenance gets release note only | None written; the tier matrix decides scope, `PMM/templates/Release_Note.md` and `Demo_Script.md` give shape |
| Competitive response | A competitor makes a positioning-relevant move | competitive-analyst | The signal, `Context/market/`, the messaging framework in `Context/messaging/` | Battle card, objection handler, internal brief | None written; `PMM/templates/Battle_Card.md` |
| Vertical positioning | A decision to enter or deepen a vertical | pmm-strategist | The use cases in `Context/customers/`, the messaging framework, customer stories | Vertical one-pager, messaging guide, case study brief | None written; `PMM/templates/Vertical_One_Pager.md` |
| Sales enablement | A sales request for pitch, objection handling, demo, or proposal content | enablement-writer | The messaging framework, `Context/market/`, the use cases in `Context/customers/`, the deal context | Pitch outline, talk track, demo script, proposal content | None written; `PMM/templates/Demo_Script.md` |
| Content development | Editorial calendar or a strategic priority | pmm-strategist | The messaging framework, the use cases in `Context/customers/`, the theme | Content brief, then the draft | None written; `PMM/templates/Content_Brief.md` |
