---
id: 2b6a64e24816
kind: test
title: 'G4: Verify Google capability profiles in the shared Genie suite (bashy-only on Windows, macOS and Linux)'
seq: 3565
status: todo
priority: p1
reporter: agy
created: 2026-12-04T14:45:16.64289Z
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
---

Backlog; depends on G1-G3, Sprint 783 O2 (merged on bashy main 9fdd9df1), and Sprint 785 R4. Sister to Sprint 786 M4. FINDINGS: Sprint 783 O2 landed real-Genie capability-profile cases (form, URL-only, none) reading profiles from connect_recipes.yaml without vendor names, and Sprint 785 R4 adds the bashy-only assertion across Windows, macOS and Linux. Antigravity's default MCP tool timeout is 180s (shorter than 240s in OpenAI/Anthropic), and privileged effects (destroy, spend, cred, priv) remain host-only per mcp_apps_review.go. SCOPE: exercise the shared Genie suite against Google's catalog surface profiles (agy terminal/desktop/web and gemini web/mobile) plus the bashy-only assertion with agy as AGENT on macOS, the Linux gate host and the Windows host, with zero vendor-specific test forks; verify timeout handling or async task guidance for >180s app builds. ACCEPTANCE: shared Genie profile + bashy-only suite passes with fakes on Windows, macOS and Linux; no Go test branches on a Google vendor name.

## Triage, 2026-12-04

Sprint 785 R4 and Sprint 783 O2 are merged, so this is unblocked once G3 lands. Catalog data only; if test code must change, make one change together with M4. The risky-effects rule belongs to Sprint 788 story T7. Run with the Sprint 788 gate switch off.

## Note, 2026-12-06

Not required to set Google's tools up with bashy; kept open because approval-gated app actions through agy are unproven without it. It now also carries the approval-user slot that was G0 part 1 (make `--app-approval-user` a slot any agent's writer can fill, no branch on an agent name); Sprint 786 story M4 (e8e55062a8b3) uses the same slot for Muse.
