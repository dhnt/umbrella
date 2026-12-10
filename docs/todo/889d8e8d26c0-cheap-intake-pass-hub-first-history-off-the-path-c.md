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

Done (yoke branch intake-concurrent-stores, 0cd6d220, handed to the release manager for merge):
- 2b1c4717: stores fetch at the same time (5 s -> about 2 s).
- 75673944: a store refreshed within 50 s is read from its local copy; held or failed posts are still visited and reported every pass; the one-minute job still refreshes each minute.
- 0cd6d220: the one-shot pass read each local room seat with a 25 s long poll, one after another (any host seated in a circle room waited past inbox's 20 s limit). Now a plain read.
- Idle `inbox --peek` on the dev box: 7.0-7.2 s -> 2.3 s inside the window, about 5 s on the call that refreshes. Suites green: pkg/meet, pkg/weave, pkg/feed.

Where the remaining 2.3 s goes (traced, inside the window): profile read 0.22 s, contact buffer read 0.30 s, session relay 0.22 s (these three are independent network calls; run together about 0.3 s); message board, role topics and room list 0.34 s; reading every seated meet room (bashy inbox, local) 0.73 s; render about 0.25 s. The dev box also re-runs a failing ownership check for one store's posts on every pass (todo 6bbaaf5c).

Left:
1. Under 1 s: run the three network calls together; cut the 0.73 s room read in bashy's inbox snapshot.
2. P4: `chat send --wait SECS` (DeliverFromBuffer's long poll is the piece to reuse).

Acceptance: an idle `inbox` and `chat read` under 1 s on a host with shared rooms; two fake seats, a reply to `chat send --wait 10` returns in the same call; GNU-style flag tests.
