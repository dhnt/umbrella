# Plan: shaping bashy itself from vendor assistants, desktop apps and the browser

Owner, 2026-12-11: "start transitioning to test/using different vendor
assistants for shaping bashy ... instead of the current tui only." Status:
Sprint 846, after rc.52 ships (Sprint 838); then Sprints 841/842.

This plan covers only shaping **bashy itself** from front ends other than the
terminal. The surfaces and their tools are in `design-agent-ui-portal.md`,
`vendor-chat-gateway-mvp.md` and `client-setup-claude.md`; vendor facts in
`plan-vendor-integration-ranking.md`. How the owner's agents steer each other
(any agent as manager, supervisor or worker, through the fleet and meet rooms)
is the "Steering contract across the owner's fleet" section of
`design-agent-ui-portal.md`.

## The route (unchanged, Sprint 845)

Shape in `$BASHY_HOME/src/<repo>`, prove it with a gated local `src pr`,
propose it with `shape push --to fork`, and let the `sdlc` PR lane evaluate
and merge it. A vendor assistant, desktop app or browser is a front end: it
states the wish, sees previews and diffs, and gives the go; the work runs on
the person's outpost.

1. **Wish.** `shape_wish` names bashy's own src tree.
2. **Work on the outpost.** The shaping agent edits the tree on a topic
   branch and opens a local `src pr --test`.
3. **Review in the chat.** `shape_preview`, `shape_diff`, `shape_verify`.
4. **Go.** `shape_approve` merges the local PR; a second go proposes it
   upstream from the person's fork with a DCO line.
5. **Upstream.** The `sdlc` lane merges; the result shows in `today`.

## Gaps specific to shaping bashy (Sprint 846)

1. bashy's src trees as targets of the `shape_*` tools (they address apps
   today).
2. `shape push --to fork` reachable from the chat, the go recorded through
   `approve`.
3. The fork tier recorded from the chat with one go.
4. The front end recorded per shaped change (run record and PR evidence).
5. Vendor facts re-verified live (connector reuse in scheduled runs, write
   confirmations, tool-call limits).

The steering gaps (fleet identity for non-spawnable agents, the agents
directory, stories addressed to `@agent`, mid-task steering, leases, `delegate`
as a weave run) are G1-G8 of the steering contract, also in Sprint 846.

## Rounds

- **Sprint 846:** close the gaps; on the gate host with fake vendor clients,
  then live where the vendor allows.
- **Sprints 841/842:** each round shapes at least one bashy change end to end
  from each connecting front end; a blocker is filed as a gap with evidence,
  never worked around with the terminal.
- **Then:** the browser extension (shapeware epic, Sprints 828-831) as another
  front end on the same route.

## Acceptance

A bashy change shaped from a vendor assistant is merged upstream through the
`sdlc` lane with that front end recorded; and one sprint runs with every
escalation answered through a vendor assistant.
