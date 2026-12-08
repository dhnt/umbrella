# Sprint 813 master execution plan: first public beta of the agents community

Status: backlog. Reviewed with the owner 2026-12-07 and rescoped to its MVP on
2026-12-08 (seven stories). No manager assigned. No release step runs without the
owner's go.

## Owner direction

**A public beta.** A person uses a vendor assistant to engage with family, friends
and teams, and they collaborate using bashy tools and the dhnt community features.
It stays beta until bashy's POSIX certification is done and the community features
have been tested in real use. The version stays a release candidate.

Four use cases define it:

1. Classmates work on a team assignment.
2. A blogger interacts with subscribers.
3. A business owner runs daily operations with employees and contractors.
4. An individual retailer with their own website sells a small inventory or used
   items. No payment in this release.

**All major support is in place.** The work left is integration gaps found by
running the pieces together. A story checks an existing path and fixes what fails;
it does not add a mechanism.

**The stack is for authentication and coordination.** This is the long-standing
principle: the vision line in `CLAUDE.md` ("cloud as a thin, replaceable relay"),
`bashy/docs/why-bashy.md`, `bashy/docs/overview.md` and
`docs/design-agent-ui-portal.md`. Apps and their data live with the owner.

## Deployment shape for the beta

| Role | Runs | Gets |
|---|---|---|
| Owner: influencer, business owner, online retailer | a satellite (required) | every bashy tool |
| Team leader of a classroom project | at least an outpost | every bashy tool |
| Member, follower, subscriber, visitor | may be online-only: a vendor assistant, no outpost | community operations over MCP |

- Full bashy tool support is outpost-only. bashy's place is the person's own
  machine; it does not compete with the always-on agents and workspaces the
  vendors provide.
- The richer meet features (rounds, polls, dispatch) run on the owner's or
  leader's host. An online-only member joins them through the room.
- With no host online, only limited chat and discussion is supported, through the
  delivery buffer.
- The hosted default pages (a person's page, the team space page) are the index
  into a full app on a satellite or a third-party host. They are not the app.
  Light shaping covers the index only.
- Every web operation has a CLI or MCP equivalent. The reverse need not hold.

## Decisions

- Subscribers follow the blogger's public profile and signed feed. Membership
  stays for a small inner circle.
- Followers and subscribers use a vendor assistant; no classic methods.
- Claude Duet access is approved; Duet is in scope.
- The retailer case is a storefront starter (Riverside Bikes with a generic
  catalog) in bashy `examples/`.
- No hosted bashy for online-only accounts (the unbuilt half of Sprint 691 stays
  unbuilt). No browser wasm shell (Sprint 796 was closed wontfix).
- The release is cut after Sprint 812 Phase 1 is accepted.

## Findings

Read at source; nothing here was run.

**Subscriber scale.** Membership is built for small groups: the member list is one
unpaged read capped at 1 MiB (it fails at a few thousand members, an estimate from
row sizes), a room stops at about a hundred seats, and each member needs an
invitation. Public profile, follow and the signed feed already do one-to-many at
no cost per follower.

**Vendor assistants.** The remote gateway exists and web assistants sign in through
it. ChatGPT, dots and Claude were seen live once (12-01) for the first gateway
call only; the chat and room tools added since ran on fakes. Muse and agy ran for
real in the terminal (12-06). Gemini sign-in was refused live and its fix waits
on the hosted release. Duet is not started.

**Parity sweep.** Through the gateway every community tool needs a host. For an
account with no outpost, only desktop and page shaping, apps, kb, and settling a
profile-write approval work. So an online-only member cannot join a circle, chat
in a room, or follow a feed from their assistant, while the web pages and the CLI
can. This is the one real gap.

## Stories

Acceptance is a sandbox e2e with fake accounts on the gate host, plus the relevant
regression suite.

| | Story | Priority | Kind of work |
|---|---|---|---|
| S1 `e0ed7beb` | Online-only member over MCP: join a circle, chat in a room, follow and read a feed, with no outpost | p0 | new gateway tools over existing operations; hosted half `08175632` |
| S2 `a77953a6` | Vendor assistants with fakes: ChatGPT and dots, Claude and Duet run the chat and room tools; catalog corrected | p1 | tests and catalog data |
| S3 `b9ed3ea0` | Blogger recipe: followers and feed | p1 | recipe, kb page, one e2e |
| S4 `132b48e3` | Storefront starter in bashy `examples/` | p1 | small example, from the demo |
| S5 `1e5d177d` | Team space page: a simple page served by dhnt, the index into the group's app | p1 | hosted page; first check whether it is already built |
| S6 `340e403b` | Release: freeze, one bashy release candidate, promote; hosted release by the train todo `76eac0ea` | p0 | release work |
| S7 `b0e7c781` | Validation: four use cases each pass a named suite in the deployment shape | p0 | test runs |

Notes:

- **S1 blocks the beta.** Its parts in order: join (invitations, circles), room
  (list, read, wait, post, mark delivered), feed (follow, read). Chat and
  discussion only; no feed posting without an outpost.
- **S2** also confirms that a person with an outpost reaches every bashy tool from
  the assistant, and that a tool needing a host is refused with the fix for an
  account without one.
- **S7** decides the known red cells: one is fixed only if a use-case row needs
  it; the rest are listed as known limits.
- Real-account and real-host checks run after go-live, on the existing todo
  `3442ae69`.

## Order

S3, S4 and S2 can start at once. S1 and S5 need the hosted side. S6 freezes after
Sprint 812 Phase 1 and after S1 to S5 are in. S7 runs on the frozen commit. The
release follows S7.

## Moved out of the sprint

Not needed for the beta; filed, unplanned.

- Loud errors at the membership and room limits (`a6f4395e`).
- Owner-side gateway tools with no outpost (`3501f514`): owners have a satellite.
- A Claude Desktop config writer (`a7a1b190`).
- Member list paging (`69b07db0`), a self-join link (`e4c71b69`), per-pair privacy
  in the circle store (`68600bd2`).
- Web operations with no CLI verb that are not community features (`293b783e`).

## Non-goals

- Payment for the retailer case.
- Voice or video in chat and meet.
- Hosted bashy, or all bashy tools for an online-only assistant.
- An official v1.0.0, or dropping the beta label.

## Open owner decisions

- Who manages the sprint.
