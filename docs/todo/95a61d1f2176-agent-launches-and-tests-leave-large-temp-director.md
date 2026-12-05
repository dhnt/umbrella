---
id: 95a61d1f2176
kind: bug
title: 'Agent launches and tests leave large temp directories behind: about 2.5 GB per launch, thousands of test folders'
seq: 3649
status: todo
priority: p1
labels:
    - disk
    - tests
created: 2026-12-05T05:26:55.327674Z
---

Seen on the dev box during Sprints 791 and 794, 2026-12-04. Free space fell from 78 GB to 49 GB in two and a half hours with two to four worker runs going, and one worker run died earlier the same day when the disk filled (Sprint 789). Measured in the per-user temp folder: one directory named bashy-acp-shared-<number> of about 2.5 GB left behind by each agent launch (five in two hours, none held open by any process); about 1,000 directories bashy-agentos-commands-<number>; about 550 yoke-cligw-test-<number>; about 460 interp-bin-<number>; about 160 yoke-meet-adopt-<number>; go-build and go-link folders from interrupted builds. Earlier the same evening the system temp folder held about 23,000 such entries, 45 GB. Wanted: every test removes what it creates (t.TempDir or a cleanup), including when it fails or is interrupted; the shared directory an agent launch creates is removed when the launch ends, or is reused; a doctor or prune verb that reports and removes stale bashy temp folders older than a stated age and not held open, so an agent can fix a low disk without guessing. Venue: any host that runs the suites or launches agents. Class: product defect (leak), not yet bisected to its commits. Related: the two Go build caches holding the same packages, one for worker runs and one for a manager's own commands, each over 20 GB that evening.
