# Sprints 786, 787, 788 and 789: running them side by side

Review and triage of 2026-12-04, after Sprints 783 and 785 closed. For the
sprint managers (Sprint 789 was added to this page the same day). Each plan has its own handoff section; this page holds
what they share.

## The frame the review used

A vendor's assistant is the person's UI. bashy is the gateway from it to
everything else. A story earns its place if it makes a native vendor surface
reach bashy, or makes bashy safe to reach. A story that makes bashy the UI
host for a vendor's agent is the other direction and was moved out.

## What changed for all three

- **Nothing waits on Sprints 783 or 785 any more.** Both are closed. Bashy
  main carries the approval flow, the shared Genie suite with its three
  capability cases, the bashy-only install case, and `install-agent AGENT
  --all`. Every "depends on 783" or "depends on 785 R4" is satisfied.
- **Closure is on automated evidence** (owner rule, 2026-12-04; kb page
  `working-rules-for-agents-who-decides-what`). The live pilots M6 and G6 and
  the door spikes M2 and G2 no longer wait on the owner's clicks. A sign-in
  on the owner's account is a credentials go or no-go: ask once, keep
  working, record it as an optional live check.
- **A fake can hide a defect.** Sprint 785's unit test used a fake vendor CLI
  that wrote the right file whatever it was asked; the real CLI did not
  (bashy 406286ba). M3 and G3 must run the install with the agent's real
  executable in a throwaway home.

## The lanes

| Lane | Sprint | Order inside the lane | Starts |
|---|---|---|---|
| A | 787, story G0 | shared installer groundwork | now |
| B | 786 | M1, then M2, then M3 (needs G0), then M4, then M6; M5 optional; M7 with M1 | now (M1, M2) |
| C | 787 | G1, then G2 and G3 side by side (G3 needs G0), G2h after G2, then G4, then G6; G5 optional | now (G1) |
| D | 788 | T0, then T1 and T2, then T3, T4, T5, T7 side by side with T6, then T9, then T8 | now (T0) |
| E | 789 | C0, then C1 and C3, C5 at any time; then C2 (needs 788 T2 and T3), C4, C6 | now (C0, C5); second half after lane D's T3 |

Lane A is the only cross-sprint dependency: one story, owned by the Sprint
787 manager, that both M3 and G3 wait for. Lanes B and C do not depend on
lane D, and lane D does not depend on them. Lane E's second half (C2, C4,
C6) is the only work that waits on lane D.

## Shared things, and who holds each

| Shared thing | Used by | Rule |
|---|---|---|
| Installer writers table and parts table (`installagent.go`) | G0, M3, G3, M5, G5 | G0 lands first. After it, each story touches only its own agent's rows. |
| Catalog (`connect_recipes.yaml`) | M1, M7, G1, results from M2, G2, M6, G6 | Each sprint edits only its own vendor's entries. Second to merge rebases and reruns the schema test. |
| Shared Genie suite test code | M4, G4, T8 | M4 and G4 add catalog data, not test code. If code must change, the Sprint 787 manager makes one change for both. T8 adds its own gate-on run. |
| Risky-effects rule (destroy, spend, deploy, credentials reach the person) | M4, G4, T7 | T7 owns it. M4 and G4 point to it and decide nothing. |
| The gate switch | all | Off by default until T8 passes. Sprints 786 and 787 test with it off. Sprint 788 must not change behaviour while it is off. |
| Vendor doors as inbound channels (local server, hosted relay) | T0, T3; exercised by M4, G4 | T0 lists them; T3 routes them through the gate. |
| Hosted repository | G2h, T6, T9's hosted part | Different areas. Each is filed in the hosted store, merged to its dev branch, verified on the gate host, and rides the same release train. No deploy per sprint. |
| The room tool | T3, T8 (788); C2, C6 (789) | 789 declares its operations and effects as data; 788 enforces them at the gate. T8 asserts access, C6 asserts delivery; neither repeats the other. |
| `bashy inbox` | C3 (789); read by M5, G5 | One inbox. The session hints read it; no second path. |
| Address resolver | C1 (789); identity rules from 788 | The resolver returns the existing references and decides who. The relation is decided at the gate from the hub's stamp. |
| Windows host and Linux gate lanes | G0, G3, G4, M1, M4, T8 | One job at a time per lane: `bashy claim` before, release after. |
| Module pins | all | Start on current heads; claim a pin bump before pushing it; announce merges on the board. |

## How the managers talk

Follow the chain of command. Manager to manager: the other sprint's card
thread (`bashy sprint comment N "..."`) or `bashy mb send --to conductor:N`.
Read the other card before concluding nobody answered. Host-wide matters
(disk, a stuck lane) go to the steward. The owner is asked only for budget,
result and credentials.

Announce on the board when: G0 merges (786 and 787 rebase); the catalog
schema changes; the suite's test code changes; T2 or T3 merges anything that
runs with the switch off.

## Known traps from Sprint 785

- Run heavy builds and suites on the gate host. The dev box is for edits and
  small targeted tests.
- On the gate host route, a remote command can finish while the local
  connection stays open. Write remote output to a log there and read the log.
- When running the suite outside its build host, pin the Go toolchain path
  (`GOROOT`, `GOTOOLCHAIN=local`), or a second toolchain is downloaded into
  the test's temporary home and its cleanup fails.
- `bashy dag build` is the build a release uses. A plain `go build` of the
  main command passing does not show that it passes.
- The board can record a story's holder under the wrong name when a manager
  assigns to a worker. The commit trailer is the true record.

## Duplicates removed at this triage

| Closed as duplicate | Now lives in |
|---|---|
| `39e36a8a770b` one `@NAME` addressing form | 789 C1 and C2 |
| `d3139a890cba` Sprint 785 R5, attention in a session | 786 M5 and 787 G5 |
| `7cc0a76e0df5` Windows shell part of the installer | 787 G0, part 2 |
| `ae456f9950d2` install case with the agent's real executable | 787 G0, part 3 |

Kept, with its overlap removed: `0fbc6e9efdf8` (offered tools listed as
first-class tools to a vendor assistant) keeps listing and output cards;
who may call and metering are Sprint 788's. `a6bf3dddfb40` stays the one
place that asserts a rendered card.

## Superseded, 2026-12-06

Sprints 786, 787 and 788 were merged into Sprint 801 (`sprint-801-master-execution-plan.md`), which has one manager and three lanes; the cross-sprint rules above no longer apply.
