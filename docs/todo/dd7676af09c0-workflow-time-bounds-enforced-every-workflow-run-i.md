---
id: dd7676af09c0
kind: task
title: 'workflow time bounds enforced: every workflow run is time-bounded (owner 2026-12-02: the only missing piece). In examples/workflow (no core change): ''bashy workflow start NAME [--id RUN]'' records a run under BASHY_HOME/workflows/runs/RUN.json (workflow, started, timebox from the workflow data, per-step due); ''bashy workflow done RUN STEP'' marks a step; ''bashy workflow finish RUN ok|failed'' records the result; ''bashy workflow overdue [--escalate] [--json]'' lists overdue runs and steps and, with --escalate, raises exactly one decision per overdue item via ''bashy approve request'' to the next link then any owner (idempotent: never twice, never silent). Durations like 2h, 1d, 7d, ''3d per item''. Guide: schedule it once with ''bashy schedule add --every 1h -- bashy workflow overdue --escalate''. Tests with a fake clock (WORKFLOW_NOW) and a fake bashy for approve: on time = nothing raised; overdue step = one escalation; rerun = no duplicate; finished run = never overdue. Local targeted tests only.'
seq: 3461
status: done
priority: p1
created: 2026-12-02T18:29:17.106985Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: codex-gpt6.2-sol
closed: 2026-12-02T18:47:24.524742Z
closed_by: claude-opus5.5
---


Conductor (2026-12-02): merged as bashy `54bbdbca` (per-run budget in any dimension; cost catalog with chains of rates, derived inverses, conflicts reported by `costs check`, unchained units kept raw; LLM spend from the usage ledger for the run's peers; one escalation, idempotent). Conductor added `has=python3`. One local full-suite run failed and did not reproduce in four reruns (output lost); watch it in the gate-host rerun.
