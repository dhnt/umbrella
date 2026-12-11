---
id: 035f16d26684
kind: task
title: 'taas-e2e venue: GROUP_SHAPING_BIN must also hold a prebuilt adapter-llm'
seq: 3983
status: done
priority: p1
labels:
    - s7
    - venue
created: 2026-12-10T15:59:42.08672Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-11T01:22:52.208886Z
closed_by: claude-opus5.5-s832
---

rc.49 S7 attempt 3 (/srv/s813-s7c10/taas.log): FileNotFoundError .../adapter-llm. The S7 step script builds bashy, outpost and delegate only. Find how adapter-llm is built (tests/taas-e2e/run.py) and add it to the gate-host step; also clear old evidence files first (taas-ledger refuses an existing --evidence file). Venue only, no product change.

## Done in the venue (2026-12-10, Sprint 832 S7)

GROUP_SHAPING_BIN now also holds adapter-llm, adapter-offer and adapter-files, built on the gate host from bashy's yoke module (`cd bashy/yoke/<verb> && GOWORK=off CGO_ENABLED=0 go build -buildvcs=false -trimpath -o $GB/adapter-<verb> .`; the embedded mirror under internal/agentos/adapterembed holds only the .bsh launchers). Old evidence files cleared first. Result on the promoted rc.50: taas PASS (33 s), taas T1+T2 PASS (34 s), taas ledger PASS (34 s). Evidence: /srv/s832-s7/taas-run1.log, taas-run2.log, taas-ledger.log on the gate host.
