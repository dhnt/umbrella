---
id: 730fdb8d24fe
kind: test
title: 'C6a: Circle chat sandbox gate (two owners, loud failures, repair) and the three-vendor smoke'
seq: 3623
status: done
priority: p0
labels:
    - comms
created: 2026-12-05T00:33:05.51164Z
assignee: claude-fable5.2
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-05T01:17:46.850472Z
closed_by: claude-fable5.2
---

This story carries the build of C6 (5808faf09fca); it exists as its own id because 'bashy sprint assign' refuses a story whose file is in two todo stores (todo 53ada12c70f5). Read C6's closing sections and docs/sprint-789-master-execution-plan.md from 'Owner decisions and rescope' to the end first; the later sections hold. The feature is on main: yoke e832553d, bashy f37eaf85. Repository: bashy. Branch s789-c6a. Do not push. Do not run the gate on this host: build it, compile it, and run only its unit-level checks here; the conductor runs it on the gate host.

Build bashy/tests/circle-chat-e2e, modelled on bashy/tests/contact-card-e2e (read its README, dag.md and Go fixtures first and reuse them: the fake control plane fixture for profiles and membership, two owner containers each with its own state, the one container attached to both networks). New code is Go and a dag.md driven by 'bashy dag --file tests/circle-chat-e2e/dag.md'; no new Python: where contact-card-e2e uses run.py, write the driver in Go.

Fixture: two fake owners A and B in one circle on the fake control plane, each in its own container with its own bashy home; a bare Git repository served to both as the circle's storage (use the logged test override BASHY_CIRCLE_STORAGE_TEST_LOCAL=1 with a loopback or shared-volume address; report in the evidence that the override was in effect). No real account, no provider credential.

Cases, each asserted by reading the other side's state through the bashy CLI, headless:
1. A's agent runs 'bashy chat send B TEXT'; B sees it exactly once in 'bashy inbox' and in 'bashy chat read A'; B replies; A reads the reply once.
2. A post in a shared 'bashy meet' room for the circle is seen once on the other host.
3. A send that failed to reach the store, sent again, is one message; the same text sent after delivery is a second message.
4. Before storage is set, the send exits non-zero with [hub-storage-not-configured] and names 'bashy fix-hub-storage CIRCLE'; the fake user's agent runs it; the question it raises goes through 'bashy ask' and is answered by an agent on the person's behalf with the fake address; the same send then succeeds. Nothing waits for a human.
5. An unknown recipient and a contact not in the circle each exit non-zero with their cause code and fix; after 'bashy fix-recipient-membership' with the fake invite accepted, the send succeeds.
6. A file placed in the store whose sender is not seated in the room is refused on intake and reported, and no room is created.
7. The same operations through the MCP tools (chat_send, chat_read, chat_list, profile_storage_set, profile_storage_verify) for at least case 1.

Three-vendor smoke, as a separate dag target that is skipped unless CIRCLE_CHAT_VENDORS is set to three agent bindings (for example a codex, a claude and a muse binding): three bashy homes in the same circle, one binding per home as the fake user, each started headless through bashy with one instruction: send one line with 'bashy chat send', post one line in the shared room, then read 'bashy inbox'. The harness, not the agent, asserts what each of the other two received. A binding whose probe fails is reported by name and the target fails; it is never skipped silently.

Evidence: one JSON file with the commit identities of bashy, yoke and outpost under test, each case's result by name, and for the smoke the three bindings used.

Acceptance for this story (the conductor runs the gate): the dag compiles and its Go fixtures pass 'go vet' and their own unit tests on this host; README states how to run it on the Linux Podman gate host and natively on Windows and macOS for the cases that need no container; every failure message in the harness names the case and what was expected.
