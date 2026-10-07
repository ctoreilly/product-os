# Jira integration

Jira and Confluence give the PM workflows the delivery side of the picture: the live backlog for triage, epic and story status for reporting, and a place to push approved epics and stories so nobody copies markdown into Jira by hand.

## Connecting it

- **claude.ai connector:** connect Atlassian under Settings, Connectors in claude.ai, then confirm in Claude Code with `/mcp`.
- **MCP server:** add Atlassian's remote MCP server with `claude mcp add`, per Atlassian's documentation, and authenticate with `/mcp`.

Every Jira and Confluence tool takes a `cloudId`, which can be the site URL (`<your-site>.atlassian.net`) or its UUID. `getAccessibleAtlassianResources` lists the sites the connection can see. Pass `contentFormat: "markdown"` and `responseContentFormat: "markdown"` so responses come back as markdown rather than raw document format.

## Workflows and status

Claude checks this table before calling any Jira tool. `DISABLED` means the step is skipped and the workflow uses its local fallback.

| Workflow | Section | Status |
|---|---|---|
| Backlog triage, live Jira query | [Read: backlog triage](#read-backlog-triage) | DISABLED |
| Project reporting, epic status pull | [Read: project reporting](#read-project-reporting) | DISABLED |
| PRD to artifacts, push epic and stories | [Write: artifact push](#write-artifact-push) | DISABLED |
| Discovery, related-ticket search | [Read: discovery search](#read-discovery-search) | DISABLED |

Read tools (`searchJiraIssuesUsingJql`, `getJiraIssue`, `searchConfluenceUsingCql`, `getConfluencePage` and similar) have no side effects. Write tools (`createJiraIssue`, `editJiraIssue`, `transitionJiraIssue`, `createIssueLink`, `addCommentToJiraIssue`, `createConfluencePage`, `updateConfluencePage`) need the owner's explicit approval each time.

### Read: backlog triage

**Workflow:** `PM/workflows/backlog-triage.md`, the step that fetches new ideas.

**When ENABLED:**
1. Read the last run date from the workflow's run state.
2. Query new and updated ideas:
   ```
   tool: searchJiraIssuesUsingJql
   jql: "project = <PROJECT_KEY> AND issuetype = <IDEA_TYPE> AND (created >= '<last_run>' OR updated >= '<last_run>')"
   fields: ["summary", "description", "status", "priority", "created", "updated", "labels", "reporter"]
   maxResults: 100
   ```
3. Drop IDs already processed, then classify as normal.

**Fallback when DISABLED:** read the CSV export in `$POS_DATA/corpora/backlog/`, as the workflow documents.

### Read: project reporting

**Workflow:** `PM/workflows/project-reporting.md`, the step that pulls delivery data.

**When ENABLED:**
1. For each active project with an epic key recorded in its `STATE.md`, fetch the epic with `getJiraIssue`.
2. Fetch its children with `searchJiraIssuesUsingJql` and `jql: "parent = <EPIC_KEY> ORDER BY status"`.
3. Calculate story completion and flag blockers.
4. Cross-check against `STATE.md` and report any disagreement.

**Fallback when DISABLED:** the step is skipped and the report uses only local `STATE.md` files.

### Write: artifact push

**Workflow:** `PM/workflows/prd-to-artifacts.md`, the handoff step.

**When ENABLED:**
1. The owner reviews and approves the markdown epic and stories. This checkpoint is always required.
2. Create the epic with `createJiraIssue`, `issueTypeName: "Epic"`, and the body from the approved epic file.
3. Create each story with `parent` set to the new epic key.
4. Link dependent stories with `createIssueLink`.
5. Record the created keys in `Projects/<slug>/STATE.md`.

**Fallback when DISABLED:** the epic and stories stay as markdown in `Projects/<slug>/artifacts/` and the owner enters them in Jira by hand.

### Read: discovery search

**Workflow:** `PM/workflows/discovery-synthesis.md`, after themes are drafted.

**When ENABLED:** for each theme, run `searchJiraIssuesUsingJql` with `jql: "text ~ '<theme keyword>' AND project = <PROJECT_KEY> ORDER BY created DESC"` and `maxResults: 10`, and note duplicates or related work in the synthesis.

**Fallback when DISABLED:** the synthesis draws only on local discovery inputs.

## Your setup

Filled in by setup when Jira is connected, or by the owner. Run `getJiraIssueTypeMetaWithFields` and `getIssueLinkTypes` once to confirm the issue types, required fields, and link types before switching on a write workflow.

| Setting | Value |
|---|---|
| Atlassian site (`cloudId`) | |
| Primary project key | |
| Epic issue type | |
| Story issue type | |
| Idea issue type (for backlog triage) | |
| Label for issues this system creates | |
| Required custom fields | |
| Link type for story dependencies | |
| Confluence space for product docs | |
| Confluence page for the non-functional requirements checklist | |
