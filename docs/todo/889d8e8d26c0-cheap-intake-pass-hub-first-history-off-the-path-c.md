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

Corrected facts: meet.DeliverFromBuffer is called by every intake pass (inbox, chat read), one local seat after another, each a wait of up to 25 s, after fetching every circle's history store. `inbox --wait` and `--watch` already exist (they watch local stores; hub posts are filed by the periodic rescan). `chat read` and `chat send` have no `--wait`. Pickup cadence is the owner's one minute (the today push job runs the intake pass).

Measured 2026-12-09 (dev box, idle `inbox --peek`, three circle stores, warm, traced build of the inbox adapter):
- profile read 0.2-0.3 s
- each circle store git fetch 1.5-2.0 s, one after another: about 5 s
- hub buffer: no room seat pairs on this host, so no 25 s long poll ran; contact buffer read 0.3-0.4 s
- pass total 5.7-5.9 s of a 7.0-7.2 s run; the rest (about 1.4 s) is outside the pass (process start, session relay), not split yet

Done (yoke branch intake-concurrent-stores, 2b1c4717, not merged): the stores fetch at the same time, posts still file one at a time, failures in store order. Idle `inbox --peek` 7.1 s -> 3.9 s. Tests: TestSharedStoresFetchTogether (fails on sequential fetches), TestSharedStoreFilingIsSerial; pkg/meet and pkg/feed green, -race on the new tests.

Left:
1. Under 1 s needs the history fetch off the path (fetch only every N minutes, or in the background). Owner question: a post that reaches only the store (a sender without hub credentials) would then wait up to N minutes.
2. The ~1.4 s outside the pass: measure (session relay, process start).
3. Code reading: on a host with local room seats each seat pair does a 25 s long poll in a one-shot pass (inbox caps the pass at 20 s). Not seen here; measure on a host with room seats before changing.
4. P4: `chat send --wait SECS`.

Acceptance: an idle `inbox` and `chat read` under 1 s on a host with shared rooms; two fake seats, a reply to `chat send --wait 10` returns in the same call; GNU-style flag tests.
