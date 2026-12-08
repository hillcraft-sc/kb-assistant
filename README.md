# kb-maker

A tool-neutral skill for writing **ServiceNow Knowledge Base (KB) articles** as paste-ready HTML
with inline CSS. Give your AI a topic or source material and it produces one self-contained HTML
fragment that survives ServiceNow's HTML sanitizer, with a table of contents, callouts, tables and
a consistent look.

It works with any AI: coding agents that read `AGENTS.md` or Agent Skills, GitHub Copilot, chat
UIs, and local LLMs.

## Why this exists

I wrote this to solve my own need: producing consistent KB articles in ServiceNow. What it really
produces is a single block of HTML with all CSS inline, so it may also work for other service desk
and knowledge base platforms that accept HTML in their article editors. I have only tested it on
ServiceNow. See [Caveats](#caveats).

## Example

You give the AI a prompt and some rough notes:

> Write a ServiceNow KB article from these notes. Audience: end users. Type: how-to.
>
> *Password self-service reset. You must have enrolled in MFA first. Steps: open the portal, click
> "Forgot password", enter your username, enter the code from your authenticator app, choose a new
> password, sign in. At least 14 characters, no reuse of the last 10. If you never enrolled in MFA,
> contact the service desk (I don't have the number). Account locks after 5 failed attempts and
> unlocks after 30 minutes.*

You get back one paste-ready HTML article with a title, a "how to use" box, a linked table of
contents, numbered steps, tables and "Back to contents" links. Anything your notes didn't say, such
as the portal URL and the phone number, shows as a visible `[ADD VALUE]` instead of an invented
answer.

- Full input: [examples/sample-notes.md](examples/sample-notes.md)
- The resulting article: [see it rendered](https://hillcraft-sc.github.io/kb-maker/examples/sample-article.html)
  ([source HTML](examples/sample-article.html)).

## Quick start (any chat AI or local model, 3 steps)

1. Open [dist/kb-assistant-prompt.md](dist/kb-assistant-prompt.md), click **Raw** (or the copy
   button), and copy everything. Paste it into your AI as the system prompt, custom instructions, or
   the first message.
2. Send your topic or source notes, plus the audience (technician or end user) and the article type
   (how-to, troubleshooting, FAQ, policy, release notes).
3. Copy the HTML the AI returns (without the code fence) and paste it into the ServiceNow article's
   source view. See [Publishing an article](#publishing-an-article).

Using a coding agent or Copilot instead? See the next section.

## What's in this repo

| Path | Purpose |
|---|---|
| `skills/kb-assistant/SKILL.md` | The standard: workflow, hard output rules, structure, style tokens, snippets, self-check. This is the single source of truth. |
| `AGENTS.md` | Short entry point for tools that read it (Copilot, Claude Code, Codex, Cursor and others). |
| `.github/agents/kb-assistant.agent.md` | Thin GitHub Copilot custom-agent adapter. |
| `.claude/skills/kb-assistant` | Symlink to the skill for Claude Code. |
| `dist/kb-assistant-prompt.md` | The skill as one pasteable system prompt, for tools with no skills loader. |
| `examples/` | A sample set of notes and the article they produce. |
| `.github/workflows/check-dist.yml` | CI check that `dist/` matches the skill. |
| `scripts/build-prompt.py` | Regenerates the `dist/` prompt from the skill (Python standard library only). |

## Use it in your tool

| Tool | How |
|---|---|
| Claude Code | Open the repo. The skill loads from `.claude/skills/`. Ask for a KB article. |
| GitHub Copilot (VS Code) | Select the **kb-assistant** custom agent in Chat. |
| Codex, Cursor, other `AGENTS.md` tools | Open the repo and ask. They read `AGENTS.md`, which points to the skill. |
| Local LLM (Ollama, LM Studio, Open WebUI) | Use `dist/kb-assistant-prompt.md` as the system prompt. Ollama: put it in a Modelfile `SYSTEM """..."""`. |
| ChatGPT, Gemini, other chat UIs | Paste `dist/kb-assistant-prompt.md` as the first message or custom instructions. |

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

Tested on ServiceNow **Zurich**. Other HTML-based knowledge bases may work, but they are
**untested**. If you try one, please open an issue to say what rendered and what didn't. Some rules
in the skill (such as avoiding `<details>` and the anchor-link table of contents) exist because of
ServiceNow's sanitizer and may not apply elsewhere.

Sanitizer behavior and portal themes vary by version and configuration. Fragment links
(`href="#id"`) may be intercepted in classic Service Portal, so the Contents block is written to
read as a plain outline on its own. Always preview in your instance.

## Contributing

Edit only `skills/kb-assistant/SKILL.md`. Never edit `dist/kb-assistant-prompt.md` by hand,
because it is generated from the skill. After any change to `SKILL.md`, run:

```sh
python3 scripts/build-prompt.py
```

and commit the updated `dist/` file with your change. A GitHub Action
(`.github/workflows/check-dist.yml`) rebuilds it on every push and pull request and fails if the
committed copy is out of date.

## License

MIT. See [LICENSE](LICENSE).
