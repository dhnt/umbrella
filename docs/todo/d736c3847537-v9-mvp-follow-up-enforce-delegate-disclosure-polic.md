---
id: d736c3847537
kind: feature
title: 'V9-MVP (follow-up): enforce delegate disclosure policy and commitment gate at the gateway, fail-closed'
seq: 3406
status: todo
priority: p1
labels:
    - vendor-gateway
    - privacy
reporter: muse-wonder
created: 2026-12-01T08:53:07.488622Z
---

MVP build for docs/design-delegate-disclosure-policy.md (spike #3398, Story-ID f78fd7caea60). Filed as a follow-up OUTSIDE the active Sprint 767 (no sprint): starts only on owner review. Depends on V6 (e57b504c7e07): shared rooms, room_post relay/draft/delegate mode markers, per-member posting policy. Preserve the rejected draft's scope where sound; enforcement is fail-closed per the revised design.

Scope: (1) per-member per-circle/team disclosure policy schema and storage on the hosting outpost (calendar details denied / free-busy allowed by default; contacts, files, location each allow/deny per circle); member edits own policy. (2) gateway room_post delegate-mode check with exactly two admitted shapes: (a) trusted structured payloads whose disclosure class is stamped by the gateway tool that produced them (never by the model), checked against policy, refused or tool-rendered to a smaller allowed shape; (b) member-approved free text held for ask-route approval bound by digest to the exact payload bytes and audience (room/circle). No prose scanner, keyword list or model classifier; unclassified prose is never auto-posted. (3) commitment gate: only structured booking/payment/share intents are gated and executed, via the existing ask route (digest-bound approval, ask.ApplyRemote fails closed, DenyUnanswered on timeout); a promise in free text executes nothing and takes the held-for-approval path. No new approval mechanism. (4) member posting policy stays its own check, before the disclosure check; autopilot levels reused unchanged (observe cannot post; approve does not ask per post; draft per-post approval comes from the posting policy). (5) both members read the full agent-to-agent transcript via room_read/room_brief (conversation of record stays the meet room). (6) every check, hold and override a decision-record row (guard/level kinds) with reason.

Acceptance (unit tests per case, per revised design note): 1 structured free/busy posts with attribution; 2 structured calendar details refused (or tool-rendered free/busy only) with guard row; 3 unclassified free text held, posts only on approve, nothing on deny/timeout; 4 tamper binding: changed payload or changed room/audience invalidates approval; 5 observe-level member cannot post in delegate mode; 6 draft per-post approval enforced by posting policy under approve/auto levels; 7 structured commitment executes only after approve, deny/timeout cancels with nothing executed; 8 free-text promise executes nothing; 9 both members read transcript, non-member refused (V6); 10 every refusal/hold/override logged with reason, override bound to exact payload and audience. V8 delegate leg is conditional on this follow-up being delivered; until then V8 covers relay and draft only. No vendor-specific code; no prompt-level enforcement.

Spec: docs/sprint-767-master-execution-plan.md, docs/research-agentic-ui-as-messenger.md, docs/design-delegate-disclosure-policy.md, docs/autonomy-design.md. Rules: bashy is all you need; one group model and one agent model; routes are user choices; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.
