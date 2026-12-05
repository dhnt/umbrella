---
id: e800b8e588de
kind: task
title: 'R6i: director pass entry checked first, live steward seat only, and answering as a separate switch (off by default)'
seq: 3658
status: done
priority: p1
created: 2026-12-05T06:27:55.077729Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T06:48:09.035568Z
closed_by: claude-opus5.5
---

Specification first; the code follows it. Base: yoke origin/s794-r6h (d71c47ec); bashy origin/s794-r6g (08a8989c) only if the verb's wiring needs it. Change only pkg/meet (director.go and its tests); nothing in pkg/ask, pkg/team or pkg/principal.

A. Two switches in the director configuration, set with the director verb (and its same-named MCP tool):
- dispatch: read the seat's inbox and start the seat's harness, with the start cap and the harness time limit. On when the seat is configured.
- answering: decide or answer a harness's request with the model under the owner's delegation. A separate setting, OFF by default.
With answering off, every request a harness raises is forwarded up the chain unchanged with a note, and no model call is ever made.

B. Who the caller is. At the entry of the pass (the director-pass verb, DirectorInboxPass, dispatchContactDirector), BEFORE any director record, cursor move, harness start, forward or model call: the calling process must be the agent that holds the seat's LIVE steward seat (the role store's live holder), and that name must equal the director's configured identity. Never use the holder recorded on a request. If the steward seat is vacant or held by someone else, or the configured identity is empty or different: refuse with [not-steward], non-zero, with cause and fix; nothing recorded, no cursor move, nothing started, forwarded or climbed, zero model calls.

C. All-or-nothing. Before acting on any pending request in a pass, check every one of them; one refusal means none was acted on.

D. The table (one table-driven test; extend the existing 60-row table with an answering column):
Pass entry, callers S (live steward holder = configured identity), A (another agent), N (no agent identity), V (S's name but the steward seat vacant or held by another):
1. A, N or V, any message (member, non-member, none), any state (normal, cap reached, harness timeout, harness error, zero new needs): REFUSED [not-steward] | no record | no cursor move | no harness start | 0 model calls.
2. S, member message, normal: harness started | 'started' record | cursor advances | 0 model calls.
3. S, non-member message: ignored | 'ignored-non-member' record | cursor advances | 0.
4. S, member message, cap reached: not started, non-zero [start-cap-reached] | record | 0.
5. S, harness timeout or error: [harness-timeout] or failure | record | cursor not advanced on error | 0.
Requests raised by the harness, caller S: with answering OFF every row is FORWARDED with a note, climbs, 0 model calls; with answering ON the existing 60 rows apply unchanged.
The test asserts, per row: the error cause, the director record file (absent or its fields), the cursor, harness starts, the request's link before and after, and model_calls.

Commit in yoke (and bashy only if needed); do not push; do not touch umbrella pins or kb. Go only.
