# Figma integration

Figma lets the prototype and handoff workflows start from the real design instead of a pasted screenshot: design context and screenshots for prototypes, deep links to frames in epics and stories, design tokens and components from the design system, and FigJam diagrams.

## Connecting it

- **claude.ai connector:** connect Figma under Settings, Connectors in claude.ai, then confirm in Claude Code with `/mcp`.
- **MCP server:** add Figma's MCP server with `claude mcp add`, per Figma's documentation, and authenticate with `/mcp`.

Figma tools take a `fileKey` and a `nodeId`, parsed from the URL:

- `figma.com/design/:fileKey/:fileName?node-id=:nodeId`: convert `-` to `:` in the node ID.
- `figma.com/design/:fileKey/branch/:branchKey/:fileName`: use the branch key as the file key.
- `figma.com/board/:fileKey/:fileName`: a FigJam board, read with `get_figjam`.

The Figma connector ships skills for complex operations, such as `figma-use`, which must load before any `use_figma` call. Claude loads them on demand.

## Workflows and status

Claude checks this table before calling any Figma tool. `DISABLED` means the step is skipped and the workflow works from whatever screenshots or descriptions the owner provides.

| Workflow | Section | Status |
|---|---|---|
| Prototype, pull design context | [Read: prototype input](#read-prototype-input) | DISABLED |
| Artifacts, link frames in epics and stories | [Read: artifact references](#read-artifact-references) | DISABLED |
| Design system, query tokens and components | [Read: design system](#read-design-system) | DISABLED |
| Diagrams, generate in FigJam | [Write: diagrams](#write-diagrams) | DISABLED |

Read tools (`get_design_context`, `get_screenshot`, `get_metadata`, `get_variable_defs`, `search_design_system`, `get_figjam`) have no side effects. Write tools (`use_figma`, `create_new_file`, `generate_diagram`, Code Connect mappings) need the owner's explicit approval each time.

### Read: prototype input

**Workflow:** `PM/workflows/prd-to-prototype.md`, when parsing the PRD and when building.

**When ENABLED:**
1. When the owner gives a Figma URL with a prototype request, parse the file key and node ID and call `get_design_context` with `clientLanguages: "html,css,javascript"`.
2. Treat the returned code as a reference, not output, and adapt it to the prototype's standalone HTML, CSS and JavaScript.
3. Call `get_screenshot` for further frames the owner points to while iterating.

Use `get_design_context` when building a screen, `get_screenshot` when a visual reference is enough, and `get_metadata` when the file's structure is needed to judge scope.

**Fallback when DISABLED:** the prototyper works from the PRD and any screenshots or descriptions the owner provides.

### Read: artifact references

**Workflow:** `PM/workflows/prd-to-artifacts.md`, when generating the epic.

**When ENABLED:** if the owner has given a Figma file, call `get_metadata` for page names and key frame IDs, and write deep links into the epic's references table and into each story that maps to a screen:

```
| Figma | [Screen name](https://figma.com/design/<fileKey>/...?node-id=<nodeId>) |
```

**Fallback when DISABLED:** the references table carries the URL the owner gave, unvalidated.

### Read: design system

Not tied to one workflow step. Use it when a prototype needs to match production.

**When ENABLED:** `search_design_system` finds existing components that fit what the prototype needs, and `get_variable_defs` returns the colour, spacing, and type tokens.

**Fallback when DISABLED:** prototypes use the design system in `Design/` or generic styling, and alignment with production is checked by hand.

### Write: diagrams

Not tied to one workflow step.

**When ENABLED:** `generate_diagram` draws an opportunity solution tree or a flow in FigJam, next to the design files.

**Fallback when DISABLED:** diagrams stay as Mermaid in markdown, as `PM/templates/OST.md` defines.

## Linking conventions

| Where | Format |
|---|---|
| `STATE.md` or PRD references | `Figma: [descriptive name](URL)` |
| Epic or story references table | `\| Figma \| [Frame or page name](URL) \|` |
| Prototype README | `Design source: [Figma link](URL)`, noting which frames were prototyped |

## Your setup

Filled in by setup when Figma is connected, or by the owner.

| Setting | Value |
|---|---|
| Primary design file | |
| Design system library file (if separate) | |
| Team or project the system may create files in | |
