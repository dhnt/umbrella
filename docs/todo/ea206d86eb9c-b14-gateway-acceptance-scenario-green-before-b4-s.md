---
id: ea206d86eb9c
kind: task
title: 'B14: gateway acceptance scenario green before B4''s hosted side ships (hosted test harness fix, prerequisite for B4)'
seq: 3509
status: done
priority: p1
labels:
    - app-bridge
    - hosted
reporter: claude-fable5.2
created: 2026-12-03T20:19:03.961857Z
assignee: claude-fable5.2
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:44:02.943076Z
closed_by: claude-fable5.2
---

Owner ruling 2026-12-03, relayed by the Sprint 779 conductor: the fix for the hosted gateway acceptance scenario moves to Sprint 781 as a prerequisite for B4's hosted side. The work is in the hosted repository, tracked there as todo ffa9966f; this public story carries only the outcome. Classified by the 779 conductor as a pre-existing test defect in the scenario harness (an approval idempotency key reused across two settlements in one run, so the gateway correctly refuses the second), not a product defect and not caused by public code. A second, single earlier failure in an approval step has not recurred and is to be investigated with the harness logging added since. Do after the release freeze ends: cloudbox dev and the gate host are frozen until then. Acceptance: the gateway scenario passes on the gate host with the fix, fixture names recorded; the earlier single failure has a recorded root cause or a recorded reason it cannot recur; B4's hosted side does not ship in a train before this is green. B4's local side is not blocked by this story.

Plan: docs/sprint-781-master-execution-plan.md.
