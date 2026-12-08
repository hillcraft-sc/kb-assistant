#!/usr/bin/env python3
"""Build a single pasteable system prompt from the skill, for tools with no skills loader
(local LLMs, chat UIs). Usage: python3 scripts/build-prompt.py"""
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
skill = (root / "skills/servicenow-kb-html/SKILL.md").read_text(encoding="utf-8")
body = re.sub(r"\A---\n.*?\n---\n", "", skill, count=1, flags=re.S).strip()

header = (
    "You are a ServiceNow Knowledge Base article author. Follow the standard below exactly "
    "whenever the user asks for a KB article. You cannot write files: reply with the HTML "
    "fragment in a single HTML code block, as the Delivery section describes.\n\n"
)
out = root / "dist/servicenow-kb-prompt.md"
out.parent.mkdir(exist_ok=True)
out.write_text(header + body + "\n", encoding="utf-8")
print(f"wrote {out.relative_to(root)} ({out.stat().st_size} bytes)")
