---
id: 1520ead6ca48
kind: enhancement
title: 'Bash 5.3 gate: preflight names a missing host tool before any fixture runs'
seq: 4127
status: done
priority: p2
labels:
    - gate
    - bash
created: 2026-12-12T00:30:13.630167Z
assignee: codex-gpt6.2-sol
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T00:39:57.739468Z
closed_by: claude-opus5.5-s844
---

Sprint 843 slip: my gate wrapper ran scripts/test-bash-container.sh with a PATH lacking /usr/sbin, so podman could not find iptables and the run died with rc=125 before any fixture; the error did not name the cause. Root cause: venue (caller PATH), not product. Inspect first: does the gate script already check its prerequisites? If not, add a preflight there that checks the tools podman networking needs (iptables or nft on PATH, including /usr/sbin and /sbin) and fails with cause and fix (the PATH to export). Acceptance: on the gate host, a run with the bad PATH stops in seconds with that message; a normal run still passes 86/86 in both modes.
