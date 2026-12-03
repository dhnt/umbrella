---
id: 6f45f7f748e5
kind: feature
title: 'S2: one connection for the social verbs: profile uses the paired machine like contacts, and retries a refused write after the S1 approval'
seq: 3514
status: wontfix
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:14.056932Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T20:59:20.415975Z
---

Merged into T1 (70cf8d92) by the owner's triage of Sprint 782 on 2026-12-03; closed here, tracked there.

Depends on S1. Today bashy profile ignores the paired machine's token and fails before any permission check, while bashy contacts walks the full ladder. Behavior: both verbs resolve their connection the same way; a write picks the scoped token when present; on insufficient_scope the verb raises the S1 request, reports pending with the approval key, and retries once after approval. Core change in yoke pkg/social. Verification: a paired machine reads its profile with no flags; a write without the scope ends as pending, not as an error; after approval the retry succeeds; --dry-run still sends nothing.

Plan: docs/sprint-782-master-execution-plan.md (gap table and rules). Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind the verb and the tool; a token never appears in output, logs, records or a model's context, asserted by a test wherever a token is handled; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract and no hosted internals go into public text.
