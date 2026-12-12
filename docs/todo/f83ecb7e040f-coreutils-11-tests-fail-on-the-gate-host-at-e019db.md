---
id: f83ecb7e040f
kind: test
title: 'coreutils: 11 tests fail on the gate host at e019dbe0 and at d00c23ef (getconf, ls, mv, pathchk, pkg/collate)'
seq: 4126
status: done
priority: p2
labels:
    - coreutils
    - gate
created: 2026-12-12T00:30:13.138704Z
assignee: muse-wonder
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T01:02:06.314055Z
closed_by: claude-opus5.5-s844
---

Found in Sprint 843 (fdabbd87) while comparing unit suites against the previous pins on the gate host (root, no terminal, GOWORK=off). The failing set is identical at the previous pin d00c23ef, so it predates the baseline. Failing tests: cmds/getconf TestLinuxDerivedValuesMatchHostGetconf; cmds/ls TestLsQuestionMarkUsesGermanSingleByteCType; cmds/mv TestMvCopyFallbackFailures; cmds/pathchk TestPathchkRejectsUnsearchableDirectoryPrefix; pkg/collate (glibc tests) TestCompareAgainstOracle, TestCompareAntisymmetryTransitivity, TestNulInputRejected, TestOpenAcceptsBothAliasesCaseInsensitive, TestCloseIdempotentAndFencesCompare, TestOverlappingCompareAndClose, TestCodesetVerified. Suspected environment (root bypasses permission checks; host locales such as de_DE and the glibc oracle missing). Acceptance: reproduce in the authoritative lane, classify each test (product, test or environment) with evidence, fix where the cause lives (a venue preflight or a skip that names the missing locale and its fix, never a silent skip); full suite green or each remaining failure tracked by name.
