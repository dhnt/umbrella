# Connect an agent to the Bashy gateway

Give the agent `https://ai.dhnt.io` or the URL of a shapeware site. The
site’s **For agents** block and MCP server card identify the gateway.
A CLI agent asks once before registering the server with its own MCP
configuration command. The client starts OAuth and the person reviews
permissions and signs in.

```sh
bashy connect --gateway CLIENT --cli
bashy connect --gateway CLIENT
bashy connect --gateway CLIENT --guide
```

The first command prompts once before writing local client configuration.
The second opens a fresh settings tab in the signed-in browser when the
recipe supports live mode. Use `--browser edge` or `--browser brave` when
using that browser’s hub. When the browser is unavailable, a selector has
drifted, or the recipe calls for a guided setup, Bashy opens a sheet with
the exact clicks and a **Copy** button. Use `--no-open` to print the sheet
path without opening it. The third command opens the sheet directly.

Vendor recipe and account behavior live in Bashy’s
`internal/agentos/connect_recipes.yaml`. The browser runs only the
initial steps that open settings or fill public connector fields. Bashy
leaves the first permission prompt and any subsequent vendor or OAuth
approval to the person. The account’s vendor may require multiple distinct
prompts. Use the authorization server’s advertised OAuth capabilities
instead of supplying credentials to Bashy.

## Open in my assistant (launch templates)

A vendor assistant only pulls a shape request: it sees it when the person
next talks to it. While a request waits for one of the person's own
assistants, the Shape form and the browser extension show **Open in my
assistant**. It opens that assistant's own UI beside the page (a new tab, or
Chrome's split view from the extension) with a short message that names the
shape room and the request. The person presses send; the assistant then reads
the request with `room_brief` and takes it with `shape_handoff`. Bashy sends
nothing, and a vendor UI is never framed.

Where each UI opens is the `launch` block of the catalog entry:

| Field | Meaning |
|---|---|
| `url` | the page that starts a new conversation (HTTPS, no query) |
| `clients` | the OAuth client names the gateway sees for this assistant |
| `prefill` | `verified`, `unsupported` or `unchecked` |
| `param` | the query parameter, recorded only with `prefill: verified` |
| `verified` | `live YYYY-MM-DD`, required unless `unchecked` |

`verified` means a live check in a signed-in browser saw the message in the
composer and saw that it was **not sent**. A parameter that sends on arrival
is recorded `unsupported`. Without a verified parameter the form copies the
message to the clipboard, opens the UI bare and shows one line saying to
paste it.

The live check is the owner's, by hand, in their own browser:

```sh
bashy connect --gateway CLIENT --launch-check                      # the recorded address
bashy connect --gateway CLIENT --launch-check --prefill-param q    # try a candidate
```

The command prints an address whose message reads "dhnt prefill check: do not
send this message" and opens nothing. Open it signed in, look at the
composer, and record the result and the date in the catalog.

Status on 2026-12-02: every entry (ChatGPT, Claude, Gemini, Grok, Perplexity)
is `unchecked`, so each uses the clipboard path. No live check has been run;
it is not automated because a parameter that sends on arrival would post in
the owner's account, and some vendors' terms bar automated access.

## Public discovery for the release train

The Sprint 697 page block at `https://ai.dhnt.io` includes the master
endpoint, Streamable HTTP, OAuth 2.1, CIMD discovery, and the V5 skill and
index. The portal at `https://dhnt.io` redirects to the gateway with the
requested path and query. The gateway also serves the connection metadata at `/.well-known/mcp/server-card.json` in a `connect`
object. A shapeware site keeps its own top-level `endpoint` and
`authentication`, and the nested object describes the master gateway.

```json
{
  "connect": {
    "endpoint": "https://ai.dhnt.io/mcp",
    "transport": "streamable-http",
    "authentication": "OAuth 2.1",
    "oauth_protected_resource": "https://ai.dhnt.io/.well-known/oauth-protected-resource",
    "client_registration": "Use CIMD when advertised by the authorization server and supported by the client. Discover registration using OAuth metadata.",
    "skill": "https://ai.dhnt.io/.well-known/agent-skills/bashy-shapeware/SKILL.md",
    "skills_index": "https://ai.dhnt.io/.well-known/agent-skills/index.json"
  }
}
```

Use the V5 skill index digest to verify the skill. The client follows the
MCP Bearer challenge and authorization server metadata for the available
OAuth registration method. Sign-in and release-train checks use the owner’s
V12 workflow.

## One-click install links and landing badges

Catalog entries may carry an `install_link` template (Bashy
`internal/agentos/connect_recipes.yaml`). Render it for the real endpoint
with `bashy connect --gateway <client> --install-link`; the landing page
renders one badge per non-empty link and no badge otherwise. Sanctioned
forms: VS Code `vscode:mcp/install?{json}` (web fallback
`https://vscode.dev/redirect?url=vscode:mcp/install?{json}`), Cursor
`cursor://anysphere.cursor-deeplink/mcp/install?name=&config=<base64>`,
Goose `goose://extension?url=&type=streamable_http`, and LM Studio
`lmstudio://add_mcp`. Hosted chat vendors offer no prefilled add-connector
link (checked 2026-12-01), so they keep the guided sheet. No UI automation
is needed for any of these routes; the person confirms in the vendor app
and clicks the OAuth consent.

## Gateway OAuth checks (hosted; check on the gate host before relying on them)

These are requirements for the hosted authorization server, not facts
verified by the public connect tests:

- Redirect allowlist must cover VS Code (`http://127.0.0.1:33418`,
  `https://vscode.dev/redirect`) and Codex/Gemini CLI loopback redirects.
- ChatGPT clients must be able to request `offline_access` so refresh
  tokens survive restarts.
- Claude clients must be able to register with CIMD (V4) using Claude's
  published client identity; a mismatched document must be refused and
  DCR must still work.

Verify each against the exact hosted candidate on a gate host and record
the candidate and verdict with the story evidence; do not deploy to
production from this page. Status at the V13 follow-up gate (see the
story record): not yet verified — no hosted candidate was exercised.

## Admin route (once per workspace)

- Claude Team/Enterprise: the organization owner adds the connector once
  under Organization settings, Connectors; members then enable it.
- ChatGPT Business/Enterprise: a workspace admin publishes the plugin for
  the workspace; members then connect and consent individually.

Directory submissions stay owner-approved per directory (todo
3df13882b716); nothing here submits anything.

## Gate evidence (V13 follow-up, story 96a726bcab59)

Exact candidates: Bashy `cf0b69fd`, umbrella `5704816d6`. Venue: Linux
gate host (x86_64, Go 1.27.4 toolchain), candidate staged from the
committed archive with `COPYFILE_DISABLE=1` (no AppleDouble files) and
built there as `/tmp/v13-gate/bashy-bin`. Verdict: PASS.

- `go vet ./internal/agentos/`: clean.
- `go test ./internal/agentos/ -run TestGatewayConnect`: all PASS,
  including `TestGatewayConnectInstallLinks` (VS Code JSON and Cursor
  base64 decode back to the endpoint; no link for Claude; unknown
  placeholders refused). `TestGatewayConnectV8` SKIP: it needs Chrome
  for Testing (`BASHY_BROWSER_EXT_CHROME`), not installed on this host.
- `go test ./...` in `examples/vendor-gateway` with `BASHY_BIN` set to
  the candidate binary: all 12 PASS, no skips, including
  `TestPublicRepoServesEveryInstallFormat`.
- Live `--install-link` output matched the catalog forms for VS Code,
  Cursor and Goose.
- Hosted OAuth checks above: NOT verified (no hosted candidate was
  exercised); they remain gate requirements, not results.

## V8 gate leg

On the Linux gate host, from the exact Bashy candidate, run the live
extension against a fake vendor settings page with Chrome for Testing
and a temporary profile. Supply the gate’s Chromium executable in
`BASHY_BROWSER_EXT_CHROME`.

```sh
GOWORK=off go test ./internal/agentos -count=1 -run '^TestGatewayConnect' -v
(cd examples/shaping/site/template && GOWORK=off go test ./... -count=1)
```

Require an explicit `PASS` for `TestGatewayConnectV8` with no skip.
The fixture checks endpoint submission, zero consent clicks, and a stale
selector that produces a drift report and a copy sheet. From the umbrella
checkout, give the discovery probe a public origin. The optional mirror
arguments route requests to the corresponding fleet-mirror origins.

```sh
python3 script/v8-connect-discovery.py https://ai.dhnt.io --mirror "$V8_GATEWAY_MIRROR"
python3 script/v8-connect-discovery.py https://dhnt.io \
  --mirror "$V8_PORTAL_MIRROR" --gateway-mirror "$V8_GATEWAY_MIRROR"
```

The probe reads the server card, follows its OAuth resource metadata and
skill index, and checks the served V5 skill against the advertised digest.
