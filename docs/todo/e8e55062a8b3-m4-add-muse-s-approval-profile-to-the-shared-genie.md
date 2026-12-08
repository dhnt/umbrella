---
id: e8e55062a8b3
kind: test
title: 'M4: Add Muse''s approval profile to the shared Genie suite'
seq: 3558
status: done
priority: p1
reporter: muse
created: 2026-12-04T14:19:34.206182Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T01:03:36.203649Z
closed_by: claude-opus5.5
---

Backlog; depends on M1-M3 and Sprint 783 O2 on bashy main (do not stack on the O2 branch - same rule as 785 R4). FINDINGS: O2 owns the shared capability cases keyed by form, URL-only and no elicitation, read from connect_recipes.yaml surfaces rows with no vendor name in the cases (783/785 split, 2026-12-04); approvals are host-owned and digest-bound with the 'approve' tool as fallback where elicitation is absent. Muse does not fit the three profiles cleanly: it has its own approval system (approval modes untrusted|on-request|never, an LLM approval judge, sandbox permission profiles) and structured user-input prompts - which profile that constitutes for a bashy app action, and whether the human decision is made by muse's native channel or bashy's, is unrecorded. Sprint 783's owner-requested review already flagged: (a) some clients can answer elicitation by hook/auto-approve, so destroy/spend/credential effects may need to stay on the host's own approval channel (decision owed in 785 R3, still open); (b) mcp_apps_review_test.go lacked expired-approval and second-decision cases though the code checks both; (c) after approval the model must retry the original action. SCOPE: express muse's measured profile as catalog data consumed by the O2 cases (add a profile value only if form/url/none cannot express muse-native approval; data, not a vendor branch); decide and record the risky-effects rule for muse; if (b) is still open when O2 merges, add those two cases here rather than forking the suite. ACCEPTANCE: merged suite passes with fakes for muse's profile on every OS M1 verified for muse, in minutes; R4's bashy-only assertion holds with muse as the AGENT (empty home wired by --all --yes alone); denied/expired/changed-digest approvals leave the action unexecuted and an approved action runs exactly once.

## Triage, 2026-12-04

Add Muse's profile as catalog data only; if the suite needs new test code, coordinate one change with G4 through the Sprint 787 manager. Do not decide the risky-effects rule here: Sprint 788 story T7 owns it (non-delegable actions reach the person whatever the mode says). Record the limit and point there. Run with the Sprint 788 gate switch off.
