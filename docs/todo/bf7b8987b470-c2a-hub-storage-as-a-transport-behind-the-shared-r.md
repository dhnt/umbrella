---
id: bf7b8987b470
kind: feature
title: 'C2a: Hub storage as a transport behind the shared-room seam'
seq: 3618
status: done
priority: p0
labels:
    - comms
created: 2026-12-04T23:14:40.590692Z
weave: 2
assignee: codex-9b722181
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-04T23:29:52.775337Z
resolution: fixed
closed_by: codex-9b722181-b
---

Split from C2 (56bb6df1) so one worker has one reviewable change. Repository: yoke. Read docs/sprint-789-master-execution-plan.md from 'C0 findings' to the end first.

Build a storage transport for a shared meet room, beside the session relay, not replacing it:
- Outbound: when a shared room has a storage address, a post is written as one file rooms/<room-id>/msg/<message-id>.json (the post's universal id from Origin, with from, to, kind, at, body, room topic and roster as meet.SharedEvent needs) into a clone of that Git repository, committed and pushed; on a rejected push fetch, rebase once and push again. Reuse yoke/pkg/feed/sink_git.go; add a listing of files not yet seen.
- Inbound: on the inbox pass, inside yoke beside weave.DeliverRemoteMail so the three bashy inbox copies are not edited, pull each storage this host is configured for and hand every unseen file to meet.DeliverShared, which already files a post once by id. Keep a per-store cursor of what was seen.
- Intake check: file a message only when its named sender is seated in that room's roster; otherwise refuse and report, with the cause code.
- The local transcript.jsonl is unchanged and is never put in the store.
- For this story the storage address is given directly (room state field and a test hook); where the address comes from (circle card, group directory) is C2b.
- Every new error names the cause code and the fix an agent can run as written; exit non-zero; nothing dropped silently.

Acceptance (unit tests with a local bare Git repository as the store, two BASHY_HOME directories as two hosts): a post on host A appears once in host B's mirror room and once in B's inbox reading; a second pull adds nothing; two hosts posting at once both land with no conflict; a file whose sender is not seated is refused and reported; an unreachable or read-only store fails the send loudly with the local record kept; existing meet and bus tests unchanged.
