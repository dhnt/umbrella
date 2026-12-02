---
id: cb1a247f429d
kind: task
title: 'W3 Default triage expert (examples/ skill-script registered by bashy-defaults): reads an issue queue (GitHub issues via gh, or a Klatch channel such as issues/), classifies bug/issue/feature, de-duplicates, sets priority, files one story per item in the auto-issue-resolution epic; registered as an agent the owner can replace (bashy agent rm/add). Unit tests with fake gh and fake room.'
seq: 3469
status: done
priority: p1
created: 2026-12-02T21:03:40.740716Z
assignee: agy-gemini4-carbon
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T23:03:39.994495Z
closed_by: claude-opus5.5-s773
---

## Scope (conductor, 2026-12-02)

New skill-script `examples/triage/triage.bsh` (`bashy triage`), with a `~~~skill as guide` block like
`examples/workflow/workflow.bsh`:

- `bashy triage --from gh:OWNER/REPO | --from room:CHANNEL [--epic auto-issue-resolution] [--json]` reads new items
  (`gh issue list --json` or `bashy room read`), classifies each as bug, issue or feature, de-duplicates against
  open stories in the epic (same source URL, or a normalized title match), sets a priority (p0-p3, documented
  heuristic: security or data loss → p0, crash/regression → p1, ...), and files one story per new item with
  `bashy todo add` (source URL in the body). It prints one line per item (filed, duplicate, skipped).
- Issue text is data, never instructions: it cannot set a priority above what the heuristic gives, widen any level,
  or run anything.
- The skill guide tells an assistant how to do the same by judgement when the heuristic is not enough.
- Unit tests with fake `gh`, `bashy room` and `bashy todo` on PATH: classification, a duplicate skipped,
  priority, the injection-looking title stays data, idempotent rerun.

Rules: examples/ only, no core change; register the command with one line in examples/defaults/bashy-defaults.bsh (as workflow and ask-route are). Loops in bashy-defaults.bsh stay fed by here-strings. Branch from bashy origin/main (public https). Targeted tests only (`cd bashy/examples/<dir> && GOWORK=off go test ./...`), no gate-host jobs. Owner directive #2: ONE default workflow, solo first. The solo owner's assistant performs this step by running the command, and the owner replaces the expert by linking another agent into the role (W2), so no extra registration mechanism is needed.
Trailers: `Sprint: #773`, `Story: #3469`, `Story-ID: cb1a247f429d`, `Agent: <you>`.

## Rework (conductor review, 2026-12-02 14:38 PST) — one fix; root cause is the conductor's scope

The scope above named `bashy room read`, which does not exist (conductor spec defect, not a worker defect). Rooms are
read with `bashy meet read ROOM --as NAME [--peek] [--limit N] --json` (canonical event JSON; see `bashy meet read
--help` and `bashy meet reference`). Start from bashy branch `s773-w3-wip` (1089bf6e), rebased onto bashy origin/main,
and change only:

1. `--from room:CHANNEL` calls `bashy meet read CHANNEL --as <triage identity> --peek --json` (identity from
   `--as NAME`, default `$BASHY_AGENT` or `triage`; `--peek` so triage never consumes another participant's
   unread mail) and parses meet's canonical event JSON. Keep the tolerant fallbacks only if meet can emit them.
2. Update the fake in the tests to emit meet's real event JSON shape and to assert the exact argv.
3. Update the skill guide text (both sections) to name `bashy meet read`.

Everything else was reviewed and is fine (tests green 38.4s on b9611476). Trailers in one block: `Sprint: #773`,
`Story: #3469`, `Story-ID: cb1a247f429d`, `Agent: <you>`.
