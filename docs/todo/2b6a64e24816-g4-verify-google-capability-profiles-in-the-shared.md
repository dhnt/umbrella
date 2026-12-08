---
id: 2b6a64e24816
kind: test
title: 'G4: Verify Google capability profiles in the shared Genie suite (bashy-only on Windows, macOS and Linux)'
seq: 3565
status: done
priority: p1
reporter: agy
created: 2026-12-04T14:45:16.64289Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T01:23:24.203357Z
closed_by: claude-opus5.5
---

Backlog; depends on G1-G3, Sprint 783 O2 (merged on bashy main 9fdd9df1), and Sprint 785 R4. Sister to Sprint 786 M4. FINDINGS: Sprint 783 O2 landed real-Genie capability-profile cases (form, URL-only, none) reading profiles from connect_recipes.yaml without vendor names, and Sprint 785 R4 adds the bashy-only assertion across Windows, macOS and Linux. Antigravity's default MCP tool timeout is 180s (shorter than 240s in OpenAI/Anthropic), and privileged effects (destroy, spend, cred, priv) remain host-only per mcp_apps_review.go. SCOPE: exercise the shared Genie suite against Google's catalog surface profiles (agy terminal/desktop/web and gemini web/mobile) plus the bashy-only assertion with agy as AGENT on macOS, the Linux gate host and the Windows host, with zero vendor-specific test forks; verify timeout handling or async task guidance for >180s app builds. ACCEPTANCE: shared Genie profile + bashy-only suite passes with fakes on Windows, macOS and Linux; no Go test branches on a Google vendor name.

## Triage, 2026-12-04

Sprint 785 R4 and Sprint 783 O2 are merged, so this is unblocked once G3 lands. Catalog data only; if test code must change, make one change together with M4. The risky-effects rule belongs to Sprint 788 story T7. Run with the Sprint 788 gate switch off.

## Note, 2026-12-06

Not required to set Google's tools up with bashy; kept open because approval-gated app actions through agy are unproven without it. It now also carries the approval-user slot that was G0 part 1 (make `--app-approval-user` a slot any agent's writer can fill, no branch on an agent name); Sprint 786 story M4 (e8e55062a8b3) uses the same slot for Muse.

## Manager brief, 2026-12-07 (Sprint 801, claude-opus5.5): G4 and M4 as one change

One worker delivers G4 and Muse's M4 (e8e55062a8b3) together, because both touch the same suite and the same slot.

1. Approval-user slot. `--app-approval-user` works only for codex today (`internal/agentos/installagent_codex_review.go`, the flag in `installagent.go`). Make it a field in the install-agent writers table that any agent's writer can fill, with no branch on an agent name. Codex keeps its behaviour, and its existing tests must stay green. Fill the slot for an agent only when that agent's local server entry can carry the argument; otherwise the agent refuses the flag with an error that names the fix.
2. Profiles as catalog data. Add the approval profiles for Muse (terminal, headless) and Google (agy terminal; Gemini web and mobile) to the surfaces rows in `connect_recipes.yaml`, in the form the shared Genie profile suite reads (`checkGenieAppApprovalProfiles` in `internal/agentos/genie_apps_profiles_e2e_test.go`, run from `TestGenieAppsE2E`). Write no new test code unless the suite cannot express a profile; if it cannot, make one small change that serves both vendors. Muse has its own approval modes: record which suite profile it is, or record the limit. Record Antigravity's 180 s MCP tool timeout where the catalog keeps timeouts.
3. Risky effects: do not decide them here. Link the rule text in `docs/inbound-tool-approval.md` (T7) from the rows.
- No vendor name in Go product code. Unverified claims stay "unverified".

Verify: `GOWORK=off go test -count=1 ./internal/agentos/ -run 'TestInstallAgent|TestGatewayConnectCatalog|TestGenieAppsE2E'`.
