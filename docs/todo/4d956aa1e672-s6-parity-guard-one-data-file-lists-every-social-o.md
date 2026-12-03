---
id: 4d956aa1e672
kind: test
title: 'S6: parity guard: one data file lists every social operation with its verb and its tool; a test fails when either is missing'
seq: 3518
status: wontfix
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:15.416371Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T20:59:27.419984Z
---

Merged into T2 (a725e2f4) by the owner's triage of Sprint 782 on 2026-12-03; closed here, tracked there.

Depends on S3 and S4. bashy docs/ui-cli-parity.md is a hand-kept table with no test. Behavior: a data file of social operations (operation, CLI argv, typed tool); a test that every operation has both and that every social tool in the table appears in the file; ui-cli-parity.md renders from or links to it; the hosted side adds its own guard over its route list, filed in its own store. Verification: the guard passes; deleting one row's tool makes it fail with the operation named.

Plan: docs/sprint-782-master-execution-plan.md (gap table and rules). Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind the verb and the tool; a token never appears in output, logs, records or a model's context, asserted by a test wherever a token is handled; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract and no hosted internals go into public text.
