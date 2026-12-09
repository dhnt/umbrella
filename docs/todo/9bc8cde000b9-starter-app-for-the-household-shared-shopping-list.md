---
id: 9bc8cde000b9
kind: feature
title: 'Starter app for the household: shared shopping list, chores, family calendar and notes (bashy examples/household)'
seq: 3915
status: done
priority: p2
labels:
    - starter
created: 2026-12-09T21:51:38.771655Z
closed: 2026-12-09T22:23:12.444541Z
---

Owner, 2026-12-09: the group version of Today, for two or more people sharing a home (Today serves 1 and 2 owners, 12-08; family summaries, Sprint 816). The first test of a family shaping its own app together; reuse team-space membership. No money. Same pattern as examples/artisan and examples/storefront (owner, 2026-12-09): an independent standard-library Go module with content as data, an agent-readable JSON endpoint, a request API returning a dhnt.order/v1 receipt, a .bsh command in the binary with every web operation on the CLI (--passcode-stdin for MCP), and a cli_test.go that drives the real command through every verb. No online payment.
