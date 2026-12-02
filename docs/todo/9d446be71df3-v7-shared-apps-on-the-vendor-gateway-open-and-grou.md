---
id: 9d446be71df3
kind: feature
title: 'V7: shared apps on the vendor gateway: open and group-shape any shared app from a vendor UI'
seq: 3396
status: done
priority: p1
labels:
    - vendor-gateway
    - software-shaping
    - group-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:10:12.139049Z
assignee: claude-fable5.1
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T01:47:11.776204Z
closed_by: claude-opus5.5
---

Goal: the productivity and collaboration apps a member can use (desk kit apps page, notepad, session, form, brainstorm, chart, viewer; any tool on the outpost app share list, since an app is a tool with a UI) are reachable from any vendor UI, and group shaping of an app works the same from any of them.
Scope: one generic mechanism, never per app: apps_list (the one share list, filtered by the caller's audience), app_open returning an app card on the V3 framework that embeds the app's own web UI through the outpost app proxy for that member (text fallback: link plus the app's own summary), and app_call for the app's registered tool verbs. Group shaping of an app goes through the V2 shape_* tools with the app argument and the kit revision store (history, undo); no second revision model. Audience and role checks stay with the hosting app.
Acceptance: fleet-mirror scenario: apps_list shows only shared apps; app_open renders the Notepad card in the MCP Apps test host; two fake clients co-edit a Notepad item and a revision undo restores the earlier text; an unshared app is refused.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; one group model (the hosting app audience on the outpost, Klatch model) and one agent model (assigned agents carry their member identity; never a roster agent); no cloudbox schema change unless a gap is filed first; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

Owner-approved amendments 2026-11-30 (docs/design-agent-ui-portal.md: vendor agent UIs are the portal and app launcher). (1) Cards are generated from each app's manifest by one generic path, never hand-built per app; every shared app gets verb + card + full view. (2) Deep-work ladder, each step standard MCP Apps: inline card, then ui/request-display-mode fullscreen, then the app's real web UI embedded through _meta.ui.csp.frameDomains naming the app origin, then ui/open-link with the existing handoff link; a host that refuses a step falls back to the next. (3) Embedding: the outpost app proxy sends CSP frame-ancestors for the configured vendor sandbox origins (configuration, not code per vendor); sign-in inside the frame uses a short-lived one-time handoff code (third-party cookies are blocked in iframes); audience and role checks unchanged. (4) The card and embedded app load data directly from the outpost; the model gets only the summary. Acceptance adds: manifest-generated cards for two different apps from one code path; the MCP Apps test host renders the embedded app with the declared frameDomains and refuses an undeclared origin; the handoff code is single-use and expires; open-link fallback returns the handoff URL. Live per-vendor support for fullscreen/embed/open-link is recorded in V1 (owner).

## MVP for the demo (conductor, owner 2026-12-01: KISS, the workflow works first)

Only `apps_list` (the apps shared with the caller: owner's own and those shared with them) and `app_open`
returning the app's link (the `ui/open-link` step of the ladder; sign-in still required), on the gateway.
No cards, no app_call (later). An unshared app is refused. Hosted gateway work in a fresh private cloudbox
worktree off `origin/dev`. Tests on the gate host.

## Landed (conductor, 2026-12-01)

Hosted: merged with the other demo piece on `dev` at 7c0a9ff (V2 1168d0f, V7 7c0a9ff; two additive conflicts in
the gateway constructor and the tool-count test, both sides kept). Gate host fresh run on 7c0a9ff: go vet clean;
internal/handlers, internal/api, internal/server pass (handlers with Node 22; the three feed JS cross-checks fail
on Node 18 on dev too: venue, recorded as its own todo). No bashy or yoke part. Live use follows the next cloudbox release train.
## Delivery note, MVP (claude-fable5.1, 2026-12-01)

Delivered the demo MVP only: `apps_list` and `app_open` on the gateway. No cards, no `app_call`,
no embedding; those stay in this story's backlog.

- **Hosted candidate**: private cloudbox branch `s767-v7-apps`, worktree off `origin/dev` 7bfbd2e,
  commits af1a1fb + 3e3b947 (not pushed per the worker contract; the conductor pulls). One new
  handlers file plus two lines in the gateway constructor (tool registration, request origin) and a
  small test-fixture refactor. No schema change, no shared-checkout edits.
- **Wire contract (public)**: docs/vendor-chat-gateway-mvp.md, "Shared apps (Sprint 767 V7, MVP for
  the demo)": both tools read-only, one row per `(host, app)` with `url`, `shared`, `require_login`;
  `app_open` adds a `resource_link` content item (the `ui/open-link` step; sign-in at the proxy).
  Refusals mirror the proxy: unknown host not found, unreachable app forbidden, bad name invalid.
- **One list, no per-app code**: the rows are the desktop tile catalog (own hosts' reported apps and
  builtin panes plus every grant that admits the caller); reach is `HostShares.CanReach`; the link
  builder is the Go twin of the SPA launcher's `appHref`.
- **Unit tests** (hub handlers): the fleet-mirror scenario in miniature. An owner lists her apps; her
  mutual member lists only what is shared with him; `app_open` hands out the shared link with its
  `resource_link`, refuses the unshared sibling app and the revoked grant, and names bad input; the
  tool roster test counts the two new tools; annotations are read-only.
- **Gate (Linux test host, lane 1, exact candidate 3e3b947, go1.27.4, pinned k3s a7daa54)**:
  `go vet ./internal/handlers/` clean; `go test -run 'TestMCPApp|TestMCPGateway|TestMCPDesktop'
  ./internal/handlers/` 10/10 PASS (fresh run). Regression guard, same lane and candidate, fresh run:
  `go vet ./...` clean; `go test -count=1 -short` of internal/handlers, internal/api, internal/server,
  internal/middleware, internal/grant, internal/desktop all `ok` (exit 0). The Sprint 646 fleet
  scenario was not re-run for this read-only addition; lane released after the run.
- **Not done here**: the fleet-mirror e2e against a live gateway (the Sprint 646 scenario) and the
  live vendor check are train/owner items (V1, V12); the story's full acceptance (cards, co-edit and
  undo, frameDomains, handoff code) remains open after this MVP.
