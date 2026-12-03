---
id: 91bb526e7893
kind: feature
title: 'S4: missing verbs: bashy contacts unfollow, and removing a card from a profile'
seq: 3516
status: wontfix
priority: p2
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:14.727394Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T20:59:22.879726Z
---

Merged into T1 (70cf8d92) by the owner's triage of Sprint 782 on 2026-12-03; closed here, tracked there.

No verb removes a followed contact, and profile updates only merge so a card cannot be deleted. Behavior: contacts rm NAME (local book), and profile card rm with the same circle and public selectors as card set; both support --dry-run and --json. Core change in yoke. Verification: unit tests for both, including a card removed from one audience leaving the others unchanged.

Plan: docs/sprint-782-master-execution-plan.md (gap table and rules). Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind the verb and the tool; a token never appears in output, logs, records or a model's context, asserted by a test wherever a token is handled; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract and no hosted internals go into public text.
