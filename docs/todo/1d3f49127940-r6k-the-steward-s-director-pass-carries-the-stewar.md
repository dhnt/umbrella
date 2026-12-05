---
id: 1d3f49127940
kind: task
title: 'R6k: the steward''s director pass carries the steward''s identity'
seq: 3664
status: done
priority: p1
created: 2026-12-05T07:19:01.52736Z
assignee: codex-gpt5.6-sol
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T07:47:18.381706Z
closed_by: claude-opus5.5
---

Product gap found at the landing gate (manager, 2026-12-05). bashy internal/agentos: starting the steward takes the live seat itself (startStewardSession -> acquireHostStewardSeat; steward.go ~312), but the loop's director pass runs 'bashy meet director-pass --reader <agent>' as a subprocess with cmd.Env = os.Environ() (steward_director.go invokeDirectorInboxPass), so it carries whatever identity the supervisor's launcher had: none when a person starts the steward. The director (R6i, reviewed) then refuses it as not the steward.

Fix in bashy only: the steward's director pass runs with the seat holder's identity taken from the steward session: BASHY_AGENT = the steward agent's name, plus its instance when the seat is held by an instance (Sprint 791's rule), with inherited identity variables (BASHY_AGENT, BASHY_INSTANCE, BASHY_PRINCIPAL, harness markers) cleared first. Base: bashy origin/s794-bashy-land (2852cf7a) with yoke origin/s794-r6-final (9354e7ae) in the umbrella workspace.
Tests: a steward started from a process with no agent identity runs a pass that the director accepts as the steward; a steward whose session identity does not hold the seat is refused with the cause; existing steward and director tests pass unmodified. Commit on a bashy branch on top of 2852cf7a; do not push; do not touch umbrella pins or kb. Go only.

## Director's ruling, 2026-12-05

1. The pass carries the identity of the seat the steward session actually
   holds (agent name, plus the instance when the seat is held by an instance),
   taken from the session AFTER the seat is acquired, never from the
   environment the steward was started in. All inherited identity variable
   names are cleared, compared without regard to case (the same rule Sprint
   791 applies to the genie shell). If the session does not hold the seat, no
   pass runs, and the steward says why and how to fix it.
2. No default for the director's identity: it stays an explicit setting. If it
   is unset or not equal to the steward agent, refuse with the cause and the
   exact command that sets it (`bashy director --identity NAME`).
3. Tests: the two above, plus: a steward started from a shell that carries
   ANOTHER agent's identity still runs its pass as the seat holder, and that
   other identity appears nowhere in the director record.
