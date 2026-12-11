---
id: a2f0b4db6825
kind: feature
title: Already-paired outposts catch up to the canonical outpost scopes without a person (follow-up to the today push scope refusal)
seq: 3901
status: wontfix
priority: p1
labels:
    - hub
    - outpost
    - today
created: 2026-12-09T18:14:12.155732Z
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-09T19:33:13.00935Z
---

Follow-up to eae7633d. Today the hub catches an older outpost token up to its canonical outpost scope set only through the owner's Refresh scopes action on the Hosts page (account session); an outpost token is refused there by design. Under 'agents do the work', an already-paired outpost needs a path that needs no person's click: for example the outpost's credential renewal (Sprint 820 G5) asks for the canonical scopes for its own token, under the hub's existing rules (never wider than canonical, only the caller's own outpost token). Hosted half ships with the release train; public wire contract only in this repo.

## Closed, 2026-12-09 (sprint manager): superseded for public beta
The motivating failure was today push from an outpost paired the default way (pair once), whose host token holds only `host`. A cloudbox dev candidate (hosted train) makes the content write route admit that token, so no scope catch-up is needed for it. Outpost tokens of the older kind receive the canonical outpost scope set when they are issued, and content:write is in that set from 2026-12-09, so beta users (all paired after that) are not affected. What remains is the owner's own fleet tokens issued before 2026-12-09; the hub's Refresh scopes action covers them. Reopen if an agent-runnable catch-up is wanted for another scope.
