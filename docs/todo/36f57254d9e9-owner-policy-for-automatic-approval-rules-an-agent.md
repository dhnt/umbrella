---
id: 36f57254d9e9
kind: feature
title: 'Owner policy for automatic approval: rules an agent''s decision is checked against (extra opening hours, price bargaining within a limit)'
seq: 3702
status: todo
priority: p2
labels:
    - showcase
    - approval
created: 2026-12-05T17:16:06.968707Z
---

Owner idea, 2026-12-05. Price bargaining could be a feature retailers want: a visitor asks for a better price, and the shop answers within a limit the owner set (for example up to 5 percent off) with no person involved. The same mechanism covers other routine requests, such as extra opening hours.

Gap today: automatic approval is a delegation. The owner names one agent to approve on their behalf and that agent decides; no rule is enforced. An agent can be told a rule in words, but nothing checks that it followed it.

What is asked: the owner states rules as data (YAML), each with a limit; a request inside the rules is approved under delegation and the decision records which rule allowed it; a request outside them goes to the owner. The check is code, not the agent's judgement. Show it on Riverside Bikes: Saturday hours allowed by rule, a 5 percent price request allowed, a 20 percent one sent to the owner.

Not started. Review and scope before any work; reuse the approval chain and delegation as they are. Related: Sprint 794 (visitor row), Sprint 795.

Owner, 2026-12-05 (second note): the shape of it is that customers bargain with a pricing agent the owner appoints. The agent talks to the customer and may agree a price; the limit the owner set is what the code checks, so the agent can negotiate freely but cannot agree anything outside it. Each shop names its own agent and limits.
