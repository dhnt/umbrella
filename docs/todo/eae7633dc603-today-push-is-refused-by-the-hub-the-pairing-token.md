---
id: eae7633dc603
kind: bug
title: 'today push is refused by the hub: the pairing token has scope host, PUT /api/v1/content/today requires content:write'
seq: 3898
status: done
priority: p0
labels:
    - today
    - outpost
    - hub
created: 2026-12-09T17:25:43.023218Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T04:36:27.205542Z
closed_by: claude-opus5.5-s822
---

Found 2026-12-09 on the dev box after installing bashy main cd12913 (rc.49 candidate) and running `bashy today install`. The one-minute today-push job runs, but every push gets 403 `{"code":"insufficient_scope","granted_scopes":["host"],"required_scope":"content:write"}`. The push sends the outpost pairing token (`examples/today/runner/engine.bsh` `pairedHub`, the pairing's cloudbox token). `bashy outpost check` reports everything ok (paired, online through the satellite), so the error's named fix does not fix it.

Root cause (wire level): the hub's content route requires `content:write` and the pairing token carries only `host`. Either the hub admits an owner's host token for that owner's own content, or pairing and credential renewal mint `content:write`. The two halves were built apart (story e78a4e636b18, Sprint 816); its acceptance named a live check on the dev box, and no record of one exists. Sandbox fakes do not check scopes.

Effect: dhnt.io and MCP today never get a push from this outpost. The intake half still runs: `today push` builds `today --json` first, which runs the inbox and chat read intake each minute.

Also fix the error text: it must name the real cause and the command that fixes it.

Cause found 2026-12-09: the hub catches older outpost tokens up to its canonical outpost scope set (which includes content:write) only through the owner's "Refresh scopes" action on the Hosts page (an account session; an outpost token is refused there by design). This outpost's token dates from 2026-11-14 and holds only `host`. bashy d5147508 makes the push error name that cause and that fix instead of `outpost check`. Open: the owner refreshes scopes once; follow-up for an agent-runnable path (no person click) is a hosted change.

2026-12-09 18:36 UTC, after the owner ran Refresh scopes: the push is still refused (granted `host`). Root cause, corrected: an outpost paired through the default pair-once flow holds a host token whose only scope is `host`; Refresh scopes catches up only the older named outpost tokens, so it never reaches a pair-once token. The content route requires `content:write` and does not admit `host`, so no outpost paired the default way can push today. Classified: product defect on the hosted side (the route and the pairing flow were built apart; the story spec says the push uses the owner's outpost token). Fix where the cause lives: the hub's content write route admits the owner's host token for that owner's own content (the bearer middleware already supports an alternate scope). Needs a hosted change and a deploy on the release train; no bashy change. The bashy error text now points at Refresh scopes, which does not help pair-once outposts: correct it once the hosted fix is decided.

2026-12-09 18:5x UTC: the agent ran Refresh scopes on the hub Outposts page in the owner's signed-in browser (bashy browser live, owner asked). The next push is still refused with granted `host`, confirming the root cause above: Refresh scopes does not reach a pair-once host token. (The earlier note assumed the owner had refreshed; they had not.)

Fixed on the hub side 2026-12-09: cloudbox dev 6af2b537 (fast-forward of fce1a5e6). The content write route admits the host scope as an alternate; the handler resolves the calling host from the token's host binding (as the chat ticket and chat buffer routes do); an unbound host scope and unrelated scopes are refused; outpost-* tokens unchanged. Test: TestOwnerContentPutAcceptsPairOnceHostBearer. Gate host (Windows test host, Ubuntu WSL, Go 1.27.4, k3s copy whose go.mod matches pin a7daa544): default build passes and api, handlers, middleware, server, auth pass; cloudbox_satellite build passes and api, middleware, server, auth pass; handlers has 2 failures (TestMCPAppsListAndOpenAttachedOutpost, TestGatewayRoomCardMemoryOAuthToOutpost) that fail identically on the base fce1a5e6 ("no such table: satellites" in the satellite-build test DB): pre-existing test defect, not this change. bashy d21a0ac9 makes the push refusal name the hub-side fix for pair-once outposts. Live: ships with the hosted train (release manager informed); acceptance is a push landing after that deploy.
