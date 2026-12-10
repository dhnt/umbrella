---
id: ac8f2456f1db
kind: bug
title: calendar and desk shaping checks call the go adapter trampoline inside a contained check
seq: 3971
status: todo
priority: p2
labels:
    - shaping
    - examples
created: 2026-12-10T15:12:23.677986Z
---

Found by Sprint 824 S11. A shape verifier check runs with HOME in the clone; 'bashy go' then dispatches to the toolchain/go adapter, which rebuilds itself from Go sources the embedded mirror does not carry ('no Go files in .../embedded-adapters/.../toolchain/go'), or downloads its module deps. The starters were fixed by running BASHY_ADAPTER_INPROC=1 bashy go (the spelling the adapter uses for its own build) on the managed toolchain the verifier hands over. examples/calendar/checks/go.bsh and the desk apps' checks/go.bsh still use plain 'bashy go' and would fail the same way on a host whose adapter cache lacks a built go adapter. Reproduce: run the check under a scrubbed env with HOME in a fresh clone. Fix the same way, or make the go front door fall back in-process when the adapter cannot build.
