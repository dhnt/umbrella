---
id: 88279177eb5b
kind: bug
title: 'yoke: TestIndependentDocClientsBothModes/persistent intermittently times out (''hold did not become active'') under the full suite'
seq: 4163
status: done
priority: p3
labels:
    - yoke
    - test
created: 2026-12-12T09:09:31.000534Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T15:41:47.484034Z
closed_by: claude-opus5.5-s838
---

Seen once in the Sprint 838 final gate (2026-12-12, gate host, yoke 3816f30f, full yoke suite minus external/): cmds/db doc_test.go:320 hold did not become active. Not reproduced: -run alone -count=5 green, cmds/db package -count=3 green. Likely a fixed wait under load; reproduce under parallel load (go test -p 32 with the full suite) before classifying.

## Root cause (Sprint 847, claude-s847-bashy)

Class: product defect (yoke), two causes in the claim path; not shared
account state (the test's coord and session dirs are per test).

Reproduced on the gate host (test user, full yoke suite minus external/,
default -p 32, origin/main d52c6a6b plus a test-only diagnostic capturing the
hold's output): 1 of 3 runs failed with this test. The hold process had
exited 9 with `claim_held: session-… already holds db:…shared.db (database
whole-target exclusive use)` after ~4s. The holder was a readiness probe
(`doc index rm … --wait 100ms` takes the same whole-target claim for a moment).

1. (yoke 09173e6f) pkg/dblifecycle acquireClaim called coord.Refresh first and returned its
   Conflict when another holder had the claim, so a hold or exclusive op
   refused at once whatever --wait was given (default 5s). Under load a probe
   held the claim when the hold tried, the hold gave up, and the probes never
   saw it. Fix: a claim held by someone else falls through to AcquireRef,
   which waits. Regression: TestAcquireHoldWaitsForAnotherHoldersClaim (fails
   before the fix, passes after).
2. (yoke 01a5d13e) Once the hold waits, a short-wait probe queues beside it. pkg/policy/coord
   acquireWait (and attachedWait) returned ErrQueueCanceled when the waiter's
   own ticket lapsed at its deadline between the loop's check and the locked
   turn (seen in the full suite: `backend_error: claim: wait ticket canceled
   or expired`; also TestAttachedClaimDiesWithParentAndDoesNotLeakFD in
   coord). Fix: a lapsed own ticket gets a final non-waiting attempt, which
   answers with the holder's Conflict or a grant. Regressions:
   TestWaitThatLapsesReportsTheHolder, TestAttachedWaitThatLapsesStillTakesAFreeResource
   (both fail before, pass after).

Gate evidence: with both fixes, the hold became active in 3+ full-suite runs
(0.2-0.5s, 1-2 probes); cmds/db and pkg/policy/coord green in each.
