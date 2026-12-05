---
id: 0a4ff80619e2
kind: test
title: 'Run the three-vendor smoke of circle chat: a sandbox image with three vendors'' agents usable from a fresh home'
seq: 3624
status: wontfix
priority: p2
labels:
    - comms
created: 2026-12-05T01:18:19.52282Z
closed: 2026-12-05T01:48:08.841612Z
---

Follow-up to Sprint 789. The target exists and has never been run: bashy tests/circle-chat-e2e, dag target vendor-smoke, enabled by CIRCLE_CHAT_VENDORS naming three agent bindings from three different vendor tools. On each of three isolated homes in one circle it starts one headless turn (send one line with bashy chat send, post one line in a shared meet room, read bashy inbox) and the harness asserts what the other two received. It could not run in Sprint 789 because each home is isolated (fresh home, offline, no host credentials) and a real vendor agent has no sign-in there. Needed first, as an owner decision (a real credential placed in a sandbox, not a fake one): either (a) a sandbox image in which the three vendors' agents are usable from a fresh home, with their sign-ins supplied for the run only, or (b) a mode that runs the three agents on a host where they are already signed in, each with its own bashy home, accepting weaker isolation. What the seven-case gate already shows without it: every operation works through the bashy CLI and the MCP tools on Windows, macOS and Linux, which is all any vendor's agent uses. Acceptance: the vendor-smoke target passes with three bindings from three vendor tools, and its evidence names them.

## Folded into Sprint 794, 2026-12-04

Closed as a duplicate, not as unwanted. The owner turned the smoke into a showcase that is also a test: three vendors' agents as owner, admin and contractor build and shape Riverside Bikes from public shapeware specs. Stories R3 (67e5320e05c0, the recipe) and R4 (c05d47f29919, the real run) of Sprint 794 replace this item; the real run is the smoke. The isolation problem recorded above is answered there: the real lane runs where the agents are already signed in, and the deterministic lane uses genie on a controlled model, so no vendor sign-in is placed in a sandbox.
