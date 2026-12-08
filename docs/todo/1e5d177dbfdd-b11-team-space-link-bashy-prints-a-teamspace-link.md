---
id: 1e5d177dbfdd
kind: bug
title: 'B11 Team space link: bashy prints a /teamspace link the hosted side does not serve'
seq: 3830
status: todo
priority: p1
labels:
    - release
    - parity
created: 2026-12-08T08:05:46.806348Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

**Purpose of the page (owner, 2026-12-08):** the hosted default pages (a person's page, the team space page) are the default and primary index into a full app hosted on a satellite or on a third-party hosting site. The team space page is that index for a group: it shows the group and its room and links to the group's shared app wherever it is hosted. It is not the app, and it does not grow app features; light shaping covers the index itself.

**Direction (owner, 2026-12-08):** the team space page is a simple single-page app served by dhnt. So the outcome is to serve it, not to stop printing the link. Still first: establish whether a page is already built and waiting on the release, so nothing is built twice. If it is missing, the minimum: one page for a group in the leader's circle showing the group, its room and its shared app, with the light shaping the hosted default pages allow. It ships on the release train.

profile show --group G --url prints the link (yoke pkg/social/profile_cmd.go); the sweep found the route only in the test fake. Sprint 803 listed the hosted route as a release-train item. Establish whether it is built and waiting or missing; then serve it or stop printing it. Root cause recorded before any fix. Rule (owner): every web UI operation has a CLI or MCP equivalent, and the person's primary interface is a vendor assistant over the hosted MCP gateway, including for an account with no outpost. Found by the 2026-12-08 parity sweep: on the gateway, every community tool needs a host; only desktop, apps, kb, next steps, own tasks and settling a profile-write approval work without one. Fix shape: gateway tools that act on the signed-in account directly, no host argument, same checks and errors as the web route. Acceptance with fakes: an account with no outpost does each operation from a fake OAuth assistant; rows added to bashy docs/ui-cli-parity.md with an MCP column. Hosted half ships on the release train. Plan: docs/sprint-813-master-execution-plan.md.
