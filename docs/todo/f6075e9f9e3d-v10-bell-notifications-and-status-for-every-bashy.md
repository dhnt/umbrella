---
id: f6075e9f9e3d
kind: feature
title: 'V10: bell - notifications and status for every bashy/cloudbox user (working name)'
seq: 3399
status: done
priority: p1
labels:
    - communications
    - vendor-gateway
reporter: claude-opus5.5
created: 2026-12-01T05:20:49.973421Z
weave: 67
assignee: codex-gpt6.2-sol
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T10:03:48.326807Z
closed_by: claude-opus5.5
---

Owner direction 2026-11-30: chat apps are a pre-AI legacy; bashy fills the notification gap itself. MCP cannot push to vendor UIs, so people need one bashy-owned way to be told and to see status, whatever agent UI they use.
Scope: one verb (working name bell; decide at review whether it is a new verb or the human-facing routes of the existing bashy notify, reuse preferred) that (1) delivers a short alert to a member on the routes they choose (phone push via the ntfy route of story 46433a7796d3, desktop OS notification, the web UI, the Klatch push relay of private story ea31ee9674f6 when ready); (2) shows status: what is waiting for me (approvals, @mentions, room activity, task states) as --json and as a card on the V3 framework; (3) quick actions that need no model: Approve / Deny, Open, and short quick replies posted through the V11 fast path. Routes are listable and user-chosen; quiet hours and per-room mute are configuration (shaping hook). No message bodies in the alert beyond a short subject (comms-strategy rule: an alert opens a conversation, never hosts one).
Acceptance: unit tests per route with fakes; an @mention and a pending approval reach a fake device; a quick reply lands in the room without any model call; status --json lists exactly the pending items.

Spec: docs/sprint-767-master-execution-plan.md and docs/research-agentic-ui-as-messenger.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; the conversation of record is the meet room on the hosting outpost (docs/comms-strategy.md layer 1); one group model and one agent model; routes are user choices; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

## Sweep review (2026-12-02): blocked on V3

Branch `s767-v10-bell` (2c79730e) builds on V3's mcpcard package (f2a2eea9), which has open review
findings (2d98925f). Re-review V10 after V3 lands: rebase onto main with the fixed mcpcard, rerun
membernotify tests on the gate host.

## Unblocked (conductor, 2026-12-02)

V3 landed on bashy main 0a967229 (internal/mcpcard, the reworked card: initialized after the ui/initialize
response, inbound only from window.parent). Rebase `s767-v10-bell` (2c79730e) onto current bashy main, drop
any copy of the old card package in favour of the merged one, rerun the V10 tests on the gate host (Linux
lane; Node 22 where a harness needs it), and resubmit with tests by name.
