---
id: ed033f4f0e76
kind: spike
title: Pilot reproducible input receipts for one agent-bench case
seq: 3756
status: todo
created: 2026-12-06T07:33:20.223425Z
sprint: 800
sprint_id: c4fad6e0-9ee0-502f-9669-1b7873a24a60
sprint_title: OpenWorker adoption trials for bashy
---

OpenWorker bounds a collection of relative paths and UTF-8 contents, validates it, and returns a digest and file count. Reference implementation: https://github.com/andrewyng/openworker/blob/83dc779b6e6f36316b4886a7ba460b687d5ae183/harness/runtime/src/replay_fixture.rs

Inspect one existing file-dependent benchmark pack and reuse its pinned inputs and restoration mechanism where available. Restore into two fresh directories and verify equal receipts. Change one file and verify the digest changes. Include the receipt in failure evidence and record what input state it covers. Model output equality is outside this check.
