---
id: 70cf8d92fb04
kind: feature
title: 'T1: the agent writes its own profile: social verbs use the paired machine''s identity; a write that needs profile:write asks once and the owner approves'
seq: 3513
status: done
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:13.719752Z
assignee: codex-gpt6.2-sol
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-04T02:39:17.25834Z
closed_by: claude-fable5.2
---

THIS RUN (run 2 of 2, the client code): the mechanism is now written in docs/design-contact-card.md, section 'Paired-machine write approval', including the conductor review note; implement the client side of it. In the yoke submodule of your run workspace, branch s782/t1-profile-write from the current yoke default branch. (1) profile, contacts and sphere chat resolve their connection the same way, paired machine first. (2) A profile write refused with insufficient_scope opens or reuses one grant request and ends as pending with the bashy approve key, exit status as other pending approvals, never an error dump; after the owner's decision the retry redeems once and succeeds; denial stays denied. (3) The scoped token goes straight to bashy secret under an issuer, owner and pairing specific name; clear it on expired or revoked. (4) Bring yoke pkg/fleet cloudboxfake in line with the section so the sandbox tests exercise request, owner decision, redemption, denial and revocation. (5) Tests: the behaviors above, plus a leak test that the scoped token reaches no stdout, stderr, log, audit or approval record. (6) unfollow and remove-a-card verbs only if each is a one-liner over the existing wire; otherwise leave them and say so. Do not edit the hosted repository; instead end your delivery note with the exact public-contract requests and responses the hub must accept, for the conductor to file. Push the yoke branch yourself; do not bump pins; do not use side clones outside the run workspace; targeted go test for the packages you changed only (GOWORK=off).

Merges S1, S2, S4 and S5. Gap: acting as the owner's agent on a paired machine, bashy profile visibility public was refused with insufficient_scope; bashy profile does not use the paired machine's token at all (yoke pkg/social ResolveConn) while bashy contacts does (fleet.NewMemberClient); one contact-sync read and the chat ticket are refused for a machine holding only its pairing token. Behavior: profile, contacts and sphere chat resolve their connection the same way, paired machine first; a write that needs profile:write asks once through bashy approve (risk access, never delegated) by the smallest viable mechanism, over the existing wire and with no new REST surface; the scoped token is kept with bashy secret; a denied request stays denied; pairing tokens are unchanged by default. Write the mechanism down first as a short section in docs/design-contact-card.md, stating who checks the approval so the asking agent cannot forge it; the conductor reviews it before the code. The missing verbs (unfollow, remove a card) only if each is a one-liner; otherwise note them and leave them. Bring the sandbox fake (yoke pkg/fleet cloudboxfake) in line where the tests need it. This is a core change in yoke; any hosted part is filed in the hosted store. Verification: a paired machine reads its profile with no flags; a write without the scope ends as pending with the approval key, not as an error; after approval the retry succeeds; a leak test that the scoped token reaches no output, log or record; contacts sync and sphere chat send pass in the sandbox on a paired-machine token.

Plan: docs/sprint-782-master-execution-plan.md. Owner triage 2026-12-03: reuse what exists (shaping workflow, circles, cobra schemas); the CLI is the default surface and MCP comes from the same schemas; no new REST surface, new operations are CLI verbs over the existing wire. Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind verb and tool; a token never appears in output, logs, records or a model's context, asserted by a test; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract.
