---
id: 859975adbae5
kind: bug
title: 'bash: promoted-method nil receiver regressed (TestBashPPSprint162PromotedMethodNilReceiver)'
seq: 4155
status: done
priority: p1
labels:
    - bash
    - bashpp
    - release
created: 2026-12-12T05:18:31.859112Z
assignee: codex-gpt6.2-sol
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'rc.52: validate the dhnt/bashy rename and the shaping route in a release; Go 1.27.5, patched modules, no waived advisories'
closed: 2026-12-12T07:05:23.29395Z
closed_by: claude-opus5.5-s838
---

Found by the rc.52 full-suite gate (Sprint 838), bisected on the gate host (go1.27.4, CGO_ENABLED=0; fails in every configuration): first bad commit ccbf4c22 (bashpp: mixed typed expressions yield their value or a refusal, never source text). Symptom: bashpp_sprint162_nilptr2_test.go:103: promoted/promoted_nil_receiver: run error exit status 2, want error false; output 'println recovered: true / fmt recovered: true / assign recovered: true'. Root-cause at source in what ccbf4c22 changed for typed expressions/method calls on a nil embedded pointer; fix the product, keep the test's expectations.
