# Sprint 767 plan: one world, a mesh of vendor agent UIs on cloudbox/bashy

Status: active. Filed 2026-11-30 as backlog, then widened the same day by owner rulings; since
started under a manager (owner review corrections to individual stories still apply).

## Goal

The goal is the one-world vision of bashy. A mesh of vendor agentic UIs uses cloudbox/bashy as its
backing service. The UIs include Claude (also Cowork and Duet), ChatGPT (also dots), Gemini (also
Spark), and IDE agents such as VS Code Copilot, Cursor and Goose.

From any of those UIs, a member can:

- shape apps;
- chat and collaborate in shared rooms;
- open and group-shape the productivity and collaboration apps shared with them.

Members of one circle can each sit in a different vendor's UI and still work together.

Framing (owner, 2026-11-30): Matrix tried to bridge chat apps, and cloudbox/bashy is now that bridge
for agentic tool UIs. Each vendor UI is one more client of the same rooms, apps and shaping, not a silo
we integrate one by one.

We are the service that vendor agents call; we never drive them. None of the always-on vendor agents
has an official inbound API, and unofficial bridges are out of scope. A vendor UI that signs in with
OAuth becomes that member's **assigned agent**. It carries the member's exact identity, with a
client attribution added, under the existing one agent model. It is never a roster row.

## Owner rulings (2026-11-30)

1. The owner runs V1, the live acceptance, from their own vendor accounts.
2. Decision 6 of docs/vendor-chat-gateway-mvp.md is lifted. In-chat UI (MCP Apps) is supported
   wherever the host renders it, not only for the shape preview. The text fallback stays the default.
3. Scope widened from shapeware alone to chat, collaboration, group shaping and productivity apps.
4. The research in docs/research-agentic-ui-as-messenger.md is folded in. User M on Muse can chat with
   user O on dots.
5. Chat apps are a pre-AI legacy (see the docs/comms-strategy.md ruling):
   - the agent UIs are the messenger;
   - Klatch is the model-free realtime backend, reached via cloudbox;
   - bell (working name) is bashy's own notification and status channel;
   - Telegram, Discord and Matrix are only optional bridges.

6. Vendor agent UIs are also the **portal and app launcher**, replacing the browser-centric UI.
   This is recorded in docs/design-agent-ui-portal.md. The V7 amendments follow from it:
   - cards generated from each app's manifest;
   - the deep-work ladder: inline, then fullscreen, then embedded through `frameDomains`, then
     `ui/open-link`;
   - framing and sign-in rules for embedding.

7. **Rod, with a few fish for proof.** Every agentic UI is supported only through the standard protocols:
   MCP, OAuth (CIMD and DCR) and MCP Apps. There is no vendor-specific code. Vendor differences are
   configuration: allowed sandbox origins, and which ladder steps a host supports.

   A few selected targets are the proof of concept and the test set, not the scope:

   | Fish | Choice | Why |
   |---|---|---|
   | Vendors | Claude and ChatGPT | Both take custom remote MCP with OAuth and render MCP Apps |
   | Fake hosts | The standard MCP Apps test host and a fake MCP client | Used in the e2e; they prove standards conformance without vendor accounts |
   | Apps | The shaping site, Notepad, Page, Form, Brainstorm and Viewer | The first three already carry the kit revision store. Form adds a different card shape. Brainstorm and Viewer were added on 2026-11-30 for the owner's final test |

   Other vendors (Gemini, IDE agents, dots, Duet) and the remaining apps need no new code. They work if
   they follow the standards and the app has a manifest. No reshuffle of this sprint (owner).

## What already ships, and is reused

- **The Sprint 646 gateway** (docs/vendor-chat-gateway-mvp.md):
  - one public MCP front door with OAuth 2.1, PKCE, dynamic client registration and
    protected-resource metadata;
  - the tools `hosts, run, delegate, task, reply, approve, cancel`;
  - a sync or pull route with digest-bound approval, plus the hosted route;
  - client guides for Claude, ChatGPT and Gemini.
- **Per-site `/mcp`** with tiered `shape_*` tools (bashy `internal/agentos/mcp_site.go`), and
  per-subcommand atlas effects (todo 1d91d26edc7c).
- **Group shaping** (Sprints 684 and 685, docs/group-shaping-coverage-matrix.md):
  - the desk kit revision store, used by page, notepad and session;
  - one group model, the hosting app's audience;
  - `@NAME` addressing;
  - `bashy meet` rooms (brief, ask, dm, invite, observe).
- **The one share list**, `outpost apps share`. An app is a tool with a UI.

## Stories

The split, and why: each story is one generic mechanism on the existing router. There is never a
story per app or per vendor.

| ID | Todo | Title | Depends on | Acceptance (summary) |
|---|---|---|---|---|
| V1 | 3fc5f21fac12 (#377), owner | Live vendor acceptance and mesh baseline | owner accounts | Claude, ChatGPT and Gemini each: add the connector, consent, make a read call, make a gated call, and resume from a second client. Check that dots, Duet and Spark sessions see their account's connector. Check that two vendor UIs, signed in as two members, see the same room and app. Evidence is recorded without tokens |
| V2 | 41bb56dd2737 (#3391) | Typed `shape_*` tools on the gateway, with vendor attribution | V1 baseline | Reuses the site MCP shape handlers. Reads run with no approval, wish is budget-admitted, approve and undo keep the digest approval. The ledger records the client |
| V3 | 2d98925fd9fa (#3392) | In-chat UI card framework (MCP Apps), first card: shape preview | V2 | One `ui://` template with shared chrome and standard `ui/` messages only. The text fallback is built from the same payload and works inline on mobile |
| V4 | 57160913bb32 (#3393) | Client ID Metadata Documents on the gateway authorization server | - | A client using only CIMD completes the flow. A mismatched client is refused. Dynamic client registration still passes. Built in the hosted repository; this sprint records the public wire contract only |
| V5 | ce1562aa9a52 (#3394) | bashy-shapeware skill, plugin manifest and connect-any-vendor probe | V2 | The skill and manifest validate and the probe passes. Each directory listing needs explicit owner approval |
| V6 | e57b504c7e07 (#3395) | Shared rooms and DMs on the gateway: `room_list/brief/read/post/ask/join`, rooms as subscribable resources, and the posting modes relay, draft and delegate | V2 | Two fake clients who are members of one circle chat with `@mentions`. A non-member is refused. Each transcript entry carries the member and the client. A room card on V3 |
| V7 | 9d446be71df3 (#3396) | Shared apps on the gateway: `apps_list`, `app_open` (app card), `app_call` | V2, V3 | Only shared apps are listed. The Notepad card renders. Two clients co-edit, then undo. An unshared app is refused |
| V8 | dce5e16afa36 (#3397) | One-world e2e: cross-vendor group shaping and a cross-vendor DM | V2, V3, V6, V7, V10, V11 (V4, V9 if delivered) | Three fake vendor clients plus one Klatch member. Room chat, then wish, preview, approve and undo on a shared app. A DM from "muse" to "dots" in relay and draft mode, a bell alert, and a model-free quick reply. Full attribution. A member of another circle is refused. Runs in minutes |
| V9 | f78fd7caea60 (#3398) | Disclosure policy for delegate mode (spike) | V6 | A design note and one MVP story. Disclosure limits and a commitment gate are enforced at the gateway, not in prompts. Both members can read the transcript |
| V10 | f6075e9f9e3d (#3399) | bell: notifications and status for every user | V3 (V11 for quick replies) | Routes are the user's choice. The phone route is story 46433a7796d3, now relinked to this sprint. Status lists exactly the pending items. Approve, Deny and quick replies need no model |
| V11 | 16005c7892b0 (#3400) | Klatch as the realtime room backend via cloudbox | V6 | A quick reply fans out in realtime and appears once in the room transcript. Builds on private stories e7f2d0be4fd1 and ea31ee9674f6 |
| V12 | ed458cabd7f8, owner | Final acceptance: dots, Duet, Muse and Spark in one bashy meeting, with a brainstorm, a form and a viewer | V1, V6, V7, V10, V11 | All four sign in through a custom connector. For each agent the record shows whether it connected, which ladder step worked, and any gap. A vendor gap is recorded with evidence, not counted as a product failure. PoC level is accepted |
| V13 | 1ecee3eedaf6 | Zero-touch connect: agents and the person's own browser add the connector to any vendor UI | V5 (V4 for CIMD) | An agent given only a dhnt URL finds the gateway from the Sprint 697 agent block or server card. A CLI agent adds itself after one confirmation. `bashy connect --gateway` fills a vendor's settings page from a YAML recipe in the person's browser and stops at the OAuth consent, which the person clicks. A drifted recipe falls back to a generated connect sheet. No vendor names in Go code |
| V14 | b5400669fe95 | Shape button agent picker: hand shape requests to my own assistant, my outpost or satellite, or the site owner's agent via the room or queue (absorbs backlog 5c40de2dad8e) | V6, V7 | A fake "dots" client claims a Shape-button request and returns a candidate for approval; outpost and site-owner agents use the same path; lease and timeout behave. Vendor UIs cannot be iframed (checked live 2026-12-01) |
| V15 | b7ec7e429b17 | Shape button "open in my assistant": vendor UI beside the page (tab or split view), prefill only where verified, otherwise clipboard | V14 | Launch templates as data; never auto-send; per-vendor prefill support recorded from a live check |
| V16 | 411bf7cbd191 | Anti-framing for ai.dhnt.io pages; framing allowed in shaping mode for a developer id's registered origins | - | frame-ancestors self by default, none for sign-in, consent and approval; registered developer origins only with a valid shaping session; vendor sandbox origins for app views only. Hosted repository; public wire contract here |

## Order

1. V1 (owner) is an optional early probe of the already-deployed Sprint 646 gateway: can each vendor UI, and the always-on agents dots, Duet, Muse and Spark, add the connector and sign in? It never gates a story (owner, 2026-12-01). The Sprint 646 gateway scenario is the regression guard.
2. V2 and V4 run in parallel.
3. Next V3, V5 and V6.
4. Then V7, V9, V10 and V11.
5. Then V13, then V8 (V13 adds a V8 leg).
6. Finally V12, the owner's final test.

Listing submissions (todo 3df13882b716, owner, backlog) start only after V12 validates bashy through
custom connectors. Like a browser extension, the product is proven first and listed later.

## Demo journey and what comes next (owner, 2026-12-01)

The demo journey is a Drive document shared from a Muse user to a dots user: one sentence in Muse, a
bashy Form with the file and the recipient pre-filled, one click to approve, then the dots user's
assistant sees it in their shared room and reads a read-only, time-boxed link. It is V8's cross-vendor
leg run with V17, on fake vendor clients in the e2e and live with the owner's accounts at V12.

After onboarding and the mesh, the priority is real use cases for team and circle collaboration among
members who use different vendor assistants. That is the key value for a group: working together
seamlessly whatever assistant each member uses.

## Not in the MVP

- Calling vendor agents outward. herald covers A2A and `commands add` covers REST, both as data, once a
  vendor publishes an official API.
- Push into vendor UIs. Rooms are subscribable resources where the client supports it; otherwise `room_brief` is polled, and people get alerts through V10 bell.
- Meta AI. It has no custom connectors; it stays on todo 3a958d1596b8.
- Per-app adapters, and live merge beyond whiteboard.
- An always-on personal agent of our own (the AIC), which is a separate future plan.
- go-sdk 2026-07-28 interop (todo 65e122506d13), which is blocked upstream.

## Verification

- Unit tests run per story.
- V8 is the sprint's single fleet-mirror e2e on the gate host, using fake MCP clients and a fake
  MCP Apps host. It should finish in minutes. Run the [V13 discovery and fake-vendor connect leg](gateway-connect.md#v8-gate-leg) as part of V8.
- The Sprint 646 gateway scenario stays green.
- Live vendor sign-ins and card renders are run by the owner as release-train items, not sprint
  acceptance.
