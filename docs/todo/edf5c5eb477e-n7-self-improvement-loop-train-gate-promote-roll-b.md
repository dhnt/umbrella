---
id: edf5c5eb477e
kind: spike
title: 'N7: self-improvement loop - train, gate, promote, roll back local models (design + MVP story)'
seq: 906
status: todo
priority: p2
labels:
    - bashy
    - genie
    - nanopipe
created: 2026-11-30T04:29:45.044588Z
sprint: 760
sprint_id: b09d9004-eb2f-5410-919c-cf9321f48aa9
sprint_title: 'bashy x nanopipe: fast local decisions, run-anywhere GPU jobs, a local domain model'
---

Owner goal (2026-11-29): bashy and genie learn and improve on their own, using small local models (ollama) trained by nanopipe, at no cost: owned machines, open weights, the open teacher.

The missing piece across N1-N6 and nanopipe Sprints 758, 759 and 761 is the loop that decides when a new model replaces the current one:
1. Collect: opt-in local outcomes (N5) and ambience facts (N6) accumulate into a training set.
2. Train: on a schedule or once enough new rows exist, run a nanopipe job on an owned GPU host through `bashy gpu run --venue host` (N1). The cloud is used only with the owner's go. Usually a cheap update: decider recalibration, LoRA or SFT on the latest checkpoint.
3. Gate: the candidate replaces the current model only if it beats it on a fixed held-out set and regresses on nothing pinned (domain sets, permutation flips, calibration). Results are kept as evidence.
4. Promote: the candidate is registered as the ollama or `bashy model` route the decision points and genie use. The previous model stays one command away (rollback).
5. Watch: live outcomes after promotion. An automatic rollback happens when they fall below the old model's.

Rules: guards stay authoritative; no premium-vendor output as training data; nothing leaves the machine without opt-in; every promotion and rollback is logged and reversible.

Output: a design note (schedule, data thresholds, gate metrics, route switch, rollback trigger) and one MVP story. The suggested MVP is the decider only: recalibrate, gate and promote on one decision point. Depends on: N1, N3, N5; nanopipe Sprint 759. Commit trailers Sprint: #760, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>.

Owner-approved amendment, 2026-11-30 (form s764-c3-amendments, applied as written). Shared contract (Sprint 764 C3; docs/agentic-constructs.md sections 5 and 8). (1) The gate, promotion, the one-command rollback and the automatic rollback apply to skill variants (N6) in the same way as to models. (2) Every promotion gives the model, rule or variant a version, and that version is the one the decision spans of N5 carry. (3) A newly trained model takes over a decision a person used to make (the bar, a conflict between goals) only through this gate, and then decides inside the envelope the owner set.

MVP, 2026-11-30 (owner: keep only what Sprint 762 needs). This is the loop behind the owner's ruling that a decision a person makes today trains the model that makes it tomorrow. (1) MVP as already suggested: the decider only, on the one decision point N3 picks. Refit its calibration from the rows of N5, gate against the current one on a fixed held-out set, promote, keep the previous one a command away, roll back automatically. (2) No GPU and no N1: a calibration refit runs on the CPU. LoRA or SFT updates, the cloud, ambience facts (N6) and skill variants are not in MVP. (3) Depends on: N3, N5 and nanopipe Sprint 759. Output: the design note and one filed MVP story.
