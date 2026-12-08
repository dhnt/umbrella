---
id: 27ff891831d3
kind: doc
title: 'T4 Docs: chain of command shipped, member shaping shipped, team-space rows in the coverage table'
seq: 3775
status: done
priority: p3
labels:
    - docs
created: 2026-12-06T17:48:46.951552Z
assignee: claude-opus5.5
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
closed: 2026-12-08T01:33:39.924979Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-803-master-execution-plan.md. design-team-chain-of-command.md still says backlog, no code yet, though bashy team shipped in Sprint 791 (yoke pkg/team, TestTeamChainE2E). access-tiers.md still has a row saying shaping is owner-only though scoped members shape through the site MCP. Correct both status lines and add the team-space rows to the access-tiers coverage table. Verification: the two lines match the code named here.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Added scope, one line: when the chain-of-command status is corrected here, also correct the standing of requirement 5 in docs/design-dhnt-agent-community-requirements.md, which records it as 'designed and partly enabled' from what Sprint 807 saw.
