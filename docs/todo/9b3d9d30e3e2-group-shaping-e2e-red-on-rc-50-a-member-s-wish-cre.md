---
id: 9b3d9d30e3e2
kind: bug
title: 'group-shaping-e2e red on rc.50: a member''s wish creates a candidate the owner''s ''shape status'' does not list (regression vs rc.49)'
seq: 4043
status: done
priority: p0
labels:
    - shaping
    - regression
    - rc50
created: 2026-12-11T00:52:47.543012Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
---

Sprint 832 S7 on the promoted v1.0.0-rc.50 (bashy dda01aeb, yoke fe9fafeb, coreutils d00c23ef, outpost c52662e), gate host, test user, fakes only: tests/group-shaping-e2e FAILS at sandbox.py:161 owner_candidate: after 'ok - wish attributed to c@example.invalid on the mounted app' the owner's 'bashy shape status site-shaping --json' returns "candidates": [] (active a0277961...), so 'found, = [...]' raises ValueError. Control in the same venue with rc.49 (bashy 92fb232f + its pinned yoke, same outpost): group-shaping PASS. So a regression between rc.49 and rc.50. Evidence on the gate host: /srv/s832-s7/group-shaping-run1.log (rc.50), /srv/s832-s7/ctl49-group-shaping.log (rc.49 control). Suspects (owner line changes since rc.49): bashy 5ec8b72f 'mcp site: shape on the console's host owner line', e64320d1 'mcp site: host owner line only for apps without a bound owner; owner by admin_users, else the paired owner', yoke a15ca61a 'webconsole: export HostOwnerPrincipal'. Next: bisect bashy 92fb232f..dda01aeb with the group-shaping gate on the gate host (about 2 min per step), root cause, fix with the sandbox case as the regression test; then rc.51.

## Root cause (2026-12-10, gate host, group-shaping gate per commit)

Bisect, same venue as S7 (test user, fakes only), bashy built per commit with the rc.50 outpost:
d1e71c86 rc=0 (78 ok) · **5ec8b72f rc=1 (18 ok)** · e64320d1 rc=1 (18 ok). First bad commit: bashy
5ec8b72f "mcp site: shape on the console's host owner line". The 5ec8b72f failure has the rc.50
signature (sandbox.py:161 owner_candidate, ValueError: 0 candidates). Evidence:
/srv/s832-s7/bisect.out, gs-<commit>.log.

Classification: product regression, in two parts.

1. Queue mismatch, which is the failure seen here. Since 5ec8b72f the site MCP files every
   candidate of an app without a bound owner on webconsole.HostOwnerPrincipal() (os:USER). The
   owner's local CLI (`bashy shape status/show/diff/approve`, BASHY_PRINCIPAL = the owner's email)
   still reads the app owner's email-keyed queue, so `shape status` lists nothing. Fix candidate:
   bashy ccf48a6c (branch s832-9b3d9d30, not on main). A local CLI call by the host owner (the
   line itself, the OS user, or admin_users/paired owner from the outpost config) on such an app
   uses the host owner line. Regression test: TestShapeLocalOwnerReadsTheHostOwnerLine. Gate at
   ccf48a6c gets past line 357, then fails at line 358.
2. Served-line mismatch, the real design gap. 5ec8b72f's premise holds for console-served apps:
   the console serves an app with no bound owner from os:USER (webconsole shapedApp.ownerPrincipal).
   It does not hold for a self-served app. The shapeable website example (`website serve ... --principal P`,
   the S7 topology) follows the active revision of its configured principal, usually the owner's
   email, and registers no fleet owner. Its members' candidates now activate on os:USER, which the
   site never serves, so an approved change never shows. sandbox.py:358 asserts
   activation_principal == OWNER, and 377/400/412 assert the owner's email line as well.

Open decision, needed before a product fix (fix attempt 1 = ccf48a6c, partial):
(a) Recommended. The site MCP uses the host owner line only for console-served apps, and a
    self-served app keeps the owner's email line. This needs a reliable discriminator; the outpost
    app entry fronting the console is one candidate, and the S11 hosted-starters registration must
    be checked. ccf48a6c then uses the same rule.
(b) Make the website example follow os:USER, and change sandbox 358/377/400/412 to the host line.
    This changes the website starter's documented --principal contract for existing deployments.
(c) Revert 5ec8b72f/e64320d1 and re-solve S11 another way.
No pin bump, no release. main is unchanged.

## Fix (2026-12-10, conductor decision: option a)

bashy main 38f423ec (on top of ccf48a6c). The host owner line applies only when the console
serves the app. That is read from how outpost routes it: either no outpost entry (only the
console shows the app), or an entry on the console's port (webconsole.DefaultPort, or the
console's own "apps" entry) at the app's mount /<app>, which is how the hosted starters publish
(`outpost apps add APP --url http://127.0.0.1:22749/APP`). The site MCP and the owner's local
CLI use the same rule. A self-served app (`outpost apps add NAME --port`, as the shapeable
website) keeps the owner's own line on both sides.
Tests: TestOutpostConsoleServed, TestSiteShapeSelfServedKeepsOwnerLine,
TestShapeLocalSelfServedOwnerLine (mirrors sandbox.py:161/:358). The console-served cases
(TestSiteShapeTargetsTheHostOwnerLine, TestSiteShapeHostOwnerRule, gateway,
TestShapeLocalOwnerReadsTheHostOwnerLine) are unchanged.

Gate host, same venue as the bisect (evidence /srv/s832-s7/fix2.out, gs-38f423ec.log,
uf-/ut-38f423ec.out):
- group-shaping-e2e at 38f423ec: PASS, rc=0, 78 ok (same as the last green, d1e71c86).
- Focused shape/site/gateway tests: PASS.
- `go test -timeout 30m ./internal/agentos`: one failure, TestMCPCircleStorageRepairs. This is a
  pre-existing flake, not this change: on main dd0ae160 (before the fix) it failed 1 of 3 runs,
  and at 38f423ec it passed 3 of 3. It wants "address check failed" but sometimes gets
  "[hub-storage-unreachable] credential check failed". Tracked separately; not fixed here.
No pin bump, no release (rc.51 picks this up).
