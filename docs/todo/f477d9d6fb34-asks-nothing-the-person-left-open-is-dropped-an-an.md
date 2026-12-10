---
id: f477d9d6fb34
kind: feature
title: 'Asks: nothing the person left open is dropped; an answer stays open until acted on'
seq: 4021
status: todo
priority: p2
labels:
    - ask
created: 2026-12-10T19:49:06.248117Z
---

Source: study of github.com/agentvivekkumar/dontbemichael, 2026-12-10 (docs/designs/card-lifecycle.md, ask-me-leftovers.md, owner-items-reach-ask-me.md, src/shared/cardGuards.ts in that repository).

What it does there: a question left unanswered, or answered "Not yet", becomes a leftover. The asker must decide one of dropped, settled, now or later, with a reason (and a time for later); undecided leftovers are shown to the manager every turn. One open ask per item, and duplicates fold into it. The person's answer reaches the agent as a request that stays open until the agent replies done; that rule followed six answered cards that stalled because the answer had been delivered as plain information. Their stated rule: no time limit on deciding, only on forgetting.

Why here: bashy ask and today are the person's only queue. docs/autonomy-design.md records that a decided request is dropped after one hour and that an unanswered one can be recorded as a denial on timeout.

First step: verify the gap before any build. Inspect yoke pkg/ask/approval.go (Raise, Decide, DecisionRetention, DenyUnanswered) and the today example in bashy: what happens to an answered ask whose asker never acted, and to an ask nobody answered.

Smallest change: one query that lists asks answered but not acted on and asks nobody answered, as data, so nothing leaves the queue unseen. What to do with each (drop, settle, ask again) is the project's or the person's policy; bashy requires no disposition and no fixed lifecycle.

Guideline (owner, 2026-12-10): rod, not fish. bashy offers this as small verbs and plain data a project may use, extend or ignore. It enforces no form, schema or workflow on any project. Every bashy feature and tool is self-contained, composable and optional: this one works alone, needs no other feature switched on, and nothing else depends on it.
