---
id: 49f84ce1380f
kind: feature
title: 'M5: Bring bashy inbox and pending approvals to a Muse session'
seq: 3559
status: wontfix
priority: p3
reporter: muse
created: 2026-12-04T14:19:36.297228Z
sprint: 786
sprint_id: ee0d607f-8a2b-5a7c-bbcf-4c86021eb0da
sprint_title: 'Meta Muse pilot: bashy gateway behind Muse'
closed: 2026-12-06T08:33:43.385323Z
---

Backlog; optional like its parent idea; depends on M3. FINDINGS: 'bashy install-agent --hooks' installs the turn-boundary inbox hook only for claude (SessionStart+UserPromptSubmit settings hooks) and codex (inline config.toml hooks); it runs 'bashy inbox-hook' read-only, emits one model-visible unread hint, never consumes mail. Sprint 785 R5 (d3139a89, p3, todo) generalises push of pending approvals+mail 'where the client declares it' but names no muse mechanism. Muse offers candidate mechanisms none of which bashy uses today: plugin hooks ('muse plugins hook test' exists), peer-session messaging ('muse session-message', list_peer_sessions/send), and session monitors. Without this, a muse daily-driver only learns of a pending bashy approval or board mail when the person asks - the exact gap R5 exists to close for other vendors. SCOPE: pick the smallest muse-native mechanism that can surface a read-only hint (plugin hook preferred, matching the claude/codex shape); wire it as a parts-table entry in install-agent muse --hooks; push stays off by default; never ack/consume mail from the hook. Coordinate with R5 so there is one behaviour contract, two transports. ACCEPTANCE: fake-session test: a seeded inbox item and a seeded pending approval each produce exactly one visible hint in the next muse turn and remain pending afterwards; silence when nothing waits; --check/--uninstall cover the hook part.

## Triage, 2026-12-04

Sprint 785's R5 was moved out and is an unsprinted follow-up (d3139a89), so there is no contract story to wait for: the contract is the existing hooks part that two agents already have. This story adds Muse's entry to that table and nothing else. G5 does the same for agy; the two touch different rows.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to set Muse up as a person's primary interface to bashy (owner review of Sprint 786; plan section 'M2 result and rescope, 2026-12-06'). No work was done. A room drives each seat's turn itself, so chat and meet do not depend on a hint inside an open Muse session. Refile if people ask for it.
