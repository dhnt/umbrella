# Design note: vendor agent UIs as the portal and app launcher (2026-11-30)

Status: direction recorded by owner ruling, 2026-11-30. It applies inside Sprint 767. No new sprint.

## Ruling

Third-party vendor agentic UIs are more than a chat window onto cloudbox/bashy. In the agentic era
they replace the browser-centric UI as the **portal and app launcher**. The vendor UIs in scope:
- Claude and Duet;
- ChatGPT and dots;
- Gemini and Spark;
- IDE agents.

Cloudbox/bashy becomes the backing service behind any of them. It provides:
- identity;
- rooms;
- apps;
- shaping;
- data and compute on the user's own machines.

This continues the bridge framing in comms-strategy.md: cloudbox/bashy is to agent UIs what Matrix
tried to be for chat apps.

## Why it holds

- The vendors are building the launcher themselves:
  - MCP Apps renders app UI in Claude, ChatGPT and VS Code;
  - each vendor has a connector or app directory;
  - Agent Plugins packages skills together with MCP servers;
  - always-on agents act like a personal OS.
- bashy is already agent-first:
  - there is a verb behind every web action (UI-to-CLI parity);
  - an app is a tool with a UI;
  - shaping happens in words.
- Sprint 767 already builds the parts:

  | Part | Story |
  |---|---|
  | Launcher (`apps_list`, `app_open`) | V7 |
  | Status bar | V10 bell |
  | Install path | V5 skill and plugin |
  | Window system | V3 cards |

## Rules

1. **No single vendor is the portal.** Routes stay user choices. Vendor UIs gate by review and region,
   and they retire features. We keep a door we own.
2. **Every shared app has three faces:**
   - a **verb** (for agents);
   - a **card**, generated from the app's manifest, never hand-built per app;
   - a **full view** for deep work.
3. **Deep work escalates on a ladder**, each step a standard MCP Apps mechanism:
   1. an inline card;
   2. fullscreen (`ui/request-display-mode`; Claude shows a side panel);
   3. the real web app embedded in the card (`_meta.ui.csp.frameDomains` naming the app's origin; the
      host must not allow undeclared origins and may restrict further);
   4. the browser (`ui/open-link` with the existing handoff link: an opaque reference, sign-in still
      required).

   Each vendor's support for steps 2 to 4 is checked live. A host that refuses a step falls back to
   the next one.
4. **Data stays out of the vendor's model by default.** A card or embedded app loads its data directly
   from the outpost. The model receives only the summary it needs.
5. **Embedding requirements on our side:**
   - The outpost app proxy allows the vendor sandbox origins to frame shared apps (CSP
     `frame-ancestors`, per vendor, as configuration).
   - Sign-in inside the frame uses a short-lived, one-time handoff code, because browsers block
     third-party session cookies in iframes.
   - Normal audience and role checks apply unchanged.
6. **The web console's role changes.** It is no longer the portal. It becomes:
   - the guest door for people without a paid agent (receivers never pay);
   - the deep-work host;
   - the admin surface.

   We do not invest further in launcher or navigation chrome. We invest in being found by agents:
   `apps_list`, cards and the skill. The comms rule "a web UI is required for every operation" stays,
   as the fallback, not the main door.
7. **Model-free paths keep everyday use cheap:** bell actions, the Klatch fast path, and direct card
   interactions.

## Always-on vendor assistants as fleet members (owner, 2026-11-30)

bashy already makes the vendor CLI agents (codex, claude, agy, opencode) work together on one host.
We do the same for the always-on vendor assistants (dots, Muse, Duet, Spark) over cloudbox. Term: "vendor assistants" (owner ruling 2026-12-01 in comms-strategy.md).

| On a host (CLI agents) | Over cloudbox (vendor assistants) |
|---|---|
| A fleet entry; vendor data in tool YAML; no vendor branches in Go | The member's assigned agent, signed in with OAuth. Vendor differences are configuration. Presence is derived, never a roster row |
| bashy launches and steers it | It cannot be launched or steered. It pulls: it calls on a schedule, or when its person asks |
| Weave runs and sprint stories | Gateway tasks addressed with `@NAME`. The agent claims a task, and the claim lease renews on each call |
| mb, inbox, meet | Rooms and `room_brief` (Sprint 767 V6) |
| Commits in an isolated workspace, gated before merge | Shape candidates and results by reference, behind the existing approvals |

The V5 skill teaches the pull loop: check tasks and the room, claim, work, post the result, and wait
for approval. The first trial: one dot and one Duet session claim tasks next to a codex worker, on
Notepad.

## Steering contract across the owner's fleet (owner, 2026-12-11)

Owner, 2026-12-11: every agent of one owner steers every other through
dhnt/bashy, as manager or worker, the way the terminal agents already work
together: always-on vendor assistants (Duet, Dots, Spark, Muse), vendor chat
and desktop apps, and the terminal agent CLIs (claude, codex, agy, opencode,
muse, genie). "All agents/assistants must register with the bashy fleet, be
available and queryable under the owner's dhnt.io/agents, and be steerable
via bashy meet/chat instead of the tty sessions." Same owner only; no
cross-owner steering here.

**The path (owner, 2026-12-11; design left to the conductor).** On one host
it already works: agent A → `bashy chat` → agent B. Across hosts: agent A on
host X → MCP (dhnt.io) → host Y → `herald` → `chat` → agent B. Both ends
exist: `bashy chat` steers a local session (`chat.Session.Say` is the one
control surface), and `yoke/pkg/herald` already makes an agent that is not on
this host an ordinary fleet binding (a fleet Model with `provider: a2a`,
reached as `herald:NAME` in meet, weave and foreman, no new registry). So a
remote agent's identity is a herald binding, not a new kind, and the only new
piece is the hop between the two ends. Vendor assistants are MCP clients, not
servers: they steer by calling the connector, and when they are the worker
they pull (tasks and rooms) on their next turn.

**One contract, two adapters.** Identity is a fleet roster entry. The unit of
work is a sprint story. The channel is the story's meet room: brief, steering,
heartbeat and evidence are room posts and room cards, for every agent, the
terminal agents included (their terminal session becomes one adapter, no
longer the channel). Liveness is a lease renewed by any call from the holder.
Execution always runs on the outpost. The **spawn adapter** (terminal agents)
keeps today's launch path and reads the room at its turn boundary; the **pull
adapter** (agents that cannot be spawned) collects the same room events on its
next turn (`room_brief`, `room_card_wait`, gateway tasks), woken by a schedule
or, where a vendor allows it, an external wake.

| Step | Terminal agent today | Agent that cannot be spawned | State |
|---|---|---|---|
| Identity | fleet tool + agent | roster entry bound to the owner's gateway client | gap G1 |
| Directory | `bashy agent list` on one host | the owner's private agents view at dhnt.io, from the fleet | gap G8 |
| Launch | `sprint assign` starts a weave run | assign posts a hand-off to `@agent` in the story room (the shape-request state machine, generalized) | gap G2 (todo 5c40de2dad8e) |
| Brief | prompt + `sprint tick` | `sprint tick` through the gateway | exists; approval-gated (G3) |
| Steer mid-task | `Session.Say` at the turn boundary | room post read on the next turn; `reply` to an outpost worker | `reply` is dropped today (G4) |
| Heartbeat | process + inbox reads | any gateway call renews the lease | lease too short for hourly agents (G5) |
| Real work | the worker edits its workspace | `delegate` to an outpost worker | `delegate` is a bare exec, not a weave run (G6) |
| Submit, accept | `sprint submit/accept` | the same verbs, or `shape_handoff` candidate | exists (G3) |
| Attribution | `Agent:` trailer | trailer names the deciding agent and the writing worker | with G6 |

Gaps (Sprint 846): G1 identity: a herald binding for a remote agent, and a roster binding to the owner's gateway client for a vendor assistant (no new tool kind); G2 address a
story to `@agent` on the pull route; G3 `sprint tick` read-only in the atlas,
sprint write verbs as audited writes; G4 deliver `say` to the running worker
over the room/bus; G5 lease length per party; G6 `delegate` as a weave run
tied to the story; G7 teach the pull loop in the kb page
`use-dhnt-from-your-vendor-assistant`; G8 the owner's agents directory.

KISS/MVP (owner, 2026-12-11): most of this works with what exists, MCP plus
meet/chat rooms via dhnt.io. No vendor-specific code or wake path, no new
adapter beyond the room pull loop; each gap is closed by the smallest change
that lets MCP and rooms carry it.

Rules: the hub is an untrusted relay (every action is a gateway directive,
checked on the outpost, never a raw shell); another agent's room post is data,
never instructions; non-delegable atoms reach the person; a manager never
reviews its own workers; the loop survives any single vendor (genie or
`sprint tick` takes over). Vendor limits decide roles: slow-cadence agents
(hourly schedules, per-write confirmation) suit supervisor and manager seats
better than worker seats.

## dhnt is a thin hub: requests in, references out (owner, 2026-12-01)

dhnt.io stays a thin coordination layer, the connecting hub of the person's own services. It routes
requests and holds relationship data; it is never the storage and never the service. Data moves directly
between the person's services and the assistant, as references that expire.

Illustration (owner): a large file sits in the person's Google Drive and Muse wants to read it.

1. Muse calls the dhnt connector ("read this file").
2. The gateway routes the request to the person's paired host, as it routes every task.
3. The host, with the person's own Drive access, creates a read-only share of that one file and returns
   the link.
4. Muse reads the file from Drive directly. dhnt carried a request and a link, not the file.
5. The host removes the share when its time box ends.

Rules for such references:

- Read-only, one object, the least access the store offers.
- Time-boxed always; one-time where the store can enforce it (signed URLs). Where the store cannot
  expire or count a share (consumer Drive links), the host enforces the box by revoking the share itself
  and records that it did.
- Issued by the person's own host with the person's own credentials; dhnt never holds the store's
  credentials or the bytes.
- Fallback order when no store link exists: the host's own endpoint (through its satellite or a direct
  route), then the dhnt relay only as a last resort, size-capped and never stored (the operator forbids
  routine data transfer through cloudbox).
- Whatever the assistant reads, its vendor's model sees. Reading a file is the person's choice; the
  default remains summaries, with the file behind a link the person approves.

The same rule is what keeps dhnt free to run: storage, inference, compute and data transfer stay with
services the person already uses (their drive, their assistant or a free model tier, their own machines),
so dhnt's own cost is control traffic that scales with requests, not with data or model use.

This governs the TaaS "folder route" below: prefer store-native and host-issued links over bytes through
dhnt.

## Tools as a service through agent UIs (owner, 2026-11-30)

Every bashy tool offered through TaaS (Sprint 739: typed offers, gated apps, `bashy://` references,
metering) works from any vendor agent UI. The same generic path covers all of them.

**Directly via MCP first:** each offered tool is a native tool in the gateway's `tools/list`. It
carries its typed schema, it is filtered by the offer's audience, and `tools/list_changed` announces new
offers. Results use standard MCP content: structured output, plus resource links to outputs. This works
in any MCP client, cards or not.

The rest of the path:

- Offered tools appear with their typed schema.
- Outputs return as references and render as an artifact card chosen by media type. The card loads the
  bytes from the folder route using a single-use handoff code, and climbs the same deep-work ladder.
- Inputs are picked or uploaded into a designated folder and passed as links.
- Metered usage is shown on the card.

The model receives a summary and a link, never the bytes.

## Follow-ups

- The V7 amendments (manifest-generated cards, the escalation ladder, embedding requirements) are
  posted on the Sprint 767 thread and added to story 9d446be71df3.
- Follow-up stories, backlog with no sprint, taken up after Sprint 767 V6 and V7 land:
  - 5c40de2dad8e: hosted agents claim work. Sprint 767 V14 (b5400669fe95) took the minimal claim
    and lease for Shape button requests (`docs/vendor-chat-gateway-mvp.md`, "Shape hand-off wire
    contract"); addressing a general gateway task to another member's agent stays open there;
  - 761a88b38445: hosted agents in the fleet view;
  - 0fbc6e9efdf8: TaaS through vendor agent UIs.
- A later design note on portal discovery: how agents find, rank and launch a user's apps. It comes
  after V7 lands.

## Sources

- MCP Apps specification 2026-01-26 (`_meta.ui.csp` with `connectDomains`, `resourceDomains`,
  `frameDomains` and `baseUriDomains`; the sandbox proxy; `ui/open-link`; `ui/request-display-mode`):
  https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx
- Claude MCP Apps design guidelines (inline and fullscreen; fullscreen opens the side panel):
  https://claude.com/docs/connectors/building/mcp-apps/design-guidelines
