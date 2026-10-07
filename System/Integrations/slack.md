# Slack integration

Slack lets finished work reach the people who need it without the owner retyping it: drafted summaries of reports, triage results and PRD reviews posted to the right channel, a search of internal channels for customer feedback during discovery, and canvases for async review.

## Connecting it

- **claude.ai connector:** connect Slack under Settings, Connectors in claude.ai, then confirm in Claude Code with `/mcp`.
- **MCP server:** add a Slack MCP server with `claude mcp add`, per its documentation, and authenticate with `/mcp`.

Messages use standard markdown and are limited to about 5,000 characters. Canvases use their own markdown flavour; check the canvas tool's description for the syntax before writing one.

## Drafts before sends

Every outbound message is created with `slack_send_message_draft` first, so the owner reviews it in Slack before anything posts. `slack_send_message` and `slack_schedule_message` run only when the owner says to send that specific message. Building or testing a Slack workflow is not approval to send. This holds whatever the status flags below say.

## Workflows and status

Claude checks this table before calling any Slack tool. `DISABLED` means the step is skipped and the output stays local.

| Use | Section | Status |
|---|---|---|
| Report distribution | [Write: report distribution](#write-report-distribution) | DISABLED |
| Triage highlights | [Write: triage highlights](#write-triage-highlights) | DISABLED |
| Review summary sharing | [Write: review sharing](#write-review-sharing) | DISABLED |
| Discovery input | [Read: discovery input](#read-discovery-input) | DISABLED |
| Async review canvases | [Write: canvases](#write-canvases) | DISABLED |

Read tools (`slack_search_public`, `slack_search_channels`, `slack_read_channel`, `slack_read_thread`, `slack_read_canvas`, `slack_read_user_profile`) have no side effects. `slack_search_public_and_private` reaches private channels and needs the owner's consent each time. Write tools need the owner's explicit approval each time.

### Write: report distribution

**Workflow:** `PM/workflows/project-reporting.md`, after the report is generated.

**When ENABLED:** once the owner approves the report, compose a summary from its executive summary and attention items, draft it to the reporting channel, and leave the send to the owner.

**Fallback when DISABLED:** the report stays as a local file.

### Write: triage highlights

**Workflow:** `PM/workflows/backlog-triage.md`, after the triage output is generated.

**When ENABLED:** once the owner approves, extract the top themes, recommendations, and items needing attention, and draft them to the triage channel.

**Fallback when DISABLED:** the triage output stays as a local file.

### Write: review sharing

**Workflow:** `PM/workflows/prd-review.md`, after the multi-perspective review.

**When ENABLED:** once the owner accepts the consolidated review, draft its verdict (proceed, revise, or hold), top risks, and key recommendations to the project's channel or the review channel.

**Fallback when DISABLED:** the review stays in `Projects/<slug>/reviews/`.

### Read: discovery input

**Workflow:** `PM/workflows/discovery-synthesis.md`, as a supplementary source.

**When ENABLED:** search the feedback channels for the topic, for example `slack_search_public` with `query: "<topic keywords> in:#<feedback-channel> after:<date 30 days ago>"`, and add relevant threads to the synthesis as evidence with links. Anything a customer said is still subject to `System/definitions.md`: it informs the synthesis as a pattern, de-attributed, and the raw thread never enters the repo.

**Fallback when DISABLED:** the synthesis draws only on files in `$POS_DATA/corpora/`.

### Write: canvases

Not tied to one workflow. Use it to share a PRD summary, a prototype review with links and screenshots, or a project brief for async feedback, created with `slack_create_canvas`.

A canvas created through the connector belongs to the owner's personal identity. If a scheduled Operation needs to update canvases in place, give it its own Slack bot with its token in the system keychain, and record that in the Operation's `RUNBOOK.md` rather than here.

**Fallback when DISABLED:** not used.

## Your setup

Filled in by setup when Slack is connected, or by the owner. `slack_search_channels` finds a channel's ID from its name.

| Purpose | Channel | Channel ID |
|---|---|---|
| Owner's Slack user ID | | |
| Portfolio and project reports | | |
| Backlog triage highlights | | |
| PRD review summaries | | |
| Customer feedback to search during discovery | | |
