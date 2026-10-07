# Proof library

> Template. This file answers: what evidence backs a claim, and may it be used in customer-facing material? It opens with a summary paragraph that should be enough for most tasks on its own. To draft it, ask Claude to extract every result, quote, rating, and award from your published case studies, website, review pages, app store or marketplace listings, press coverage, and approved reference materials, one row each. Delete this note once the file is filled.

<Summary paragraph, two or three sentences: how many Approved rows there are and of which types, which claims and use cases are well covered, and where proof is thin.>

## The rule

Only rows with Status `Approved` may appear in customer-facing output: decks, one-pagers, web pages, emails, proposals, store listings, anything a customer or prospect will read. `Internal` rows may inform internal reasoning and drafts but must not reach a customer. If a claim has no Approved proof, the asset makes the claim without proof or does not make it; it never borrows an Internal row.

A row is `Approved` only when it meets the approval rule for its type below and the owner has checked it. Record who approved it and when.

## Proof types

| Type | What it is | Approved when |
|---|---|---|
| Customer story | A case study, testimonial, or quote from a named customer | The customer has agreed to publication: a published case study, or written permission on file, linked in Source |
| Third-party review or rating | A review or star rating on a public site, app store, or marketplace | Source links the public page and gives the date read; a rating also gives its score and the number of ratings behind it |
| Press | An article, broadcast, or podcast that covers the company or product | Source links the piece and gives its publication date |
| Award | A prize, ranking, or certification from a named body | Source links the award page and gives the year |
| Aggregate usage figure | A number across many customers, such as orders shipped or active users | Evidence states the count, the period, and the source system, and the owner confirms the figure may be published |
| Analyst | A report, ranking, or quote from an analyst firm | Source links the report and gives its date, and any permission the firm requires for quoting is on file |

## Rows

| ID | Type | Claim it supports | Evidence | Customer or source | Source | Status | Approved by, date | Review by |
|---|---|---|---|---|---|---|---|---|
| P1 | <type from the table above> | <message pillar or use case> | <result, quote, or rating, with figure, base, and period> | <a customer named only if published, otherwise a description such as "mid-size logistics company"; for a review, the site, never the reviewer's name> | <link and date, or the permission record> | Approved / Internal | <name, date> | <date to recheck> |

## Writing a row

- One result, quote, or rating per row, so a row can be approved or withdrawn on its own.
- Every figure carries its base and period ("cut weekly scheduling time from 6 hours to 2 across 40 managers over one quarter", not "67% faster"). A rating carries its count and date ("4.6 from 1,200 ratings, read on <date>").
- A customer is named only from a published source, using only the published facts. An Internal row describes the customer without naming them.
- Quotes attributed to a named person appear only in Approved Customer story rows, word for word from the published source. A review is credited to its site and date, never to the reviewer's name.
- No deal amounts, contract values, order records, or anything from a private conversation. Those belong in the local data store, not here.
- Other files cite proof by ID. When a row is withdrawn, change its Status to `Withdrawn` rather than deleting it, so the IDs that cite it can be found and fixed.
