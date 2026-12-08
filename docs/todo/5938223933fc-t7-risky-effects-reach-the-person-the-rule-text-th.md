---
id: 5938223933fc
kind: feature
title: 'T7: Risky effects reach the person: the rule text, then effect names mapped to the non-delegable tags'
seq: 3577
status: done
priority: p1
created: 2026-12-04T15:05:13.841303Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:37:15.434514Z
closed_by: claude-opus5.5
---

A call with a non-delegable tag, or one the owner's policy says to ask about, becomes a pending approval bound to the exact request through the existing approval path. Acceptance: a world caller with full mode still cannot deploy, spend, delete or touch credentials without the person. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Triage, 2026-12-04

This story owns the risky-effects rule that Sprints 783 and 785 left open and that M4 (786) and G4 (787) were each going to decide: destroy, spend, deploy and credential actions reach the person on the host's own approval channel, whatever the client or the mode says. M4 and G4 now point here.

## Rescope, 2026-12-06 (after the survey)

No longer waits on T2. Two parts: (1) the rule as text, published first because Sprint 786 M4 and Sprint 787 G4 point to it: destroy, spend, deploy and credential actions reach the person on the host's own approval channel, whatever the client says; (2) one mapping from the effect names the tools already carry to the non-delegable tags the approval path already knows, so an inbound call with such an effect becomes a pending approval bound to the exact request. The survey found the approvals exist on the hosted mode, the pull route and a trusted local client, and that the tags apply to questions only.

Acceptance: a member's call with a destroy, spend or credential effect is not executed without the person's approval on each door that carries a caller's identity; the rule text is linked from M4 and G4.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirement 5 and the principle that people stay the accountable principals. The four kinds of question a person answers (go or no-go, credential, policy, budget) are now fixed forms in the official dhnt sentence list (P1 to P4), and the bashy test suite executes P1, P3 and P4 (bashy approve request --kind decision, with --risk money for a budget question). Rescope of part 1 only: write the rule text in those words and name those forms, so the rule and the list cannot drift. Part 2 and the acceptance are unchanged.

## State on 2026-12-07

bashy `0171ff9a`, `f73ff656` (a codex worker), merged: destroy, spend and credential effects are kept out of a server-wide grant on the sync door, so each reaches the request-bound approval; a restricted approval is reviewed on the host, not through a client; the rule text is in bashy docs/inbound-tool-approval.md. Stated as not covered: the app and offer execution doors, deployment as a risk (the atlas has it as a stage), owner-defined ask policies on inbound doors, and anything on the hosted side.
