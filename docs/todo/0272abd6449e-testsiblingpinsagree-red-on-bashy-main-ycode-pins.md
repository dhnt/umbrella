---
id: 0272abd6449e
kind: task
title: 'TestSiblingPinsAgree red on bashy main: ycode pins trail bashy (coreutils; yoke after Sprint 824 bump)'
seq: 3948
status: todo
created: 2026-12-10T09:58:38.397051Z
---

Pre-existing on bashy main 0a8137f7 (seen 2026-12-10, Sprint 824): release_pins_test.go:64 'ycode requires coreutils v0.0.0-20261209074320-7b202670f63a, older than bashy v0.0.0-20261210014501-2daaaa06d4f5'. checkSiblingPins stops at the first mismatch; Sprint 824 moves bashy's yoke to c1a30abe, so ycode's yoke pin will trail too. Fix (release cascade, per memory rule): a pins-only ycode commit at bashy's exact coreutils/yoke versions, then bump bashy's ycode pin + genie replace. Owner: the release/pin-cascade session. Check: GOWORK=off go test . -run TestSiblingPinsAgree in bashy.
