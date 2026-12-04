---
id: e866a1738012
kind: feature
title: 'R2h: Hosted gateway answers match the pairing contract'
seq: 3552
status: done
priority: p2
reporter: claude-fable5.2
created: 2026-12-04T09:16:41.532517Z
assignee: muse-wonder
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T18:10:04.449625Z
closed_by: claude-fable5.2
---

Follow-up from R2 (98fefbcfba07). The assistant-facing contract for the three account states (paired online, no paired host, paired offline) is pinned in bashy examples/vendor-gateway/pairing_test.go and the bashy-apps guide. next_steps and the host list are answered by the hosted gateway, not by bashy, so the real answers must be made to match: unpaired gives exactly one next step (install and pair, with the commands); offline says so, names how to bring the host back, and queues nothing. File the hosted change in the hosted service's own store against this public contract; it ships with the next release train. Acceptance here: the hosted item is filed and linked, and after that train a live check of the unpaired and offline answers is recorded.

Filed in the hosted service's store as item f8eea2f147df (2026-12-04).
