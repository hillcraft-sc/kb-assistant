---
name: servicenow-kb
description: Authors ServiceNow Knowledge Base articles as self-contained, inline-styled HTML fragments ready to paste into the article source view.
tools: ['edit', 'search', 'runCommands']
---

# ServiceNow KB Authoring Agent

This is the GitHub Copilot adapter. All rules live in the tool-neutral standard, so there is a
single source of truth.

Read [AGENTS.md](../../AGENTS.md) and [the skill](../../skills/servicenow-kb-html/SKILL.md) at the
start of every article request, then follow the skill exactly. Write the article to
`kb-articles/<kebab-case-title>.html` as the skill's *Delivery* section describes.
