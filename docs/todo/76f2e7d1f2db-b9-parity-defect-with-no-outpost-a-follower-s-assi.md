---
id: 76f2e7d1f2db
kind: bug
title: 'B9 Parity defect: with no outpost, a follower''s assistant cannot follow a feed, read it or mark it read'
seq: 3828
status: wontfix
priority: p0
labels:
    - release
    - parity
created: 2026-12-08T08:05:45.095864Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T08:39:30.751709Z
---

**Scope (owner, 2026-12-08):** Owner decision, 2026-12-08: full bashy tool support stays outpost-only. bashy's place is the person's own machine, where it can do every action locally; it does not compete with the always-on agents and workspaces the vendors provide. An online-only vendor assistant gets the community operations only. For this story that means follow, unfollow, following and read through the gateway. Posting to a feed with no outpost is not in scope through a hosted signer or a hosted bashy: the person publishes from the web compose page, or from an outpost.

**Option noted (owner's thought, 2026-12-08; not a decision):** the person's virtual space (trove, with the vault that already holds its layout) could serve an online or browser-only client. For posting, three candidates to weigh when this story is worked: the assistant drafts and the person publishes from the web compose page, which already signs in the browser; a signing key kept in the person's vault and used by a hosted signer; a hosted bashy over the person's trove, as planned in `docs/sprint-691-master-execution-plan.md`. The second and third let the hosted side sign as the person, which has to be squared with the rule that the hub holds relationship data only.

The web feed pages do follow, unfollow, read and groups; the CLI has feed follow, unfollow, following and read. The blogger use case (A1) puts the audience on followers and feed, and followers use a vendor assistant, so this blocks that use case. Composing a post needs a device signing key and is the harder part: scope it separately if it does not fit. Rule (owner): every web UI operation has a CLI or MCP equivalent, and the person's primary interface is a vendor assistant over the hosted MCP gateway, including for an account with no outpost. Found by the 2026-12-08 parity sweep: on the gateway, every community tool needs a host; only desktop, apps, kb, next steps, own tasks and settling a profile-write approval work without one. Fix shape: gateway tools that act on the signed-in account directly, no host argument, same checks and errors as the web route. Acceptance with fakes: an account with no outpost does each operation from a fake OAuth assistant; rows added to bashy docs/ui-cli-parity.md with an MCP column. Hosted half ships on the release train. Plan: docs/sprint-813-master-execution-plan.md.
