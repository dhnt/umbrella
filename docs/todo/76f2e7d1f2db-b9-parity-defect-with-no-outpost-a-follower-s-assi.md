---
id: 76f2e7d1f2db
kind: bug
title: 'B9 Parity defect: with no outpost, a follower''s assistant cannot follow a feed, read it or mark it read'
seq: 3828
status: todo
priority: p0
labels:
    - release
    - parity
created: 2026-12-08T08:05:45.095864Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

The web feed pages do follow, unfollow, read and groups; the CLI has feed follow, unfollow, following and read. The blogger use case (A1) puts the audience on followers and feed, and followers use a vendor assistant, so this blocks that use case. Composing a post needs a device signing key and is the harder part: scope it separately if it does not fit. Rule (owner): every web UI operation has a CLI or MCP equivalent, and the person's primary interface is a vendor assistant over the hosted MCP gateway, including for an account with no outpost. Found by the 2026-12-08 parity sweep: on the gateway, every community tool needs a host; only desktop, apps, kb, next steps, own tasks and settling a profile-write approval work without one. Fix shape: gateway tools that act on the signed-in account directly, no host argument, same checks and errors as the web route. Acceptance with fakes: an account with no outpost does each operation from a fake OAuth assistant; rows added to bashy docs/ui-cli-parity.md with an MCP column. Hosted half ships on the release train. Plan: docs/sprint-813-master-execution-plan.md.
