---
id: 95ec16e5a710
kind: feature
title: 'C2c: bashy chat send, read and list to a contact over hub storage'
seq: 3622
<<<<<<< HEAD
status: done
=======
status: todo
>>>>>>> origin/main
priority: p0
labels:
    - comms
created: 2026-12-04T23:57:41.462017Z
<<<<<<< HEAD
assignee: codex-9b722181
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-05T00:25:11.792125Z
closed_by: claude-fable5.2
=======
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
>>>>>>> origin/main
---

This story carries the build of C2 (56bb6df15f23). It exists because `bashy sprint assign` refuses C2 itself: that story file is present in two todo stores the sprint tracks (the shared checkout and the worker clone), and there is no verb to untrack one. Nothing is added to C2's scope. When this story is accepted, C2 is closed with it. Read docs/sprint-789-master-execution-plan.md from 'Owner decisions and rescope' to the end first; the later sections hold.

## What is there, what this story does

Already on branch s789: C1 (yoke 234d247e, bashy 10763568) resolves a contact and `bashy chat send` reaches a known contact but stops at a route error; C2a (yoke 447785c9) moves a shared room's posts through Git storage; C2b (yoke 003d90f5, bashy 3cc6fddf) reads a circle's storage address from the circle's contact card (`bashy profile storage set|verify`, the same as MCP tools, two repair skill-scripts, a kb page).

Build, in yoke and bashy, on branch s789-<story> from the workspace heads:
1. `bashy chat send NAME TEXT` to a contact succeeds: open or reuse the shared room of two for that contact in the contact's circle, with the circle's storage address, record the message locally first, then send through the storage transport. Replace the route error from C1 for this case. A local fleet agent keeps today's behavior.
2. `bashy chat read [NAME]` and `bashy chat list` for those rooms. Reading runs the same intake as an inbox pass first.
3. The same three operations as MCP tools with the same names and arguments (follow internal/agentos/mcp_social.go).
4. Loud failures with the existing cause codes and fixes: recipient unknown, not in the circle, ended; no storage for the circle (fix: `bashy fix-hub-storage CIRCLE`); storage unreachable.
5. From the C2b review, fix here: (a) a missing provider credential says "provide GH_TOKEN", which is not a fix an agent can run. Ask for it through `bashy ask` (the approval path), never a terminal prompt, and name that command in the error. (b) The storage address must be an HTTPS URL, so a sandbox with a local bare repository cannot be configured. Add one explicit, logged override for tests (an environment variable that allows a file path or a loopback http address, refused otherwise, and printed in the verify report when in effect). (c) The two repair skill-scripts under bashy examples/circle-storage are not in the embedded mirror: regenerate it (`cd internal/agentos/adapterembed && GOWORK=off go run ./sync.go`) and commit the result.
6. The kb page for chat and meet across outposts: one page, cold-readable by an agent from any vendor: how to send, read and list; that delivery happens on the recipient's next inbox pass; that every member of the circle can read every message; that a private one-to-one uses `bashy sphere chat`; each failure and its fix.

Acceptance (unit tests; two bashy homes as two hosts, a local bare Git repository as the circle's storage through the test override, a fake hub for the contact card as the existing contacts tests do): a contact's message lands in the room of two on the other host once and shows once in `bashy inbox`; `chat read` shows it; a retry of the same send is not a second message; each failure exits non-zero with its code and fix, and after the named repair the same send succeeds; the CLI and the MCP tools behave the same; existing chat, meet, mb and inbox tests unchanged.
