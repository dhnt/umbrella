---
id: 6ff6d72ccf6c
kind: bug
title: 'circle-chat-e2e red on rc.50: chat and meet posts never reach the other owner (regression vs rc.49)'
seq: 4044
status: todo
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
