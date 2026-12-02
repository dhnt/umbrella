# Tessaro gateway and plugin qualification — Sprint 772

Checked 2026-12-02 for story #3455 (`3f893a2d4bd4`). **Source inventory complete;
marketplace qualification remains pending.** This is one shapeable workflow,
shipped as one plugin for OpenAI and Claude: initially one owner holds every
role; later invitations add members to links. Use cases reshape that owner's
copy, not separate workflows or new starters.

## Evidence boundary and identities

- Umbrella checked source: `69210e0279967648eea82bf05a98450d3d09da15`.
- Bashy checked source: `9c6db2bd701ef3c7bca119dbf19869fa51a8387f`, equal to
  public main fetched during this audit. No submodule or branch was changed.
- The effects table dependency is Yoke `96aeb1db74f31c5b2d83eb51da592e2eab95c73c`,
  matching Bashy's versioned dependency.
- Sprint 767 closure announcement reports hosted candidate `eac99a5`, final
  rerun 680/680, and umbrella pin record `2a56dc0d9`. This is attributed
  fleet-mirror evidence, not an independently repeated result in this audit.
  It includes the served V5 skill parity and attached-outpost `apps_list`
  fixes required by this story. No production deployment is inferred.
- The supplied 32-tool list is the conductor's connected **owner-account**
  observation on this date. It is not a clean scoped-reviewer observation.
- This audit executed no remote gate jobs, OAuth sign-in, or production probe.
  Evidence is source-level and attributed fleet-mirror only. Production
  artifact identities and qualification come from the coordinated release train.
  A released binary/container digest was not independently checked here.

The checked package identifies itself as `bashy-shapeware` version `0.1.0`.
These are SHA-256 identities of source artifacts, not signed release bundles.
Paths below are relative to `bashy/examples/vendor-gateway/`.

| Artifact | SHA-256 |
|---|---|
| `plugin/.claude-plugin/plugin.json` | `4de518360c8af74dc6b252d656a5387e3e954c35cc4390809f017f3220b33830` |
| `plugin/plugin.json` | `b83d8d6b3d7b40f7ff1963923915a8b9cadbe493f2c00d1bdb0c26ee8e238d5a` |
| `plugin/.mcp.json` | `b26f9edda60a167156570d3f987ba212ce5918604f9de6311590a486327668d2` |
| `plugin/mcp.json` | `6b462b837e442d33adf7eba16642a6ac1e6f266b95171e2b90f3e3a3fb34722d` |
| `plugin/gemini-extension.json` | `89ede38522c6f7ee51326108b10a577db1786da80e24c39018e121a48858a884` |
| `plugin/skills/bashy-shapeware/SKILL.md` | `426edbf63ba33322793bbd8d13815e782e725e29e5da7a54bcaa3187a25f4944` |
| `connect.bsh` | `5c974accf2918ad7938d00adefdda513184ca97e995d3e73165fea1e8e2a12da` |

## Package inventory

Assessment uses the recorded requirements in
[marketplace findings](tessaro-marketplace-findings.md), not a new review of
vendor policy. Across the package there is no dedicated privacy policy,
verified support/contact metadata, icon, or complete reviewer dossier. Author,
repository and license fields do not substitute for these. Tool annotations
come from the server, not these manifests; no manifest restricts tools.

| File | Purpose and vendor | Gaps against the OpenAI/Claude submission baseline |
|---|---|---|
| `plugin/.claude-plugin/plugin.json` | Claude manifest; author, homepage, repository, license, keywords and HTTP MCP configuration | Required user-supplied `gateway_origin` substitutes into `/mcp`; describes HTTPS and OAuth discovery but supplies no fixed verified submission origin. Privacy/support, icon and reviewer notes missing; annotations and reduced surface need server evidence. |
| `plugin/plugin.json` | Portable agent-plugins manifest; OpenAI/Codex packaging candidate | Only schema, name, version, description and license. No origin or OAuth configuration in this file; companion configuration needs validation on the target client. Privacy/support, icon and reviewer notes absent; no annotation evidence. |
| `plugin/.mcp.json` | Claude-compatible MCP server configuration | Still points at `https://gateway.example/mcp`. Replace placeholder for submission; no OAuth metadata or annotation evidence in file. Legal/support/icon/reviewer information must be supplied elsewhere. |
| `plugin/mcp.json` | Portable Streamable HTTP MCP configuration for compatible clients, including the OpenAI package candidate | Same placeholder endpoint; no demonstrated stable origin, OAuth discovery or tool annotations. Legal/support/icon/reviewer information absent. |
| `plugin/gemini-extension.json` | Gemini extension with `httpUrl`; follow-up vendor | Same placeholder. Does not establish OpenAI/Claude packaging compliance; no discovery evidence, annotations, privacy/support, icon or reviewer notes. |
| `plugin/skills/bashy-shapeware/SKILL.md` | Cross-vendor shaping instructions, including Claude and ChatGPT | Describes PKCE, metadata and lifecycle, but endpoint is a template. References `hosts`, generic `run` fallback and a room handoff flow outside the proposed public surface. Needs a marketplace-specific revision with the one workflow and no fallback to excluded tools. No legal/support/icon metadata or complete reviewer cases. |
| `connect.bsh` | Cross-vendor checklist, discovery/401/initialize/tools-list probe and skill-index digest generator | Accepts an origin rather than establishing a stable deployment. Checklists use `hosts` and `task`; these need package-specific revision. Probe does not complete OAuth, enforce a tool allowlist, check annotations or prove vendor packaging. No privacy/support/icon or complete reviewer dossier. |

OpenAI submission evidence still needs the five positive cases, three negative
cases and walkthrough; Claude needs sample-data access and at least three
working examples. Stable HTTPS/domain control, privacy/support, icon and
reviewer instructions belong in the subsequent package story. Nothing here
submits or publishes either package.

## Proposed public tool boundary

All 32 supplied names are classified below. “Keep” is a target allowlist,
not a claim that today's gateway enforces it. Discovery is limited to the
seeded app and one workflow. The `host` value returned with an app is an
opaque routing value; it must not grant host administration.

| Tool(s) | Classification | Reason or constraint |
|---|---|---|
| `shape_list`, `shape_show`, `shape_diff` | Keep | Named shaping state and candidate inspection. |
| `shape_wish`, `shape_verify`, `shape_preview` | Keep | Request, verify and isolated preview. |
| `shape_approve`, `shape_undo` | Keep | Owner-controlled activation and rollback. |
| `apps_list`, `app_open` | Keep | Discover/open the approved sample app; no shell, desktop or SSH panes. |
| `approve` | Keep conditionally | Required by the shipped shaping lifecycle to settle the digest-bound request. Must accept only this workspace's shaping approvals; broad generic approval is not qualified. |
| `run`, `delegate`, `task` | Exclude | Generic execution/delegation/task surface. |
| `hosts` | Exclude | Host inventory/administration. |
| `desktop_allowance`, `desktop_catalog`, `desktop_get`, `desktop_history`, `desktop_schema`, `desktop_set`, `desktop_undo`, `desktop_wish` | Exclude | Desktop/host administration outside app shaping. |
| `cancel`, `reply` | Exclude | Generic task control, not a named shaping operation. |
| `next_steps` | Exclude | General onboarding/host guidance unnecessary for a seeded account. |
| `page_invoke`, `page_list`, `page_result` | Exclude | General page-action surface unnecessary for this workflow. |
| `room_list`, `room_post`, `room_read` | Exclude | Collaboration/messaging is not required for the initial solo workflow. |

The source skill also mentions `room_brief` and `shape_handoff`; the effects
table includes `shape_autonomy`. None is in the supplied observed list or this
allowlist. Their presence in another discovery result requires review, not
automatic inclusion. No new tool is implied by a generic workflow requirement.

### Annotation audit

Bashy's [gateway shape registration](../bashy/internal/agentos/mcp_gateway_shape.go)
(`registerGatewayShapeTools`) derives annotations from
[Yoke's typed effects table](../yoke/pkg/atlas/typed.go). It sets
`ReadOnlyHint: true` only when write, destroy, spend and persist effects are
absent. It does not explicitly set `DestructiveHint`. The following records
source declarations, not a captured hosted `tools/list` response. Omitted
hints are not explicit false values or proof of safety.

| Kept tool | `readOnlyHint` in inspected source | `destructiveHint` in inspected source |
|---|---|---|
| `shape_list` | true | Not explicitly set |
| `shape_show` | true | Not explicitly set |
| `shape_diff` | true | Not explicitly set |
| `shape_preview` | true (read + execution effects) | Not explicitly set |
| `shape_verify` | true (read + execution effects) | Not explicitly set |
| `shape_wish` | No annotation assigned | Not explicitly set |
| `shape_approve` | No annotation assigned; destroy effect is gated | Not explicitly set |
| `shape_undo` | No annotation assigned; destroy effect is gated | Not explicitly set |
| `apps_list` | No definition in public Bashy source; public contract says read-only | Unverified |
| `app_open` | No definition in public Bashy source; public contract says read-only | Unverified |
| `approve` | No definition in public Bashy source; settles an approval | Unverified |

The latter three are hosted tools described by the
[public gateway contract](vendor-chat-gateway-mvp.md). Public source cannot
prove their served annotations; private implementation was not inspected.
The reviewer check must capture both hints for every retained tool, resolve
omissions, and compare behavior to declarations. In particular, verification
executes checks despite its read-only hint, and activation/undo change state.

## Restriction mechanism and gap

The [CIMD public contract](cimd-wire-contract.md) says scopes filter
`tools/list`, but advertises the broad `mcp:read` / `mcp:write` permissions.
These also cover desktop and page tools. Neither the checked package nor
public gateway contract documents a marketplace scope/profile/per-client
allowlist that yields the 11 names above. Client attribution is not a filter;
local MCP server tool selection does not establish filtering at the hosted
endpoint. Hiding tools in skill prose is not enforcement.

Filed one hosted-side requirement:
[todo `64ab26cd9e7e`](todo/64ab26cd9e7e-hosted-gateway-enforce-a-marketplace-shaping-only.md).
It requires filtering both discovery and calls, sample-app-only discovery,
shaping-bound approval, and explicit annotation evidence. Until resolved,
the existing gateway cannot be declared qualified for this public package
from the available contract. This records an unproven capability, not a claim
about undisclosed hosted implementation.

## OAuth and reviewer setup

Follow [gateway discovery](gateway-connect.md) and `connect.bsh`:

1. Read `/.well-known/mcp/server-card.json`, its `connect` endpoint,
   transport, authentication, skill URL and skill index.
2. Read `/.well-known/oauth-protected-resource`; require its `resource` and
   `authorization_servers`. An unauthenticated `/mcp` initialization must
   return 401 with a Bearer challenge; follow its metadata reference.
3. Fetch the advertised authorization server metadata (the documented
   well-known authorization-server path). Use advertised endpoints and
   registration capabilities: CIMD when advertised and supported, otherwise
   advertised DCR. Do not assume the skill's older DCR wording is exhaustive.
4. Authorize with code flow, PKCE S256, exact redirect URI and MCP resource.
   The reviewer signs in and consents; the client redeems the code with its
   verifier, then initializes MCP and requests `tools/list`. Refresh support
   and client-specific redirect compatibility remain release checks.
5. Verify the served skill against both the advertised index digest **and
   the checked candidate bytes**. Self-consistent stale skill/index bytes
   alone do not prove the V5 parity fix.

Provide a disposable reviewer identity with a scoped sample workspace,
seeded sample app and candidate history, and a bounded shaping budget. The
reviewer can act as owner of that sample only for approval/undo; a second
restricted sample persona supports non-owner and cross-workspace negative
checks. Grant no host, shell, desktop, SSH or production access. The service
may route the approved sample app to an attached outpost without granting
host access to the reviewer. Keep credentials and raw account evidence out
of the package and public repository.

## Remaining fleet-mirror check — after the release window

The conductor must first confirm the rc.45 window is lifted and claim the
venue/account. Use the released artifacts containing both Sprint 767 fixes;
record exact release/source identities and binary/container digests in the
restricted evidence record, with a public sanitized verdict. The checkout
used for the probe must match those identities, not an arbitrary installed
binary.

Create a fresh vendor connection with no cached owner authorization or MCP
session. Sign in with the scoped sample account and the marketplace client
profile. Privately inject its newly authorized token as `BASHY_GATEWAY_TOKEN`
and set `REVIEW_GATEWAY_ORIGIN` to the fleet-mirror HTTPS ingress serving that
same profile (no production fallback). From the umbrella root, run exactly:

```sh
: "${BASHY_GATEWAY_TOKEN:?Set the scoped reviewer token privately}"
: "${REVIEW_GATEWAY_ORIGIN:?Set the fleet-mirror HTTPS origin}"
bashy --bashsharp bashy/examples/vendor-gateway/connect.bsh probe "$REVIEW_GATEWAY_ORIGIN" --timeout 20
```

This makes a new initialize/session and lists tools. Require all three steps
and exactly the 11 kept names; **exit 0 alone is insufficient** because the
probe accepts any nonempty list. It uses `bashy-connect-probe` as MCP client
info: also capture the actual fresh vendor client's complete `tools/list`
(including pagination and annotations) under its OAuth client identity to
prove per-client behavior. Record denied `tools/call` attempts for excluded
names without executing host actions. Confirm `apps_list` includes the seeded
attached-outpost app, exposes no other apps or builtin administrative panes,
and `app_open` opens only that app. Check owner, non-owner, stale-digest and
cross-workspace approval behavior.

The discovery probe's index comparison must be supplemented by direct
candidate-byte parity; the existing probe checks served digest consistency
only. Run the existing discovery check with the release operator's logical
public origin and mirror ingress variables, keeping their values private:

```sh
python3 script/v8-connect-discovery.py "$REVIEW_PUBLIC_ORIGIN" --mirror "$REVIEW_GATEWAY_ORIGIN"
```

Compare the served skill SHA-256 to the checked candidate skill SHA-256
above (or record the successor candidate explicitly). A changed package
requires new hashes and requalification. These checks remain **not run** in
this local-only delivery; neither the owner observation nor Sprint 767's
aggregate mirror pass substitutes for them or for production release evidence.
