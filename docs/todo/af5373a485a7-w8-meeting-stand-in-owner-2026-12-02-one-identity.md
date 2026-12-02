---
id: af5373a485a7
kind: task
title: 'W8 Meeting stand-in (owner 2026-12-02): one identity outside, chain of command inside. Per person per meeting a response mode: off (the person answers), draft (default; the person''s assistant prepares the reply as a bashy form, the person edits or clicks Send), auto (the assistant answers on the person''s behalf inside a per-meeting budget), delegate (routed to an agent in the person''s chain of command, which follows its own mode). Others only ever see and address user-x; routing stays opaque. Guardrails: commitments (promises, dates, money, access) always come back to the person as a draft even in auto/delegate (V9 commitment gate, non-delegable list); auto-sent messages carry a one-bit disclosure (e.g. ''user-x (auto)''), draft messages the person sent carry none. Lives in examples/ over meet, the gateway room tools, D9 levels and the Sprint 773 chain and budgets; no core change unless a verb is missing. Sandbox e2e with fakes: one person in two meetings at once, one in auto and one in draft; a commitment in auto comes back as a draft; others see only user-x.'
seq: 3473
status: done
priority: p1
created: 2026-12-02T21:24:43.956446Z
assignee: codex-gpt6-astra
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T22:53:59.135014Z
closed_by: claude-opus5.5-s773
---

## Scope notes (conductor, 2026-12-02)

Base: bashy origin/main bd0023ec+ (the umbrella pin now matches; W1 runner, W2 links, W6 check/wish are there).
examples/ only; if `bashy meet` lacks a verb you need, file it as its own generic todo with `bashy todo add --sprint 0`
and use the narrowest adapter. Per-person per-meeting mode (off/draft/auto/delegate) is owner data in the person's
workflow copy or a sibling YAML, never in core. The "sandbox e2e with fakes" here means unit-level tests with fake
meet/gateway on PATH that run locally in minutes. No gate-host jobs (rc.45 window, Sprint 773 directive #3).
Trailers in one block: `Sprint: #773`, `Story: #3473`, `Story-ID: af5373a485a7`, `Agent: <you>`.
