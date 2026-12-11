---
id: 6ff6d72ccf6c
kind: bug
title: 'circle-chat-e2e red on rc.50: chat and meet posts never reach the other owner (regression vs rc.49)'
seq: 4044
status: done
priority: p0
labels:
    - chat
    - meet
    - regression
    - rc50
created: 2026-12-11T01:22:11.922751Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
---

Sprint 832 S7 on the promoted v1.0.0-rc.50 (bashy dda01aeb, yoke fe9fafeb), gate host, test user, image localhost/s7-e2e-base:rc49, fakes only: tests/circle-chat-e2e FAILS 26 cases, e.g. direct_chat_once_and_reply ('expected B's inbox to contain "circle direct hello" 1 time(s), got 0'), shared_meet_once (owner b: 'no meeting matches 2026-12-10-circle-gate-board-...'), failed_send_retry_and_repeat, every git_chat/git_meet P2/P3 row, late_joiner, unseated_sender_refused. Control in the same venue with rc.49 (bashy 92fb232f, yoke 131464e7, umbrella-shaped tree): circle-chat PASS (383 s). Regression between rc.49 and rc.50. Evidence: /srv/s832-s7/circlechat.log (rc.50), /srv/s832-s7/ctl49c-circlechat.log (rc.49 control). Suspects in yoke 131464e7..fe9fafeb (meet intake): 75673944 'feed, meet: read a store refreshed within 50 s from the local copy' (a reader right after a send would get a stale local copy), 0cd6d220 'meet: the one-shot intake pass reads each seat without waiting', 2b1c4717 'meet: fetch circle stores together in the intake pass'; less likely d051150f (only the 404 peer-board path). Next: bisect yoke between the pins with the circle-chat gate on the gate host, root cause, fix with the failing case as the regression test; then rc.51.

## Root cause (2026-12-10, Sprint 832)

Classification: product defect in yoke `pkg/meet` intake.

First bad range: yoke 131464e7..0cd6d220. Bisect on the gate host used bashy at its own yoke-bump commits. bashy 3f360502 has its adapters on yoke 131464e7 and PASSES. bashy 0a8137f7 is the first point with yoke 0cd6d220 in both go.mod and the adapter module `bashy/yoke/go.mod`. The commits in that range that touch intake are 2b1c4717 (fetch stores together), 75673944 (store fetch window) and 0cd6d220 (one-shot seat reads without a long poll). The failure mechanism is 75673944, by code analysis. The skipped E2/F2 points would have split the range further.

Mechanism: 75673944 lets an intake pass skip the store fetch when this host refreshed the store within 50 s (`feed.VisitStoreFilesWithin`). It reads the local clone or listing instead, on the premise that new posts arrive through the hub buffer. The circle-chat fixture hub serves no buffer (`/api/v1/chat/circles/` is 404 until `/fixture/buffer/on`). So A's contact post and the board invite live only in A's circle store. B's previous `inbox --peek` had refreshed that store seconds earlier, so B's next peek read the stale local copy and saw 0 posts. This is what failed direct_chat_once_and_reply, shared_meet_once and the git matrix P2/P3 rows. The in-process buffer-absence mark could not help: each CLI call is a new process. 0cd6d220 makes the seat reads one-shot, so a read never waits for a pending post. The starter-gate harness_question send-then-peek row has the same shape.

Fix (yoke main): 5f28e30d + 218f93fc (cherry-picks of bcd10bff + d64bcf5e). The store fetch window now applies only with positive evidence that posts reach this host through the hub buffer. That evidence is an on-disk stamp of the last intake whose buffer reads all succeeded, younger than 2 min. No hub credential, a hub without a buffer, a failed or unreachable buffer read, or a pass with any buffer failure drops the stamp, and every read then fetches the stores. The absence mark stays in memory only.

Regression tests (pkg/meet):
- TestSendThenOneImmediatePeekSeesThePost runs four cases with the real 50 s window: no hub credential, a hub without a buffer, an unreachable hub, and a hub with a buffer. On the gate host it FAILS all four on rc.50 yoke fe9fafeb ("immediate read after a send delivered 0") and PASSES on the fix.
- TestStoreFetchWindowNeedsARecentBufferRead.
- pkg/meet and pkg/feed are green at the fix on the gate host.

Evidence (gate host, test user, image localhost/s7-e2e-base:rc49; outpost c52662e8 in every run, including the passing rc.49 control):
- G: bashy 38f423ec + yoke 218f93fc, replaced in both bashy and its adapter module. build, setup, two_host_relay, missing_storage_repair, direct_chat_once_and_reply and shared_meet_once all PASS.
- H (control): bashy 38f423ec + yoke 9bd09068, i.e. main just before the fix. direct_chat_once_and_reply and shared_meet_once FAIL, same shape as rc.50.
- An earlier full run (ccfix3) was not a test of the fix. The gate builds the chat/inbox/meet CLI adapters from the separate `bashy/yoke` module, which kept yoke fe9fafeb; only the bashy binary had the replace.
- Final: the rc.51 candidate bashy be342b93 as built, with no replaces. yoke 218f93fc is pinned in go.mod and in the adapter module, outpost is c52662e8, and the dag is the shipped one: tests/circle-chat-e2e PASS, 43 cases, 0 failures, 707 s of test time (rc.49 control: 383 s). The run takes longer than the rc.49 control because, without a buffer, every read fetches the stores. Logs on the gate host: /srv/s832-s7/rc51cc.log and rc51cc-evidence.json; bisect points in /srv/s832-s7/bisect.out and bs-{C,G,H}.log.
