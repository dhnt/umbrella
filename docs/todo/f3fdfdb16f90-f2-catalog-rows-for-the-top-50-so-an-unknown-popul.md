---
id: f3fdfdb16f90
kind: feature
title: 'F2: catalog rows for the top 50, so an unknown popular name resolves instead of failing'
seq: 893
status: todo
priority: p1
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:02.007763Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Problem: on a fresh host a popular name such as figma ends in command not found. Code inspected 2026-11-29 at bashy 41d2d05c: bashy commands schema has exec, script and download fields but no field naming an MCP server; bashy adapter maps common options (json, dry_run, fields) onto foreign commands and is not a catalog. Behaviour: one declarative row per popular name giving its route (MCP server address, managed CLI or skill address), effects and licence; the existing command-not-found recommender proposes the row; nothing is downloaded or connected until the person accepts. Data only, no per-vendor code; non-permissive tools are referenced, never vendored. Depends on F1 for the MCP route field. Verification: a table test over the 50 names from the comparison, each resolving to a row or to a recorded exclusion (Vercel by owner rule, Sequential Thinking as not needed). Not in MVP: rows beyond the top 50, automatic refresh from any ranking site.
