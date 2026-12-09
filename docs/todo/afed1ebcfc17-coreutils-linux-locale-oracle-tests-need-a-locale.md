---
id: afed1ebcfc17
kind: task
title: coreutils Linux locale-oracle tests need a locale-equipped venue for the release gate
seq: 3882
status: todo
priority: p2
labels:
    - coreutils
    - venue
    - gate
created: 2026-12-09T11:07:13.177835Z
---

2026-12-09 rc.49 gate: running coreutils go test ./... in the bashy-build container failed only locale-oracle tests (pkg/collate, pkg/ctype, cmds/ls TestLsQuestionMarkUsesGermanSingleByteCType): de_DE.ISO-8859-1 not installed, newlocale errno 0. Classification: environment (the container has no locale data); the 818 stories ran scripts/ci-test-gate.sh on macOS where these glibc oracle tests do not build. Fix in the venue: a gate image or preflight with locales generated (de_DE.ISO-8859-1 and the others the oracle tests name), then run scripts/ci-test-gate.sh as the coreutils leg.
