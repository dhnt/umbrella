---
id: e9eaa537c670
kind: bug
title: 'bash: inherited Bash# Go-interop failures in make test-full (unsafe pointers, reflect and slice bridges, bodiless callees, go/types equivalence)'
seq: 4156
status: todo
priority: p1
labels:
    - bash
    - bashpp
created: 2026-12-12T07:00:21.912915Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Present at the relocation snapshot 1d71872 (2026-11-17) and at HEAD, gate host, go1.27.5, CGO_ENABLED=0 and 1: TestGoSourceBridgeReflectRefusals, TestGoSourceBridgeSliceRetainedRefusal, TestGoSourceLaunchBodilessCalleesThreeModes, TestGoSourceS319UnsafePointerAggregateValues, TestGoSourceS319UnsafeSizeofRuntimeUintptrArithmetic, TestGoSourceUnsafeSliceViewAllocator, TestGoSourceUnsafeSliceViewBytes, TestGoSourceUnsafeSliceViewRefusals, TestGoTypesParserCheckNativeEquivalence, TestS374ImportedSliceHeaderLiteralInShortDeclaration (with CGO_ENABLED=0 also TestBashPPRefusedClassesFailAtImport). Example: 'BASHPP-EASSIGN-MISMATCH: cannot use native *int as unsafe.Pointer'. Shipped in rc.51 and rc.52 as known limits (owner 2026-12-11). Find the last green record (the qiangli/sh history before relocation, or the Go version at the time) before fixing; fix at source.
