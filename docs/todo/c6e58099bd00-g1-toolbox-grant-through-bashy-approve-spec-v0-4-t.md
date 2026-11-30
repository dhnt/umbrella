---
id: c6e58099bd00
kind: feature
title: 'G1: toolbox grant through bashy approve (spec v0.4 T-03, T-18, T-19) and the two detection repairs from the A1 smoke'
seq: 907
status: todo
priority: p1
labels:
    - mcp
created: 2026-11-30T04:39:58.585653Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Owner ruling 2026-11-29: grant goes through bashy approve. Build to spec v0.4 (bashy examples/toolbox): toolbox grant NAME raises an argv approval (bashy approve request -- toolbox grant NAME, with effects; credentials risk when a secret is bound) and exits 6 with the id as approval; after bashy approve allow, the next toolbox grant records the grant; after deny it exits 1. Also repair two detection gaps found by the conductor smoke (A1 findings): (a) a skills collection repository (skills/<name>/SKILL.md, the Claude plugin marketplace convention .claude-plugin/marketplace.json) is detected as kind skill with one entry per skill; (b) a github.com .../blob/REF/PATH/SKILL.md URL is read as its raw file. Done when all 20 contract assertions PASS and offline Go tests cover (a) and (b) with local fixtures. Same commit rules and build brief as F1 (story b77105107fc9). Runs after F3 (same file).
