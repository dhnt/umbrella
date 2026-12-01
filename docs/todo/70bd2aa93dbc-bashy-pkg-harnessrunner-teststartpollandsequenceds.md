---
id: 70bd2aa93dbc
kind: task
title: 'bashy pkg/harnessrunner TestStartPollAndSequencedStdin is timing-dependent: the duplicate stdin chunk (idempotency check) can arrive after ''read value; printf done'' has already exited, returning Outcome blocked instead of an idempotent ok. Failed once in the loaded full rc.42 dag test (2026-12-01); 50/50 pass in isolation on the same lane and image. Class: test defect. Fix: send the duplicate while the process is still blocked on input (e.g. a script that reads twice), or accept blocked-after-exit as idempotent if that is the contract.'
seq: 3422
status: todo
priority: p2
labels:
    - test
    - flaky
created: 2026-12-01T18:43:00.391667Z
---
