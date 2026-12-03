---
id: f42da2e5da34
kind: task
title: 'Share apps, not hosts (owner 2026-12-02): remove host sharing as a concept; every share is one app (built-ins shell/ssh/desktop/files are apps you share explicitly)'
seq: 3447
status: done
priority: p1
created: 2026-12-02T08:39:52.766282Z
assignee: claude-opus5.5-s778
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
closed: 2026-12-03T08:18:13.414193Z
closed_by: claude-opus5.5-s778
---

## Scope (owner 2026-12-02; conductor findings)

Today every grant already names one app (`host_shares.app` is NOT NULL), so no data migration is needed.
What makes it "host sharing" is on top:
1. UI: a "Share host" dialog (tick apps), and the recipient's "Hosts shared with you" section grouped by host.
2. Visibility: the owner's host appears in a member's host list once any app on it is shared.
3. Elevation: `CanReach(host, app="")` lets ANY grant on the host count for the host-wide elevation gate.

Change (KISS, no new mechanism):
1. Share from the app: each app row (custom apps and the built-ins shell, ssh, desktop, files) has Share;
   remove the "Share host" entry points. Built-ins are never shared implicitly.
2. Recipient: "Shared with you" lists apps (grouped by owner, with the host only as detail); a member's
   Outposts/host list shows only their own hosts.
3. Elevation and built-in routes require a grant on that built-in app (shell, ssh, desktop), never "any
   grant on the host"; `CanReach` with app "" is removed or limited to the owner.
4. Fold in todo b304074d: the app's share list shows every grant that reaches it with its source
   (direct, via suite NAME, via circle NAME) and where to revoke it; the recipient row says how.
5. Parity: `outpost apps share/shares/unshare`, the gateway (`apps_list` stays app-first) and the kb page
   (how to share and unshare an app) say the same.
6. Existing grants keep working unchanged (they are per app); list any grant that only worked through the
   host-wide rule (3) in the delivery note before the switch, so no member loses access silently.

Tests: hub (grant evaluation, visibility, elevation), UI (share from app, recipient list), CLI parity;
gate host. Hosted repo; the conductor reviews and ships it with a cloudbox release.

## Root cause of the reported case (conductor, 2026-12-02, read-only look in the owner's console)

Suite `lern-si-class` (from the 2026-11-08 class) holds `*/brainstorm`, `*/klatch`, `*/whiteboard` shared
with circles `team` and `team2027`. The `*` host expands the entry to every host of the owner that runs the
app, so members of those circles see the owner's dev box and test host as "shared by" the owner, and nothing shows on the host
pages. Add to the scope: a suite entry names a specific host (no `*` host wildcard; existing `*` entries are
listed in the delivery note with the hosts they expand to, and the owner chooses the host); and fix the
suite page's "Shared with ... Invalid Date".

## Owner decision (2026-12-02): remove the support for host sharing

Not hidden, removed: no host-level share API, UI or CLI; no `*` host in suites; no host-wide grant
evaluation. Sharing is per app only (built-ins shell/ssh/desktop/files shared explicitly as apps).
Interim action taken by the conductor in the owner's console: suite `lern-si-class` (`*/brainstorm`,
`*/klatch`, `*/whiteboard`) had its two shares (circles team, team2027) removed; the suite itself is kept
unshared.
