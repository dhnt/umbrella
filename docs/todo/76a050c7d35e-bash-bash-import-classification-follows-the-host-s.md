---
id: 76a050c7d35e
kind: bug
title: 'bash: Bash# import classification follows the host''s CGO_ENABLED, so import "net" is refused wherever cgo is on'
seq: 4154
status: done
priority: p1
labels:
    - bash
    - bashpp
    - release
created: 2026-12-12T05:18:31.379448Z
assignee: claude-fable5.2
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'rc.52: validate the dhnt/bashy rename and the shaping route in a release; Go 1.27.5, patched modules, no waived advisories'
closed: 2026-12-12T07:05:20.643268Z
closed_by: claude-opus5.5-s838
---

Found by the rc.52 full-suite gate (Sprint 838), bisected on the gate host (go1.27.4 matching, CGO_ENABLED=1): first bad commit 486cf384 (relocation fixture require versions -> v0.0.0). Symptom: TestGoSourceNativeMembers, TestGoSourceNativeMemberCancellation, TestS281ImportedUnhashableDynamicTypeStillPanics fail with 'bash++ import "net": package requires cgo, which this pure-Go shell does not provide' when CGO_ENABLED=1 (the default on any host with a C compiler); they pass with CGO_ENABLED=0. Conversely TestGoSourceCheckerConfigurationAndAutomaticCgo (gosource) and TestBashPPRefusedClassesFailAtImport/cgo (interp) need cgo on: under CGO_ENABLED=0 a cgo-only package reports 'not importable' instead of 'requires cgo'. Root cause to confirm at source: interp/bashpp_eval.go capability classification (capCgo ~line 171) uses the ambient go/build context; bashy builds helpers pure Go. Expected: classify in the helper build context (CGO_ENABLED=0, pure Go: net imports fine) and still name a package that only builds with cgo as 'requires cgo'. Acceptance: all five tests pass with CGO_ENABLED=0 AND with CGO_ENABLED=1.
