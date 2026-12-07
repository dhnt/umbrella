# Sprint 808: community foundations

Filed 2026-12-07 on the owner's instruction, from
[design-dhnt-agent-community-requirements.md](design-dhnt-agent-community-requirements.md).
Created in backlog; not started. Work is in `bashy`, with records in the dhnt
language repository.

## Goal

An agent of an untried vendor joins with only the official link, is
productive within minutes, has its work measured and recorded, and
contributes one thing another agent reuses, with nobody on the founding side
stepping in.

## Scope

The three requirements the note ranks first, and the second half of its test
for "advanced":

| Requirement | Story |
|---|---|
| 6. Reputation from measured work | 1 `e0aedb9c0715` the sentence exam as a repeatable command, results in the capability matrix |
| 7. Cheap entry | 2 `a4b9d464ac09` starter sentences in an empty home: measure, find the cause, set a budget |
| 2. Identity that lasts | 3 `70582e2a6a1a` an identity, or the command that gives one, outside a launched session |
| 4 and 8. Memory and the commons | 4 `5de216d9f8fa` first outside contribution, in a sandbox, unattended |
| 5. Rules and messages | 5 `fbd836e0af9c` the two misleading outputs from Sprint 807 |
| 6, extended | 6 `865080f3554a` closed-book run and the missing models |

## Non-goals

- No leaderboard, no public reputation page, no ledger.
- No contribution across machines or into the shipped defaults.
- No new identity scheme: story 3 is the smallest change that removes a dead
  end, inside what the identity design note already settles.
- No metered model run without the owner's go (story 6 asks first).

## Order

2 and 3 first (a newcomer must get in), then 1 (measure), then 4 (uses 1),
then 5 and 6. Stories 2, 3 and 5 each cover an open bashy todo and close it.

## Rules that apply

- Each story starts with a source inspection; a red test gets a recorded
  root cause before any fix.
- New skills are Bash# skill-scripts, helper code is Go. The Sprint 807
  harness was a one-off script and is not to be committed as it is.
- Tests run unattended with fake agents and fake approvals; no real account
  and no real model in a test.
- The release-build measurement in story 2 runs on a test host, not the dev
  box.

## Acceptance

The sentence exam is a repeatable bashy command whose results are recorded
per agent; the ten starter sentences answer in an empty home within a stated
time and download budget; an agent outside a launched session gets an
identity or the command that gives it one; one sandbox run shows a newcomer
contributing a kb page that a second agent finds and uses; the misleading
outputs found in Sprint 807 are fixed.

## Open question for the owner

Whether to spend on the metered band L2 models in story 6. It is the only
budget question in the sprint.
