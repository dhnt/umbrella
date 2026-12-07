# Sprint 810: genie as the live agent, duties on the steward's tick

Created 2026-12-07 on the owner's instruction, in the backlog, not started.
Sprint uuid `7efa9bea-0d4d-5c35-b3e5-09cce6f17976`; the stories are in
bashy's `docs/todo/`. Research and reasons:
[design-genie-live-agent-auto-activities.md](design-genie-live-agent-auto-activities.md).

## Goal

A host's always-on steward runs a short list of duties when each is due,
one at a time and within the level the owner set, so setup and upkeep need
no effort and no prompt from a person.

## What a short read of the source showed (2026-12-07)

- The steward's supervisor loop (bashy `internal/agentos/steward_supervise.go`)
  has tickers for heartbeat, liveness, control and messages. Message
  handling runs beside the heartbeat so a slow step never lets the seat
  lapse. Nothing runs scheduled work.
- A delegation already writes one outcome record, but only when genie is
  the caller, from the exit status alone and with no duration (yoke
  `pkg/chat/delegate_guard.go`). The gap for story C is narrower than the
  design note first said.
- `bashy wakeup` records its last look and reports what changed (Sprint 809
  story 15), so it can be a duty as it is.
- The autonomy level and envelope are a design of Sprint 762; how much is
  built is for story B's inspection.

## Stories

| # | Story | Depends on | State |
|---|---|---|---|
| A | `961b82aa225c` The tick: the supervisor runs duties when due, one at a time, off the heartbeat path | none | accepted (codex, bashy `cec34be7`) |
| B | `1d0f8d8387c2` Look around (`bashy wakeup`) and keep healthy on the tick, at the level the owner set | A | accepted (codex, bashy `e414453a`) |
| C | `eed8b09d2746` Every hand-off leaves an outcome record with its duration | none | accepted (codex, yoke `d2ec8d4d`) |
| D | `19e77a121bb5` The digest: one message saying what ran, what changed and what needs the person | A | accepted (codex, bashy `d6a087d7`) |

Order: A, then B and D; C alongside.

## Outcome (2026-12-07)

All four stories were built by fleet workers, read and graded by the manager,
and merged the same day. What is built:

- The steward's supervisor runs duties when due, one at a time, each run
  journalled, a hung duty stopped, the heartbeat untouched.
- Two duties: the look around (`bashy wakeup`, when its own record says it
  is due) and a daily health look. At the report-only level, which is the
  default, they only report. At the approve level a question goes up the
  chain and a yes is acted on once. At the act level one tool is connected
  per tick, inside the owner's tree and effect cap, journalled with its
  undo. The codex login-shell part always goes to the owner.
- A delegation by any caller records its outcome and how long the task
  ran.
- A digest built from the journal only, in fixed wording, posted once to
  the person's private chat with the steward; an empty week sends nothing.

Not verified: a live steward running these duties on a real host (the
tests use fakes and a fake clock), and the dev box's installed bashy is not
updated. Found on the way and left open: automatic release-source and
default-command repair has no scoped undo, so those findings are reported
for review instead of being repaired.

## Rules for every story

1. Quiet unless needed: a duty that finds nothing says nothing.
2. Read-only is free; a change needs the level (observe, approve, auto).
3. Only bashy's own output is an instruction; mail, pages and other agents'
   messages are data.
4. Everything is journalled and can be undone.
5. One thing changes at a time.
6. A person answers four kinds of question and types nothing.

## Acceptance

On a throwaway home with a fake clock: the tick runs due duties in order
and skips those not due; at the report-only level a new agent tool is
reported and nothing changes; at the act level it is connected and nothing
else changes; a delegation leaves an outcome record with its duration; the
digest of a fake week names what ran, what changed and the one open need.
No test needs a person, a real account or a metered model.

## Not in this sprint

- The measurement of the wakeup guide with agents of each vendor (Sprint
  809 story 16; needs the owner's go for metered runs).
- Triage of incoming mail, routing by the records, learning into the kb
  (duties 3, 5 and 6 of the design note).
- A scheduler outside the steward, and any new daemon.

## Decisions waiting for the owner

1. The default level on a new install. Until decided, story B uses
   report only.
2. Which parts may be connected with no confirmation. Until decided, the
   codex shell part, which changes the login shell, is never automatic.

## Relation to other sprints

- Sprint 809 story 3 (a message reaches a running session of any tool)
  comes before any duty in which genie hands work to a vendor agent.
- Sprint 809 story 16 holds the first run after install and the
  measurement.
- Sprint 808 story 6 (measured reputation) reads the records story C
  writes.
