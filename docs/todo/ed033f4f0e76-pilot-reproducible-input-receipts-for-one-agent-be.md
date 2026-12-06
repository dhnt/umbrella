---
id: ed033f4f0e76
kind: spike
title: Pilot reproducible input receipts for one agent-bench case
seq: 3756
status: wontfix
created: 2026-12-06T07:33:20.223425Z
sprint: 800
sprint_id: c4fad6e0-9ee0-502f-9669-1b7873a24a60
sprint_title: OpenWorker adoption trials for bashy
closed: 2026-12-06T07:42:41.330935Z
---

OpenWorker bounds a collection of relative paths and UTF-8 contents, validates it, and returns a digest and file count. Reference implementation: https://github.com/andrewyng/openworker/blob/83dc779b6e6f36316b4886a7ba460b687d5ae183/harness/runtime/src/replay_fixture.rs

Inspect one existing file-dependent benchmark pack and reuse its pinned inputs and restoration mechanism where available. Restore into two fresh directories and verify equal receipts. Change one file and verify the digest changes. Include the receipt in failure evidence and record what input state it covers. Model output equality is outside this check.

## Closed without implementation (2026-12-05 review)

Cause: the reference solves a problem agent-bench does not have. Read in context, `replay_fixture.rs` is one part of a hosted eval-replay service: inputs captured from a live operation are stored as JSON, claimed under a lease, restored into a workspace and acknowledged with a receipt. Its bounds (16 files, 16 KB of text, 48 KB on the wire) exist because the inputs travel over the wire.

agent-bench fixtures are directories pinned by git, and `agent-bench/scripts/bashsharp_l2_experiment.py` already records a `fixture_tree_sha256` per task and rejects any result row whose digest does not match. The spike's checks (two restores give equal digests; one changed file changes the digest) hold by construction for a tree hash, so the spike would establish no new fact.

Remaining gap, not filed: the l5 packs declare `fixture: fixture/` without a digest, and the existing digest is taken from the source fixture, not the restored workspace. If that matters, file it as one small todo against the existing digest function.
