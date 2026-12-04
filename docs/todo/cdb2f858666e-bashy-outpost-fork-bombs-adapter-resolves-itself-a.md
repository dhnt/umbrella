---
id: cdb2f858666e
kind: bug
title: 'bashy outpost fork-bombs: adapter resolves itself as the outpost binary'
seq: 3602
status: done
priority: p0
labels:
    - outpost
created: 2026-12-04T20:55:26.587561Z
assignee: claude-opus5.5
closed: 2026-12-04T21:02:31.463018Z
---

Symptom (dev box, 2026-12-04): every `bashy outpost ...` fails with
`fork/exec <adapter cache>/yoke/outpost: resource temporarily unavailable`
after ~3600 nested processes (per-user cap 4000). Other verbs then fail
while the process table is full.

Root cause (product defect): yoke external/meshagent resolve() returns the
first executable named `outpost` beside the running binary (c91f5975, Oct).
bashy's yoke/outpost adapter (62ee3c74) is itself a binary named `outpost`,
so it resolves and execs itself recursively. The same holds for a PATH or
$OUTPOST_BIN entry that points at the adapter.

Fix: resolve() never returns the host executable (os.SameFile) at any
step, and walks PATH so a real outpost later on PATH still wins.
Regression test TestResolveNeverReturnsSelf. Lands as yoke fix + pin
cascade (ycode, outpost, bashy, umbrella).

Landed 2026-12-04: yoke 45426942 (fix + TestResolveNeverReturnsSelf),
ycode cd4deda and outpost e5c9838 (yoke pin), bashy d92df2ee (all yoke pins,
src_mount, ycode/genie/outpost). Verified on the dev box: meshagent tests,
GOWORK=off builds of ycode, outpost, bashy cmd/bashy and the yoke/outpost
adapter; TestSiblingPinsAgree and TestSrcPins pass; the rebuilt adapter
returns `outpost status` even when first on PATH. Pre-existing and unrelated:
`go list -m all` fails in seven bashy nested modules at origin/main too.
Reaches installed hosts with the next bashy release; until then call
`outpost` directly instead of `bashy outpost`.
