# R2k visitor row handoff

Story `3c4a9038cdc2` (#3699), 2026-12-05. Implemented for manager container
validation; **not an all-stages-PASS claim**.

## Implementation

Built on bashy `0de7b547` with the starter-gate files from `2195a713`, and
the agent-bench `s794-r2i` pack changes. No product code changes.

`seats.yaml` uses a **row-specific source override**, `row_sources.visitor-aoc`,
at spec v0.4 `79f79de1e05694cdffcdee01b53a8d439d9ef687`. Price rows retain
their v0.3 source. The app baseline remains `02038bc`. The prepared Saturday
patch is confined to bashy's starter tests and derived from the public
`e307733` implementation; the pack contains no answer code.

The visitor row creates a fourth fake account, opens the shop through the
shipped website shaping layer, sends the first-line visitor question through
`site_request`, and requires the admin to read exactly one visitor-room
message before sending the detailed Saturday request by contact chat.
The existing contractor director, stand-in, verify/preview, owner genie and
delegation, app load, judge, result, scrub and scratch publication stages follow.

The negative stops at `visitor_question` with the opt-in disabled and requires
the specific tool refusal, unchanged circle-store HEAD, no local visitor room
and no subsequent admin send or contractor dispatch. The launcher checks this
failure location separately from the positive row.

## Serving composition and limitations

The original CLI app cannot directly supply the site-module renderer protocol.
The manager authorized this composition through the collaboration board:

- `website.bsh enable` creates the shaping layer around the running shop.
- The gate builds and runs that shipped layer's Go server on loopback.
- `outpost apps add --offline` registers a public app only in the serving
  seat's private configuration. No outpost daemon runs.
- `bashy mcp serve --tools site --site-dir LAYER --site-app starter --outpost`
  listens on loopback. The visitor sends no stamp or bearer credential and is
  therefore anonymous. Without `--outpost`, the caller would be the local owner.
- All seven shape tools must refuse that same unsigned client as anonymous.

These setup and refusal stages are named in evidence. The satellite/outpost
ingress route is fake-replaced, not exercised. The fake hub/accounts, fake
owner authorization, controlled model, stand-in and fixture activation remain
explicitly disclosed. Visitor HTML is fetched normally; site read-tool success
is not claimed. The website layer lacks the site module's page twins.

Findings reported to the manager: `website.bsh serve` neither starts nor
registers site MCP; `outpost apps add` has no `--mcp-port` although the MCP
registration tool has that field; the website root Go package does not fit
site MCP's `cmd/server` renderer fallback. The manager tracks the renderer
mismatch in `176ec492`. None was worked around by changing product code.

## Validation and remaining lane

Fresh local checks:

- `go test ./bashy/tests/starter-gate-e2e/... -count=1`: input, seat/source
  routing and launcher checks PASS; workflow execution remains opt-in.
- Public starter plus the prepared patch, built through its shipped launcher:
  base contract 38/38 PASS, Saturday contract S-01 through S-11 PASS.
- Unpatched starter: exactly S-04, S-05, S-06, S-07 and S-08 FAIL, confirming
  the required before-change inventory; every other Saturday check PASS.
- Pack check: all 11 checks PASS, including visitor v0.4 selection, model
  floors, planted-secret scrubbing and preserved answer-key evidence.
- `go vet ./bashy/tests/starter-gate-e2e/...`: PASS.
- No agentos e2e or container workflow was run on the dev box.

The manager owns the gate-host container run, including both
`recipe-visitor-aoc` and `recipe-visitor-aoc-questions-off`. Full acceptance
requires fresh per-stage evidence from that lane. No real account, external
model, public publication or Git push was used.
