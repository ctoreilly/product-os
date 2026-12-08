# [Project name]: spec

> **Approved by the owner:** [YYYY-MM-DD, or "not yet"]
> **Changed since approval:** [none, or the dated list of changes the owner approved]

<!--
How this file is made and used. Delete this comment block in the project copy.

- The structure follows GitHub's spec-kit spec template, and the way the file is made
  and used follows the Claude Code best-practices guidance: interview until the spec
  can be written, write SPEC.md, build in a fresh session from it, review the result
  against it. Two sections are additions: Inputs, because a session that misreads what
  an input is for builds the wrong thing, and Constraints, which the Anthropic Academy
  capture-intent lesson treats as part of intent.
- The spec says what and why. It never says how: methods, scripts, file layouts, the
  order of work, and where the first sample stops all go in a plan under plans/.
- Fill every section you can from the request, the repo, and Context/. Ask the owner
  only what is left, as short multiple-choice questions, a few at a time, until nothing
  a build session would have to guess remains.
- Anything still unresolved stays in Open questions as [NEEDS CLARIFICATION: ...].
  Never fill a gap with a plausible guess.
- A build session reads this file before anything else and works from it. When the work
  reveals the spec is wrong, stop, propose the change to the owner, and record it in the
  header once approved. Do not drift silently.
- Review of finished work checks it against this file, requirement by requirement and
  constraint by constraint.
-->

## What and why

[The objective in one or two sentences, quoting the owner's own words from the request where they exist. Then the problem it solves and why it matters now.]

## Users and scenarios

[Who uses the output and what they do with it. One short scenario per user: in what situation they open it, what they are trying to decide or do, and what they do next. Name the person or role, never "stakeholders".]

## Requirements

- **R1.** [One requirement, stated so anyone can check whether the output meets it.]
- **R2.** [...]

## Success criteria

- [How anyone can check the work is done: a test, an observable result, or a check the owner would make. Measurable where the work allows; where it does not, a concrete check a reviewer can apply without asking the owner.]

## Constraints

- **[System or rule]:** [A limit this work must respect, e.g. "CRM: reads only, never writes" or "Slack: nothing sent without the owner's yes". Name every system the work reads from or writes to. Rules the repo's hooks already enforce everywhere need no line here.]

## Out of scope

- [What this work deliberately does not do, including the tempting adjacent threads.]

## Inputs

| Input | What it is for | What it is not |
|---|---|---|
| [File, link, paste or example the owner gave] | [The role it plays in the work] | [e.g. "an example of the tone, not the scope"] |

## Open questions

- [NEEDS CLARIFICATION: ...]
