---
id: 7f1e8e7b9d45
kind: task
title: 'W5+W7 auto-issue-resolution end to end: wire the starter through W1-W4 into group-shaping under the owner''s D9 autonomy level; sandbox e2e with fakes on the gate host in minutes: a fake GitHub issue and a Klatch issues/ post become stories, research attaches a sketch, shaping produces a candidate that goes live at auto with no human step and the owner is notified; a non-delegable case escalates to the owner; an over-budget run escalates once; repeat single-person single-tool; an agent removed with bashy agent rm drops out of its link.'
seq: 3471
status: todo
priority: p1
created: 2026-12-02T21:03:41.282827Z
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
---

## Scope (conductor, 2026-12-02; directive #2: ONE default workflow, solo first)

Base: bashy origin/main (= the umbrella bashy pin) with W1 runner, W2 links, W3 `bashy triage`, W4 `bashy research`,
W6 check/wish/approve/undo, W8 meeting. examples/ only; compose the shipped verbs, add no new mechanism.

1. **W5 wiring (data, not code):** reshape the `default` starter's intake/triage/research steps so their `via` names
   `bashy triage --from ...` and `bashy research STORY --run RUN`, and its shape/decide steps the W6 wish loop under
   the active copy's autonomy level. The starter stays solo (`holders: [owner]`). The contract (`workflow check
   default`) must still pass.
2. **W7 e2e as one Go test** (`examples/workflow/e2e_test.go`, fakes on PATH, no network, finishes in minutes),
   covering:
   - a fake GitHub issue (`gh`) and a fake `issues` room post (`meet read`) become stories;
   - research attaches a sourced sketch and charges the run;
   - the owner link's agent (fake `delegate`) produces a candidate; at `auto` it goes live with no human step and the
     owner gets one notice;
   - a non-delegable item (e.g. a credentials change) reaches the owner for go/no-go instead;
   - an over-budget run escalates exactly once;
   - after `bashy workflow link default triage other-agent` and then `bashy agent rm other-agent`, the next run
     escalates instead of delegating to the removed agent;
   - the whole scenario repeats single-person single-tool (one person holds every role, one agent): same
     assertions.
3. Same test command runs later on the gate host in the official image (conductor's job after the rc.45 window
   lifts). Workers run it locally only.

Trailers in one block: `Sprint: #773`, `Story: #3471`, `Story-ID: 7f1e8e7b9d45`, `Agent: <you>`.
