---
id: 2f0b1e964257
kind: feature
title: 'D9: autonomous shaping - the autonomy level applied to bashy shape, with undo as the safe stop'
seq: 3375
status: done
priority: p1
labels:
    - bashy
    - shaping
    - autopilot
created: 2026-11-30T17:40:56.387441Z
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
assignee: muse-wonder
closed: 2026-12-02T17:27:20.571544Z
closed_by: claude-opus5.5
sprint: 767
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

After D6. Owner, 2026-11-30: autonomy also applies to software shaping. Level per app and per represented user, set by the owner of the app. observe: suggestions and incident findings are reported with a proposed change and nothing is activated. approve: today. auto: a candidate that passes verification inside the envelope the app's spec already declares (effect cap, checks contract judged by the independent certifier, computed release class verified, per-app budget) is activated through the same sealed activation gate without asking, and the person is told what changed and how to undo it. Sources of work at auto: incidents and issue feeds (the field loop) and accepted suggestions; a new goal or change of scope is always a person wish. Safe stop: undo to the last version that worked plus an incident record; an activation that raises an incident is undone first, investigated after. Always a person: submit, release, offer, adopt, spending, credentials. Fix the method, not one app: the app is the test case. Acceptance (sandbox e2e with fake accounts, minutes): at auto a passing candidate activates and is reported; a failing or out-of-envelope candidate is not activated and one plain-words approval is raised; a post-activation incident triggers undo; at approve and with no level set, behaviour is unchanged. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #<the sprint that takes this up>, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Owner decision, 2026-11-30: at auto a candidate whose change needs a high-impact atom still waits for a person.

Taken off Sprint 762 on 2026-11-30 (owner: descope to an MVP). Not cancelled: it stays an open item with no sprint, and nothing in it changed. It applies the level to shaped apps, so it follows a working level and a working run (D6, D8).

## Taken up by Sprint 767 (owner, 2026-12-02)

Owner decisions (bashy form): (1) yes, the app owner's chain of command may put a change live without the
owner when the candidate passes its checks, stays within the member's shaping scope and needs no
non-delegable atom (deploy, security, credentials, money, delete, access); undo is always available;
otherwise the owner is asked. (2) A per-person chain that follows a person across vendor assistants is a
later, separate sprint. (3) V8 proves the no-human path.

Owner's model, recorded: the two chains (the member's and the owner's) are one chain in the implementation.
Activation always reaches the owner's agents, and the owner's chain decides whether it must reach the owner.
When the chain defines no final agent, the person is always asked. An owner with no outpost is served by
their vendor assistant, the last link before the person (same chat session).

Conductor guidance for the build: the level is evaluated where activation happens (`Service.Approve` on the
hosting outpost), deterministically and with no model, so an `auto` activation needs nobody online. The
owner's vendor assistant is where the owner sets and reads the level (through the gateway, as the owner's
own identity) and where escalations land (the queue item, V10 notification). Activations made at `auto` are
attributed as the owner's policy, not as a person's approval. Members' wish text never reaches the decision:
the checks and the effect table decide.

Acceptance in Sprint 767 (sandbox e2e with fakes, minutes, gate host): as written above, plus: the owner sets
`auto` for one app through the gateway as the owner's client; a member's passing in-scope candidate goes live
with no human step and the owner's room or bell gets a "what changed, how to undo" note; a candidate needing a
non-delegable atom raises one approval for the owner; at `approve` and with no level, behaviour is unchanged.

## Review of run 119 (conductor, 2026-12-02): core accepted in principle; second run

Core on yoke branch `s767-d9-autonomy` (`ab49026b`, pushed; the umbrella yoke checkout also has the branch):
`SetLevel` (owner tier only, decision-logged), `Level`, `AutoDecide` (deterministic; verifier, spec check,
effect atoms; one approval per waiting candidate), `AutoIncident` (undo once, incident record), ~12 unit
tests green. Continue from that commit (rebase onto current yoke main; do not start over).

Required changes:
1. **A member's wish qualifies (owner decision 2026-12-02 supersedes the 11-30 line "a new goal or change
   of scope is always a person wish").** At `auto`, a candidate whose source is a member's wish activates
   when the wish came from a member inside their shaping scope (scope is already enforced at wish time),
   it passes the trusted verifier, it does not change the app's own checks or spec (`SpecFrom`/`SpecChange`
   still wait: that is the change of scope), and it needs no high-impact or unknown atom. Field-loop
   sources keep today's rule. Add the tests: member wish at auto activates; member wish changing the spec
   waits; member wish needing `spend` waits.
2. **Wire the callers:** run `AutoDecide` when a candidate becomes ready or verified on the wish path and
   the field loop; run `AutoIncident` when an incident is recorded against an unattended activation.
3. **Owner sets and reads the level:** a `bashy shape autonomy <app> [observe|approve|auto|unset]
   [--user U]` verb and a typed tool on the shaping tool surface (site MCP and the gateway's typed shape
   tools from V2), owner tier only, as the owner's own identity.
4. **Notices:** map `Options.Notify` in production to the shipped routes: the approval queue for a waiting
   candidate, and the member notification route (V10) plus the room for "activated, how to undo".
5. Unit tests per package on the gate host; then V8 adds the no-human leg.

## Review of run 123 (conductor, 2026-12-02): code complete but one gap; last run

Branches `s767-d9-autonomy`, rebased on current main: yoke `bb269d1f` (`shape_autonomy` typed tool on top of
`658f4f68` intake wiring and `8573e3cb` the core) and bashy `bc64ce63` (gateway tool, `Notify` to the approval
queue (one request per candidate, bound to `shape approve APP CANDIDATE`) and the room timeline) on `7704b19f`
(`bashy shape autonomy`). Unit tests green apart from two venue failures under `WEAVE_ISSUE` (Adhoc refused
inside a run; same on main) and `TestCensusCoversEveryPackage` (pre-existing on main: `pkg/sharedfiles`, filed
separately).

Last run:
1. **Widening needs an approval (autonomy design 4.1, "Raising").** Through the gateway or site MCP, setting a
   wider level (toward `auto`, or `unset` from a narrower one) does not take effect in one call: it raises the
   same digest-bound approval as `shape_approve`, which the owner confirms; narrowing takes effect at once. The
   local `bashy shape autonomy` verb run by the owner in their own shell stays direct. Test both directions.
2. **Requester is the owner** for the queued approval on the hosting outpost, so the owner's notify routes
   pick it up; add the test.
3. **Gate host e2e (sandbox, fakes, minutes):** the four cases through the real gateway path: auto activates a
   member's passing in-scope wish with a "what changed, how to undo" notice; a failing or spec-changing or
   `spend` candidate waits with one approval; an incident undoes the unattended activation; unset and approve
   are unchanged.
4. Record "Code inspected" on this card (edit the file directly; `bashy todo` is read-only in a workspace).

Code inspected: yoke `pkg/shape/autonomy.go`, `pkg/shape/state/autonomy.go`, `pkg/shape/service.go`, `pkg/ask/approval.go` and bashy `internal/agentos/shape_autonomy.go`, `shape_notify.go`, `shape_local.go`, `internal/membernotify/` on branches `s767-d9-autonomy` (yoke f11a0458, bashy rebased onto current main) before changing anything in this run. The level is evaluated deterministically in `Service.AutoDecide`/`ChangeLevel` (no model); widening to auto through the gateway/site path raises one digest-bound approval whose requester is the owner, narrowing is immediate, and the local owner verb (`bashy shape autonomy`) calls `SetLevel` directly. Notify maps to the existing approval queue and room routes (V10/C3 surfaces, no new queue).

Root cause (TestMemberNotifyPendingToDeviceAndReply, run 124 follow-up): the test set `BASHY_PRINCIPAL` to the fixture member but left `BASHY_INSTANCE` from the surrounding agent/weave session; `principal.SelfInstanceUUID` reads `BASHY_INSTANCE` second, so `bus.BoardIdentity` answered as `instance:<uuid>` and the pending snapshot for that instance was empty (`pending = []`). It passed on a plain gate host with no instance stamp. Classification: test defect (not hermetic), fixed in the test by clearing `BASHY_INSTANCE`; verified failing before and passing after in the same agent-session environment, and passing on current main only with that env cleared.

Verification in this run (local, fake accounts): yoke `go test ./pkg/shape/ -run 'TestAuto|TestChangeLevel|TestNoLevel'` passes (the four acceptance cases: passing candidate activates and is reported, failing/out-of-envelope candidate waits with one approval, post-activation incident undoes, approve/unset unchanged, plus observe and per-user levels); bashy `internal/agentos` shape-autonomy/notify tests and `internal/membernotify` pass after the rebase. Gate verdict (gate host, lane 3, exact candidate yoke f11a0458 / bashy d52e633c / ycode 799c39b, cloned from local bundles and verified by `git rev-parse HEAD` on the host): PASS. On the gate host, yoke `TestAutoPassingCandidateActivatesAndIsReported`, `TestAutoFailingCandidateWaitsOnce`, `TestAutoOutOfEnvelopeWaits` (high-impact and unknown atoms), `TestAutoUnsetAndApproveAreUnchanged`, `TestAutoIncidentUndoesActivation` and `TestChangeLevelWideningNeedsConfirmedDigest` all pass; through the real gateway path, bashy `TestShapeAutonomyRemoteWideningNeedsOwnerConfirmation` and `TestShapeNotifyApprovalQueueAndTimeline` pass and the full `internal/membernotify` package passes (GOWORK=off, modules published to the host's local proxy with a candidate-built bashy; go.sum regenerated on the host only). Lane outputs were cleaned and the lane claim released after the run. The coupled pin move is prepared locally and not pushed: yoke f11a0458 pinned in ycode (799c39b) and bashy, ycode 799c39b pinned in bashy via the local module proxy, verified with `GOWORK=off`.

## Integrated (conductor, 2026-12-02)

yoke main `f11a0458` (core, intake wiring, typed tool, widening confirmation); ycode main `c3dc992` (yoke f11a0458);
bashy main `145e9464`: `3b869091` verb, `5e18d85c` typed tool + Notify, `a4011c69` widening approval, `52e89e95` notify test
fix (root cause: test defect, `BASHY_INSTANCE` leaked from the agent session), `825ca13b` coupled pins (root, custom,
optional, yoke modules; ycode, genie). Standalone (`GOWORK=off`) checks on the integrated tree: `TestSiblingPinsAgree`,
`internal/membernotify`, the autonomy/notify/gateway/owner-identity tests, `go vet ./cmd/bashy`. Gate-host four-case e2e
PASS on the run's candidate (above). Remaining: the consolidated verification on integrated heads.
