---
id: ce1562aa9a52
kind: feature
title: 'V5: bashy-shapeware agent skill + plugin manifest and a connect-any-vendor runbook'
seq: 3394
status: assigned
priority: p2
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:02:13.586735Z
weave: 68
assignee: genie-glm-5.3
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
---

Problem: a user of any vendor agentic UI has no single, portable way to discover and connect bashy shapeware. Agent Skills (open standard) and Agent Plugins 1.0 (skills + MCP server packaging) are supported across vendors.
Scope: one bashy-shapeware skill (skill.md: what shaping is, the typed shape_* tools, wish -> preview -> approve -> undo) and an Agent Plugins manifest pointing at the gateway MCP URL, served from the existing agent-ready /.well-known/agent-skills/ index. A kb runbook plus a Bash# skill-script that prints the per-vendor connect checklist (from docs/client-setup-*.md) and runs a round-trip probe (discovery, 401 challenge, tools/list with a token). Directory submissions (Claude connectors, ChatGPT apps, Google Connected Console) are outward-facing: each one only on explicit owner approval, not part of this story.
Acceptance: the skill and manifest validate against the published schemas; the probe passes against a fleet-mirror gateway; the kb page teaches the verbs.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host, live vendor checks are operator/train items. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.
