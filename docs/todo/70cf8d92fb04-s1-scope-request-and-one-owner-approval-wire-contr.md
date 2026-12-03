---
id: 70cf8d92fb04
kind: feature
title: 'S1: scope request and one owner approval: wire contract, then both ends; scoped token kept in the vault'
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

The core gap. Today an agent's token can only mint a subset of what it holds, and write access to the profile can be obtained only by creating a token by hand on the web console. Behavior: the agent asks for a named scope for this machine; the request is bound to the machine, the scope and a digest; the owner approves once through bashy approve with risk access (never delegated); on approval the machine receives a token limited to that scope and stores it with bashy secret; a denied request stays denied; a changed request asks again; nothing is granted by default and pairing tokens are unchanged. First deliverable is the contract: a new section in docs/design-contact-card.md stating who checks the approval so the asking agent cannot forge it, reviewed by the conductor before either end is built. This story is a core change in yoke and has a hosted part filed in the hosted store. Verification: unit tests against the sandbox fake for pending, allowed, denied and changed requests; a leak test that the scoped token reaches no output, log or record; revoke on bashy secret rm.

Plan: docs/sprint-782-master-execution-plan.md (gap table and rules). Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind the verb and the tool; a token never appears in output, logs, records or a model's context, asserted by a test wherever a token is handled; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract and no hosted internals go into public text.
