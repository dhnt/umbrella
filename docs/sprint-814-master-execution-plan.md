# Sprint 814 master execution plan: today, the agentic-era starter apps

Status: backlog, created 2026-12-08 on the owner's instruction. No manager
assigned. **It starts only after Sprint 813 has ended.** Design of record:
[design-agentic-ux-today.md](design-agentic-ux-today.md).

## Goal

A person asks their vendor assistant for their today and gets one finite page
of what needs them and what is new. It is built from starter apps in bashy
`examples/` that they, or their team, can shape.

## Owner direction (2026-12-08)

- The word is **today**; the verb spelling is confirmed by the usual cold
  poll of agents across vendors.
- Every app (today, chat, shopping, tasks, later additions) is a starter in
  bashy `examples/`, shapeable by a person and by a group or team. The
  team's version is the team space app at `niwota.info/teamspace/OWNER/GROUP`.
- A person's today is served at both `dhnt.io` and `niwota.info`.
- The hosted plane never stores app data. It lives on the outpost or the
  satellite.
- A person's choice of another store (an online drive, a task service) is
  made by shaping after release, with tools registered in bashy. The starters
  carry no storage options.
- Every operation runs in the one dhnt/bashy stack through the vendor
  assistant; an outside dependency is a registered bashy tool.

## MVP

Compose what exists. One new command (`bashy today`), one new data format
(the order record), and wiring. Anything a story finds already present is
only wired and tested.

## Stories

| | Story | Priority | Repositories | Depends on |
|---|---|---|---|---|
| T1 `6c3145db` | today starter: the poll, the five sections from existing verbs, `today seen` | p0 | bashy | none |
| T2 `d2c0b17f` | today is a shaped app for a person and for a team | p0 | bashy | T1 |
| T3 `a8c57f10` | chat by intent and by brief: on-behalf mark, family working style, room briefs | p1 | bashy, yoke | T1 |
| T4 `f7ab1d9a` | shopping: order record format, buyer recipe, standing wish | p1 | bashy | T1 |
| T5 `17626ec0` | tasks starter on the board and `bashy todo` | p2 | bashy | T1 |
| T6 `ac16f918` | dhnt sentences: the word today and S1 to S3 | p1 | dhnt language repository, bashy | T1 |
| T7 `db94360f` | today served at both addresses by reference; hosted half filed in the hosted store | p1 | yoke, hosted | T2 |
| T8 `faec0738` | acceptance: three flows end to end with fake accounts | p0 | umbrella | T1 to T7 |

Eight stories, one per surface. No story is split further without a recorded
reason.

## Order

T1 first. Then T2, T3, T4, T5 and T6 can run side by side. T7 follows T2. T8
runs last on the frozen commit.

## Rules for every story

- Start on current heads; inspect at source before writing; reuse verbs,
  starters and the one shaping workflow.
- New code is Go only where a verb needs it; a starter is a Bash#
  skill-script; data is YAML or JSON.
- No app-specific page or flow in bashy core or yoke.
- A test never waits for a person and never needs a real account.
- Every new error names the cause and the next command.
- No per-sprint hosted deploy: T7's hosted half is done when merged to dev
  and verified on the gate host, and ships with the next release train.

## Acceptance

Sandbox e2e with fake accounts on the gate host:

1. `bashy today --json` returns the five sections from fixtures; `today seen`
   moves the mark.
2. One person shapes their today and a team shapes its own; neither changes
   the other.
3. A chat sent by intent shows as a brief; an on-behalf answer is marked.
4. A buyer orders from the storefront starter with one budget approval; the
   order shows on today.
5. No app data is written to the hosted plane.
6. The dhnt sentences carry the word today and its sentences; bashy's
   sentence test passes.

## Non-goals

- Payment.
- Storage choices or adapters in the starters.
- A catalog, a launcher or a directory of people.
- Voice or video.
- New hosted storage of any kind.
- Live tests with real accounts (after go-live).

## Risks

- The base moves while Sprint 813 freezes and releases: this sprint starts
  after it, on fresh heads.
- T3 may find more missing than expected (the on-behalf mark). If it is more
  than a small change, the manager raises it before building.
- T7 depends on the team space route of the release train.

## Open owner decisions

- Who manages the sprint.
