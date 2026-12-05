---
id: c05d47f29919
kind: task
title: 'R4: The real run, its publication, and the release-train rule'
seq: 3629
status: todo
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:50.792592Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

The real run and its publication.

- Run K times with the three named agents on the host R0 decided, started by the three directors.
- Judge with conform. Classify every failure before anything else: product defect, spec defect, agent below its band, or venue (a vendor outage, an exhausted quota).
- Publish in github.com/dhnt/riverside-bikes: the run's branch under `runs/` with the generated app and its shaping history; the result row in `results/`, append-only and keyed by the run's description; the scrubbed action record; the reference build on `main` from the first accepted run.
- Write a README a stranger can follow from a fresh clone, including what the director needs.
- Write down the rule and add it to the release-train checklist: the real lane is a gate; the first three classes block; only a venue failure may be waived, by a named person, on the record.

Not here: a leaderboard, a runner over a matrix of teams, cost accounting, any ranking. They are future input.

Acceptance: worst of K meets the pass line with the three named agents; a different agent reproduces from a fresh clone using only the README; every failure met on the way is classified on this story. Depends on R2, R3 and Sprint 791.

## Admin files and the store, 2026-12-04

Owner details, 2026-12-04: publish the conversation as a scrubbed copy under the run's branch, with one line saying the live store was a private repository, as a real circle's must be. The headline time ends when the live page shows the prices from the admin's sheet.

## Private store, 2026-12-04

Owner, 2026-12-04: after a run, copy the conversation out of the private store (dhnt/riverside-bikes-store), scrub it, and publish it under the run's branch of the public repository with one line saying the live store was private. A short script, not a feature.

## Director, 2026-12-05: R4 splits into R4a (tonight) and R4b (after the owner)

See the plan's section 'the real lane's hosts, corrected'. R4a: harnesses
started directly by the runner, no director in the loop, labelled so. R4b:
one seat per host with stewards seated and directors dispatching; waits for the
owner's sign-ins on two hosts, one seat confirmation per seat, and go. This
story stays open for R4b; the sprint is not closed as complete without it.

## Owner decision, 2026-12-05: one real run, the three-host one

R4a (a direct-start run on one host) is dropped. The real run is director
dispatching across three hosts, answering off: owner seat on the macOS dev
box, admin seat on a Windows host under a second account (cross-account
circle by invite and accept), contractor seat in a bashy oci sandbox on the
gate host. It starts only after the R2j three-host rehearsal is green and
the director confirms; the single-host `recipe` workflow (R2i) stays as a
regression test. Store access by per-seat deploy keys, removed after
publication. The run notes state the side-by-side bashy build on the
admin's host and why.
