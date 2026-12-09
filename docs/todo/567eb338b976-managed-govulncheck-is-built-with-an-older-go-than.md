---
id: 567eb338b976
kind: bug
title: managed govulncheck is built with an older Go than the managed toolchain; fails on go1.27 modules
seq: 3880
status: todo
priority: p1
labels:
    - yoke
    - govulncheck
    - toolchain
created: 2026-12-09T10:21:03.527648Z
---

2026-12-09, P layer-1 scans: bashy govulncheck (govulncheck@v1.9.0, Go: go1.27.4 reported) fails on every module: 'package requires newer Go version go1.27 (application built with go1.26)' and 'method must have no type parameters' in go1.27.4 math/rand/v2. The scanner binary must be rebuilt with the managed Go it reports (or rebuilt whenever the managed Go moves past the build version). Error should name the fix (rebuild the managed binary). Conductor workaround for this scan: private build with go1.27.4.
