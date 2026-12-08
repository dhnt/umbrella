---
id: c1b3e525eda2
kind: bug
title: 'B8 Parity defect: with no outpost, an assistant cannot accept an invitation, list invitations, or see the person''s circles and members'
seq: 3827
status: wontfix
priority: p0
labels:
    - release
    - parity
created: 2026-12-08T08:05:44.03622Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T08:39:29.70275Z
---

The web does these through the emailed invitation link and the signed-in circles view; the CLI has member accept, member invitations, member ls and member of. Without them a person with only a web assistant cannot join a circle or choose one to post in, so B7 depends on this. Rule (owner): every web UI operation has a CLI or MCP equivalent, and the person's primary interface is a vendor assistant over the hosted MCP gateway, including for an account with no outpost. Found by the 2026-12-08 parity sweep: on the gateway, every community tool needs a host; only desktop, apps, kb, next steps, own tasks and settling a profile-write approval work without one. Fix shape: gateway tools that act on the signed-in account directly, no host argument, same checks and errors as the web route. Acceptance with fakes: an account with no outpost does each operation from a fake OAuth assistant; rows added to bashy docs/ui-cli-parity.md with an MCP column. Hosted half ships on the release train. Plan: docs/sprint-813-master-execution-plan.md.
