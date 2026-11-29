---
id: 4f0c1c347b5e
kind: feature
title: 'F3: prove the most-installed skills import by address through the existing admission gate'
seq: 894
status: todo
priority: p2
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:02.328301Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Problem: the popular skills (frontend-design, superpowers, code-review, grill-me and similar) are unavailable through bashy although they are mostly Markdown. Code inspected 2026-11-29 at bashy 41d2d05c: bashy skill add already accepts a folder, a skill record, an HTTP(S) site, a skill index or a SKILL.md URL behind a verified-admission gate, so this is a proof and repair story, not a new mechanism. Behaviour: import the ten most-installed skills and the skill parts of the five most-installed Claude plugins from their source repository addresses; fix only what the gate or the importer gets wrong; plugin hooks are ignored. Import from the source repository, not through a Vercel-run directory. Verification: an admission report per skill, a recorded licence per skill, and a short list of the ones refused with the reason. Not in MVP: rewriting any skill, a marketplace browser.
