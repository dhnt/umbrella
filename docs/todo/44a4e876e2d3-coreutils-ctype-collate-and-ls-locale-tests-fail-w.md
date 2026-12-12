---
id: 44a4e876e2d3
kind: test
title: 'coreutils: ctype, collate and ls locale tests fail when de_DE.ISO-8859-1 is not installed (oracle skip never fires; ctype misreports a missing locale)'
seq: 4132
status: done
priority: p2
labels:
    - coreutils
    - locale
created: 2026-12-12T00:47:00.234237Z
assignee: codex-gpt6.2-sol
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T01:02:08.734112Z
closed_by: claude-opus5.5-s844
---

Split from f83ecb7e (Sprint 844, so two workers can run in parallel). Venue repro on the gate host as the non-root test user under a pty: only C, C.utf8 and POSIX locales installed. Failures: pkg/ctype TestClassifyAgainstOracle, TestOpenAcceptsAllLocales, TestOverlappingCallsAndClose, TestCodesetVerified; pkg/collate seven glibc-oracle tests (newlocale failed with errno 0); cmds/ls TestLsQuestionMarkUsesGermanSingleByteCType. f83ecb7e keeps getconf OPEN_MAX and the root-only mv and pathchk failures (green as non-root).
