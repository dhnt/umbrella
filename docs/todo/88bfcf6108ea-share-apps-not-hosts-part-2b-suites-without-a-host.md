---
id: 88bfcf6108ea
kind: task
title: 'Share apps, not hosts, part 2b: suites without a ''*'' host, an app-first console, share sources'
seq: 3451
status: done
priority: p1
created: 2026-12-02T09:21:46.480851Z
assignee: codex-gpt6.2-astra
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
closed: 2026-12-03T09:35:20.28525Z
closed_by: claude-opus5.5-s778
---

## Scope (owner 2026-12-02: remove the support for host sharing; part 1 f42da2e5 landed the server rule)

Part 1 is on hosted dev d1a4992 (built-in elevation needs that built-in's grant; no host-wide reach; ssh host
list and built-in flags per app), bashy def78495, outpost 076d2c9, umbrella 54684ff2d
(docs/design-share-apps-not-hosts.md). Remaining, hosted repo unless noted:
(Item 1, the release prerequisite, was split out on 2026-12-02 as story 03719a8a, part 2a; owner approved the split.)
2. Suites: no `*` host. Creating or editing a suite entry requires a specific host; existing `*` entries
   are listed with the hosts they expand to, and the owner picks the host (the owner's case was suite
   lern-si-class with */brainstorm, */klatch, */whiteboard). The suite page's "Shared with ... Invalid
   Date" is fixed.
3. Console, app-first: sharing starts from an app (each app and each built-in has Share); the "share a
   host" entry points are gone; the recipient's "Shared with you" lists apps grouped by owner; the
   launcher counts shared apps, not hosts.
4. Sources (folds todo b304074d): every share row shows where it comes from (direct, via suite NAME, via
   circle NAME) and links to where it is revoked; `outpost apps shares` and the gateway say the same.
5. Satellite host index `shared_with` (private master-satellite wire): decide per-app rows or keep the
   derived meaning; record the decision.
Tests per item on the gate host; UI in the node:22 container.

## Manager brief (Sprint 778, 2026-12-03)

Order: item 2 (suites name a host; fix the Invalid Date), item 4 (share sources with a revoke link, CLI and
gateway parity), item 3 (app-first console), item 5 (record the decision in the delivery note). Item 1 is
story 03719a8a, not this one.

- Repository: the private hosted repo. Clone it fresh, branch `s778-share-apps-2b` off its `origin/dev`,
  push only that branch; never push `dev`. The manager reviews, runs the gate and merges.
- Keep existing grants working; no data migration. Existing `*` suite entries are listed (with the hosts
  they expand to) for the owner to choose; they are not rewritten silently.
- Tests: hub handler/api tests per item, UI tests for the console changes. On this machine run only the
  targeted Go tests you touch (`go test ./internal/<pkg>/ -run <Name>`); the manager runs the full hub
  packages and the UI suite on the gate host.
- Commits carry Sprint/Story/Story-ID trailers. Public text (this file, umbrella docs) names no hosted
  internals; put design notes in the hosted repo.
- Delivery note: the branch head, each item with its test names, and the item 5 decision.
