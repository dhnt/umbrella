# Sprint 790 master execution plan — green suites after the pin sync

Filed 2026-12-04 at the owner's request, from three todos left by the
Sprint 785 close-out, the sibling pin sync and the bashy and ycode cycle
removal. Plan only; backlog. Short: three stories. Sprint uuid
`106604b3-d324-531c-b894-93c89303d44b` (790 is this host's local label).
Epic `gate-health`.

## Goal

The bashsharp, bashy and ycode Go suites pass on the dev box and on the
Linux gate lane at current heads, or every remaining failure has an
established cause and an owner.

## The gap

1. Bash# Go imports accept one reviewed Go toolchain, 1.27.2. The workspace
   builds with 1.27.4, so two bashsharp tests fail and a person on 1.27.4 is
   refused.
2. Two bashy tests fail on unchanged main.
3. The 2026-12-04 run of the bashy and ycode suites on the gate lane left
   failures that predate that day's changes. Some are from how the run was
   set up, one is a test that leaves state behind, and three have no
   established cause.

## Scope

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| F1 `437a8d7ad5da` | Move the reviewed Go toolchain for Bash# imports to the workspace baseline, with digests from the official release archives and a second check of them; make the child build independent of the caller's toolchain | bash, then consumers' pins | none | The two bashsharp tests pass under Go 1.27.4 with no override, on the dev box and the gate lane; an unlisted toolchain is still refused |
| F2 `4aac74136361` | The two bashy tests that fail on unchanged main: the `bashy mcp` skill golden and the pinned-adapter source fetch | bashy | none | Both pass on the dev box and the gate lane; the cause of each is recorded |
| F3 `8088b0568cc0` | Gate-lane leftovers: rerun in a correct venue, fix the test that leaves a registered command behind, make the shaping tests self-contained, establish the ycode stream test's cause, write the venue settings down | bashy, ycode | F1, F2 | One closing run of the suites on the gate lane with zero unexplained failures |

## Non-goals

Windows runs. The sealed-image gates (`bashy dag test`, `test-bash-gate`).
New features. A change to the interpreter beyond F1's table and child
environment. Any release or deploy.

## Order

F1 and F2 side by side. F3 last, on the heads that carry both.

## Rules for every story

- Root cause before any fix: name the failing test, check the venue,
  compare with the previous commit in the same venue, record the cause, then
  fix where the cause lives. No skip or re-baseline without a recorded cause.
- Start on current heads; `bashy mod drift` clean before submitting. A
  commit in a sibling makes its consumers stale: batch, then sync once.
- bashsharp's suite needs the umbrella workspace (`go test ./...` without
  `GOWORK=off`).
- Heavy runs on the gate lane, claimed with `bashy claim`; the dev box is
  for edits and targeted tests.
- F1 changes a security-reviewed table in the interpreter: digests come
  from the official archives, and a second agent checks them before merge.
- Closes on automated evidence. Public repository rules: hosts by role.

## Coordination

Sprints 786 to 789 touch other files. One contact: F1 moves the bash
module's head, so every consumer's pin goes stale once; announce the merge
on the board so those sprints rebase.

## Owners, hosts, budget

Conductor: not assigned. Workers: the Meta and OpenAI coding agents by
default; F1's digest check by a different vendor's agent than its author.
No paid vendor runs.

## Risks and rollback

- F1 is in the interpreter's import path. A wrong digest refuses every Bash#
  Go import; the test for an unlisted toolchain and the second check guard
  it. Rollback is one constant and its table.
- F3 may find a real defect behind a failure now read as venue. It is then
  filed with its cause, and fixed here only if the fix is small.
