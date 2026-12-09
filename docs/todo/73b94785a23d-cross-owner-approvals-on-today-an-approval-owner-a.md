---
id: 73b94785a23d
kind: feature
title: 'Cross-owner approvals on today: an approval owner A asks of owner B reaches B''s Needs you, B answers once, it leaves both pages'
seq: 3854
status: done
priority: p1
labels:
    - today
    - approval
    - two-owners
created: 2026-12-08T18:51:21.707623Z
assignee: claude-opus5.5
sprint: 816
sprint_id: 6986b26b-dd96-57e0-a10b-58a6609e2f36
sprint_title: 'today, wave 3: chat by intent, shopping, tasks on today'
closed: 2026-12-09T10:25:00.448558Z
closed_by: claude-opus5.5
---

Found 2026-12-08 by the Sprint 815 T11 acceptance (TestTodayAcceptance/two_owners_approval, bashy run #94 193cc4b0): approvals live in each machine's local queue (yoke 26e81456 local queue; 591e6ac6 caller-owned typed requests); there is no route to another owner's queue, so today cannot show A's request on B's page. Not a regression. Release 813/814/815 ships two-owner today via shared rooms (messages and replies) and lists this as a known limit. The removed subtest (in run #94's commit) is the acceptance for this story.
