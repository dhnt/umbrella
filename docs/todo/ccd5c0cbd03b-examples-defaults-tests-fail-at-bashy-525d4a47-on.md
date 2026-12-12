---
id: ccd5c0cbd03b
kind: bug
title: 'examples/defaults tests fail at bashy 525d4a47 on the gate host: TestApplyFetchesRegistersAndReports, TestApplyUsesRunningBashyNotPath (exec.0 is the temp bashy path, test wants the bare name), TestAppsThroughRegisteredCommand (fleet: no app today)'
seq: 4100
status: done
priority: p2
created: 2026-12-11T17:45:17.900356Z
assignee: agy-opus5.5
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T01:01:11.878555Z
closed_by: claude-opus5.5-s844
---

Found by the Sprint 840 conductor, 2026-12-11. Gate host, clean clone, GOWORK=off CGO_ENABLED=0, run as root with HOME set to the test user's home: cd examples/defaults && go test ./... -count=1. The same three tests fail at 525d4a47 (the Sprint 837 green head) and at the Sprint 840 branch s840/defaults (8095b77a), so they are pre-existing and not caused by story ab71b8da. Not classified yet (product, test or venue): the run as root with a non-root HOME is a venue difference to rule out first. The 837 evidence did not run this package. Next: reproduce as the non-root test user at 525d4a47; then bisect from the last green record of this package.
