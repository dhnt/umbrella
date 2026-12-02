---
id: b7ec7e429b17
kind: feature
title: 'V15: Shape button ''open in my assistant'': open the chosen vendor UI beside the page with the request ready (tab or split view, prefill only where verified)'
seq: 3408
status: done
priority: p2
labels:
    - vendor-gateway
    - shape-button
reporter: claude-opus5.5
created: 2026-12-01T10:07:49.908366Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: claude-fable5.2
closed: 2026-12-02T17:27:31.279465Z
closed_by: claude-opus5.5
---

Owner ruling 2026-12-01. Companion to V14. The Shape button's "open in my assistant" shortcut opens the chosen vendor UI beside the page: a new tab, or Chrome split view where available (validated earlier for the copy sheet), with the shape request ready to send. The person still presses send in their assistant, and the assistant uses the dhnt connector to act.

Scope:
- Per-vendor launch templates are data (YAML next to the V13 recipes): the base URL and, only where verified live, a prompt prefill parameter.
- Where no prefill exists, copy the request to the clipboard and open the vendor UI, with a one-line hint.
- Never auto-send.
- The request text names the shape room or task so the assistant can find it through the connector.

Acceptance:
- The templates validate.
- A fake vendor page receives the prefill.
- The clipboard fallback works.
- Each vendor's prefill support is recorded as verified or unsupported with a date, by a live check in the owner's browser.
- No vendor names in Go code.

## Delivery record, run 127 (2026-12-02, claude-fable5.2)

Candidates (local commits on top of the V14 candidates, not pushed; the conductor pushes):

| Repository | Branch | Head | Base |
|---|---|---|---|
| yoke | `s767-v15-open-in-assistant` | `677579e6` | `s767-v14-shape-handoff` `81b36a5b` |
| bashy | `s767-v15-open-in-assistant` | `cdd95be0` | `s767-v14-shape-handoff` `9999928c` |

The bashy pin names yoke `677579e6`; it resolves once that yoke branch is pushed unchanged (push yoke first). The pin was resolved from the local yoke repository and the catalog tests pass with `GOWORK=off`.

No hosted change: the launch is decided on the hosting outpost and shown by its own Shape forms.

What it is (`docs/gateway-connect.md`, "Open in my assistant"; yoke `docs/browser.md`):

- A shape request that waits for one of the person's own assistants carries `launch` in what the Shape form reads: the address of that assistant's UI, a short message, whether the address carries the message, and the one-line hint.
- The page's Shape form opens it in a new tab. The extension popup (0.14.0) opens it in Chrome's split view where available, otherwise as the next tab, reusing the copy sheet's code. A vendor UI is never framed.
- The message names the shape room and the request id and the two connector tools. The wish stays in the room.
- Launch templates are the `launch` block of the vendor assistant catalog (bashy `internal/agentos/connect_recipes.yaml`): `url`, `clients`, `prefill`, `param`, `verified`. Only a parameter recorded `prefill: verified` with `verified: live DATE` is used. Otherwise the message is copied to the clipboard first and the hint says to paste it.
- Nothing is sent: neither form types into or posts to the assistant's page.
- yoke names no assistant: bashy hands the entries to `meet.SetShapeLaunchers`.

Also changed, with its cause: the wish sheet's overlay now scrolls. The new browser test could not click the button in a 413-pixel-high window: the open hand-off row made the sheet taller than the window and the fixed overlay did not scroll, so the lower controls were unreachable (product defect on short windows, fixed in `genie.js`).

Acceptance, by evidence on these exact heads (dev box, macOS, fresh local runs):

| Acceptance | Evidence | Verdict |
|---|---|---|
| the templates validate | bashy `TestGatewayConnectLaunchTemplates` (embedded catalog, thirteen refused shapes, one client name per UI), `TestGatewayConnectLaunchReachesShapeForms` | pass, local |
| a fake vendor page receives the prefill | yoke `TestDOMGenieOpensTheRequestInMyAssistant` (tag `verifydom`, real browser): the new tab's composer holds the message; extension `shape_test.cjs` 38/38 (split view, next-tab fallback, non-web addresses refused) | pass, local |
| the clipboard fallback works | same browser test, second leg (message copied, page opened bare, hint shown, zero requests sent to the fake assistant); popup fixture including a refused copy | pass, local |
| never auto-send | the fake assistant counts non-GET requests: 0; the worker runs no script in the assistant's tab | pass, local |
| the request text names the shape room or task | yoke `TestShapeLaunchPrefillsOnlyWhereTheEntrySaysSo` (room id, request id, tool names; the wish is absent) | pass, local |
| no vendor names in Go code | the catalog YAML holds every name; non-test Go in both repositories adds none | pass, by inspection |
| each vendor's prefill support recorded as verified or unsupported with a date, by a live check in the owner's browser | **NOT DONE.** All five entries (ChatGPT, Claude, Gemini, Grok, Perplexity) are recorded `prefill: unchecked` and use the clipboard path | open |

Why the live check is open: it was not run from this worker. A prefill parameter that sends on arrival would post a message in the owner's vendor account, and the catalog records some vendors' terms as barring automated access, so the check is the owner's, by hand. `bashy connect --gateway CLIENT --launch-check [--prefill-param NAME]` prints the address to open (its message says not to send it) and opens nothing. Record `verified` only when the message is in the composer and was not sent; otherwise `unsupported`; both with `verified: live DATE`. The story's last acceptance line is not met until then.

Other things not done:

1. The `clients` names are the assistants' product names, assumed to match the OAuth client names the gateway attributes. They were not compared with real registrations; a wrong name means no button, never a wrong page.
2. dots, Duet, Spark and Muse have no launch entry: their UI addresses were not established.
3. Gate-host runs (directive #20 in force): the yoke and bashy suites on Linux, and the `verifydom` browser test on Linux. The full bashy `go test ./internal/agentos` was started on the dev box and stopped at the ten-minute limit with no result; only the targeted tests named above ran there.
4. The umbrella branch of this run is based on the shared checkout, which trails origin `main`; origin's change to `docs/gateway-connect.md` is in a different section.
5. Local failures that are not this change: yoke `TestShapeSubmitHTTPMatchesLocalAndDoesNotActivate` fails inside a weave run (`WEAVE_ISSUE` set; passes with it unset); yoke `pkg/browser/probe` `TestLiveProbeSkippedWhenUnavailable` fails on this box (a debugging port answers with no browser open); neither package path is touched there.

Conductor (2026-12-02): candidates pushed as branches `s767-v15-open-in-assistant` (yoke `677579e6`, bashy `cdd95be0`, on top of V14). Merge with V14 after the consolidated verification. The live prefill check per vendor is an owner check by hand (`bashy connect --gateway CLIENT --launch-check`); until then every vendor uses the clipboard path, which is safe.

## Integration record, V14+V15 rebase run (2026-12-02, muse-wonder, directive #27b)

Rebased on top of the rebased V14 onto current mains: yoke `s767-v15-open-in-assistant` at `6ecc5494`, bashy at `9b20efc7` (coupled pin to that yoke head), ycode pin `1b264e4` on the same yoke. Local commits, not pushed. Local targeted tests only (no gate runs, directive #26); the owner's live prefill check per vendor remains open as recorded above.

Conductor (2026-12-02): merged on mains: yoke `6ecc5494`, ycode `34ea3ac` (pin redone on ycode main), bashy `1c1d8388` (`aedcf23a`, `d93a2801`, coupled pins), hosted dev `b41f707`. Standalone targeted tests and `go vet ./cmd/bashy` green. Consolidated verification next.
