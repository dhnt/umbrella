---
id: 7f1e8e7b9d45
kind: task
title: 'W5+W7 auto-issue-resolution end to end: wire the starter through W1-W4 into group-shaping under the owner''s D9 autonomy level; sandbox e2e with fakes on the gate host in minutes: a fake GitHub issue and a Klatch issues/ post become stories, research attaches a sketch, shaping produces a candidate that goes live at auto with no human step and the owner is notified; a non-delegable case escalates to the owner; an over-budget run escalates once; repeat single-person single-tool; an agent removed with bashy agent rm drops out of its link.'
seq: 3471
status: done
priority: p1
created: 2026-12-02T21:03:41.282827Z
assignee: codex-gpt6-sol
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T23:45:08.375975Z
closed_by: claude-opus5.5-s773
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

## Rework (conductor review, 2026-12-02 15:30 PST)

Start from bashy branch `s773-w5w7-wip` (1786d968), rebased onto bashy origin/main. Intake, triage, research, budget,
escalation, agent-rm and single-person coverage are good. One conceptual fix:

- **The shape and decide steps must change the owner's APP, not the workflow definition.** `bashy workflow wish`
  (W6) reshapes the workflow itself; issue resolution shapes the app the issue is about. Add one owner-data field to
  the default starter, `app: APP` (a placeholder the owner sets; `workflow check` still passes). Then:
  `shape` = `bashy shape wish APP TEXT` (generation by the owner-link agent, as the shape loop already does);
  `decide` = the app's D9 level, `bashy shape autonomy APP` (bashy main; observe/approve/auto); at auto a passing
  in-scope candidate goes live with one owner notice; otherwise `bashy shape approve` after one owner decision;
  `deliver` records the outcome.
- **The e2e must fake `bashy shape wish/verify/approve/autonomy/undo APP`** and assert that the APP's active version
  changed, that the workflow copy did NOT change, that auto produced exactly one owner notice, and that the
  credentials item reached the owner instead of going live. Drop the `autonomy: auto` injection into the workflow
  copy.

Targeted tests only. Trailers in one block: `Sprint: #773`, `Story: #3471`, `Story-ID: 7f1e8e7b9d45`, `Agent: <you>`.
