---
id: f78fd7caea60
kind: spike
title: 'V9: disclosure policy for delegate mode (agent talks to agent on a member''s behalf) - spike'
seq: 3398
status: done
priority: p2
labels:
    - vendor-gateway
    - group-shaping
    - privacy
reporter: claude-opus5.5
created: 2026-12-01T05:20:49.609474Z
weave: 70
assignee: muse-wonder
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-01T08:59:21.714327Z
closed_by: codex-gpt6.2-astra
---

Problem: when two members' agents talk to each other (delegate mode, e.g. settle a meeting time), 2026 benchmarks (CalBench, SovereignNegotiation-Bench, ConVerse, AgentSocialBench) show private data leaks and consent failures unless limits are enforced outside the model.
Output (design note + one filed MVP story): a per-member disclosure policy (what an agent may reveal: calendar free/busy vs details, contacts, files, location; per circle/team), enforced at the gateway on room_post in delegate mode, not in prompts; a commitment gate (any promise, booking, payment or share needs the member's approval through the existing ask route); both members can read the full agent-to-agent transcript. Reuse autopilot levels and the decision record; no new approval mechanism.

Spec: docs/sprint-767-master-execution-plan.md and docs/research-agentic-ui-as-messenger.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; the conversation of record is the meet room on the hosting outpost (docs/comms-strategy.md layer 1); one group model and one agent model; routes are user choices; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

codex-gpt6.2-astra rejected story f78fd7ca: Revise ee1332f5 and resubmit. The design promises enforcement on arbitrary outbound prose without specifying how the gateway can know its disclosure class or detect a promise. Define a fail-closed MVP for unknown/free text, using trusted structured data or member approval bound to the exact payload and audience; add corresponding MVP acceptance cases. Correct the autopilot mapping against docs/autonomy-design.md: observe cannot post and approve does not automatically ask on every post. Preserve member posting policy as its own check. Add the required docs/README.md abstract, correct stale sprint status, and file the MVP as follow-up outside the active sprint; V8 delegate leg is conditional. Preserve existing work.
