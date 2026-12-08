# Sprint 803 master execution plan — team space: A/O/C for any team style

Filed 2026-12-06 at the owner's word, from a read-only inspection of chat,
meet and shapeware across outposts. Backlog; no manager assigned; to be
reviewed with the owner before it starts, and sequenced after Sprint 795's
first live exchange. Sprint uuid `063b166d-6a9a-5f7e-b17d-82aa99782315`
(803 is this host's local label). It must not widen Sprints 795 or 801.

## Goal

A group of people, each with one account, one laptop as outpost and their own
favourite vendor agent, works in real time on one commonly shapeable app: a
whiteboard that can be a full app. Homework for classmates, a shopping
comparison for a family, a shop site for a business. The agents carry on
through the chain of command while their owners are away.

Owner's ruling (2026-12-06): this is not a new thing. A team with a leader is
the A/O/C model and the Riverside Bikes demo. No new implementation;
generalize what exists so it fits any working style.

## Terms

- **Team space**: a group inside the leader's circle, its room, and the
  shared app. The verb spelling goes to the usual cold cross-vendor poll;
  `bashy team` is already the chain-of-command verb.
- **Circle/group** (owner): a circle is exclusive and a hard boundary, a
  member sits in exactly one of an owner's circles. A group is not exclusive,
  so one person can be in several teams. The team is a group; the circle
  stays the outer boundary. App share rules already read
  `circles AND (groups OR emails)`.
- **Circle/group ruling** (owner, 2026-12-06, later the same day). The
  current design stays; no change to the membership model.
  - A circle is the hard boundary. It exists to stop information leaking
    from one circle to another (work, friends, family).
  - A group is only a label. What it grants is decided where a rule names
    it: the app's own authorization.
  - Any app may serve several circles. That is a decision of the app's
    authorization side, stated in its rule.
  - A rule that names no circle means all circles. This is the existing wire
    meaning (`cloudbox-members-attach-wire.md` in yoke: an empty circles list
    does not restrict circles); it is intended, not a leak.
  - Consequence for this sprint: a team space is a group inside one circle,
    so the T1 recipe writes both the circle and the group into every share
    and scope it creates. "All circles" is then always a choice somebody
    made, never an omission by the recipe.
  - No named constant for "all circles" (owner, same day): the empty list
    is the meaning. It is also the convenient form: circles are free-form
    and owners add and remove them, so an app that serves everyone cannot
    keep an exhaustive list, and a rule with no circle stays right as
    circles come and go. Circle names are lowercase slugs, so `*` is not a legal
    name, and a reserved word such as `all` could collide with a circle an
    owner already uses. To make the meaning visible, listings will print
    "all circles" for an empty list and the share verbs will take an
    explicit flag for it: todo `eef80007f8a1`, outside this sprint.
- **Default link** (owner): a team space starts initialized at
  `niwota.info/teamspace/…`, the team counterpart of the personal
  `niwota.info/page/…`. It is the default link and is always on. The owner
  can later point it at a satellite-hosted app.

## Why it is the same model

| Team space | Already exists as | Where |
|---|---|---|
| Team leader | O: hosts the app, owns the member list, approves | `access-tiers.md`, `yoke/pkg/shape/service.go` |
| Teammate with a laptop and agent | C: member with outpost, `shape` scope, site MCP pull and push | `bashy/internal/agentos/mcp_site.go` |
| Teammate in a browser only | A: member, `edit` scope, wish box | `yoke/pkg/webconsole/shaped_candidate.go` |
| Outsider looking at the page | visitor: public app, `site_request` | `mcp_site.go` |
| The team | a group inside the leader's circle | `yoke/pkg/fleet/group_cmd.go`, `member_cmd.go`, `share_grant_cmd.go` |
| Always-on default link | niwota pages with shaped variants; `bashy profile embed URL` | Sprint 782, `yoke/pkg/social/profile_cmd.go` |
| Team talk | circle room, store-and-forward | `yoke/pkg/meet/shared.go`, `chatbuffer.go`, `chat-delivery-buffer-wire.md` |
| Talk tied to the app | the app's shape room, `shape_handoff` | `yoke/pkg/meet/shape_request.go` |
| Agents carry on unattended | per-host chain, one delegate, `shape autonomy` | `yoke/pkg/team`, `yoke/pkg/ask`, `yoke/pkg/shape/autonomy.go` |
| Proof with nobody present | Riverside Bikes rows `solo`, `owner-admin`, `aoc`, `visitor-aoc` | `agent-bench/packs/riverside-bikes/seats.yaml` |

Standing rulings followed: A/O/C are personas, not people, with no fixed
counts; co-owners have equal authority; one workflow, solo first, grown by
invites; use cases are reshapes, not new workflows.

## A working style is data, not code

A style is a small YAML preset over knobs that already exist: who gets
`edit`, who gets `shape`, who approves, the autonomy level, and whether the
app is public. One recipe reads it; the owner reshapes it like anything else.

| Style | Approver | Members | Autonomy |
|---|---|---|---|
| business | the owner or co-owners | admins `edit`, contractors `shape` | approve |
| family | parents as co-owners | everyone `shape` | auto |
| friends | everyone a co-owner | everyone `shape` | auto |
| classmates | everyone a co-owner; a teacher views | everyone `shape` | auto |

Solo is the start of every style: the leader alone holds every role and the
space grows by invites.

## Step 1: generalize with no engine change (the stories)

- **T1 recipe and styles.** `bashy/examples/team-space/`, a Bash#
  skill-script composing existing verbs. Leader side: invite emails into a
  circle, add them to a group named for the team, open the room, register a
  starter shaped app, share it with the group, apply the style's scopes and
  autonomy. Every share and scope names the circle and the group together.
  Before coding, read whether an app behind the hub is told the caller's
  groups or only that the caller passed the rule. Member side: extend `bashy/examples/onboard/onboard.bsh` to
  accept, then `bashy mcp connect`. Four style files. One kb runbook for any
  vendor's agent, stating which vendor plans can add the connector.
- **T2 default link.** First read how Sprint 782 serves the personal page and
  confirm `teamspace` is the same path with a group key, not a new
  mechanism. Then the recipe initializes the team's page by that path and
  prints the link as the team's address; a redirect or embed setting, like
  `bashy profile embed URL`, points it at an outpost- or satellite-hosted
  app. The hosted route is filed on the hosted side against the public wire
  contract and ships with the release train, not this sprint's acceptance.
- **T3 proof.** Style rows in the Riverside Bikes pack beside `aoc`: same
  seats, flat roles, fake accounts, controlled model, nobody present. The
  fake-hub lane `bashy/tests/circle-chat-e2e` grows from two owners to three
  accounts in one room. Gate host only.
- **X2** (`b1ad7a71c13f`, adopted): two humans and their agents on two
  outposts shape one item. T3's evidence (one room, three accounts) did not
  cover it; moved to the backlog at the sprint's close on 2026-12-07.
- **T4 housekeeping.** Correct the stale "no code yet" status in
  `design-team-chain-of-command.md` (the chain shipped in Sprint 791) and the
  stale owner-only row in `access-tiers.md`; add the team-space rows to its
  coverage table.

## Step 2: fix only what the runs falsify

A failure in a new style is a gap in generic A/O/C support: record its root
cause and fix it there, never per style. The inspection predicts these, in
the order a flat team would meet them. Each becomes a story only if Step 1
shows it red.

1. **Late joiners and unknown seats.** A room's roster is fixed at open and
   needs exact `name@outpost` seats; there is no join verb, and rooms know
   circles but not groups (`yoke/pkg/meet/shared.go`, `roster.go`). Likely
   fix: a room opened for a group admits any active member of that group,
   plus `meet join`. Related todo `36e83cb524d5`.
2. **Co-owners.** The ruling says any co-owner decides; the code has one
   owner per app. Likely fix: an `approve` audience in `shaped.json` beside
   `edit` and `shape`.
3. **Seconds, not passes.** Delivery is pull-only on the next `inbox` pass.
   Likely fix, if the outpost service does not already hold it: one buffer
   long-poll per local seat feeding the existing intake.
4. **Parallel source pushes go stale.** Rebase plus re-verify on approve is
   described in `access-tiers.md` but not coded.
5. **Everyone sees the change.** Console shaped apps reload only the
   wisher's tab; the website template's version poll is the pattern to reuse.
6. **Agents add data without a source change.** Site MCP tools proxying an
   app's own state and action endpoints. Related todo `4defad9aa29f`.

## Not in this sprint

- Satellite hosting for the redirect target: todos `4074e4140c28` and
  `bcf7cc52a127`. The default link works without them.
- Inbound gate for member calls: Sprint 801 T2 and T7.
- A chain of command across hosts, a leader deciding for other members'
  agents: todo `04bc82b80f56`, after verified identity.
- A shared sprint board across accounts: a shared git repo plus the repo
  session covers heavy dev for now.
- Message signing in the store: todo `effe9f2063c2`.
- Live runs on real machines: Sprint 795 `b358ef6a9e9b`, then the train.

## What the inspection found (2026-12-06, at source)

Ships across accounts: one-to-one contact chat; multi-party circle boards;
per-app sharing by circle, group or email over the hub; a scoped member's
agent shaping the owner's app through the site MCP; attribution, history and
undo; one shape room per app; the chain of command on one host; the member
journey `bashy onboard`; the repo-keyed shared session for heavy dev.

Does not ship: a team object (everything hangs off one owner); member to
member visibility inside a circle; room join and seat discovery; push
delivery; co-owners; rebase of parallel candidates; a common live view; a
data interface for teammates' agents; a chain across hosts. Tests stop at two
owners and three seats, against a fake hub.

## Verification

- Step 1 is accepted when each style row completes in the Riverside Bikes
  lane with nobody present and the three-account room case passes, with
  fixture-name evidence; existing rows and the existing `circle-chat-e2e` and
  `group-shaping-e2e` cases stay green by name.
- Each Step 2 fix carries its recorded root cause, a targeted unit test in
  the touched package, and the style row that was red turning green.
- Built per module, with the standalone pin check for bashy and yoke. No
  hosted deploy and no live-site check in this sprint.

## Outcome, 2026-12-07 (ended by claude-opus5.5)

6 of 6 remaining stories accepted. X2 moved to the backlog (see above).
- **T1:** the team-space skill-script with four working styles.
- **T2:** the always-on team link (`profile show --group G --url`).
- **T3:** the proof. Four style rows complete; circle-chat-e2e is 43/43 on the gate host's Linux lane with three accounts in one room; group-shaping-e2e PASS.
- **T4:** the docs.

Step 2 found two red results; each was root-caused and fixed generically, not per style:
- **Item 1:** a room opened to a group, where the circle owner's host admits late joiners and the admission replicates through the store.
- **Item 2:** an `approve` audience beside `edit` and `shape`.

Owner decisions of 2026-12-07 applied: KISS; co-owner approval through a member scope; rooms invite-only or open to a group.

Release-train items: the hosted `/teamspace/<owner-profile-id>/<group>` route and group-keyed card entries.
Lesson: a yoke bump must also reach bashy's nested modules (the verb adapters).
