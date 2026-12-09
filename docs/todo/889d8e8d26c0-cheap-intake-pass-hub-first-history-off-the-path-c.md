---
id: 889d8e8d26c0
kind: enhancement
title: Cheap intake pass (hub first, history off the path, concurrent seat waits) and chat send --wait
seq: 3888
status: todo
priority: p1
labels:
    - chat
    - cli
    - yoke
created: 2026-12-09T14:11:48.315024Z
---

Proposals P4 and P4b in docs/design-chat-responsiveness-no-satellite.md (rescoped 2026-12-09; the first premise was wrong).

Corrected facts: meet.DeliverFromBuffer is called by every intake pass (inbox, chat read), one local seat after another, each a wait of up to 25 s, after fetching every circle's history store; one `bashy inbox --peek` took 8 to 10 s on the dev box with nothing new. `inbox --wait` and `--watch` already exist (they watch local stores; hub posts are filed by the periodic rescan). `chat read` and `chat send` have no `--wait`. Pickup cadence is the owner's one minute (the today push job runs the intake pass).

Work:
1. Measure one intake pass: history store fetch, ownership checks, buffer waits.
2. P4b: take new posts from the hub first and return; fetch history stores off that path; wait on the seats concurrently. Target: an idle pass under 1 s.
3. P4: `chat send --wait SECS` shows a live reply in the same assistant turn, reusing the buffer wait.

Acceptance: an idle `inbox` and `chat read` under 1 s on a host with shared rooms; two fake seats, a reply to `chat send --wait 10` returns in the same call; GNU-style flag tests.
