---
id: ab34c84a34cb
kind: test
title: 'R2: Gate lane: the scenario end to end with genie on a controlled model'
seq: 3627
status: wontfix
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:50.164625Z
assignee: muse-ember
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:39.160236Z
---

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

The gate lane: one deterministic gate in bashy `tests/`, composed from `tests/circle-chat-e2e` (two owners, circle Git storage, fake control plane, native and container targets) and `tests/group-shaping-e2e` (wish, verify, preview, approve). No second harness, no new Python.

- In each seat genie is the director (R6, the product code, configured with its own verb) on a controlled model: the in-process model server pattern of bashy `internal/agentos/genie_apps_e2e_test.go`.
- The seat's harness is a stand-in with fixed edits, as the group-shaping gate uses. This lane tests the director, the conversation, the storage, the approvals and the shaping steps, not an agent's skill.
- Flow: the contractor seat has the app from the R1 specs; the admin asks for the change with `bashy chat`; the contractor's director starts its harness; the change is verified and previewed; the owner approves; a shared `bashy meet` room carries the discussion; conform judges the result.
- Tools are the ones bashy provisions, never a bare name from PATH; native owners share the host's provisioned tool cache (both learned in Sprint 789).

Acceptance: passes natively on Windows, macOS and Linux and in containers on Linux, in minutes, with no account; nothing waits for a person, each question goes through the approval path and is answered by an agent for the owner; the director is shown to use only its allowed tools; one negative case shows the gate fails when a workflow step is broken; the evidence file names the commits and each case. Add when Sprint 791 lands: a blocked harness raises a request and it is answered up the chain. Depends on R1 and R6.

## Manager, 2026-12-04: the reference build exists

R1b built the app from spec v0.1: dhnt/riverside-bikes branch `runs/reference`
(92f0b06), 37/37 PASS, conform mutate 191/191. This is the contractor's
starting app for the gate lane. Run the judge from `spec/` as `dag.md test`
does. Known defect before the Windows lane: `cmd/riverside/server.go`
`serverAlive` uses `proc.Signal(syscall.Signal(0))`, which Windows does not
support, so `riverside start` cannot see a running server there. Reproduce on
the Windows host, record the root cause, fix it on `runs/reference` (a TCP dial
alone is a sufficient liveness check), and rerun the contract.

## Manager, 2026-12-04 (19:55 PST): this run's brief

Where this section differs from the text above, it holds.

- **The director in this build** (director's ruling on R6): the steward
  dispatches by rule with no model; genie on the controlled model is used only
  where an agent answers a question: here, answering the owner's approval
  through the approval path. Assert in the gate that a dispatch-only pass made
  zero model calls. The chain case ("a blocked harness raises a request answered
  up the chain") waits for Sprint 791 K2; leave a named, skipped case for it.
- **Base**: bashy and yoke branches `s794-r6-director` on origin (bashy
  7744aef9, yoke 9a324f65: R6's first delivery). R6b (run 211) is adding a
  start cap per room, a wall-time limit per harness turn, and moving the pass
  off the steward's liveness loop, without changing how a gate calls it. Set
  the cap and the time limit explicitly in the fixture once they exist (they do
  not yet on your base; leave the setting step ready). Rebase once at the end.
- **The app**: dhnt/riverside-bikes `runs/reference` at 02038bc (spec v0.2,
  38/38, the Windows liveness defect already fixed there). The admin's change
  is the price import (`spec/features.yaml` `price-import`, tbd); the
  stand-in harness applies fixed edits that build it and add its assertions.
- **Negative case**: the start cap is reached and the director stops, loudly
  (non-zero pass, cause code), or, until the cap exists on your base, a broken
  workflow step (owner never approves) makes the gate fail.
- **Where it runs in this run**: natively on macOS in the workspace only, in
  minutes. Do not use other hosts; the manager runs Windows, Linux and the
  container targets on the gate hosts afterwards. Go only for new gate code
  (no new Python); reuse tests/circle-chat-e2e and tests/group-shaping-e2e.
- Commit on the `s794-r6-director` branch in bashy; do not push; do not touch
  umbrella pins or kb.

## Director, 2026-12-05: acceptance narrowed, with its cause

A host has one steward seat (per OS account, by design) and no test may take a
real host's seat. So the seated cases (dispatch, approval_by_genie, the harness
question, the four negatives) run with each seat in its own container on the
official bashy image (never alpine), with no network beyond what a case needs,
on the Linux gate host. The native run on each system runs only the cases that
need no steward seat, and its evidence lists by name every case it did not run
and why ("needs a steward seat; runs in the container target"); a case not run
is reported as not run, never as passed. Landing condition: the container run
green by case name plus the native subset green on macOS; Windows and Linux
native subsets follow in the lanes. The seated flow has no native coverage on
Windows or macOS (follow-up filed).

## Manager, 2026-12-05: native lanes at the landed heads (bashy bb627c8a)

- Windows (Windows test host, umbrella venue): PASS, 9 measured stages; seated
  stages and the five negatives NOT_RUN by design in native mode.
- Linux native: NOT RUN, lane stopped under the owner's three-failure rule.
  Four attempts, all venue/manager errors: (1) no STARTER_GATE_EVIDENCE;
  (2) GOWORK=off (the gate needs the umbrella workspace); (3) git refused the
  checkout as dubious ownership (checkout owned by the container user, native
  run as root; the gate rightly isolates git's config); (4) the allowed retry,
  spent: the manager's script deleted /dev/null in the distro (restored at
  once), the gate never started. Linux is covered by the container lane at
  the landed content (main plus four negatives PASS).
- macOS native: not run (no tests on the dev box).
- Gap for closing: the gate's preconditions are spread over five helpers with
  bare messages; no single place states them with the fix for each.

## Moved to Sprint 795, 2026-12-05 (owner decision via the director)

Not done in Sprint 794. The container lane is green for the owner's cases (single owner, three persons, owner with admin, visitor row, negatives; run 2 on 2026-12-05). Not met: the native lanes. Linux native stopped after four failures (venue, covered by containers); macOS native not run (no gate runs on the dev box); Windows native passed earlier. The answering-on opt-in rows are red, cause open (todo f282dd7a). Sprint 795 is the human live e2e sprint; its prerequisites are the signed-in decision page (todo f78d9c0c) and the shipped single-owner path (todo 35320d70).
