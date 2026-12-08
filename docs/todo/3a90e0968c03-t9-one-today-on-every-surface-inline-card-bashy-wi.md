---
id: 3a90e0968c03
kind: feature
title: 'T9 one today on every surface: inline card, bashy window and form, terminal render; kb page and Bash# skill-script'
seq: 3844
status: done
priority: p0
created: 2026-12-08T14:51:33.692874Z
assignee: claude-opus5.5
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
closed: 2026-12-08T18:05:13.063617Z
closed_by: claude-opus5.5
---

TestRegisteredCommandUI also caught a test expectation issue on the dev box: the SDK adds server metadata and resultType and normalizes the typed output JSON. The regression test now checks the actual legacy envelope and compares the whole no-view result after refresh.

Bashy T9 rework: TestTodayAnswer failed in the Today CLI because answer dispatch was absent. TestMCPRegisteredCommandUI failed on the in-memory bashy MCP server because its command adapter omitted the declared view. A no-checkout bisect traced the separate Today tool and the MCP-only answer guard to fc9a985d. Register the CLI command view generically and validate against the current page in Today itself.
