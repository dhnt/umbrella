# Plan: every app is a facet of one app that renders and shapes per person

Status: approved by the owner 2026-12-09 with decisions D1 to D4 below;
a dedicated sprint runs it now (cross-repository: yoke, bashy).

Owner decisions (2026-12-09):
- **D1** shared app data is opt-in (`"data": "app"` in `shaped.json`).
- **D2** visitor shaping is curated personalization only: options the owner
  offers, chosen by the visitor, stored with the visitor, no model call (the
  website starter's model).
- **D3** member sub-roles are any group the owner defines; `admin` and
  `contractor` are the starters' examples.
- **D4** a dedicated sprint, now.

## Requirement (owner, 2026-12-09)

Validate the kb recipe `create-a-shapeable-app-from-a-brief` and the five
starters (artisan, professional, storefront, household, club) against:

- **a)** every app is shapeable by agents, through the CLI and so through MCP;
- **b)** every app is multi-faceted: views for, and shaped by, each
  perspective (public visitor, owner, member such as an admin or a
  contractor), and pluggable into Today. All apps are organic parts of one
  app that shapes and renders to each user.

## Validation result: not met

The starters and the kb page pass their own tests, which run each starter
as a standalone server (`bin/<app> -data DIR`). They do not meet a) and b)
once installed as a shaped app in the console, which is what
`bashy <starter> install` does. Findings, from the code (not a live run):

| # | Gap | Evidence |
|---|---|---|
| G1 | **Data is per person, not per app.** The console starts one server process per (app, version, principal) with that principal's own `$DATA`; an anonymous visitor gets a scratch directory removed when the server stops. A visitor's request or RSVP therefore never reaches the owner's records. Members share the owner's data only when they hold a shaping scope on an owner-hosted app. | `yoke/pkg/webconsole/shaped.go` (`handler`, `dataDir`, `store`), `shaped_server.go` (process key, `EnvSet`) |
| G2 | **The app learns who, not what relationship.** The console passes `BASHY_PRINCIPAL` (per process) but not the relationship (owner, member with circle and groups, account, visitor, anonymous). The starters ignore it and use their own shared passcode with one fixed login per app. Nothing declares or routes facets, so a member, admin or contractor facet cannot be activated without redesigning the app: the blueprint is missing, not only the views. | `shaped_server.go` `EnvSet`; starters' `*Authorized` functions |
| G3 | **The CLI does not reach the console-hosted app.** Each starter's `.bsh` defaults to a fixed loopback port (`ARTISAN_URL=http://127.0.0.1:8091`, ...), while the console runs the shaped app on a random loopback port behind `/<app>/`. CLI and console are two separate deployments. | `examples/*/*.bsh` url defaults |
| G4 | **Agent shaping is CLI-first, MCP partial.** `bashy shape wish/diff/preview/approve APP` works from the CLI. Typed MCP shape tools exist only on the outpost gateway (`bashy mcp serve --transport http --outpost`) and the site profile; on the default local MCP an agent reaches them only through the generic run-command tool. Shaping a server-based starter by a wish is allowed by the code but has not been run. | `bashy/internal/agentos/mcp_gateway_shape.go`, `mcp_site.go` |
| G5 | **No Today contract.** Today reads a fixed list of bashy verbs. Apps contribute only through the visitor's receipt store (`apps/orders`), plus a storefront-only environment variable for the owner side. No app can add owner, member or visitor rows of its own. | `bashy/examples/today/runner/engine.bsh` |
| G6 | **Visitors cannot shape.** Strangers (anonymous, account, visitor) are refused shaping by design on owner-hosted apps. The only visitor-level personalization today is the website starter's curated, client-side wishes. | `yoke/pkg/shape/service.go` (`AdmitsScope`), `shaped_candidate.go`; `bashy/examples/shaping/website/README.md` |
| G7 | **The kb page overclaims.** Its bar item 11 ("works out of the box after install") and its passcode-based owner side describe the standalone run, not the console-hosted app. | `bashy/kb/defaults/pages/create-a-shapeable-app-from-a-brief.md` |

What already exists and is reused, not rebuilt: per-person versions of an
app (each principal's active revision), owner-defined shaping scopes
(`edit`, `shape`, `approve` by circles AND groups or emails), signed
relationship stamps (owner, member, account, visitor) on the outpost and site
MCP routes, the website starter's audience model and private fields by
audience, the receipt schema `dhnt.order/v1`, and Today's `apps orders` row.

## Model: one app, many facets

- **Code and views are per person** (unchanged): each person sees and shapes
  their own version; the owner's version is the base for everyone else.
- **Data is per app**: one record store for the app, owned by the owner.
  Each request carries the caller's relationship; the app decides what each
  facet may read and write (a visitor sees the public data and their own
  submissions; a member sees what their group allows; the owner sees all).
- **Facets**: `owner`; `member` with the owner's groups as sub-roles (an
  `admin` group, a `contractor` group, any other the owner defines);
  `account` (signed in, no relationship); `visitor` (a known visitor id);
  `anonymous`. The same names as the existing relationship stamps.
- **The blueprint, not every facet** (owner, 2026-12-09): an app need not
  build every facet. It must carry the blueprint ("gene") for all of them,
  so a dormant facet is activated later by a wish from the participant who
  needs it, without a redesign. The blueprint is: the facets declared in
  `shaped.json` (each `active` or `dormant`, with its view, its data access
  and its Today rows named); requests routed by relationship, with a
  dormant facet answering as the nearest active one (a member as a
  visitor, say) and saying how to activate it; data access checked per
  facet in one place; a Today hook per facet that returns no rows while
  dormant; and a CLI verb group per facet. Activating a facet is then one
  wish that fills the named slots.
- **Today is the frame**: every installed app contributes rows to each
  person's Today for that person's facet (owner: new requests; member:
  assigned work; visitor: their receipts), through one contract.
- **Data access is first-class CRUD per facet** (owner, 2026-12-09): the
  consumers are agents acting for their owners. Every record kind an app
  keeps has create, read, update and delete operations, each allowed or
  refused by the caller's facet and the owner's permissions, and each is a
  verb of the app's command (so an MCP tool too). Pages are views over the
  same operations. Y1 gives the app the facet on every request (headers
  `X-Bashy-Facet`, `X-Bashy-Principal`, `X-Bashy-Circle`, `X-Bashy-Groups`,
  set only by the console).
- **Agents first**: every facet's actions are CLI verbs of the app's command,
  reaching the console-hosted app as the calling person, so MCP comes with it.

## Minimal alternatives considered

1. **Keep standalone servers** (the starters as they are, outside the
   console): no work, but no per-person versions, no console identity, and
   shaping changes a copy nobody serves. Rejected: fails a) and b).
2. **Owner-hosted apps share the owner's data for everyone** (extend the
   existing owner-line mapping to visitors): smallest yoke change, but
   visitors would then also run the owner's version and could not have their
   own. Rejected unless D1 chooses it.
3. **Proposed: shared app data opt-in plus a signed relationship header.**
   A shaped app declares `"data": "app"` in `shaped.json`; the console then
   gives every principal's process the app's one data directory and forwards
   the caller's relationship on each request. Existing per-person-data apps
   are unchanged.

## Stories (MVP, owner reminder 2026-12-09: KISS)

Four stories. One starter (club) proves the pattern before it is copied.
In the spirit of shapeware (owner, 2026-12-09): the first cut need not be
perfect; it is shaped later to meet needs. Each story proves its behavior
once; what is found later becomes a wish or a follow-up todo.

| Story | Repo | What | Acceptance |
|---|---|---|---|
| Y1 | yoke | Console: `shaped.json` `"data": "app"` runs one server process for the app with the app's one data directory, whoever calls (so writers are serialized by the app itself); each proxied request carries the caller's relationship (`X-Bashy-Relationship`, `X-Bashy-Principal`, `X-Bashy-Groups`), set only by the console, stripped from inbound requests. Default unchanged. | console tests: a visitor's POST reaches the owner's process; a per-person app still isolates data; spoofed inbound headers are removed; each tier arrives as stamped |
| B1 | bashy | Club carries the facet blueprint: facets declared in `shaped.json` (visitor, owner active; member groups such as `admin` dormant, plus the curated visitor options of D2); routing by the console's relationship (passcode kept only for the standalone run); one per-facet access check; a dormant facet answers as the nearest active one and names the wish that activates it; `club.bsh` reaches the console-hosted app by default (`--url` for standalone). | club tests per active facet and for the dormant answer; one test activates the `admin` facet by a wish-sized change (a view and an access rule); CLI test through every verb against the console with fake principals |
| B2 | bashy | Today contract: `bashy APP today --json` returns rows `{id,title,count,next}` for the caller's facet, none for a dormant facet; Today calls it for every installed app that has it. | Today contract test with two apps and three facets, one dormant |
| B3 | bashy | Copy B1 and B2 to artisan, professional, storefront and household; update the kb page `create-a-shapeable-app-from-a-brief` (blueprint in the bar, facets from the console, `"data": "app"`, the Today verb); validate the page with a fresh agent building a new app from a brief. | each starter's tests per facet; a fresh agent's app passes the page's checks; page status validated |

Dependencies: Y1 before B1; B1 before B2 and B3.

Not in this sprint: typed MCP shape tools on the local profile. Decision: the
CLI plus the generic run-command tool is the MCP surface (CLI base, MCP free);
revisit only on a recorded need.

## Owner decisions (settled)

- **D1** Data model: shared app data as an opt-in field (proposed), or as the
  default for apps with a server.
- **D2** Visitor shaping: none (today's rule), or curated personalization
  only (the website model: chosen options, no model call, stored with the
  visitor), or full per-visitor versions (needs a cost and abuse policy).
- **D3** Member sub-roles: fixed names (`admin`, `contractor`) or any group
  the owner defines, with `admin` and `contractor` as the starters' examples
  (proposed). Which facets each starter ships active is part of S3; the rest
  ship dormant.
- **D4** Sprint: open a dedicated sprint for S1 to S7, and its timing
  relative to the release train.

## Compatibility, risks, rollback

- `"data": "app"` is opt-in; existing shaped apps keep per-person data.
- Shared data, concurrent writers: a `"data": "app"` app runs one process,
  and the starters already save atomically under one mutex.
- One process means one version: a person's own shaped version of a
  shared-data app is served only through its views until per-person
  processes over shared data are needed; recorded as a follow-up, not built.
- The relationship header is trusted only from the console; S2's stripping
  test is the security gate. A hub compromise must still not reach outposts:
  the header is set by the outpost's own console, never by the hub.
- Rollback: remove the field from a starter's `shaped.json`; the console
  falls back to per-person data.

## Test hosts and budget

Unit and console tests on the dev box (no containers). The end-to-end check
(three fake principals through the console, sandbox fakes) runs on the gate
host. No hosted change; nothing ships before the next release train.

## Outcome (Sprint 823, 2026-12-09)

All four stories accepted.

| Story | Landed | What |
|---|---|---|
| Y1 | yoke 131464e7 | console: opt-in `"data": "app"` (one process over the owner's data dir); `X-Bashy-Facet`, `-Principal`, `-Circle`, `-Groups` on every proxied app request, inbound copies dropped |
| B1 | bashy 56d0d089 | club: facet blueprint (`cmd/server/facets.json`), CRUD `/api/{kind}` per facet, dormant admin, curated visitor options, console-first command |
| B2 | bashy 81f26173 | Today contract: `GET <mount>/today.json` rows per facet; Today reads every registered app |
| B3 | bashy 0d4ac81b, 3541866e, 3925d7b7 | artisan (assistant), professional (contractor), storefront (clerk), household (sitter, private) follow club; kb recipe updated and validated |

Validation: a fresh agent with no other context built a community-garden
volunteer-shift app from a one-line brief using only the kb page
`create-a-shapeable-app-from-a-brief`; every verification check passed and its
findings were fixed the same day.

Follow-ups (not in this sprint):
- todo 02a0c1f8: the app registry ignores `BASHY_HOME`/`XDG_CONFIG_HOME`, so
  tests cannot isolate a registration (the default-console-URL test step was
  removed for that reason).
- A person's own shaped version of an app with `"data": "app"` (one process
  serves the owner's version for everyone).
- Remote members reaching an owner's app (today: the local console's owner
  and console-paired callers).
- Visitor options beyond the starters' fixed filters (an option the owner
  adds by data needs a matching filter in code today).
