# Design note: a codified chain of command (`bashy team`)

Status: design note, 2026-12-04; shipped in Sprint 791 as `bashy team` (yoke
`pkg/team`, from `958a47dc`; end-to-end `TestTeamChainE2E` in bashy
`internal/agentos/team_chain_e2e_test.go`). The goal and the two requirements in
"The gap" are the owner's; where the shipped code differs from the mechanism
below, the code is the record.

Related: `design-agent-identity-chain-taas.md` records the owner rulings on
the chain of command and the wider identity and gating design. This note is
the smallest local build of the chain itself. Where the two differ on the
access model, `gating-model.md` wins.

## The gap

The chain of command (agent, sprint manager, steward, owner assistant, owner)
is written in the knowledge base, not in code. The code has two levels: a
request goes to the person's one delegate, or to the person. So an agent from
any vendor that is given bashy does one of two things when it is blocked:

- it asks whoever happened to start the tool, or
- it prints a question on a console nobody is reading, and the work stalls
  for hours or overnight.

Two requirements follow:

1. **Find and follow.** Any agent finds the existing chain through bashy
   itself and escalates along it.
2. **Create and graft.** An agent can create the roles a task needs, for that
   task only or for reuse, and every such role is grafted under the fixed
   chain. A host may add roles such as "site manager" or "regional manager",
   but all of them report to the host's steward, and the steward reports to
   the owner assistant, the final stop for the account owner.

## What already exists

- Addressable role seats with a live holder: `steward`, `conductor:N`,
  `deputy:<scope>`, with role inboxes on the message board.
- The approvals queue (`bashy approve`), with one scoped delegate and six
  tags only the person answers: deploy, security, credentials, money, delete,
  access.
- Seat liveness from heartbeats.
- Delivery to the person: `bashy notify` over web, desktop and phone, and
  the hosted approval path.
- The weave reaper, which flags a run that needs attention.

What is missing is one record of who reports to whom and one rule that routes
every request along it.

## Design

### 1. The chain record

A role is:

| Field | Meaning |
|---|---|
| `label` | open string, for example `architect:790` or `site-manager:east` |
| `reports_to` | the label of its parent role |
| `scope` | `sprint:N`, `task:<todo id>` or `host` |
| `holder` | the agent or person seated in it, if any |
| `decides` | the kinds of request and risk tags it may answer |
| `budget` | optional, in points |
| `expires` | optional end time |

The spine is fixed and cannot be edited: `conductor:N` (for work inside a
sprint) reports to `steward`, which reports to `assistant` (the owner
assistant), which reports to `owner` (the person). Spine seats keep coming
from their current owners; the team store adds only `assistant` and `owner`.

Custom roles are kept in one file under the bashy home directory, written
under a file lock like the approvals and claims stores.

**Graft rule, checked on every write:**

- `reports_to` names an existing role;
- there is no cycle;
- following `reports_to` reaches `steward`;
- depth is at most 6.

A write that fails any check is refused, so no role can sit outside the spine.

**Who may add a role.** The person and the steward, anywhere. An agent, only
at or below its own role.

**What a role decides.** By default a custom role answers `info` and
`decision` requests with no risk tag, inside its scope. Everything else
passes up. The existing single delegation keeps working and becomes the
`decides` scope of the steward link.

**Lifetime.** A role scoped to a sprint or a task is removed when that sprint
or task closes. A `host` role stays until removed.

**Addressing.** Custom roles join the existing role address table, so mail to
`architect:790` and its role inbox work with no further change.

### 2. Routing

A request raised through `bashy approve request` takes the `chain` route:

1. **Start** at the caller's parent: the caller's own role if it holds one,
   else the conductor of its sprint, else the steward.
2. **Walk up.** The request lands on the first link whose seat is live and
   whose `decides` covers it. A vacant or lapsed seat is skipped and the skip
   is recorded.
3. **Non-delegable tags** go straight to the final stop.
4. **Final stop** is `assistant`. While that seat is vacant the request
   passes to the person over `bashy notify` and the hosted approval path. A
   vendor assistant can hold the seat later without changing the rule.
5. **Timed climb.** Each hop has a deadline by urgency: urgent 15 minutes,
   normal 2 hours, low 8 hours, all configurable. A request still undecided
   past its deadline moves up one link. The check runs from heartbeats that
   already exist (the weave reaper and the steward) and from any `approve`
   or `inbox` call. There is no new daemon.

Each request records its chain, where it is now, when it next climbs, and a
log of hops. It may be answered by the holder of the current link, by any
link above, or by the person.

### 3. Making agents use it

Bashy cannot stop an agent from printing a question. The rule is enforced
where bashy has control:

- **Discovery.** `bashy inspect context` and the bashy skill show the
  caller's chain with live holders, and one line: a blocking question goes to
  `bashy approve request`, not to the console.
- **The answer says what to do.** `approve request` returns who has the
  request, the hop deadline, and the instruction to continue other work or
  wait with `bashy approve wait`.
- **A stalled run raises the request itself.** When the reaper flags a run as
  needing attention, it also raises a request at that run's parent link.

### 4. The verb

Working name `bashy team`. The final name is chosen by the usual cold poll of
agents across vendors.

| Verb | Does |
|---|---|
| `team chain [--from ROLE]` | the caller's path to the owner, with holders and liveness |
| `team show [--scope ...]` | the tree on this host, with budget totals |
| `team add ROLE --reports-to PARENT` | create a role; the graft rule applies |
| `team set ROLE`, `team rm ROLE` | change or remove a custom role; removing one re-parents its children to its parent |
| `team assign ROLE --to AGENT`, `team vacate ROLE` | seat or unseat a holder |
| `team apply TEMPLATE --scope ...`, `team save TEMPLATE`, `team templates` | reuse a set of roles |

Templates are YAML data. One starter ships: `webapp`, with architect,
ux-designer and code-reviewer. A role for one task is `team add` with a
scope; a reusable set is `team save` then `team apply`.

### 5. A sprint manager's team

The conductor of sprint N holds `conductor:N`, so the graft rule already
allows it to build a team for its own sprint during planning:

- by hand, `team add ROLE --reports-to conductor:N --scope sprint:N`, or
- from a template, `team apply webapp --scope sprint:N`.

Typical roles are architect, code reviewer, UX designer and QA manager, chosen
by the length and difficulty of the work. Each role may carry a budget in
points, and `team show --scope sprint:N` totals them so the manager can put
the cost of the team in the sprint plan. Budgets are recorded and reported,
not enforced, in line with the observe-only budget experiment. The roles end
with the sprint.

## Not in the first build

- Any change to the hosted service.
- Chains that cross hosts.
- The owner assistant agent itself.
- Enforced budgets.
- Hooks into a vendor harness to catch a printed question.

Chains across hosts wait for the verified identity planned in Sprint 788.
This design does not depend on it, and story T7 of that sprint can build on
the `chain` route.

## Order of work

1. Team store, graft rule and the basic verbs.
2. The `chain` route for requests.
3. Timed climb and final stop.
4. Reaper raises requests; scoped roles are cleaned up.
5. Templates, the sprint manager's team, discovery.

Stories 3 and 4 can run at once after story 2. Code lands in yoke first, then
the bashy pin.

## Acceptance

In a sandbox with a fake user, run headless through the bashy CLI:

- a sprint manager applies a team template to its own sprint;
- a worker's request lands on the right link, climbs on timeout and reaches
  the fake user's notify route, and `bashy approve allow` wakes the worker;
- a role with no path to the steward is refused;
- the existing approval, steward and sprint tests stay green.

## Added 2026-12-04: a consumer, and rules that arrived after this note

Appended by the Sprint 794 planner; the design above is unchanged.

- **A consumer.** Sprint 794 (Riverside Bikes) runs three vendors' agents
  unattended, one per seat, with genie holding each seat's steward seat as
  the director that starts the harness. The owner called that the production
  configuration of a circle. It needs, within one host: the role store and
  graft rule, requests routed along the chain, and discovery. It does not
  need chains across hosts. Its stories R3 and R4 wait for this sprint.
- **Order that serves it.** K1, K2, then the discovery part of K5; K3 and K4
  beside them; templates last.
- **Owner rules of the same day that apply to every story here.** Built to
  run unattended: every question has a path on which an agent in the chain
  answers for the person, and a test never waits for a human. Every error
  names the cause and the fix. Every verb is also an MCP tool.

