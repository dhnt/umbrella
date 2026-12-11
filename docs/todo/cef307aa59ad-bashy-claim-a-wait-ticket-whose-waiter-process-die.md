---
id: cef307aa59ad
kind: bug
title: 'bashy claim: a wait ticket whose waiter process died stays at the head of the queue as ''ready; awaiting acquisition'' and blocks every later waiter'
seq: 3539
status: todo
priority: p1
created: 2026-12-04T05:57:56.459867Z
---

Seen 2026-12-03 on the Windows test host during Sprints 781 and 782. 'bashy claim queue' showed three tickets from one session: position 1 'ready; awaiting acquisition' (its 'bashy claim ... --wait' process no longer existed), positions 2 and 3 'earlier conflicting ticket' with live waiter processes. The target was not held by anyone ('claim show' said not held) and the host was idle, yet both live waiters sat for 17 minutes and one then failed with 'bashy claim: lock held' after its --wait expired; each failed attempt cost a 15 minute build. 'bashy claim queue cancel TICKET' on the dead ticket let the next waiter acquire at once. Wanted: a ticket records its waiter's pid and start time, and the queue reaps a ticket whose waiter is gone before treating it as ahead of anyone (the same liveness check claims already use for a room); 'claim --wait' that times out says which ticket is ahead and that it looks dead, instead of 'lock held'. Also: waiters from one session identity for the same target should not conflict with themselves in a way that needs a manual cancel.
