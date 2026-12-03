---
id: 418a0600b822
kind: task
title: 'S5: reads a paired machine needs: contact sync and the chat ticket; the sandbox fake matches the real service'
seq: 3517
status: wontfix
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:15.060017Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T20:59:25.176224Z
---

Merged into T1 (70cf8d92) by the owner's triage of Sprint 782 on 2026-12-03; closed here, tracked there.

Depends on S1. Findings: one contact sync read and the chat ticket are refused for a machine holding only its pairing token, and the sandbox fake differs from the real service on profile reads and has no chat ticket route. Behavior: decide per route, in the S1 contract, whether the paired machine's token is accepted or the S1 request is used, and implement it (hosted part in the hosted store); bring yoke pkg/fleet cloudboxfake in line with the public contract. Verification: contract tests for the fake; contacts sync and sphere chat send pass in the sandbox on a paired-machine token.

Plan: docs/sprint-782-master-execution-plan.md (gap table and rules). Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind the verb and the tool; a token never appears in output, logs, records or a model's context, asserted by a test wherever a token is handled; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract and no hosted internals go into public text.
