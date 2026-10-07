# Backlog taxonomy

> Template. The `backlog-triage` skill reads this file to classify feature requests and to tag themes in call summaries. Until the tag sections below are filled, the skill has nothing to classify against and will say so. To draft it, give Claude an export of your feature request backlog (or 100 or more requests from it) and ask it to propose tags following "Defining your own tags" below, then review the proposal. Delete this note once the file is filled.

**Version:** <n.n, date>
**Tags:** <count>
**Scope:** <what this taxonomy classifies, for example every idea in the product feedback backlog and themes extracted from customer calls>
**Owner:** <who approves a change to the tag list>

## How classification works

Every request is classified on two dimensions, plus one exclusion rule.

1. **Problem tags (required).** One to three tags per request, never more than three. A tag names the problem the user is trying to solve, not the feature they asked for. A request for "a CSV export of shift swaps" is about getting data into another tool, so it is tagged for that problem, not for "CSV". When a request spans several problems, apply each relevant tag up to three. When two tags compete, choose the one whose definition most precisely matches the core pain.
2. **Product area (tracked alongside, not instead).** The part of the product the request touches. It is a separate field because the same problem shows up in several areas, and reading problems across areas is the point of the taxonomy. The skill records it where the input has it and does not infer it as a substitute for a problem tag.
3. **Exclusion rule.** A request whose status means it has been absorbed into another request is not tagged; its parent is. Name that status in "Input columns" below.

Tags are grouped into families. A family is a heading for reading and reporting; requests are tagged with tags, never with a family name.

## Input columns

The skill's bulk mode reads a CSV export from your backlog tool. Name the columns it should use:

| Field | Column name in your export |
|---|---|
| Issue key | <for example `Issue key`> |
| Summary | <for example `Summary`> |
| Description | <for example `Description`> |
| Status or phase | <the column holding the merged or duplicate status> |
| Excluded status value | <for example `Merged`> |
| Product area | <column name, or "none"> |

## Tag index

| Tag | Family |
|---|---|
| <tag> | <family> |

Keep this alphabetical. The skill uses it as the quick reference when the full definitions are not loaded.

## <Family name>

<One sentence: the kind of problem this family covers.>

### <Tag>

- **Definition:** <what problem this tag names, in one or two sentences>
- **Applies when:** <the test a classifier runs on a request to decide this tag fits>
- **Not when:** <the nearest neighbouring tag and how to tell them apart>
- **Example requests:** <two issue keys from your backlog that are clear cases>
- **Common product areas:** <where these requests usually land>

Repeat for every tag in the family, then repeat the family section for every family.

## Defining your own tags

A good taxonomy comes from your backlog, not from a product map. Build it this way:

1. **Sample.** Take 100 to 300 recent requests across all product areas. Fewer than 100 misses the long tail; a sample from one area produces area-shaped tags.
2. **Name the problem in each.** For each request, write one line naming the problem behind it, in the user's terms. Ignore the solution requested.
3. **Cluster.** Group lines that name the same problem. Each cluster is a candidate tag. Name it as a short noun phrase for the problem space (`Schedule conflicts`, `Data export`), never as a feature or a screen.
4. **Size the list.** Aim for 20 to 40 tags. Under 20 and tags are too broad to tell you anything; over 40 and two people will tag the same request differently. Merge any tag with fewer than three requests into its nearest neighbour, and split any tag holding more than a tenth of the sample.
5. **Group into families.** Five to nine families, each a stage of the user's work or a kind of need.
6. **Write the definitions.** Every tag gets all five fields above. "Not when" is the field that keeps tags apart; write it for every pair that gets confused.
7. **Test.** Have Claude tag 30 requests that were not in the sample, and tag the same 30 yourself. Where you disagree, the definition is unclear: fix it and retest. Ship when you agree on at least 25 of 30.
8. **Version it.** Change the version and date on every change to the tag list. Renaming or merging a tag means retagging the requests that carry it, or noting in the version line which tags were merged into which.

## Worked example

An invented team-scheduling product for operations managers might have a family like this:

### Coverage planning

Problems in deciding who works when, before the schedule is published.

### Schedule conflicts

- **Definition:** The manager cannot see or resolve clashes between shifts, time off, and availability before they cause a gap.
- **Applies when:** The request is about detecting, preventing, or resolving a clash in a schedule that has not yet run.
- **Not when:** The clash surfaces on the day as a no-show; that is `Absence handling`.
- **Example requests:** <two keys>
- **Common product areas:** Scheduler, Time off

A request reading "warn me when I assign someone who has approved leave" gets `Schedule conflicts`. A request reading "let me export the conflict report to a spreadsheet" gets `Schedule conflicts` and `Data export`, because the user has two problems: seeing the conflicts, and getting them into another tool.
