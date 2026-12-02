---
id: a693acfbc9e1
kind: task
title: 'W1 Workflow runner (examples/workflow, no core change): bashy workflow run NAME [--id RUN] moves one run through its steps in order; each step is performed by the agent registered for its actor link (agent-performed) or handed to a person (person-performed: steps whose via is outside bashy, e.g. a pull request or an external site); every hand-off and decision is a decision record; the run''s budget (start/charge/finish/overdue, already shipped) bounds it; escalation goes to the next link, then any owner. Unit tests with fake agents.'
seq: 3467
status: todo
priority: p1
created: 2026-12-02T21:03:40.184581Z
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
---
