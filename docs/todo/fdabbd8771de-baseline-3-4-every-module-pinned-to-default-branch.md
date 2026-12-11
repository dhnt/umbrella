---
id: fdabbd8771de
kind: task
title: 'Baseline 3/4: every module pinned to default-branch heads, gated on the gate host'
seq: 4123
status: done
priority: p1
created: 2026-12-11T22:08:08.553947Z
assignee: claude-opus5.5-s843
sprint: 843
sprint_id: 1c79827b-6c99-56d9-9c66-a376aa9ae68e
sprint_title: Clean baseline and code freeze before the dhnt/bashy rename
closed: 2026-12-11T22:47:17.490995Z
closed_by: claude-opus5.5-s843
---

In progress: producer-first cascade on baseline/freeze branches (coreutils e019dbe0 -> yoke 9b40b751 -> bashsharp 468e7995, outpost cce335ba, ycode 36424c47 -> bashy), bash 4c21dd25 (two Bash# fence commits) now pinned everywhere; mains fast-forward only after the gates: six-starter table, bash 5.3 gate both modes, per-repo unit suites compared with the previous pins (coreutils: no new failure, 11 env failures all present at d00c23ef).

## Closed, Sprint 843 (2026-12-11)

Gated baseline (gate host /srv/s840/base1, fakes): bashy e04ac074 table runner PASS 1052 s, ROW 29 PASS + 2 n/a, team and copy rows no red; bash 5.3 gate 86/86 in both modes (BASH53_BASHPP=0 and 1, sealed hermetic image; bin/bash53-evidence-{0,1}.json); units: gateway, autonomy, club, yoke pkg/shape/... pkg/fleet pkg/webconsole, outpost internal/agent green; coreutils and bashsharp failing sets identical to their previous pins (environment, root without a terminal; filed ccd5c0cb-style as dd86981a for bashsharp). Second pass go.mod only (yoke pkg/core bash pin; ycode bashsharp pin): builds green, TestSrcPins* and TestEmbeddedAdaptersMatchSourceTree pass at bashy d057a897. bashy mod drift: 0 stale. Venue note: the first bash-gate attempt failed because my script's PATH lacked /usr/sbin (iptables), fixed in the script.
