---
id: c40219d713d5
kind: feature
title: 'Starter app for the club or community organizer: events, RSVPs, members, announcements (bashy examples/club)'
seq: 3916
status: done
priority: p2
labels:
    - starter
created: 2026-12-09T21:51:39.219339Z
closed: 2026-12-09T22:23:13.81192Z
---

Owner, 2026-12-09: a running club, parents' group or small nonprofit. Events with capacity and RSVPs (members' agents RSVP for them), members, announcements, an optional 'dues paid in person' note. Reuse team-space membership and the storefront booking capacity pattern. Same pattern as examples/artisan and examples/storefront (owner, 2026-12-09): an independent standard-library Go module with content as data, an agent-readable JSON endpoint, a request API returning a dhnt.order/v1 receipt, a .bsh command in the binary with every web operation on the CLI (--passcode-stdin for MCP), and a cli_test.go that drives the real command through every verb. No online payment.
