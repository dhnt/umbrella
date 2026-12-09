---
id: 1c6b6614cb77
kind: feature
title: 'Starter app for the professional (personal brand): bashy examples/professional'
seq: 3914
status: done
priority: p1
labels:
    - starter
created: 2026-12-09T21:51:38.312059Z
closed: 2026-12-09T21:59:26.508166Z
---

Owner, 2026-12-09: the third starter of the influencer / personal brand / artisan trio. A consultant, freelancer, tutor or coach, hired for what they know. Content as data: summary, credentials, case studies, services with rates, weekly hours and slot length. Visitors and their agents read /pro.json, book a slot for a service, or send an inquiry with a brief, and get a receipt; the owner lists bookings and inquiries and confirms, declines or completes them. Same pattern as examples/artisan and examples/storefront (owner, 2026-12-09): an independent standard-library Go module with content as data, an agent-readable JSON endpoint, a request API returning a dhnt.order/v1 receipt, a .bsh command in the binary with every web operation on the CLI (--passcode-stdin for MCP), and a cli_test.go that drives the real command through every verb. No online payment. Built first of the three.
