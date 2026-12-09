---
id: a2f0b4db6825
kind: feature
title: Already-paired outposts catch up to the canonical outpost scopes without a person (follow-up to the today push scope refusal)
seq: 3901
status: todo
priority: p1
labels:
    - hub
    - outpost
    - today
created: 2026-12-09T18:14:12.155732Z
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
---

Follow-up to eae7633d. Today the hub catches an older outpost token up to its canonical outpost scope set only through the owner's Refresh scopes action on the Hosts page (account session); an outpost token is refused there by design. Under 'agents do the work', an already-paired outpost needs a path that needs no person's click: for example the outpost's credential renewal (Sprint 820 G5) asks for the canonical scopes for its own token, under the hub's existing rules (never wider than canonical, only the caller's own outpost token). Hosted half ships with the release train; public wire contract only in this repo.
