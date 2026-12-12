---
id: e9eaa537c670
kind: bug
title: 'bash: inherited Bash# Go-interop failures in make test-full (unsafe pointers, reflect and slice bridges, bodiless callees, go/types equivalence)'
seq: 4156
status: done
priority: p1
labels:
    - bash
    - bashpp
created: 2026-12-12T07:00:21.912915Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T17:06:50.958076Z
closed_by: claude-opus5.5-s838
---

Present at the relocation snapshot 1d71872 (2026-11-17) and at HEAD, gate host, go1.27.5, CGO_ENABLED=0 and 1: TestGoSourceBridgeReflectRefusals, TestGoSourceBridgeSliceRetainedRefusal, TestGoSourceLaunchBodilessCalleesThreeModes, TestGoSourceS319UnsafePointerAggregateValues, TestGoSourceS319UnsafeSizeofRuntimeUintptrArithmetic, TestGoSourceUnsafeSliceViewAllocator, TestGoSourceUnsafeSliceViewBytes, TestGoSourceUnsafeSliceViewRefusals, TestGoTypesParserCheckNativeEquivalence, TestS374ImportedSliceHeaderLiteralInShortDeclaration (with CGO_ENABLED=0 also TestBashPPRefusedClassesFailAtImport). Example: 'BASHPP-EASSIGN-MISMATCH: cannot use native *int as unsafe.Pointer'. Shipped in rc.51 and rc.52 as known limits (owner 2026-12-11). Find the last green record (the qiangli/sh history before relocation, or the Go version at the time) before fixing; fix at source.

## Root cause (Sprint 847, 2026-12-12, claude-s847-bash)

Venue: gate host, test user, go1.27.5, `-tags full`; same failures with
GOTOOLCHAIN=go1.27.2 (the toolchain of the time), so not a Go-version change.
Last green: sh `ba1870e1` (all 10 pass). First red: sh `21e9dd7f`
"migration(A): restore reviewed frozen tree" (all 10 fail), imported into
bash by `1d71872`. That restore dropped three reviewed Sprint 557 repairs
made in sh on 2026-11-01. Four causes:

| Tests | Cause | Class | Original fix | Fix in bash |
|---|---|---|---|---|
| S319 Unsafe{Sizeof...,PointerAggregate}, S374 SliceHeaderLiteral, UnsafeSliceView{Allocator,Bytes,Refusals} | An unsafe.Pointer slot reached the generic imported-type check before the unsafe pointer evaluator, so `unsafe.Pointer(&x)` was refused as native `*T` (`BASHPP-EASSIGN-MISMATCH`). The ordering was first introduced by sh `49489078` (bisect: `6791d15e` good, `49489078` bad) | product | sh `e8ace498` | `1693a34` |
| BridgeReflectRefusals/allocsperrun | The callback lifetime proof admitted testing.AllocsPerRun; bridge allocations make the count wrong, so the refusal was lost | product | sh `b6b0d090` | `ad9a66a` |
| BridgeSliceRetainedRefusal | The test still expected the old retention refusal; Sprint 374 shared-view Reverse made the fixture run as native Go does | test | sh `b6b0d090` (test half) | `06a5079` |
| GoTypesParserCheckNativeEquivalence | A zero interface from the worker had its Interface identity overwritten by the source alias, so `case nil` missed | product | sh `6c5220fd` (`fd63e914` red, `6c5220fd` green) | `bf17de8` |
| LaunchBodilessCalleesThreeModes/{mutex_unlock,waitgroup_done}_method_value | Resident sync method values were not bound; the resident table got the unsupported op `get` | product | sh `6c5220fd` | `e07af55` |

Evidence: at bash `e07af55` on the gate host,
`go test -tags full -count=1 -run '^(<the 10>|TestBashPPRefusedClassesFailAtImport|TestS557.*|TestAllocationObserverRejectsSourceLifetimeProof)$' ./interp/`
reports ok in both CGO_ENABLED=1 (55 s) and CGO_ENABLED=0 (53 s). The whole
interp package at `2807f81` with no timeout limit has 2533 pass, 0 fail
and 30 skip (foreign toolchains absent).

Final gate-host evidence on pushed bash `32e161d` (fresh): DAG.md `test-full` body (`-tags full -timeout=90m ./...` + `cmd/...`) exit 0, interp ok 2111 s, lower ok 869 s. Earlier per-failure evidence was taken on the same commits before the rebase onto `18c4d77`.
