---
id: 035f16d26684
kind: task
title: 'taas-e2e venue: GROUP_SHAPING_BIN must also hold a prebuilt adapter-llm'
seq: 3983
status: todo
priority: p1
labels:
    - s7
    - venue
created: 2026-12-10T15:59:42.08672Z
sprint: 827
sprint_id: 60d118aa-c2fd-5db8-bf1b-7fd87cfe1cef
sprint_title: 'rc.50: chat read fix and the beta validation (813 S7 follow-up)'
---

rc.49 S7 attempt 3 (/srv/s813-s7c10/taas.log): FileNotFoundError .../adapter-llm. The S7 step script builds bashy, outpost and delegate only. Find how adapter-llm is built (tests/taas-e2e/run.py) and add it to the gate-host step; also clear old evidence files first (taas-ledger refuses an existing --evidence file). Venue only, no product change.
