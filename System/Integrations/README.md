# Integrations

One note per external service the system can use. Each note says what the service enables here, how to connect it in Claude Code, which workflows use it and whether each is switched on, and a short "Your setup" section the owner fills in with project keys, file links, or channels.

Claude reads the matching note before calling any tool for that service. A workflow marked `DISABLED`, or a note whose "Your setup" section is empty, means Claude skips that step and uses the local fallback the note describes. Switch on one workflow at a time, test it, then move to the next.

| Note | Service | What it enables | Required |
|---|---|---|---|
| `jira.md` | Jira and Confluence | Live backlog for triage, delivery status for reporting, pushing approved epics and stories | No |
| `figma.md` | Figma | Design context for prototypes, frame links in epics, design-system tokens, diagrams | No |
| `slack.md` | Slack | Drafting report and review summaries to channels, searching for customer feedback during discovery | No |
| `crm.md` | Your CRM | Account names for the customer-data guard, account context for discovery and messaging | No, optional |
| `call-recording.md` | Your call-recording tool | Transcripts in the local store for discovery and call summaries, via the call-sync module | No, optional |

## Setup writes these notes

When you connect a service during setup, Claude fills in that note's "Your setup" section with what it confirmed (the site, project key, file, or channel) and leaves every workflow `DISABLED` until you switch it on. The CRM and call-recording notes do not exist until you need them: setup creates `crm.md` when you connect a CRM, and `call-recording.md` when `transcript_sources` in `pos.config.json` lists a tool. Both follow the same shape as the three notes here.

- **CRM.** The one job that matters on day one is the account-name list the guard reads, built by `System/setup/build-account-names.py` from a CSV export or, for Salesforce, the `sf` CLI. A CRM connector in Claude Code adds read access for account context. Whatever it pulls is customer data, so it goes to `$POS_DATA/crm/` and never into the repo.
- **Call recording.** Transcripts are pulled by the call-sync module in the `pos` plugin, one sub-module per tool, into `$POS_DATA/corpora/<tool>/`. The note records which tool, where its credential is kept, and how far back to pull. The transcripts themselves never enter the repo.

## Connecting a service in Claude Code

There are two routes, and the note for each service says which one it supports.

- **A claude.ai connector.** Connect the service once in claude.ai under Settings, Connectors. Claude Code signed in with the same account sees the connector's tools.
- **An MCP server.** Add the vendor's MCP server with `claude mcp add`, following the vendor's documentation, then authenticate in a session with `/mcp`.

Either way, run `/mcp` in a session to confirm the server is connected and see its tool names, which change between connector versions.

## Safety rules that apply to every integration

- Read operations run when a workflow step that is switched on needs them.
- Write operations, such as creating an issue, editing a file, or posting a message, need the owner's explicit approval each time, whatever the workflow flag says.
- Messages are drafted, never sent directly, unless the owner says to send that specific message.
