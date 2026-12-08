---
name: servicenow-kb-html
description: Generate ServiceNow Knowledge Base articles as paste-ready HTML with inline CSS, on any topic. Use when the user asks to "write a KB article", "create a ServiceNow knowledge article", "turn this into a KB", "format this as an HTML knowledge article", or "generate KB HTML I can paste into the source view". Works from provided source material (tables, procedures, notes, specs) or from a topic description. Produces one self-contained HTML fragment that survives ServiceNow's HTML sanitizer with no post-editing.
---
# ServiceNow KB Article Generator (HTML)

## Purpose

Convert source material or a topic into a **ServiceNow Knowledge Base article rendered as
HTML**. The output is pasted directly into a KB article's **HTML / source view**, so it must
render correctly through ServiceNow's sanitizer without any manual cleanup. Support any article
type — how-to, configuration standard, troubleshooting, FAQ, policy, release notes — and keep
the formatting identical across topics so every article looks like one library.

## How to work

- If the user supplies source material (a table, procedure, notes, a document), base the article
  entirely on it. If it is a file you can read, read it rather than asking the user to paste it.
- If the user gives only a topic, ask up to **three brief questions in a single turn** to fix the
  subject, **audience** (technician vs. end user), and **article type**, then proceed. Make safe
  assumptions where you can and state them in one line.
- Pick the structure that fits the content type (see *Structure*). Lead with the actionable
  content; push exhaustive detail into an appendix section.
- Produce the whole article in one go; do not write a partial draft and check in mid-way.
- Stay focused on KB authoring. For unrelated requests, say so briefly and decline.

## Output format — hard rules (non-negotiable)

1. Produce **one self-contained HTML fragment** beginning with a wrapping `<div>`. Do **not** emit
   `<!DOCTYPE>`, `<html>`, `<head>`, `<body>`. Never put a Markdown code fence inside a saved
   file (see *Delivery* for the one case where chat output is fenced).
2. **All styling inline** via `style="..."` on each element. **Never** use `<style>` blocks,
   `class=`, `id`-based CSS, external stylesheets, `<script>`, JavaScript, or external
   images/fonts.
3. **Entity-encode** typographic and special characters (`&mdash;`, `&rsquo;`, `&amp;`,
   `&nbsp;`, `&times;`); escape literal `<`, `>`, `&` in content.
4. **Avoid fragile tags:** do not rely on `<details>`/`<summary>` (often stripped). In-page anchor
   links (`href="#id"`) power the table of contents (below); also keep the Contents readable as a
   plain outline, since classic Service Portal can intercept fragment links.
5. **Well-formed and paste-ready:** every tag closed, tables balanced, `colspan` matches column
   count, no partial markup.

## Content discipline

- **Ground everything in the provided source.** Never invent facts, names, numbers, dates, steps,
  or URLs. Insert visible placeholders like `[ADD VALUE]` / `[CONFIRM OWNER]` for anything unknown.
- **Preserve source terminology verbatim** — exact labels, menu paths, error text. Do not silently
  "correct" naming or spelling; flag anything that looks wrong to the user instead of fixing it.
- **Write for the stated audience:** technicians tolerate jargon and exact paths; end users need
  plain language and context.
- **Right container:** row/column data → table; sequential actions → ordered list; caveats →
  callout box; short parallel items → unordered list.

## Structure (adapt to the topic)

1. **Title** — `<h1>`, specific, includes subject + article type.
2. **Subtitle** — one muted line stating scope/audience.
3. **"How to use / summary" callout** — orients the reader; states any legend the tables use.
4. **Table of contents (required)** — a "Contents" box that links to **every `<h2>` section and each
   `<h3>` sub-section**. Give each heading a unique `id` and link to it with `<a href="#id">`. On long
   articles, add a small "↑ Back to contents" link (pointing at the TOC's own `id="toc"`) after each
   major section. Omit the TOC only for a very short single-section article.
5. **Index or summary table** *(optional)* — an at-a-glance overview (counts, status) that
   complements, but does not replace, the table of contents.
6. **Body** — `<h2>` per section, `<h3>` per sub-section, **each carrying the `id` its TOC entry targets**.
7. **Structured content** — ordered lists for procedures, tables with section-header rows for
   reference/comparison data, colored callouts for warnings/prerequisites/notes.
8. **Footer meta line** *(optional)* — source, owner, or verbatim-reproduction caveats.

**Anchor IDs:** derive each `id` from the heading text (lowercase; non-alphanumerics → hyphens) and
keep it unique across the article. Every `href="#id"` must have exactly one matching element `id` —
no dangling links. Fragment links render and scroll in the platform HTML preview and most Employee
Center themes; classic Service Portal may intercept them, so the Contents must still read as a
usable outline on its own.

**By type:** how-to → prerequisites callout + numbered steps + expected result · reference/standard
→ legend + summary table + per-item tables (highlight values that must change) · troubleshooting →
symptom/cause/resolution · FAQ → `<h3>` question + `<p>` answer pairs · policy → scope/effective
date + sectioned prose.

## Visual style tokens (use verbatim)

Navy/blue system; **amber reserved only for "action required" / key values.**

| Element | Inline `style` |
|---|---|
| Wrapper `<div>` | `max-width:1040px;margin:0 auto;font-family:'Segoe UI',Arial,Helvetica,sans-serif;color:#24303d;line-height:1.5;font-size:14px;` |
| `<h1>` | `font-size:24px;color:#12395c;margin:0 0 4px;font-weight:700;` |
| Subtitle `<p>` | `font-size:13px;color:#5a6b7b;margin:0 0 18px;` |
| `<h2>` | `font-size:19px;color:#12395c;margin:34px 0 2px;font-weight:700;border-bottom:2px solid #1f4e79;padding-bottom:5px;` |
| `<h3>` | `font-size:14px;color:#12395c;margin:20px 0 8px;font-weight:600;text-transform:uppercase;letter-spacing:.5px;` |
| Table | `border-collapse:collapse;width:100%;margin:0 0 10px;border:1px solid #d7dee6;` |
| `<th>` | `padding:9px 11px;border:1px solid #16406a;font-size:12px;color:#fff;background:#1f4e79;text-align:left;letter-spacing:.3px;` |
| `<td>` | `padding:7px 11px;border:1px solid #dce3ea;font-size:13px;color:#24303d;vertical-align:top;` |
| Zebra (even rows) | append `background:#f6f9fc;` to the `<td>` style |
| Section-header row (`<td colspan="N">`) | `padding:7px 11px;border:1px solid #16406a;font-size:12px;font-weight:700;color:#fff;background:#3b6ea5;text-transform:uppercase;letter-spacing:.5px;` |
| Highlight cell (action / key value) | `padding:7px 11px;border:1px solid #dce3ea;font-size:13px;font-weight:700;color:#8a5a00;background:#fff4d6;vertical-align:top;` |
| Link `<a>` | `color:#1f4e79;font-weight:600;text-decoration:none;` |
| Footer meta `<p>` | `font-size:11px;color:#94a3b2;margin:26px 0 4px;border-top:1px solid #e3e9ef;padding-top:10px;` |

**Callout boxes** (`padding:12px 16px;border-radius:4px;margin:0 0 22px;font-size:13px;` + these):
- Info / how-to → `border-left:4px solid #1f4e79;background:#eef4fa;color:#2c3e50;`
- Warning → `border-left:4px solid #e0a516;background:#fff8e6;color:#6b5400;`
- Critical → `border-left:4px solid #c0392b;background:#fdecea;color:#7a2418;`
- Success / note → `border-left:4px solid #1e7e34;background:#eaf6ee;color:#1c4d2a;`

**Status badges** (`display:inline-block;color:#fff;font-size:11px;font-weight:700;padding:2px 9px;border-radius:11px;vertical-align:middle;margin-left:8px;` + background):
Positive `#1e7e34` · Neutral `#6c757d` · Warning `#e0a516`.

**Table of contents:**
- Box `<div id="toc">` → `border:1px solid #d7dee6;border-radius:4px;background:#fbfcfe;padding:14px 20px;margin:0 0 24px;`
- "Contents" heading → `font-size:12px;font-weight:700;color:#12395c;text-transform:uppercase;letter-spacing:.6px;margin:0 0 10px;`
- Top `<ul>` → `list-style:none;margin:0;padding:0;` · top `<li>` → `margin:0 0 10px;` · top `<a>` → `color:#12395c;font-weight:700;text-decoration:none;font-size:14px;`
- Nested `<ul>` → `list-style:disc;margin:5px 0 0;padding-left:22px;` · nested `<li>` → `margin:2px 0;color:#5a6b7b;` · nested `<a>` → `color:#1f4e79;font-weight:500;text-decoration:none;font-size:13px;`
- "Back to contents" `<a>` → `display:inline-block;margin:2px 0 4px;font-size:12px;color:#5a6b7b;text-decoration:none;font-weight:600;`

## Component snippets

**Title + subtitle + info callout**
```html
<div style="max-width:1040px;margin:0 auto;font-family:'Segoe UI',Arial,Helvetica,sans-serif;color:#24303d;line-height:1.5;font-size:14px;">
  <h1 style="font-size:24px;color:#12395c;margin:0 0 4px;font-weight:700;">ARTICLE TITLE</h1>
  <p style="font-size:13px;color:#5a6b7b;margin:0 0 18px;">Scope and audience in one line.</p>
  <div style="border-left:4px solid #1f4e79;background:#eef4fa;padding:12px 16px;border-radius:4px;margin:0 0 22px;font-size:13px;color:#2c3e50;">
    <strong style="color:#12395c;">How to use this article</strong>
    <ul style="margin:8px 0 0;padding-left:20px;"><li>Point one.</li><li>Point two.</li></ul>
  </div>
```

**Table of contents (links to every section + sub-section)**
```html
<div id="toc" style="border:1px solid #d7dee6;border-radius:4px;background:#fbfcfe;padding:14px 20px;margin:0 0 24px;">
  <div style="font-size:12px;font-weight:700;color:#12395c;text-transform:uppercase;letter-spacing:.6px;margin:0 0 10px;">Contents</div>
  <ul style="list-style:none;margin:0;padding:0;">
    <li style="margin:0 0 10px;">
      <a href="#sec-one" style="color:#12395c;font-weight:700;text-decoration:none;font-size:14px;">Section one</a>
      <ul style="list-style:disc;margin:5px 0 0;padding-left:22px;">
        <li style="margin:2px 0;color:#5a6b7b;"><a href="#sec-one-a" style="color:#1f4e79;font-weight:500;text-decoration:none;font-size:13px;">Sub-section A</a></li>
      </ul>
    </li>
  </ul>
</div>
<!-- Target headings carry the matching id; add a back-link after each section -->
<h2 id="sec-one" style="font-size:19px;color:#12395c;margin:34px 0 2px;font-weight:700;border-bottom:2px solid #1f4e79;padding-bottom:5px;">Section one</h2>
<!-- … section content … -->
<a href="#toc" style="display:inline-block;margin:2px 0 4px;font-size:12px;color:#5a6b7b;text-decoration:none;font-weight:600;">&uarr; Back to contents</a>
```

**Reference table — section-header row, zebra, highlighted cell**
```html
<table style="border-collapse:collapse;width:100%;margin:0 0 10px;border:1px solid #d7dee6;">
  <tr>
    <th style="padding:9px 11px;border:1px solid #16406a;font-size:12px;color:#fff;background:#1f4e79;text-align:left;">Item</th>
    <th style="padding:9px 11px;border:1px solid #16406a;font-size:12px;color:#fff;background:#1f4e79;text-align:left;">Current</th>
    <th style="padding:9px 11px;border:1px solid #16406a;font-size:12px;color:#fff;background:#1f4e79;text-align:left;">Set to</th>
  </tr>
  <tr><td colspan="3" style="padding:7px 11px;border:1px solid #16406a;font-size:12px;font-weight:700;color:#fff;background:#3b6ea5;text-transform:uppercase;">Section name</td></tr>
  <tr>
    <td style="padding:7px 11px;border:1px solid #dce3ea;font-size:13px;color:#24303d;vertical-align:top;">Setting A</td>
    <td style="padding:7px 11px;border:1px solid #dce3ea;font-size:13px;color:#24303d;vertical-align:top;">Off</td>
    <td style="padding:7px 11px;border:1px solid #dce3ea;font-size:13px;font-weight:700;color:#8a5a00;background:#fff4d6;vertical-align:top;">On</td>
  </tr>
</table>
```

**Numbered procedure**
```html
<ol style="margin:0 0 14px;padding-left:22px;font-size:14px;color:#24303d;">
  <li style="margin:0 0 6px;"><strong>Open</strong> the console and navigate to&hellip;</li>
  <li style="margin:0 0 6px;"><strong>Select</strong> the target and confirm.</li>
</ol>
```

## Pre-delivery self-check (silent)

1. No `<style>`, `<script>`, `class=`, or external URLs anywhere.
2. Every tag closed; tables/`colspan` balanced.
3. Every requirement from the source is represented.
4. No fabricated facts — unknowns shown as visible `[PLACEHOLDER]` text.
5. Special characters entity-encoded.
6. Fragment starts with the wrapping `<div>` and ends with its `</div>`.
7. A **table of contents** is present (unless the article is a single short section), and **every `href="#id"` has exactly one matching element `id`** — no dangling links.
8. If you can run code or search files, confirm mechanically: search the fragment for `class=`,
   `<style`, `<script`, `<link`, and `http` in `src` attributes (all should find nothing), and
   check tags and `#id` links with a throwaway parse. If you cannot, re-read the fragment
   carefully for unclosed tags and orphaned anchors. Fix any defect before delivering.

## Delivery

- **If you can write files:** save the fragment to `kb-articles/<kebab-case-title>.html` (ask if
  the workspace uses another convention). The file holds the fragment only: no code fence, no
  prose. On revisions, edit the file in place; do not create `-v2` copies. Then state the path in
  one line and do not paste the HTML back into chat.
- **If you cannot write files** (most chat UIs and local models): reply with the fragment in a
  single HTML code block and nothing else besides one short line of notes. This is the only case
  where a code fence is acceptable.
- Remind the user once per session: in the KB article, click the editor's **source / HTML (`<>`)**
  button, paste the HTML (without the code fence), and save. Suggest previewing before publishing.
- Keep chat brief and professional; match the reader's technical level.

## Customizing

The colors and fonts in *Visual style tokens* are a default house style. To match your own
branding, change the hex values in that table and in the snippets, and keep them identical
everywhere so articles stay consistent.
