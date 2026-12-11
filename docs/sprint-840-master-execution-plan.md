# Sprint 840 master execution plan — team shaping across vendors

Owner request, 2026-12-11: close Sprint 837 and carry its remaining tasks
into a follow-up sprint.

## The gap

Sprint 837 proved the six starters on one candidate (start, create, shape,
share, today) and the cross-vendor core of sharing: an owner and a member on
different vendors' agent stubs, an outsider refused. The typical team
scenario is not yet a set of named rows in a runner:

- A, B and C as three accounts, one vendor each, in one run.
- Two members wishing on the same base at once, ending in a redo.
- The owner's laptop offline.
- Data and view: data without a view, a member's own view, nothing rendered
  travelling.
- A candidate preview is handed to a member as the owner's local address,
  which the member cannot open.

## Scope

| Goal | Stories | Repo |
|---|---|---|
| G1 the typical team, row by row | `790c0f68` the scenario | bashy tests |
| G2 a member is never handed an address they cannot open | `87336fb2` preview through the mount (owner decision first) | bashy, yoke |
| G3 loose ends of the 837 evidence run | `ab71b8da` skipped defaults named, wording, run time, toolchain message | bashy tests, bashy |
| G4 the common path: a member's own copy of the owner's app | `1c8c417e` take a copy, run it with the owner's data, shape it locally, pull behind the scenes (shapeware plan R9) | yoke, bashy |

Non-goals: no new starter, no new verifier, no change to the membership
model, no hosted change, no real accounts or live vendor apps, and no
promotion of a member's change from their own copy to the owner (the rare
case, a later story). Row 8 of the team scenario (a member's own view) is
delivered by G4.

## The typical team

| Person | Role | Laptop agent | Phone assistant |
|---|---|---|---|
| A | owner: hosts the app, owns the member list, approves | Claude Code | Claude Duet |
| B | member of A's group | Codex | dots |
| C | member of A's group | agy | Gemini minis |

A member on an outpost shapes fully. A guest on a phone gets limited
shaping: a wish may become a request, and an approve is a request on the
owner's queue. The phone rows record that as the designed result.

## Order

1. `790c0f68` first, in `tests/hosted-starters-e2e`: one team block on one
   starter (club), reusing the share rows' fixtures and the gateway unit
   tests for the phone rows. Rows are added in the order of the story's
   acceptance list; each red row gets a root cause on the story before any
   fix.
2. `87336fb2` waits for the owner's decision: a reachable preview address
   for a member, or preview stays on the host and the tool names what a
   member can call instead (the candidate's data and diff). The second fits
   the rule that only data travels.
3. Loose ends last, each small: name the default commands skipped offline,
   correct the "registered from the source pin" wording when the copy is
   the embedded one, and cut the table's run time where rows repeat setup.

4. `1c8c417e` starts with an inspection of what can be reused (create from
   a starter, git for source, the member route, verify). The owner added it
   on 2026-12-11: for the initial release, using the owner's app is
   frictionless, and the pull request machinery runs behind the scenes, done
   by agents. It is the largest story here; if the inspection shows a new
   wire message or a hosted change, the finding goes to the owner first.
## Venue and worker rules

As Sprint 837: the dev box edits and conducts; workers run in clean weave
clones with `go vet` and `go build -o /dev/null` only; no tests, containers
or VMs on the dev box. Tests and e2e run on the gate host with fakes. A
change to command dispatch gets the six-starter table on its branch before
merge.

## Acceptance

One evidence record on the gate host for one frozen candidate: the
six-starter table still green, plus a named row per step of the team
scenario, each passing or refused with the cause and the fix. A row that
stays red is named as a known limit in the release notes and in the
`form-a-team-space` page.

## Budget and risks

- Budget: two workers at a time, one gate-host lane. The table already
  takes about ten minutes; the team block must not double it.
- Row 8 (own view of a shared app) may expose a product gap. That is a
  finding for the owner, outside this sprint's build scope.
- Rollback: test rows and each fix are separate commits.
