---
id: 70cf8d92fb04
kind: feature
title: 'T1: the agent writes its own profile: social verbs use the paired machine''s identity; a write that needs profile:write asks once and the owner approves'
seq: 3513
status: todo
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:13.719752Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
---

Merges S1, S2, S4 and S5. Gap: acting as the owner's agent on a paired machine, bashy profile visibility public was refused with insufficient_scope; bashy profile does not use the paired machine's token at all (yoke pkg/social ResolveConn) while bashy contacts does (fleet.NewMemberClient); one contact-sync read and the chat ticket are refused for a machine holding only its pairing token. Behavior: profile, contacts and sphere chat resolve their connection the same way, paired machine first; a write that needs profile:write asks once through bashy approve (risk access, never delegated) by the smallest viable mechanism, over the existing wire and with no new REST surface; the scoped token is kept with bashy secret; a denied request stays denied; pairing tokens are unchanged by default. Write the mechanism down first as a short section in docs/design-contact-card.md, stating who checks the approval so the asking agent cannot forge it; the conductor reviews it before the code. The missing verbs (unfollow, remove a card) only if each is a one-liner; otherwise note them and leave them. Bring the sandbox fake (yoke pkg/fleet cloudboxfake) in line where the tests need it. This is a core change in yoke; any hosted part is filed in the hosted store. Verification: a paired machine reads its profile with no flags; a write without the scope ends as pending with the approval key, not as an error; after approval the retry succeeds; a leak test that the scoped token reaches no output, log or record; contacts sync and sphere chat send pass in the sandbox on a paired-machine token.

Plan: docs/sprint-782-master-execution-plan.md. Owner triage 2026-12-03: reuse what exists (shaping workflow, circles, cobra schemas); the CLI is the default surface and MCP comes from the same schemas; no new REST surface, new operations are CLI verbs over the existing wire. Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind verb and tool; a token never appears in output, logs, records or a model's context, asserted by a test; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract.
