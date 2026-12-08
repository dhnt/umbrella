---
id: 290561bce79c
kind: task
title: chat read exits 1 for an old held post in another circle's store (minimal-envelope-held for an unknown room); a held post should be reported, not fail the read
seq: 3788
status: done
priority: p1
created: 2026-12-07T01:00:47.251474Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T01:30:28.674146Z
closed_by: claude-opus5.5
---

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Reprioritised to p1 and given a body; it had neither. This is live on the dev box: on 2026-12-07 bashy chat read exits 1 with a minimal-envelope-held line for post s795-live-427cb194 in room s795-live-smoke ('the room is not known here or the sender is not on its roster'). bashy chat read is sentence T8 of the official dhnt list, taught to agents of every vendor, and it passes in the test suite only because the throwaway home has no such post. bashy inbox --peek on the same host exits 0 and reports the same held post, so the two verbs disagree. Expected: a held post is reported with its cause and next step and the read still exits 0 when everything readable was read; exit non-zero only when the read itself failed. Acceptance: a test with a store that holds one post for an unknown room: chat read prints the readable posts, reports the held one once with the fix, exits 0. Serves requirement 3 (reach).

## Fixed on 2026-12-07

Root cause: shared storage intake returned the hold as a visitor error to keep an unverified post pending; the store visitor joined that refusal with real read failures, and chat read returned the joined error after rendering, so a successful read exited 1. Inbox renders delivery errors as warnings and keeps its exit status, which is why the two disagreed. Intake now records the refusal as a hold; chat read reports it once with its fix and exits 0 when everything readable was read. yoke `b1dd3c07` (a codex worker, read and merged by the manager); pinned in bashy `main`. Test: `TestChatReadReportsPendingStorePost`. Not checked on the dev box's installed bashy, which is not updated.

## After acceptance, 2026-12-07 (Sprint 804 manager)

The 804 manager accepted this story after running only its new test. The full `pkg/meet` gate later showed `TestGitIntakeAcceptsMinimalEnvelopeForKnownRoomAndHoldsUnknown` red since `b1dd3c07`, found by bisecting (it passes at `b1dd3c07~1`). The behaviour change is intended: a hold is now recorded in `intake.Held`, not returned as an error. That test still required the error. It was updated to assert the hold, with its cause and fix, in yoke `98a1cff0`. Lesson for this manager: run the whole touched package before accepting, not only the story's own test.
