---
id: 77fa392623a7
kind: bug
title: TestInboxChangeNotifierSeesNestedMeetWrite is flaky on the macOS dev box
seq: 3932
status: todo
priority: p2
labels:
    - test
    - flaky
    - inbox
created: 2026-12-10T05:03:38.699748Z
---

Found 2026-12-09 (Sprint 822). bashy internal/agentos inbox_poll_test.go:296 'filesystem change did not advance inbox notification generation' fails about 2 runs in 3. Pass/fail is mixed at every commit from 81f26173 (before the gateway merge, FPF) through 0805d31e: classified as a test or environment defect (file-notification timing under load), not a code regression. Root cause not yet identified: next step is to check whether the notifier arms the nested room watch before the write (fingerprint taken before the watch is ready), on macOS FSEvents. Repro: go test -count=3 -run '^TestInboxChangeNotifierSeesNestedMeetWrite$' ./internal/agentos/
