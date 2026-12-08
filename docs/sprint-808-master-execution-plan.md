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

## Relation to Sprints 801, 803 and 804

Reviewed 2026-12-07 on the owner's instruction. All three are in backlog and
unclaimed. Each serves a requirement of the community note that this sprint
does not cover, so nothing was moved between sprints; eleven stories gained a
review section and two gained a priority.

| Sprint | Requirement it serves | What changed |
|---|---|---|
| 801 Vendor assistants as the primary interface | 7 (cheap entry, for a person's assistant) and 5 (rules) | M3 and G3: boundary with story 2 here, and the empty-home caution. T2: the refusal's next step is a listed sentence where one fits. T7: part 1 (the rule text) is written in the list's four question forms. Nine stories unchanged |
| 803 Team space | exchange, 3 (reach across hosts), 8 (the commons) | T1: uses the list's words and question forms, and proposes its new words (team space, group, room, working style) for the list. X2: check its old dependencies at source; run after 804's reach. T4: also corrects the standing of requirement 5 in the community note. T2 and T3 unchanged |
| 804 Chat and meet, part 2 | 3 (reach) and 2 (identity) | `290561bc` (chat read exits 1 on a held post) raised to p1 with a body and acceptance: it is live on the dev box and breaks sentence T8. `56222179` (cards need a name) set to p1. `71b47dca`: owns the off-host seat decision; story 3 here stays on-host. `178911fd`: enables running sentences T6 and T7 in the gate (bashy todo `c0a093a6`). Live T2 to T4 and the room card unchanged |

Order across the four, as dependencies only; the owner's priorities stand:

- 808 stories 2 and 3 help 801's fresh-home proofs and 804's identity work,
  and block neither.
- 804's reach comes before 803's X2.
- 808 story 1 (the recorded exam) can measure agents at any point.

Not done in the review: 803 and 804 list every story as uncovered by a goal
item, and 804 has no plan document. Those are for each sprint's manager when
one is assigned.

## Open question for the owner

Whether to spend on the metered band L2 models in story 6. It is the only
budget question in the sprint.

## Outcome (2026-12-07)

Ended with 8 of 8 stories accepted.

| Story | Result |
|---|---|
| 1 Sentence exam as a command | Repeatable command; results recorded per agent in the capability matrix. |
| 2 Starter sentences in an empty home | The starter operations answer locally with no download and no compile. All ten ran inside their byte and five-second budgets on the Linux test host with a release-stamped build and the network denied. Native Windows not checked. |
| 3 Identity outside a launched session | An agent gets an identity or the command that gives it one. |
| 4 First outside contribution | One unattended sandbox run: a newcomer of one vendor contributed a kb page that an agent of another vendor found and used. |
| 5 Misleading outputs | Both fixed. |
| 6 Closed-book run | Mode built. One band 2 model: 0 of 18 with no reference, 1 of 18 with the link only. No Google model result: its subscription ran out of quota. |
| 8 Unpaired outposts | Owner decision: outposts message each other only through the hosted plane. An unpaired attempt now fails naming pairing as the fix. |
| 16 Wakeup with no effort | Survey at install, per-tool due notes, steward duties, guide measured. A run on a real host connected all five agent tools and produced two fixes. |

Found by running for real and fixed in the sprint: wakeup did nothing when genie had no model; an unattended run stopped at partly connected tools; every delegated call to one vendor's tool ran signed out because its sign-in file was not copied into the worker's home; the exam recorded failures for an agent that never started.

Carried as todos: the wakeup follow-ups (genie on a hosted model, the scheduled duty on a real host, a tool's alternative settings directory, the approval a tool asks for inside itself). Owner decisions of the day: one build of bashy, the regular one; starter commands built in, minimum only; metered runs allowed at minimum.
