---
id: "5683758602e9"
kind: bug
title: gateway cap for a read subcommand includes the verb's un-narrowed effects
seq: 3930
status: todo
priority: p2
labels:
    - gateway
    - security
created: 2026-12-10T04:36:43.460417Z
---

Found 2026-12-09 (Sprint 822, fe554cb1 e2e): 'bashy gateway run -- member ls' plans as allow with effects net,read, yet the run's cap is 'destroy,net,priv,pure,read,send,write'. gatewayPlan.run (internal/agentos/mcp_gateway_group.go) appends entry.Effects, the un-narrowed atlas entry, because yoke's Policy.Check sees un-narrowed effects. Each command is still checked against its own narrowed effects at the bashy start (S2), so current verbs stay safe. But anything a read subcommand spawns runs under a cap wider than the call needs. Tighten: cap = the group grant plus NarrowEffects(argv, entry) for the admitted call, and give the policy check the narrowed effects. Check with: gateway run -- member ls must carry a cap without destroy or priv.
