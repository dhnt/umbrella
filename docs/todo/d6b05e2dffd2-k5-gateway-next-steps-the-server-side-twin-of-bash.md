---
id: d6b05e2dffd2
kind: task
title: 'K5: gateway next_steps, the server-side twin of bashy inventory. Once any assistant connects to https://ai.dhnt.io/mcp the gateway knows the account''s state, so it guides the agent setting the person up. Read-only MCP tool next_steps returns {have:[...], next:{step, why, how:[...], kb:<slug>, url}, later:[...]} from real state: account (connected), calling client (attribution, e.g. dots), hosts paired and online, satellites owned or attached, memberships, shared apps. Ladder: no host paired -> install bashy + pair this computer (how: ai.dhnt.io Hosts, Generate invite code; outpost register --code; kb start-here step 4); host offline -> start outpost; host but no satellite -> what a satellite adds (members, shared apps, always-on, rooms) + join/provision kb slugs; then shared apps and shaping. Hints without asking: the initialize instructions say to call next_steps when helping a person set up; an empty/partial result (hosts with no hosts) carries a one-line hint naming next_steps. Same step names, kb slugs and blocked semantics as bashy inventory (examples/inventory). No secrets or other accounts'' data; no actions (minting a pair code stays a separate, approved call). Tests: fake states for each ladder rung; the gateway-mvp fleet scenario still passes. Hosted repository; public wire contract (tool name, fields) recorded here. Plan docs/sprint-770-plan.md.'
seq: 3417
status: assigned
priority: p0
labels:
    - onboarding
    - gateway
created: 2026-12-01T17:40:14.165881Z
weave: 83
assignee: claude-fable5.2
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---

## Delivery note (conductor, 2026-12-01)

Hosted-repo work in a fresh private cloudbox worktree off `origin/dev` (sibling of the umbrella; never the
shared cloudbox checkout); push branch `s770-k5-next-steps` and report it. Find the gateway tool registry
(where `hosts`, `run`, `task` are defined and where `initialize` instructions are set) and add `next_steps`
there with the existing tool conventions (read-only effect, client attribution as for other tools). State
comes from the existing APIs (hosts, satellites, memberships, shared apps) scoped to the caller. Do not
touch `hub/internal/publicsite` (K1 is working there). Unit tests on the gate host (hub tests are
Linux-only; `ssh -n` to the gate host, Ubuntu-24.04 lane, as root); run the gateway-mvp fleet scenario only
if the gate host is free, otherwise say so.

## Default profile (owner 2026-12-01)

The default user is a consumer with one laptop. The ladder's NEXT stops at: assistant connected, this
laptop paired and online, the extension. Satellites, teams and shared apps with others go under `later`
("when you work with other people"), never as `next`.

## Profile 2 (owner 2026-12-01)

When the account already owns a satellite or is a member of one (the tech-savvy sharer: developer,
contractor, employee, the family's techie), `next` leads with circle actions instead of setup: invite
members, accept pending invitations, share an app or machine with the circle, the room. Setup items for the
person's own laptop still come first if missing.
