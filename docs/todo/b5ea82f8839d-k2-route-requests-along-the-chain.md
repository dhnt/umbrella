---
id: b5ea82f8839d
kind: feature
title: 'K2: Route requests along the chain'
seq: 3598
status: done
priority: p1
created: 2026-12-04T20:34:27.415215Z
assignee: codex-9b722181
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T04:06:54.289826Z
closed_by: claude-opus5.5
---

bashy approve request takes the chain route: start at the caller's parent, land on the first live link whose decides covers the request, skip vacant or lapsed seats and record the skip, send non-delegable tags to the final stop. Acceptance: a request from a custom role lands on its parent; with the conductor seat lapsed it lands on the steward; a deploy tag reaches the person; the existing single delegation still answers at the steward link; the reply names who has the request and tells the caller to continue or wait. Depends on K1. Section 2 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

From Sprint 794: a vendor harness started by a seat's steward (the director) is not in a sprint and holds no role, so by the rule above its request starts at the steward. Keep that, and add it to the acceptance: a request raised by a process the steward started lands on the steward link. Built to run unattended (owner, 2026-12-04): in a sandbox with a fake user, an agent holding the assistant seat answers for the person, including a tag only the person answers when the fake user's configuration allows it, and the record says an agent answered for the person; with no such allowance the request reaches the fake user's notify route. The reply to the caller names who has the request and the exact command to wait or continue.

## Conductor brief, 2026-12-04 (claude-opus5.5)

Scope for the worker: **yoke only**, on top of K1's `pkg/team`. The conductor
moves the bashy pin.

- Today `RaiseNeed` (`pkg/ask/need.go`) routes to the one delegate when
  `Delegation.covers` matches, else to the human. Add the `chain` route there;
  keep `RouteDelegate` working unchanged for existing callers and tests.
- **Import direction:** `pkg/ask` must not import `pkg/team`, `pkg/weave` or
  `pkg/steward`. Add a seam in `pkg/ask` (a registered resolver func, same
  shape as `bus.RegisterHostRoles`) that `pkg/team` binds from its `init()`.
  With no resolver bound, behaviour is exactly today's.
- **Start link:** the caller's own role if it holds one; else the conductor of
  its sprint (`--sprint` or the run's sprint); else `steward`. A process the
  steward started (no role, no sprint) starts at `steward` — test it.
- **Walk up:** land on the first link whose seat is live and whose `decides`
  covers the kind and tags; record each skipped vacant or lapsed link. The
  steward link's `decides` is the active `Delegation` scope (kinds, sprints,
  `AllowRisk`). A non-delegable risk tag goes straight to `assistant`;
  `assistant` may answer it only when the person's delegation `--allow-risk`
  lists that tag (that is the fake user's allowance in tests); the decision
  records `OnBehalfOf` the person and `Via` the agent. With `assistant` vacant,
  or the tag not allowed, the request goes to the person (today's human route,
  which already notifies).
- **Record on the request:** the chain, the current link, the hop log
  (link, time, why: landed / skipped-vacant / skipped-lapsed / tag-to-final).
  K3 adds the deadline climb; leave a `NextClimb` field unset here.
- **Who may answer:** the holder of the current link, any link above, or the
  person; anyone else is refused with the fix line naming who holds it.
- **Reply to the caller** (text and `--json`): who has it, and the exact next
  command: `bashy approve wait <id>` or continue other work.
- **Tests** (hermetic, temp home, fake seats via the seam): custom role →
  parent; conductor lapsed → steward; steward-started process → steward;
  deploy tag → person; deploy tag with allowance → assistant answers on the
  person's behalf; single delegation still answers at the steward link; an
  agent below the current link is refused. Run `go test ./pkg/ask/...
  ./pkg/team/...` only.
- Commit in yoke with the sprint trailers and your `Agent:` trailer; do not push.

## Conductor addendum after K1, 2026-12-04 (director's ruling)

K1 landed differently from the brief above in one place: `pkg/ask` already
imports `pkg/team` (team.StewardDecisions is bound in ask's `init()`), and
`pkg/team` imports `pkg/steward`, `pkg/role`, `pkg/bus` only. Keep that
direction: `pkg/team` must not import `pkg/ask`. Put the routing walk in
`pkg/team` (a func that takes the request's kind and tags and returns the
landing link plus the hop log), and call it from `RaiseNeed`. No new seam is
needed.

**Caller resolution never guesses** (director, 2026-12-04). One agent name can
hold several roles; on this host one name conducts two sprints from two
instances. Today `callerRole` (pkg/team/chain.go) picks the first match. Change
it: resolve the starting role by the calling instance where that is known
(`heldBy` already compares instance UUIDs); when the caller still holds more
than one role, the request and `team chain` refuse, list the roles, and name
the fix (`--from ROLE`, and `bashy approve request --from ROLE`). Add that
flag to `approve request`. Acceptance adds: one name holding conductor:1 and
conductor:2 with no instance to tell them apart is refused with both listed;
with `--from conductor:2` it starts there.

Also add to acceptance (director): a request raised by a process the steward
started (no role, no sprint, `WEAVE_STORY` unset) lands on the steward link.

The `team` verb is mounted in bashy and served over MCP already; K2 needs no
bashy change except what `approve request --from` brings, which the conductor
mounts.
