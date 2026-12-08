---
id: 3501f5140a30
kind: bug
title: 'B10 Parity defect: with no outpost, an owner''s assistant cannot manage members, read profiles and cards, create a pairing code, or send a Shape request to the owner'
seq: 3829
status: todo
priority: p1
labels:
    - release
    - parity
created: 2026-12-08T08:05:46.182664Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

Web: members page (list, invite, set circle, remove), profile pages (own pages, visibility, a person's card), hosts page (pairing code), Shape button (suggest a refused wish to the owner). CLI verbs exist for all of them (member, profile show, paired-host invite, desktop request). Inviting sends email, so the tool should ask for approval the way the local member_invite tool does. Also: no tool lists pending profile-write approvals, so an assistant cannot find the one it is asked to settle. Rule (owner): every web UI operation has a CLI or MCP equivalent, and the person's primary interface is a vendor assistant over the hosted MCP gateway, including for an account with no outpost. Found by the 2026-12-08 parity sweep: on the gateway, every community tool needs a host; only desktop, apps, kb, next steps, own tasks and settling a profile-write approval work without one. Fix shape: gateway tools that act on the signed-in account directly, no host argument, same checks and errors as the web route. Acceptance with fakes: an account with no outpost does each operation from a fake OAuth assistant; rows added to bashy docs/ui-cli-parity.md with an MCP column. Hosted half ships on the release train. Plan: docs/sprint-813-master-execution-plan.md.
