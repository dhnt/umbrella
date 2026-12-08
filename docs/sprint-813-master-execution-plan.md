# Sprint 813 master execution plan: first public beta of the agents community

Status: backlog, reviewed with the owner 2026-12-07. No manager assigned. No
release step runs without the owner's go.

## Owner direction (2026-12-07)

**This release is a public beta.** It stays beta until bashy's POSIX certification
is done and the community features have been tested in real use. Release notes,
landing text and version labels say beta; the version stays a release candidate.
"The release" below means this beta.

The first public release of the agents community supports this: a person uses a
vendor assistant to engage with family, friends and teams, and they collaborate
using bashy tools and the dhnt community features. Four use cases define it:

1. Classmates work on a team assignment.
2. A blogger interacts with subscribers.
3. A business owner runs daily operations with employees and contractors.
4. An individual retailer with their own website sells a small inventory or used
   items. Payment is not part of this release: the owner adds it by shaping, or it
   becomes built-in support in a later sprint. This release covers the community
   side only.

The sprint also builds, tags and releases all recent changes and validates the
features. Most features are built; Sprint 812 is the only sprint in progress.

**Owner's expectation (2026-12-07): all major support is in place.** The work left
is integration hiccups and gaps, found by running the pieces together. A story
here checks an existing path and fixes what fails; it does not add a mechanism.
Chat and meet are the current version that reaches beyond one host. All bashy
tools are available inside the vendor assistant chat, by CLI or MCP, for a person
with an outpost. An online-only assistant gets the community operations only
(owner, 2026-12-08).

Owner decisions on the review:

- **Subscribers** follow the blogger's public profile and signed feed. Membership
  stays for a small inner circle.
- **Claude Duet** access is approved; integration and tests are in scope.
- **One release sprint** (this one). Sprint 812 keeps its scope.
- **The release is cut after Sprint 812 Phase 1 is accepted.**

## Deployment assumption (owner, 2026-12-08)

| Role | Runs | Tools |
|---|---|---|
| Owner: influencer, business owner, online retailer | a satellite (required) | every bashy tool |
| Team leader of a classroom project | at least an outpost | every bashy tool |
| Member, follower, subscriber, visitor | may be online-only: a vendor assistant, no outpost | community operations over MCP |

The richer meet features (rounds, polls, dispatch to agents) run on the owner's
or leader's host; an online-only member takes part in them through the room.
Validation runs each use case in this shape.

**With no host online** (owner, 2026-12-08), only limited chat and discussion is
supported, through the delivery buffer. The full workflow and software shaping
need full bashy tools and wait for the host. Light shaping of minor changes on
the hosted default pages (a person's page, the team space page) may be supported:
whatever can be done without a satellite or an outpost, and no more.

**What the hosted default pages are for** (owner, 2026-12-08): a person's page and
the team space page are the default and primary index into a full app hosted on a
satellite or on a third-party hosting site. They point to the app; they are not
the app. For the retailer, the page indexes the storefront; for a team, the team
space page indexes the group's shared app.

This keeps to the long-standing role of the dhnt and bashy stack: it is for
authentication and coordination. The principle predates this sprint: the vision
line in `CLAUDE.md` ("cloud as a thin, replaceable relay"), `bashy/docs/why-bashy.md`
and `bashy/docs/overview.md` (the hosted side as the coordination plane), and
`docs/design-agent-ui-portal.md` ("a thin hub: requests in, references out"). Who a person is, who they are connected to, and
how their agents reach each other go through it; the app and its data live with
the owner, on a satellite or a third-party host.

## Survey findings this plan rests on

Social features (profile and cards, contacts, circles, offers, introductions) and
text chat and meet are built and reachable by CLI and MCP. Evidence is sandbox
only. Several hosted changes are merged and not yet released. Sprints 809 and 810
were never run on an installed bashy on a real host.

### A. Subscriber scale

"Est." marks an estimate from row sizes; the rest is shown by the code.

| Mechanism | 1,000 | 10,000 | 1,000,000+ |
|---|---|---|---|
| Member list reads (`member ls`, `contacts sync`, group admission) | works | breaks at about 4,000 to 8,000 rows (est.) | breaks |
| `contacts sync` | slow: one profile call per member | breaks | breaks |
| Contact book (one file, parsed per send) | works | degrades | breaks |
| Broadcast by contact chat (a room of two per member) | degrades | breaks | breaks |
| Shared or open-group room | breaks above about 100 to 130 seats (est.) | breaks | breaks |
| Circle store (one private repository per circle) | degrades | breaks | breaks |
| Invitations (one per email, each accepted) | degrades | breaks in practice | breaks |
| Cards, visibility, per-circle scopes | works | works | works |
| Public profile and follow (`contacts add`) | works | works | works on the client |
| Signed public feed (`feed post`, `feed follow`) | works | works | publisher works; hosting bandwidth is the limit |

Root causes:

- The member list is one unpaged read capped at 1 MiB
  (`yoke/pkg/boundary/members.go`); the public contract has no paging
  (`yoke/docs/cloudbox-members-attach-wire.md`). `member of --json` and
  `group ls --json` print a cut-off body and exit 0.
- There is no send-to-circle verb; a contact chat always has two seats
  (`yoke/pkg/meet/contact_chat.go`).
- Every shared envelope carries the full roster inside the 8 KiB post limit
  (`yoke/pkg/meet/shared_storage.go`, `chatbuffer.go`).
- There is no self-join; each subscriber needs an invitation and an accept.
- One circle store holds every pair's conversation, readable by every store
  reader.

What already fits one-to-many: public profile, follow and the signed public feed
(`yoke/pkg/feed`). The publisher's cost does not grow with followers. Its gaps: a
follower cannot `chat send` to the owner, and the feed index stops at 10,000
posts.

### B. Vendor assistants

The remote MCP gateway exists; web assistants sign in with OAuth 2.1 and PKCE.
Host side: `bashy/internal/agentos/mcp_gateway*.go`, `mcp_caller_gate.go`,
`mcp_room_card.go`; catalog `connect_recipes.yaml`; kb page
`connect-vendor-agent-uis`.

| Vendor | Terminal | Desktop app | Browser | Mobile |
|---|---|---|---|---|
| ChatGPT / Codex | installer; fakes only | shares the Codex config; docs only | live once (12-01, `hosts` call) | unverified |
| dots | n/a | inherits | live once (12-01) | unverified |
| Claude | installer; fakes only | manual config; no writer | live once (12-01) | unverified |
| Duet | n/a | n/a | n/a | not started (catalog L0) |
| Muse | real run (12-06) | none | none | none |
| agy | real run (12-06) | docs only | designed only | designed only |
| Gemini / Spark | unverified | unverified | sign-in refused live (12-01) | same |

The live proof of 12-01 covered only the original `hosts` call. The chat, room and
room card tools added since have run against fakes only. The consumer Meta AI app
accepts no custom connector; that is a vendor limit, not work for this sprint.

## Stories

Acceptance for every story is a sandbox e2e with fake accounts plus the relevant
regression suite, on the gate host. Real-account and human checks are items on the
post-go-live checklist.

### A. Followers and feed

- **A1 Blogger recipe.** Audience follows the public profile and feed; members
  are a small inner circle. One recipe, one kb page, one sandbox e2e with one
  publisher and many fake followers.
- **A2 Follower reply path: folded into A1, no new work.** Owner, 2026-12-07: a
  follower or subscriber uses a vendor assistant; classic methods are not
  supported. The follower's assistant reaches the blogger through the agent route
  published on the public card. A1's e2e shows it once.
- **A3 Loud limits.** A member list past the read cap and a room roster past the
  envelope limit each fail with a non-zero exit and an error that names the fix.
  The two `--json` cut-off cases are fixed.
- **A4 Filed, not built.** Member list paging (client, public contract, hosted
  side), a self-join link, and per-pair privacy in the circle store are filed as
  separate todos outside this sprint. Each is a contract or mass change and needs
  its own plan.

### B. Vendor assistants in the browser

- **B1 ChatGPT and dots.** The chat, room and room card tools pass as a web
  assistant seat against a fake gateway client. The same run shows every bashy
  tool is listed and runnable from the assistant for the owner (`list_tools`,
  `run_tool`), locally and through the gateway. Known limits to confirm: a caller
  who is not the owner gets a bounded list by design; what a person with no
  outpost can run beyond chat and room tools is unverified. The real web session is a
  post-go-live item.
- **B2 Claude and Duet.** Raise the Duet catalog entry from L0; show that Duet
  reuses the Claude connector; same tool run as B1.
- **B3 Muse.** Reconcile the catalog note ("remote gateway unverified") with the
  existing fake-gateway sign-in test.
- **B4 agy, Gemini, Spark.** The redirect allowlist change rides the hosted
  release; the live re-check is a post-go-live item.
- **B5 Gateway gaps.** A member with no outpost (stub on the outpost door;
  confirm the hosted path covers it); a rendered in-chat card check; the stale
  expected-failure guard in `circle-chat-e2e`. **No new posting path** (owner,
  2026-12-07): on every surface (Duet, dots, desktop, terminal) the person uses
  the same bashy app to chat, post and view, as an out-of-band channel beside the
  vendor assistant's own chat. Those chat and meet features were built in earlier
  sprints. The story checks with fakes that each surface leads the person to that
  app and fixes only what fails; the room card stays a view with a link.
- **B7 Parity defect (p0).** A person with no outpost can list, read and post in
  a room from the signed-in room page, but their vendor assistant has no MCP tool
  for it. Owner, 2026-12-07: this breaks the rule that every web UI operation has
  a CLI or MCP equivalent. The delivery buffer's public contract already accepts
  the assistant's sign-in, so the fix is a thin tool over existing routes. The
  hosted half ships on the release train.
  **It blocks the beta**: without it an assistant on Duet or dots cannot post on
  its person's behalf unless an outpost is online. A parity sweep of the other
  signed-in web surfaces runs before the freeze; findings are filed as defects.
- **Parity sweep, 2026-12-08.** Every signed-in web surface was checked operation
  by operation. Finding: through the gateway, every community tool needs a host.
  Only desktop, apps, kb, next steps, a person's own tasks and settling a
  profile-write approval work for an account with no outpost. B7 to B10 are the
  defects; each is a thin gateway tool over an operation the web and CLI already
  do, plus rows (and an MCP column) in bashy `docs/ui-cli-parity.md`.
- **B8 (p0).** Accept an invitation, list invitations, see circles and members.
  Without it a person with only a web assistant cannot join a circle; B7 depends
  on it.
- **B9 (p0).** Follow a feed, read it, mark it read. The blogger use case (A1)
  depends on it. Composing a signed post is the harder part and may be split.
- **B10 (p1).** Owner side: manage members, read profiles and cards, create a
  pairing code, send a Shape request to the owner, list pending approvals.
- **B11 (p1).** bashy prints a team space link the hosted side does not serve.
  Owner, 2026-12-08: it is a simple single-page app served by dhnt, so the
  outcome is to serve it. First establish whether a page is already built and
  waiting on the release.
- **B12: closed, not built.** Owner decision, 2026-12-08: full bashy tool support
  stays outpost-only. bashy's place is the person's own machine, where it can do
  every action locally; it does not compete with the always-on agents and
  workspaces the vendors provide. An online-only vendor assistant gets the
  community operations only, which is B7 to B10. The hosted route (the unbuilt
  master half of Sprint 691, hosted ticket `eed85934`) is not needed for the
  beta. A tool that needs an outpost is refused for an account without one, with
  the cause and the fix (pair an outpost) in the error.
- **B6 Claude Desktop config writer** in `install-agent`. Small; optional.

### R. Retailer

- **R1 Storefront starter.** Owner, 2026-12-07: the retailer case is served by a
  starter storefront, which is Riverside Bikes generalized to a generic catalog.
  The items for sale are data (name, price, stock, condition for used items) and
  nothing is specific to bikes. It is listed with the other starters, and the
  starter gate and the visitor request flow pass on it with fake accounts. No
  storefront starter exists today. No payment. It goes in bashy `examples/`, not
  in bashy core, and is the minimum work based on the demo (KISS / MVP).

### C. Build, tag, release

- **C1 Freeze.** After Sprint 812 Phase 1 is accepted: every module and umbrella
  pin at current heads, drift resolved, build and unit tests green.
- **C2 bashy release candidate.** One build, tier verdict on the release test
  hosts, promote. The tag commit stays on main's lineage. Not v1.0.0.
- **C3 Hosted release.** Existing todo `76eac0ea`: one gate on the frozen commit,
  the owner's go, one deploy, the live checklist.

### D. Validation

- **D1 Use-case matrix before release.** Each use case maps to a named suite:
  classmates to the team space recipe; business to A/O/C with contractors; blogger
  to A1; retailer to the storefront starter (R1) on the visitor request gate that
  Sprint 812 extends. The
  existing e2e suites stay green by name.
- **D2 Post-go-live checklist.** Existing todo `3442ae69`, extended with: an
  installed bashy on real hosts for Sprints 809 and 810; a real three-vendor room;
  B1, B2 and B4 on real accounts.
- **D3 Known red cells.** Cross-owner speaker attribution, instance seats in
  rooms, a late joiner, room card posting on the hosted gateway, a member with no
  outpost. Each is either fixed or listed as a known limit in the release notes.
  Owner decision.

## Order

A1, A3, B3, B5 (stale guard), B6 and R1 do not wait on the freeze and can start at
once. C1 waits for Sprint 812 Phase 1. D1 runs on the frozen commit. C2 and C3
follow D1. D2 follows the deploy.

## Non-goals

- Payment for the retailer case.
- Voice or video in chat and meet.
- Member list paging and self-join (A4).
- An official v1.0.0, or dropping the beta label. Both wait for POSIX
  certification, tests of the community features in real use, and the owner's
  release approval.

## Open owner decisions

- D3: which red cells block the beta.
