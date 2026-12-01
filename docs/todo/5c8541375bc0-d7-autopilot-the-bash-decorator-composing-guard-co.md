---
id: 5c8541375bc0
kind: feature
title: 'D7: @autopilot - the Bash# decorator composing guard, confirm, timeout and a done-check'
seq: 3373
status: todo
priority: p2
labels:
    - bashy
    - bashsharp
    - autopilot
created: 2026-11-30T17:40:55.975192Z
---

After D6. One decorator, @autopilot(level: ..., effects: ..., budget: ..., until: ...), registered beside @guard and @confirm, that applies the D6 level and envelope to one function call; an absent decorator is identity; it composes with and never loosens an enclosing @guard, @contain or @limit. Listed in bashy inspect decorators and the decorators page. Acceptance: decorator tests for each level; a nested call cannot widen; the until check is judged after the body and a failing check invalidates the result; --what-if still describes without running. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #<the sprint that takes this up>, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Taken off Sprint 762 on 2026-11-30 (owner: descope to an MVP). Not cancelled: it stays an open item with no sprint, and nothing in it changed. The level is first delivered by the bashy autopilot level verb (D6), which needs no decorator and no change to the shell engine. Take this up once D6 is measured.
