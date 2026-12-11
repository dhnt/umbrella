---
id: 26963b722917
kind: bug
title: member and desktop verbs get 403 insufficient_scope from a pair-once outpost token
seq: 3929
status: done
priority: p1
labels:
    - gateway
    - hub
    - scopes
created: 2026-12-10T04:36:34.114688Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T23:35:25.628153Z
closed_by: claude-opus5.5-s832
---

Found 2026-12-09 (Sprint 822, todo fe554cb1 e2e): on the dev box, which is paired the default pair-once way, 'bashy member ls' exits 1 and 'bashy desktop journey next' (journey next) exits 3 with 'cloudbox: insufficient_scope (HTTP 403)'. Same exit gated and ungated, so not the gateway gate. Same class as eae7633d (today push): a pair-once host token holds only the host scope, and these hub routes require other scopes. With fe554cb1 a vendor assistant can now reach member and desktop reads through run_tool, so they fail for every default-paired outpost. Fix where the cause lives (hosted): decide which owner-content routes admit the host scope for the owner's own account, as 6af2b537 did for content write; then the CLI error names the fix. Repro: bashy member ls; bashy journey next.

## Reopened (2026-12-10, after the v0.18.104 deploy): live still 403

Live check on the dev box against ai.dhnt.io v0.18.104 (deebaab5, contains cd2ea549): `bashy member ls` -> `cloudbox: insufficient_scope (HTTP 403)`; `bashy desktop journey next` -> `{"code":"insufficient_scope","exit":3,"status":403}`. `bashy today push` with the same pairing works (`pushed ...`). The accepted fix passed its unit tests (GET /api/v1/desktop/journey with a host-scoped fake token), but the live request is still refused, so the cause is elsewhere: the live credential's actual scopes, another middleware layer before the route, or the CLI calling a different route/method than the tests model. Root cause against the live shape (decode the token's scopes, trace which check returns 403), fix where it lives, then re-verify live after the next hosted train.

## Root cause found (2026-12-10, cloudbox run #43, live read-only GETs)

Product bug in the CLI (yoke pkg/fleet), not in cloudbox: `NewMemberClient` (shared by `bashy member` and `bashy desktop journey` / `bashy journey`) replaces the paired host token that ResolveMaster resolved with `$HOME/.config/bashy/master-token`, on the stale assumption that host tokens are identity-only. A legacy master-token holding only tasks:read/tasks:write gets the 403; the host token gets 200 on GET /api/v1/members and GET /api/v1/desktop/journey against the live hub (f07682c8 and cd2ea549 are correct). Fix in yoke: reads prefer the resolved host token (fallback to master-token only when none); writes keep an owner token with members:write/desktop:write; a 403 insufficient_scope names the credential used and the fix. Regression test with a fake hub that admits the host token for reads and refuses a tasks-only master-token, both files present. Workaround: remove or replace ~/.config/bashy/master-token.

## Fix merged (2026-12-10)

yoke main: fleet uses the paired host token for member and journey reads (codex run #84, gate host go test ./pkg/fleet ok incl. a regression with a tasks-only master-token present). Open until a bashy build that pins this yoke is verified live (`bashy member ls`, `bashy journey next` from a pair-once outpost) on the next bashy release.
