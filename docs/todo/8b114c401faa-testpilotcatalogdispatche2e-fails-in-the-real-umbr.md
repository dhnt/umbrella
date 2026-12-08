---
id: 8b114c401faa
kind: test
title: 'TestPilotCatalogDispatchE2E fails in the real umbrella checkout: slot.Store.Select() after cold dispatch is empty (pre-existing at bashy ab2a3ef5; skips in worktrees without go.work)'
seq: 3833
status: done
priority: p2
created: 2026-12-08T13:49:30.976387Z
closed: 2026-12-08T17:51:30.710921Z
---

Originally observed at Bashy ab2a3ef5, ce940bd6 and 3c083777. Reproduced both named tests in the real umbrella with go.work. Fixed-pin Bashy bisects: TestPilotCatalogDispatchE2E passed at 503ed540 and failed at 742cfc72 (Yoke da4b02a4, BashSharp 5848aff4); stale test coverage after the stats Bash# adapter replaced cold slot activation. TestE2EFleetShapeHandoff passed at 89be0d3e and failed at 3ef3a00e (Yoke ab3f48d8); Bashy product regression because the paired owner check intercepted room_brief before the Meet audience check. The fixture checks the member transcript via Meet because the paired owner view correctly filters member-addressed events. Bashy fix 9b038ae1 passed both named tests in an isolated umbrella workspace using current sibling heads and passed targeted catalog and gateway tests. Both product builds passed directly, including Bashy artifact checks. The configured DAG gate reproduces the same build-bash effect-cap error on base 4c8c44b9 and the fix.


Fixed 2026-12-08, bashy ddafb434. Root causes: TestPilotCatalogDispatchE2E red since 742cfc72 (test defect: the stats Bash# adapter replaced automatic catalog activation; the test now activates the generated slot explicitly). TestE2EFleetShapeHandoff red since 3ef3a00e (product defect: the gateway owner-account check also caught room_brief, so admitted members could not poll Shape requests; room_brief now uses the member identity like shape_handoff). Both pass inside the umbrella go.work. Note: both skip outside the umbrella, which hid them.
