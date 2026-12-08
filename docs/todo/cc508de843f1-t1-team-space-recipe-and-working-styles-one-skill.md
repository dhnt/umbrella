---
id: cc508de843f1
kind: feature
title: 'T1 Team space recipe and working styles: one skill-script over existing verbs, four style presets, one runbook'
seq: 3772
status: done
priority: p1
labels:
    - shaping
created: 2026-12-06T17:48:42.695813Z
assignee: claude-opus5.5
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
closed: 2026-12-08T01:32:52.99173Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-803-master-execution-plan.md. Problem: forming a team takes separate verbs for circle, group, room, app share, scopes and autonomy; nothing composes them. Behavior: a Bash# skill-script in bashy examples/team-space composes the existing verbs. Leader side invites emails into a circle, adds them to a group named for the team, opens the room, registers a starter shaped app, shares it with the group and applies a style. Member side extends examples/onboard to accept and run mcp connect. Styles business, family, friends and classmates are YAML presets over edit and shape scopes, approver and autonomy. One kb runbook for any vendor agent, naming which vendor plans can add the connector. No engine change. Verification: the recipe forms a team in the sandbox with fake accounts for each style; T3 runs it.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves exchange and working together; first real use of requirement 8 (a way to change the commons). Two additions, both small. (1) The skill-script and the runbook use words as the official dhnt list defines them (circle, owner, member, shape, skill-script; 'Words with a precise meaning' in sentences.md of the dhnt repository), and where the recipe needs the person it uses the list's question forms (P1 to P4). (2) Added scope: this story introduces words the list does not define yet: team space, group, room, working style. Propose them for the list in the same delivery, by addition only; the upkeep steps are bump the list version, copy it to bashy cmd/bashy/testdata/dhnt-sentences.md, set dhntSentencesPinnedVersion. If the manager prefers, split that into its own p2 story; it should not hold the recipe.

## State on 2026-12-07

bashy `2ea02a99` and the commits after it (a codex worker), merged `de4c97ef`: `examples/team-space/team-space.bsh`, one Bash# skill-script over existing verbs (member invite, group add, meet open, app new, share add) with four style presets (business, family, friends, classmates), tests against a stand-in bashy, a kb page in the repository store, and four words added to the sentence list as version 0.10 (group, room, team space, working style). It stops before sharing when a style needs co-approvers, because no existing verb appoints parents or members as co-approvers; that policy goes to the owner as a question. It also added `onboard connect`, a member's connection probe. Not done: a run with real accounts, and the always-on default link (story T2).
