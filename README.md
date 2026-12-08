# kb-maker

A tool-neutral skill for writing **ServiceNow Knowledge Base (KB) articles** as paste-ready HTML
with inline CSS. Give your AI a topic or source material and it produces one self-contained HTML
fragment that survives ServiceNow's HTML sanitizer, with a table of contents, callouts, tables and
a consistent look.

It works with any AI: coding agents that read `AGENTS.md` or Agent Skills, GitHub Copilot, chat
UIs, and local LLMs.

## What's in this repo

| Path | Purpose |
|---|---|
| `skills/servicenow-kb-html/SKILL.md` | The standard: workflow, hard output rules, structure, style tokens, snippets, self-check. This is the single source of truth. |
| `AGENTS.md` | Short entry point for tools that read it (Copilot, Claude Code, Codex, Cursor and others). |
| `.github/agents/KB Assistant.agent.md` | Thin GitHub Copilot custom-agent adapter. |
| `.claude/skills/servicenow-kb-html` | Symlink to the skill for Claude Code. |
| `dist/servicenow-kb-prompt.md` | The skill as one pasteable system prompt, for tools with no skills loader. |
| `scripts/build-prompt.py` | Regenerates the `dist/` prompt from the skill (Python standard library only). |

## Use it in your tool

| Tool | How |
|---|---|
| Claude Code | Open the repo. The skill loads from `.claude/skills/`. Ask for a KB article. |
| GitHub Copilot (VS Code) | Select the **servicenow-kb** custom agent in Chat. |
| Codex, Cursor, other `AGENTS.md` tools | Open the repo and ask. They read `AGENTS.md`, which points to the skill. |
| Local LLM (Ollama, LM Studio, Open WebUI) | Use `dist/servicenow-kb-prompt.md` as the system prompt. Ollama: put it in a Modelfile `SYSTEM """..."""`. |
| ChatGPT, Gemini, other chat UIs | Paste `dist/servicenow-kb-prompt.md` as the first message or custom instructions. |

Tools that can write files save to `kb-articles/<kebab-title>.html`. Chat-only tools reply with
the HTML in a single code block, so paste it without the fence.

Small local models (under about 7B parameters) may struggle to keep every rule. Use a larger model
if the output has unclosed tags, `class=` attributes or dangling `#id` links, and run the checks
below yourself.

## Publishing an article

1. Give the AI a topic, or better, source material (notes, a procedure, a table). Say who it is
   for (technician or end user) and the article type (how-to, troubleshooting, FAQ, policy,
   release notes). With only a topic it asks up to three questions first.
2. Review the output. Anything not in your source shows as a visible `[ADD VALUE]` placeholder.
3. In ServiceNow, open the KB article, click the editor's source / HTML (`<>`) button, paste the
   HTML, save, and preview.

## Article format

Every article is a single `<div>` fragment with all styling inline: no `<style>` blocks, `class`
attributes, external stylesheets, scripts or external images. Plain `id` attributes are used as
anchors for the table of contents. The skill's colors are a default style. Change the hex values in
`SKILL.md` to match your branding, then run `python3 scripts/build-prompt.py`.

Quick mechanical check of any generated file:

```sh
grep -nE 'class=|<style|<script|<link|src="http' kb-articles/your-article.html   # expect no output
```

## Caveats

ServiceNow sanitizer behavior and portal themes vary by version and configuration. Fragment links
(`href="#id"`) may be intercepted in classic Service Portal, so the Contents block is written to
read as a plain outline on its own. Always preview in your instance.

## License

MIT. See [LICENSE](LICENSE).
