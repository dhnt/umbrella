# Vendor chat UIs and subscription agents on the full stack (Sprint 646 MVP)

Sprint 646 replaces four planning sprints:
- 642: OpenAI clients and Codex
- 643: Claude clients and Claude Code
- 644: Google clients and agy
- 645: Meta Muse clients and Muse Code

They share two goals:

- **A. The vendor's own chat is the UI.** The vendor's web, mobile and chatbox clients drive Cloudbox, Satellites,
  Outposts and Bashy. That includes software shaping.
- **B. The vendor's CLI on the owner's subscription is the agent.** It runs on the outpost through the vendor's
  official CLI.

The research in the stories of those four sprints stays as reference. The disputed points are settled here.

## Decisions

1. **One vendor-neutral gateway on the Cloudbox master.**
   - It speaks remote MCP over Streamable HTTP.
   - It authenticates with OAuth 2.1:
     - Protected-resource metadata (RFC 9728) and AS metadata (RFC 8414).
     - Dynamic client registration (RFC 7591), with a redirect allowlist made of the vendors' documented callbacks.
     - PKCE S256 and the `resource` parameter (RFC 8707).
     - Refresh tokens that rotate.
   - The authorization server is minimal and lives in Cloudbox, on the existing sign-in and scoped-token model. There
     is no external auth vendor in this path.
   - Headless clients use the existing scoped bearer.
2. **Dynamic routing, chosen per call.**
   - **Sync** is used when all of the following hold:
     - the target outpost is attached to a satellite the caller is authorized on;
     - that satellite admits the caller;
     - the host is live there.
   - On the sync route:
     1. The master exchanges the caller's token for a short-lived satellite token with the `mcp:host` scope.
     2. The satellite forwards the call over its existing outpost tunnel.
     3. The call reaches a loopback `bashy mcp serve` app on the outpost.
   - **Pull** is used otherwise. The master records a durable task with a directive, and the outpost's conductor
     pulls it over its existing session.
   - A failed sync call falls back to pull with the same idempotency key, so the work runs exactly once.
     A gated sync call is likewise re-dispatched over pull with the same key: a gated call always
     settles on the pull route (decision 3).
   - Every reply reports `route: sync|pull` (Sprint 691 adds `hosted`; see
    "Hosted route" below, so the full set is `route: sync|pull|hosted`).
   - Every delegation or gated action is a master task. A gated sync call claims the same task before the
     pull route settles it, so any client can resume it by task id, including another vendor's client.
3. **Seven tools, text first, the same for every vendor.**

   | Tool | What it does |
   |---|---|
   | `hosts` | Lists reachable outposts with their workers and credential state. |
   | `run` | Runs any bashy verb through the MCP verb atlas, gated by the verb's effects: `read` runs, writes are audited, `destroy`/`spend`/`cred`/`priv` gate to a pull-route approval (decision 3: one approval path, always on the pull route). |
   | `delegate` | Starts a worker on a host (claude, codex, agy or muse; default: the host's preference) with an idempotency key, and returns a task id. |
   | `task` | Shows a task's status, result or event tail; lists recent tasks. |
   | `reply` | Steers or clarifies a running task. |
   | `approve` | Settles an approval, bound to its digest. The owning host decides, and a remote decision fails closed. |
   | `cancel` | Cancels a task and records the outcome. |

   - Shaping is `run shape wish …` → candidate → `approve` → activate/undo.
   - Sprint 767 V2 adds eight typed `shape_*` tools on the same router; see
     "Typed shape tools".
   - A new bashy verb becomes reachable from chat with no change to the gateway.

   **Desktop tools (Sprint 641 J7).** A person with no machine has no host for
   `run`, so the master also serves eleven desktop tools directly, with no
   route. They act on the caller's own desktop only, use the same rules and
   refusal texts as the Shape button, the settings panel and `bashy desktop`,
   and are audited as `mcp-<tool>`, without patches, wishes or page input.

   | Tool | Scope | What it does |
   |---|---|---|
   | `desktop_schema`, `desktop_get`, `desktop_catalog`, `desktop_history`, `desktop_allowance` | `mcp:read` | What can change, the current look and where each value came from, the tiles, the numbered revisions, today's wish allowance or why wishes are unavailable |
   | `desktop_set` | `mcp:write` | `{patch, dry_run?, expected_revision?}`. The patch is validated against the schema and applies whole or not at all. |
   | `desktop_undo` | `mcp:write` | Steps back one change; repeat to keep stepping back. |
   | `desktop_wish` | `mcp:write` | `{wish}`. Words become a validated patch; a refusal says why and whether it counted against the allowance. |
   | `page_list`, `page_result` | `mcp:read` | Open pages and their named actions; a command's outcome, never replayed. |
   | `page_invoke` | `mcp:write` | `{page_id, action, input}` on one of your own pages; returns a command id. |

   Refusals carry a `code`: `invalid_change`, `revision_conflict`,
   `allowance_exhausted`, `not_configured`, `allowance_off`,
   `pool_unreachable` or `pool_error`.

   **Shared apps (Sprint 767 V7, MVP for the demo).** The one share list,
   reachable from any vendor UI, with no per-app code on the master. Both
   tools are read-only (`mcp:read`, `readOnlyHint`), served by the master
   with no route, and audited as `mcp-apps_list` / `mcp-app_open` with the
   outcome only (never app names, links or result text).

   | Tool | Arguments | What it does |
   |---|---|---|
   | `apps_list` | none | The apps the caller can open: those on their own hosts (the host's reported apps, then the builtin panes) and every grant that admits them, the same rows as the desktop tile catalog. One row per `(host, app)`: `host`, `app`, `owner`, `shared` (false for the caller's own hosts), `require_login`, `url`. |
   | `app_open` | `host`, `app` from `apps_list` | The `ui/open-link` step of the deep-work ladder: returns the same row as JSON text plus a `resource_link` content item whose `uri` is the app's link. Sign-in still happens at the app proxy; audience and role checks stay with the hosting app. |

   - `url` is absolute on the origin the client reached the gateway on, and
     is the app proxy link (`/matrix/h/<host>/app/<app>/<index_path>`; the
     builtin panes `shell`, `desktop` and `ssh` keep their SPA routes), the
     same link the SPA launcher builds.
   - Refusals follow the proxy: an unknown host is `api: not found`; a host
     the caller cannot reach for that app (no grant, or a revoked one) is
     `api: forbidden`; an app the owner's host does not carry is `api: not
     found`; a name with a path separator is `api: invalid argument`.
   - Later steps of the ladder (manifest-generated cards, fullscreen, the
     embedded app through `frameDomains`, the handoff code) and `app_call`
     are the rest of story 9d446be71df3, not this MVP.
4. **Direct verbs first; agents only when asked.**
   - A deterministic operation never needs a reasoning agent.
   - `delegate` picks a worker through a vendor-neutral adapter: the Sprint 584 tool YAML plus `auth.check_exec`
     and `config_dir_env`.
5. **Subscription credentials use each vendor's documented headless method only. There is never an API-key
   fallback.**

   | Worker | Credential |
   |---|---|
   | claude | `CLAUDE_CODE_OAUTH_TOKEN` from the vault, with a per-worker `CLAUDE_CONFIG_DIR` |
   | codex | ChatGPT device-code login, cached in the worker's config dir |
   | agy | One interactive sign-in, then persisted for headless use |
   | muse | Subscription-connected credential, with Contributor mode pinned off |

   - Worker states are reported honestly: ok, missing, expired, plan-limit, offline.
   - A daily probe sends Sprint 620 alerts.
   - Credentials never pass through the gateway.
6. **No push.** The model is poll plus task id. MCP Apps cards (approval, diff) are a follow-up, and the text
   fallback carries the same facts.
   **Amended 2026-11-30 (owner, Sprint 767):** the MCP Apps deferral is lifted. In-chat UI is supported
   wherever the host renders MCP Apps, through one card framework (Sprint 767 V3). The text fallback stays
   the default and carries the same facts. "No push" still holds: room_brief is the pull answer.

## Task wire contract (the pull route, and the record kept on both routes)

G2 writes this contract and O1 reads it. Both build against it independently.

**Directive.** Written as a task event of kind `directive` on `/api/v1/tasks/:id/events`, with this payload:
```json
{"verb":"run|delegate|approve|cancel|say","task_id":"…","idempotency_key":"…",
 "host":"<host name>","caller":"<opaque profile id>",
 "args":{"argv":["sprint","show","646"]}}
```

| Verb | `args` |
|---|---|
| `run` | `{argv}`, plus `tool` and `client` for a typed shape tool (see "Typed shape tools") |
| `delegate` | `{worker, prompt}`, where worker is `claude`, `codex`, `agy`, `muse` or empty for the host default |
| `approve` | `{approval_id, digest, decision: "approve"\|"deny"}` |
| `cancel` | `{reason}` |
| `say` | `{text}` |

**Outpost replies.** The outpost answers with events of these kinds:

| Kind | Payload |
|---|---|
| `ack` | `{directive_seq}` |
| `state` | `{state: queued\|running\|needs-approval\|done\|failed\|cancelled, reason}`. When a worker cannot run, `reason` is `missing`, `expired`, `plan-limit` or `offline`. |
| `approval` | `{approval_id, digest, summary, effects}` |
| `result` | `{text, exit, verified: bool}`. Asserted success is kept distinct from verified success. |

**Idempotency.**
- A second directive with the same `idempotency_key` returns the existing `task_id`. It never starts new work.
- A sync call records the same task with `route: sync`, so a fallback to pull can find it and skip it.

## Shape hand-off wire contract (Sprint 767 V14)

A vendor assistant's own UI cannot be framed in a page (owner ruling 2026-12-01), and it cannot be
launched or steered. So the Shape button does not open it. The button has a "who shapes this" picker;
the choice posts a **shape request** to the page's shape room (`Shape: <app>`), addressed `@NAME`, and
the picked agent pulls it. Two typed tools ride the existing room route, with the same Meet audience
check, OAuth client binding and idempotency as `room_post`:

| Tool | Scope | Input | Answer |
|---|---|---|---|
| `room_brief` | read | `{host, room}` | `{for_you: [request], yours: [request], choices: [choice]}` |
| `shape_handoff` | write | `{host, room, action, id?, to?, url?, title?, note?, candidate?, summary?, idempotency_key}` | the request |

On the pull route both are room directives; `shape_handoff` carries its input unchanged as
`args.shape` beside `args.ref`, `args.client` and `args.client_id`.

**Actions.** `request` (`to` is a choice id or `@address` from `room_brief`), `claim`, `candidate`
(a reference to the result, never the result), `approve`, `deny`, `show`. The caller's identity is
the signed-in member and the OAuth client the gateway attributed; it is never an argument.

**Request.** `{id, room, from, to, url, title, note, created_at, claim_by, claimant, epoch,
lease_until, candidate, summary, candidate_at, decision, decided_at, expired_at, state}`. A party
(`to`, `claimant`) is `{member, client, client_id}` for an assistant or `{agent}` for a fleet agent.

```
open ──claim──▶ claimed ──candidate──▶ candidate ──approve|deny──▶ approved | denied
  │                │
  │                └─ lease lapses ──▶ open
  └─ nobody claims by claim_by ──▶ expired
```

**Claim and lease.** This is the minimal claim that backlog 5c40de2dad8e asked for.
- The claim is a lease in the hosting outpost's claim ledger. A second claimer is refused while it
  is live, and the refusal names the holder and when the lease ends.
- Every call the holder makes (`room_brief` included) renews it. It lapses two minutes after the
  holder's last call; the request is then open again.
- A request nobody claims within ten minutes expires. The room says so once, and the person's
  `room_brief`, the Shape form and the extension popup show it.
- Only the person who asked approves or turns down. A request addressed to one client is invisible
  to the member's other clients.

**Choices.** The picker is data; no agent is named in code. A choice is
`{id, group, label, address, to}` with group `assistant` (the OAuth clients the gateway has
attributed to the member on this host), `fleet` (the host's active agents, offered to the person
whose host it is) or `owner` (what the room's owner published with `bashy meet shape publish NAME`).

A fleet agent takes the same record from the CLI: `bashy meet shape list | claim | candidate`
(`yoke/pkg/meet/reference.md`).

## Shaping walkthrough: wish → candidate → approve → activate → undo

Shaping runs entirely through the `run` and `approve` tools. The atlas entry
for `shape` carries `read, write, destroy, net, exec, spend, persist,
remote`, so every `run shape …` gates on `destroy` (versions activate and
roll back irreversibly) and `spend` (generation burns metered inference);
`write` is audited. The gate is per verb, not per subverb: even read-only
inspection (`show`, `diff`) gates, with its own digest. There is ONE
approval path: a gated call always settles on the pull route. The sync
route (`bashy mcp serve --outpost`) answers `{state: "gated",
effects: [...]}` (exit 126), executes nothing and raises nothing; the
master's router re-dispatches the same call over the pull route with the
same idempotency key, and the pull conductor raises the task-bound
digest-bound approval there.

1. **Wish.** The caller sends `run` with
   `argv: ["shape", "wish", "hello-world", "Change the greeting to Hello, Shaping!"]`.
   On the sync route the outpost answers `gated` with
   `effects: ["destroy", "spend"]` and stops. On the pull route the gateway
   resolves `shape` in the atlas, sees `destroy`/`spend`, and raises an
   `ask` approval (`source: gateway`) with
   `digest = sha256(argv, host, task_id)`. The task moves to
   `state: needs-approval` and the outpost emits
   `approval: {approval_id, digest, summary, effects: ["destroy", "spend"]}`.
   Nothing executes on either route until the approval settles.
2. **Candidate.** A second client resumes by task id (`task` shows the
   `needs-approval` state and the approval event) and settles it with
   `approve: {approval_id, digest, decision: "approve"}`. The owning host
   applies the decision through `ask.ApplyRemote`, which fails closed: a
   stale digest (the candidate changed, or the answer names another host
   or task), an unknown or expired approval, and an unallowed author are
   all refused, and the candidate never runs. On allow the conductor runs
   the wish; the candidate id comes back in `result`.
3. **Inspect.** `run shape show/diff/verify/preview hello-world CANDIDATE`
   each gate again under their own digests, then report the candidate,
   the patch, the verifier verdict, or the preview URL.
4. **Activate.** `run shape approve hello-world CANDIDATE` (shape's own
   approve verb, the sealed activation gate) gates on `destroy`, settles
   through `approve(digest)` a second time, and activates the candidate.
5. **Undo.** `run shape undo hello-world` gates the same way and restores
   the previous version through the trusted gate.
6. **Refusals.** `decision: "deny"` ends the task as `cancelled` with
   reason `denied`. An approval nobody answers is denied after the bounded
   wait (`DenyUnanswered`) and the task ends as `cancelled` with reason
   `approval-unanswered`. Either way the candidate never executes.

## Member-host app discovery and tool calls (Sprint 781 B4)

The gateway keeps a fixed, vendor-neutral tool list. A signed-in member selects
one of their own paired hosts with `host`; the master routes the request to
that host's `bashy mcp serve --outpost` endpoint. The host owns the app profile,
registered commands, effect policy, approvals and audit. The gateway stores no
profile or app credentials. An absent, unreachable or non-owned host is refused;
it never falls back to the hosted runner. Sync and pull use the same task id and
idempotency key as other host calls.

| Gateway tool | Arguments | Host operation | Reply |
|---|---|---|---|
| `apps_discover` | `host`, optional `need`, `max` (1–100), `dry_run` | `apps discover [need] --max N [--dry-run] --json` | The host's `bashy-app-records-v1` JSON: ranked candidates, evidence, proposed route, next action and source failures. |
| `apps_host_list` | `host` | `apps list --json` | The host's `bashy-app-action-v1` JSON: connected apps and machine inventory, with secret *names* only. |
| `apps_add` | `host`, `name`, optional `dry_run` | `apps add name [--dry-run] --json` | The host's `bashy-app-action-v1` JSON: status, route, reason, digest, approval and next action. |
| `apps_build` | `host`, `name`, optional `dry_run` | `apps build name [--dry-run] --json` | The same action schema, including the generated command only after the host's checks and approval. |
| `list_tools` | `host` | List that host's currently registered commands | Tool names, synopsis, usage, group and capabilities from the host at call time. |
| `run_tool` | `host`, `name`, `args` (argument array), optional `stdin`, `dir`, `env` | Call that command on that host | The host's MCP tool result, including structured output where supplied. |

`apps_list` remains the existing hosted, read-only shared-app launcher list
described under “Shared apps”. `apps_host_list` names the member-host inventory
explicitly, so an agent looking for apps on a host can guess it and each tool
name has one reply schema. `list_tools` and
`run_tool` likewise target the member's host, not the master's static tool
catalog. A registered command added after the vendor connects appears in the
next `list_tools` result and can be named in `run_tool` without reconnecting.
Listing every dynamic command as a native gateway tool is separate work
(`0fbc6e9efdf8`).

The host runs the apps skill-script and returns its JSON as data, without
reinterpreting candidates or running fetched text. For `apps_add` and
`apps_build`, that script requests digest-bound approval and answers JSON with
`status:"gated"` and an approval ID while the decision is pending. The gateway
also marks that reply `state:"gated"` with `effects:["write"]`; it preserves
the script JSON as the text payload and claims no execution key. After the
person approves on the host, the caller repeats the action. The script checks
the approved digest before registration; the gateway records the resulting
reply against the execution key so a retry does not execute again. Approval of
one digest cannot authorize changed content or another host. A dry run does no
registration or approval. The host applies its normal effect policy to
`run_tool`, records the call in its MCP audit, and makes gated effects follow
the existing pull-route approval path. A refusal or gated sync call claims no
execution key. A successful call records the key so a sync retry or pull
fallback cannot execute it twice. Both the JSON payload and any error
remain attributable to the chosen host and task.

## Knowledge base tools (Sprint 781, todo c6e9e10f1067)

Owner goal 2026-12-01, one address: an agent pointed at the site needs
nothing else. The first line of `/agents.txt`, of `/llms.txt` and of every
agent block says to start at `/kb/start-here.md` (the map), then
`/kb/index.json`; the server card carries the same two addresses.

The general gateway profile lists two read-only tools over the same pages:

- `kb_search`: arguments `query` and optional `max` (10 by default, 20 at
  most). Answers a ranked list of slug and title; an empty list for no
  match.
- `kb_show`: argument `slug` (with or without `.md`). Answers the page as
  Markdown, the same bytes as `/kb/<slug>.md`, capped in size. An unknown
  slug answers the same not-found shape as the other tools.

Both need the read scope, take no idempotency key and change nothing. They
are not on the shaping-only profile, whose tool list is fixed.

Not done here: the local MCP server (`bashy mcp serve`) does not list these
two tools; an agent on the machine reads the same pages with `bashy kb`.

## Typed shape tools (Sprint 767 V2)

The walkthrough above stays as it is: `run shape …` keeps the verb's gate.
Beside it the gateway lists eight typed tools, because a model fills a typed
tool better than an argv, and because a typed tool can carry the gate of its
own subcommand. They are a second way in to the same shaping service, not a
second implementation: on the host every one of them is the per-site MCP
shape handler (bashy `internal/agentos/mcp_site.go`) over yoke `pkg/shape`.

| Tool | Arguments | Effects | Gate |
|---|---|---|---|
| `shape_list` | `host, app` | read | none |
| `shape_show` | `host, app, id` | read | none |
| `shape_diff` | `host, app, id` | read | none |
| `shape_preview` | `host, app, id` | read, exec | none |
| `shape_verify` | `host, app, id` | read, exec | none |
| `shape_wish` | `host, app, request` (`page`, `element`, `agent` optional) | read, write, net, exec, spend, persist | none: the spend is admitted by the owner's inference budget when the shaping agent is launched |
| `shape_approve` | `host, app, id` | read, write, destroy, persist | digest-bound approval |
| `shape_undo` | `host, app` | read, write, destroy, persist | digest-bound approval |

The table is one Go value, yoke `atlas.TypedTools`, read by both routes, so
a tool has the same effects and the same gate whichever route carries it.
This adds no gating: it states per tool what the per-subcommand effects
(todo `1d91d26edc7c`) already imply, and `shape reject`, `restore`,
`release` and the rest stay reachable through `run` only.

**Who may call what.** As on the per-site MCP, the caller's tier and shape
scope come from the outpost relationship stamp, here signed with the gateway
app's key. The owner may call all eight. A member whose circle and group are
in the app's `shape` scope may call `shape_show`, `shape_preview`,
`shape_verify` and `shape_wish`, and gets the member view (no host paths, no
other person's address). A member outside the scope is refused those three
inspection tools; their `shape_wish` is filed as a request on the owner's
queue. An account holder, an anonymous caller and a caller with no
relationship stamp are refused every tool. A refusal names the caller, the
tier and the tool.

**Sync route.** `bashy mcp serve --outpost` serves the eight tools next to
`run_tool`. The master forwards a typed call with three headers:

| Header | Value |
|---|---|
| `X-Gateway-Task-Id`, `X-Gateway-Idempotency-Key` | as for every sync call |
| `X-Gateway-Client` | the calling client's name: the OAuth client name the vendor registered (or its Client ID Metadata Document name). One line, at most 64 characters; the host cleans it and treats it as attribution, never as identity |

The host answers in this order, and the order is the security property:

1. The tier and scope check. A refused caller gets `refused: …` and the
   call ends here: nothing is claimed and nothing is handed to the pull
   route.
2. The gate. `shape_approve` and `shape_undo` answer
   `{state: "gated", effects: ["destroy"]}`, execute nothing and claim
   nothing, exactly like a gated `run_tool` call.
3. Otherwise the call claims its idempotency key and runs. The reply is
   `{app, verb, principal, result}`.

**Pull route.** A typed call is a `run` directive that names its tool:

```json
{"verb":"run","task_id":"…","idempotency_key":"…","host":"<host name>","caller":"<opaque profile id>",
 "args":{"tool":"shape_approve","argv":["shape","approve","<app>","<id>","--json"],"client":"<client name>"}}
```

- `argv` must be exactly the tool's own command line:
  `shape <subcommand> <app> [<id>|<request>] --json`. The conductor refuses
  anything else (`gated-effect`, exit 126), so a tool name cannot lend its
  gate to another subcommand or to an extra flag. `page`, `element` and
  `agent` of a wish are sync-only.
- With `tool` set the conductor uses the tool's effects and gate. Without
  it the directive is the plain `run` of the walkthrough, with the verb's
  gate.
- The approval is unchanged: `digest = sha256(argv, host, task_id)`, raised
  by the conductor, settled by `approve` through `ask.ApplyRemote`.
- `client`, when present on any `run` directive, is passed to the command
  as `BASHY_SHAPE_CLIENT`.

The conductor runs as the host owner and cannot see a relationship stamp.
So **the master sends a typed shape call over the pull route only for the
owner of the host.** A member's typed call is sync-only: when the sync
route is unavailable it is refused with that reason, and a `gated` answer
is the only sync reply the master re-dispatches. A `refused` answer is
final.

**Attribution.** Every decision line a typed call writes carries the client
name, and the shape ledger lists the clients of each attempt in order of
first appearance: who wished, who verified, who activated, who undid.
`bashy shape ledger APP` prints them as a `client` line and
`--json` as `clients`. Read-only calls write no decision line; they are in
the MCP audit log like every other call. A change made on the host itself
has no client and the field is absent.

## Hosted route (Sprint 691 H3)

> **Status: reviewed and approved by the cloudbox owner (2026-11-24).** The master-side
> implementation is tracked as cloudbox todo `eed85934`, referenced here by
> id only (never quoted).

The gateway's route set is `sync | pull | hosted`. Every reply reports
`route: sync|pull|hosted`. The hosted route runs the call on a
dhnt-provisioned, on-demand `bashy mcp serve --hosted` runner acting as the
caller; it is the fallback for cloudbox-registered users who have no live
paired outpost.

**Routing rule (chosen per call, in order).**

1. **Live paired outpost → `sync`.** If the caller has a paired outpost that
   is live (attached to an authorized satellite that admits the caller), the
   call takes the sync route exactly as in decision 2. A live outpost always
   wins.
2. **Registered caller with no host, or host offline → `hosted`.** If the
   caller is cloudbox-registered and has no paired outpost, or the paired
   outpost is not live, the master dispatches the call to a hosted runner.
3. **Owner-host-bound verbs → `pull` as today.** A verb bound to an app that
   lives on someone's outpost (the owning host must execute it) never takes
   the hosted route; it follows the pull route and its durable task exactly
   as before, even when the caller would otherwise qualify for `hosted`.
   A failed sync call still falls back to pull with the same idempotency
   key (decision 2); the hosted route does not change that fallback.

**Per-call identity and secrets token.** For each hosted call the master
mints a versioned identity and a caller-scoped `secrets:read` token, sent
as one header (H1, `bashy docs/mcp-server.md` "Hosted runner", bashy
`5d160655`):

```
X-Bashy-Hosted-Identity: v1.<base64url payload>.<HMAC-SHA256>
```

The payload fields are `schema`, `caller`, `task_id`, `idempotency_key`,
`secrets_token`, `issued_at` and `expires_at`; the TTL is at most 5 minutes.
`caller` is the opaque profile id of the registered caller and is the
principal for the call. `task_id`/`idempotency_key` are the master task's
ids, so a retry with the same key never starts new work. `secrets_token`
is scoped to `secrets:read` for that caller only; the runner pulls the
caller's vault secrets itself (for example under `bashy secret exec`), no
credential passes through the gateway, and nothing persists after the call.
The signature is HMAC-SHA256 over the payload with a **shared symmetric
runner key** (not public-key material), provisioned at registration and
held `0600` on the runner. The runner verifies per request and fails
closed: an unsigned, expired or replayed identity is refused and nothing
runs.

**Gated calls settle by the caller on the master.** The effect policy is
unchanged: `read` runs, writes are audited, and
`destroy`/`spend`/`cred`/`priv` gate. On the hosted route there is no owning
host, so the runner executes nothing for a gated call and answers `gated`
with its effects; the caller settles the approval on the master through the
existing `approve` tool, bound to its digest (`approval_id`, `digest`,
`decision: "approve"|"deny"`). This is the one exception to decision 2's
"owning host decides": with no owning host the caller is the settler, and a
remote or stale-digest decision still fails closed. A denial, or an
approval nobody answers within the bounded wait, ends the task as
`cancelled` and the gated call never executes.

**Approved re-dispatch.** After the caller approves on the master, the
master re-dispatches the call with a fresh identity carrying a **new
idempotency key** and an approval block `{approval_id, digest, effects}`.
The runner allows exactly those `effects` for that call and no others; a
digest mismatch answers `gated` again and nothing executes (runner side:
H1b `94c3aa2293c4`).

**Audit.** The master logs `mcp-hosted`; the runner logs `mcp:<tool>` with
the caller as principal.

**Runner registration.** A hosted runner is registered with the master
before it may receive calls. At registration the master provisions the
shared symmetric runner key (see above); the runner holds it as a `0600`
key file re-read per request, loopback only, failing closed on any
verification error. An unregistered runner, or one whose key does not
match, receives no hosted calls. Provisioning and key rotation are
master-side operations tracked by the cloudbox ticket referenced above;
this document specifies only the public wire: the identity header in,
`route: hosted` on every reply.

**Connected accounts.** A hosted user connects a Google account through a
portal consent step on the master. The step completes the user's own
bring-your-own-project OAuth client — there is no dhnt-owned Google OAuth
client — using a web redirect to the master (no browser loopback callback
on a host, since there is no host). On consent the master writes the
resulting refresh token to the user's vault under
`google/<acct>/credentials`, where `<acct>` names the connected account.
Hosted calls then project that vault entry into the call for its duration
only; the account list is derived from the vault names (`google/*`), with
no second inventory. A user who also has a laptop may instead run
`bashy google auth-login` there and push the credential with
`bashy google auth-export --to-vault`.

## Shared Meet rooms for the Sprint 767 demo

| Tool | Arguments | Result text |
|---|---|---|
| `room_list` | `host` | JSON array of open Meet rooms available to the signed-in member |
| `room_read` | `host`, `room`, optional `after` sequence | JSON page with `events`, `next` and `more` |
| `room_post` | `host`, `room`, `text`, `idempotency_key` | JSON transcript entry for the post |

Use the durable `id` from `room_list` as `room`. A leading `@NAME` uses
Meet’s existing addressee resolver. Room posts carry the authenticated
member as the speaker and the OAuth registration as `oauth_client`
with `id` and `name`. Reuse the same idempotency key when retrying a post
from the same OAuth client.

The hosting outpost checks the Meet app audience at execution. Room access
also follows the room’s existing human attendees. A vendor connection
acts on behalf of its signed-in member and needs no agent seat.

The gateway uses the existing sync/pull router for these calls. A live
authorized satellite can carry the member’s identity and OAuth client to
the hosting outpost. Other calls settle through the hosting outpost’s
conductor. An accepted call may return a queued task. Use `task` with that
`task_id` to retrieve the result.

## Clients in the MVP

| Vendor | A: UI | B: outpost worker |
|---|---|---|
| Anthropic | claude.ai web and desktop (custom connector); mobile reuses it (pilot) | Claude Code `-p` |
| OpenAI | ChatGPT Work plugin; iOS/Android as qualified | Codex `exec` |
| Google | Gemini web Custom Connected App; mobile auto-syncs | agy `-p` stream-json |
| Meta | Muse Connector Platform submission pack only. Live use waits on Meta's review. | Muse Code `exec` |

## Open live checks

These are moved to stories C1 and E1. Each needs operator authorization before it runs.

- **Anthropic:** Claude Duet reuse of custom connectors; whether the Agent SDK may run on a subscription (policy).
- **OpenAI:** the Android Cloud UI; the mobile browser; per-plan gates; headless device-code login.
- **Google:**
  - Whether Gemini accepts the DCR redirect, and the `auth_complete` loop.
  - The Keep Activity and Workspace gates.
  - How agy refreshes its subscription login when running headless.
- **Meta:** token lifetimes and callbacks; how long the connector review takes; how Contributor mode behaves on each
  host.

## Stories

| Story | Scope |
|---|---|
| G1 | OAuth 2.1 authorization server on the master |
| G2 | `/mcp` endpoint, the seven tools, the pull route |
| G3 | Sync route and dynamic router, master and satellite |
| O0 | Loopback `bashy-mcp` outpost app trusting the forwarded identity |
| O1 | Conductor directives `run`, `delegate`, `approve` and `cancel`; idempotency; result write-back; conductor as a service |
| O2 | Worker adapter fields, vault credential projection, worker-state JSON |
| O3 | Effect gating to digest-bound approval on both routes; shaping walkthrough |
| C1 | Client setup guides; Muse submission pack |
| E1 | End-to-end acceptance on the fleet-mirror venue |

G1 to G3 live in the hosted repository. Their public contract is the OAuth and MCP standards above, plus
`/api/v1/tasks`.
