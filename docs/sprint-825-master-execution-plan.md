# Sprint 825 — feedback loop links: master execution plan

Approved scope: the owner chose option A on 2026-12-09 ("A, go ahead and
plan the sprint"): the four quick fixes and the two core changes from
`docs/design-autonomous-feedback-loop.md`. Requirement: todo `4fe66098`.

## Primary goal

A person is asked only questions that have not been answered before, and a
bug that comes back after its fix is raised again.

## Why

bashy tools are meant to improve themselves through a feedback loop
(intake → triage → backlog → story → question/answer analysis → act or
escalate). Every stage exists in yoke and bashy, but the joins are broken
(design note, "The disconnects"). This sprint closes the joins that cost
the most and are cheapest to fix. It changes no autonomy level: agents act
unattended no more than today. That step (design L6, L7) waits for the
measures this sprint adds.

## Stories

| Order | Story | Todo | Repo | Size | Depends on |
|---|---|---|---|---|---|
| 1 | L1: a fixed bug that comes back reopens its todo and is routed again | `7e546afb` | yoke `pkg/issue`, bashy `internal/agentos/issue_route.go` | small | — |
| 2 | L4: `bashy triage` files through `issue.File` | `a4b21a3a` | bashy `examples/triage` | small | — |
| 3 | L5: defects captured on this host are filed locally | `93bbbb52` | yoke `pkg/feedback`, `pkg/issue` | small | — |
| 4 | L2: precedent before asking | `75849950` | yoke `pkg/decision`, `pkg/ask`; bashy `examples/ask-route` | medium | — |
| 5 | L3: decisions written back as rules; repeats promoted | `ee81c2d0` | yoke `pkg/ask`, `pkg/decision`; ask-route rule pages | small | L2 (reader) |
| 6 | L8: weekly loop measures | `ad15d2e6` | yoke `pkg/feedback` (status) or the board panel | small | L1, L2 counts exist |

L1, L4 and L5 are independent and can run in parallel. L2 is the core and
starts as early as possible. L3 follows L2, and L8 comes last.

## Orientation facts (read from the code, 2026-12-09)

- `issue.File` (yoke `pkg/issue/intake.go`) dedupes by a signature hash
  (`fb-<hash>`). On a repeat it rewrites "seen N times" and ignores status.
  `issue.Route` runs on repeats too, but bashy's `routeFiledIssue` returns
  when `!Created`.
- Decision records: yoke `pkg/decision` has `KeyOf`, `Path` and `Append`
  only, with no reader. `pkg/ask/decision_record.go` writes approval rows.
- ask-route (bashy `examples/ask-route/ask-route.bsh`) already defines the
  lookup order (recorded rule → kb → manager → person), the rule page
  format (`type: rule`, `rule_key`, status candidate or validated), the
  asking-rule check, and `answer`/`accept-rule`. No Go code calls it.
- `bashy feedback request` (yoke `pkg/feedback/cmd.go`) already files
  through `issue.File`, so L4 reuses it rather than adding a path.
- `feedback.DrainInBackground` is called only from
  `pkg/weave/session_deliver.go`, which runs during inbox delivery.
- Never-delegate request kinds stay with people (`pkg/ask/approval.go`
  `checkDelegatedAllow` and the chain); this sprint does not change them.

## Scope and non-goals

- In scope: the six stories above, their tests, and one kb page that
  explains the loop to agents (written with L2, in bashy kb defaults,
  replacing nothing).
- Not in scope: new autonomy (agents starting work unattended outside
  shaped apps), workaround-first policy, telemetry and crash intake (design
  L6, L7, L9); any hosted change; any change to who approves money,
  credentials, deletion, access, deploys or security; a sweep of existing
  questions or errors.

## Compatibility

- `VisitNewStoreFiles`-style compatibility: existing callers keep their
  behaviour. `issue.File` gains a reopen on closed items only; the
  `Filed` struct gains a field.
- Decision rows and rule pages keep their formats; L2 and L3 add a reader
  and a writer for the existing formats.

## Verification and hosts

- Unit tests in yoke and bashy, run on the dev box per package (small).
- L2 acceptance is sandbox e2e with fake agents and a fake owner (no real
  accounts, no person in the loop). The bashy `internal/agentos` suite is
  heavy and runs on the remote test host, never on the dev box.
- yoke changes also pass `scripts/crossvet.sh`.
- Pins: yoke → bashy bumps move `srcModulePins` with `go.mod` and every
  nested module that pins yoke (see Sprint 822 and todo `889d8e8d`); no
  coreutils or sh pin moves.

## Budget

Six stories: four small, one medium (L2), and one small that depends on
L2 (L3). Target is one working day of agent time. The sprint stops and
reports if L2 needs a new store or a hosted change.

## Risks and rollback

- **L1 reopens noise** (a flapping signature reopens a closed todo
  repeatedly). Mitigation: reopen raises priority only once per close; a
  wontfix with an explicit "ignore recurrence" label stays closed.
- **L2 answers a question wrongly from a stale precedent.** Mitigation:
  precedents are cited on the answer; never-delegate kinds still reach a
  person; a decision can be demoted (L3) to restore asking.
- **L3 promotes a bad rule.** Mitigation: two matching decisions, no
  contrary one, never for never-delegate kinds; demotion restores asking.
- Rollback: each story is its own commit or commits. Reverting L2 restores
  today's asking, and reverting L1 restores count-only repeats.

## Manager

Not yet seated. Per the board rules, the owner or the release manager
names the manager (`bashy agent list`); nothing is assigned before that.
