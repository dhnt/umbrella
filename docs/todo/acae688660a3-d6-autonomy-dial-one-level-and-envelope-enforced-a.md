---
id: acae688660a3
kind: feature
title: 'D6: autonomy dial - one level and envelope enforced at the existing guard/confirm point (bashy autopilot level, session builtin)'
seq: 3372
status: todo
priority: p2
labels:
    - bashy
    - autopilot
created: 2026-11-30T17:40:55.774102Z
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
---

After D5. Deliver the level (observe, approve, auto; unset = today) and the envelope for a shell session and its children: observe describes every governed operation and runs only reads; approve runs inside the envelope and sends each high-impact operation to the existing approval queue; auto runs everything inside the envelope and yields once on anything outside it. Enforced by the runtime where @guard and @confirm are enforced; nested levels only narrow; raising a level needs a person and is logged. Surfaces: bashy autopilot level, and the session builtin as D5 settles it. Each allow, yield and override is a D2 decision event. Acceptance (fake-run tests, expected and abnormal inputs): the same script under each level does what the table in the spec says; an operation outside the envelope is not run and yields with a resume form; an unknown command fails closed; a child cannot widen its parent; with no level set, the existing suites are unchanged. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Owner decision, 2026-11-30: at auto the high-impact atoms (destroy, spend, cred, priv) and unknown commands still go to the approval queue; an envelope cannot list them. The bare session builtin exists only where agentic extensions are on.

MVP, 2026-11-30 (owner: descope). One surface: bashy autopilot level, for a session and its children. The bare session builtin is not in MVP. All three levels and the fail-closed rules stay. Acceptance unchanged apart from that surface.
