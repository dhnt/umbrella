---
id: f69ffa68d3f4
kind: test
title: 'Hosted dev: two reds that pre-date K7 (UI landing test, satellite-mode handler tests do not build)'
seq: 3444
status: todo
priority: p2
labels:
    - cloudbox
reporter: claude-fable5.2
created: 2026-12-02T08:06:13.802028Z
---

Found while gating Sprint 770 K7 (story 0218b549c00d) on the gate host, at hosted dev 17eff3f and identically at the K7 candidate; neither is in a file K7 changes, neither was repaired there.

1. UI unit test 'PeriscopeLayout signed-out satellite vs master > preserves master landing chrome and marketing content' fails (pnpm test, node:22 container). Cause, test defect: it expects landing copy ('Your cloud-hosted portal into your ...') that no source file contains any more; the landing was rewritten in Sprint 770 K3 and the test was not updated.
2. The handler test package does not compile in the satellite build mode (go vet / go test -tags cloudbox_satellite: gateway_room_test.go: undefined setupOAuthEnv). Cause, test defect: a test helper lives in a file not built in that mode. The non-test satellite build compiles. First recorded by K5 (story d6b05e2dffd2).

A third red on dev at 17eff3f, the header test 'opens its right-hand group with the home menu slot', is replaced by K7's own header test and goes away when K7 merges.

Venue notes for whoever gates there: the UI tests read files under hub/, so mount the whole checkout in the container, not ui/ alone; the feed JS cross-check tests need node 20 or later on PATH (the host's node is 18; they skip when no node is found).
