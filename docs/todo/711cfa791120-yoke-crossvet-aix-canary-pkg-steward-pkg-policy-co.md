---
id: 711cfa791120
kind: task
title: 'yoke crossvet aix canary (pkg/steward, pkg/policy/coord) fails at origin 3a951048: go-billy osfs, bash/interp and yoke/pkg/telemetry do not build for GOOS=aix; steward pulls them transitively'
seq: 3634
status: todo
created: 2026-12-05T03:06:39.645703Z
---

Found by Sprint 791 K1 review 2026-12-04; pre-existing at the baseline commit, not caused by K1. Repro: cd yoke && GOWORK=off GOOS=aix GOARCH=ppc64 go build ./pkg/steward/ ./pkg/policy/coord/
