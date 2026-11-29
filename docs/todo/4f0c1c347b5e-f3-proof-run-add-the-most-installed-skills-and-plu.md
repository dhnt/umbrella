---
id: 4f0c1c347b5e
kind: feature
title: 'F3: proof run, add the most-installed skills and plugins by address and repair what fails'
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

Problem: F2 is unproven until real repositories pass through it. Code inspected 2026-11-29 at bashy 41d2d05c: bashy skill add already accepts a folder, a skill record, an HTTP(S) site, a skill index or a SKILL.md URL behind a verified-admission gate, so the skill and plugin cases of F2 route to it and this story adds no mechanism. Behaviour: run the F2 add on the source repositories of the ten most-installed skills and the five most-installed Claude plugins (frontend-design, superpowers, code-review, context7, skill-creator and the rest of the comparison list); repair only what the detector, the gate or the importer gets wrong. Use the source repository address, never a Vercel-run directory. Depends on F2. Verification: an admission report and a recorded licence per repository, and a list of the ones refused with the reason. Not in MVP: rewriting any skill, a marketplace browser.
