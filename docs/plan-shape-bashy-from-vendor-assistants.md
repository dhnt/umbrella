# Plan: shaping bashy from vendor assistants, desktop apps and the browser

Owner, 2026-12-11: "start transitioning to test/using different vendor
assistants for shaping bashy: duet/dots/spark instead of the current tui
only", and "is it possible to have duet or dots serve as supervisor or sprint
managers?" Status: plan for Sprints 841/842 onward (after rc.52 ships, Sprint
838). Story fd50bd87 carries the goal on Sprint 841.

## Goal

A person shapes bashy itself from whichever front end they use: an always-on
vendor assistant (Duet, Dots, Spark, Muse), a vendor desktop app, a browser,
or a terminal tool. Every front end drives the same route (Sprint 845):
shape in `$BASHY_HOME/src/<repo>`, prove it with a gated local `src pr`,
propose it with `shape push --to fork`, and let the `sdlc` PR lane evaluate
and merge it. The front end changes; the route does not.

## The surfaces

| Surface | How it reaches bashy | What runs where |
|---|---|---|
| Always-on vendor assistant (Duet, Dots, Spark, Muse) | The hosted MCP connector (`ai.dhnt.io/mcp`), relayed to the person's outpost | The assistant asks, reviews and approves; the code work runs on the outpost (its local agents and gates) |
| Vendor desktop app (Claude Desktop, ChatGPT desktop, Gemini desktop) | A local MCP server (`bashy mcp`) on the person's machine, or the hosted connector | Same as above, with the full local tool set and no relay |
| Browser | The web console (guest door, deep-work views) and the browser extension (Shape chat client, Sprint 829) | Views and shaping requests; the work runs on the outpost |
| Terminal tools (Claude Code, Codex, agy, OpenCode, ycode) | bashy as the shell | Everything local (today's route) |

Only the terminal tools run code where they sit. Every other surface is a
front end: it states the wish, sees previews and diffs, and gives the go. That
is the design (the agent is the screen; consent stays with the person), and it
is why one route serves all of them.

## The shaping loop from a vendor assistant

Tools that exist on the hosted connector today: `today`, `next_steps`,
`shape_wish`, `shape_preview`, `shape_diff`, `shape_verify`, `shape_approve`,
`shape_undo`, `shape_handoff`, `shape_autonomy`, `delegate`, `task`,
`approve`, `room_*`, `kb_*`, `run_tool`.

1. **Wish.** The person tells the assistant what to change in bashy. The
   assistant calls `shape_wish` with the target tree (bashy's own repos in
   `$BASHY_HOME/src`).
2. **Work on the outpost.** The outpost's shaping agent (genie, delegating
   to the installed agent CLIs) edits the src tree on a topic branch and
   opens a local `src pr --test` with the repo's gates.
3. **Review in the chat.** `shape_preview`, `shape_diff` and `shape_verify`
   render the change and its evidence as cards (MCP Apps where the vendor
   supports them; text otherwise).
4. **Go.** `shape_approve` merges the local PR. A second go proposes it
   upstream: `shape push --to fork`, the person's fork, a DCO line.
5. **Upstream.** The `sdlc` PR lane evaluates and merges with no human in
   the loop; the assistant reports the result in `today`.

## Gaps to close (verify at source first; each is a story)

1. **bashy's own repos as shaping targets.** `shape_wish` and the other
   `shape_*` tools address shaped apps; bashy's source trees (`src/bashy`,
   `src/yoke`) are `src` trees but not apps. Either register them as
   shapeable targets or let the shape tools take a `src` tree by name. No
   new verb.
2. **Proposing upstream from the chat.** `shape push --to fork` (Sprint 845)
   is a CLI verb; expose it through the existing `shape_*` MCP surface, with
   the person's go recorded through `approve`, and a refusal when no fork
   tier is set that names the fix.
3. **Fork setup from the chat.** Recording the fork tier
   (`src upstream set --tier fork`) is an agent step on the outpost; the
   assistant asks for the go once.
4. **Evidence and cost per front end.** Record which assistant drove each
   change (attribution trailer on the delegated commit, the front end in the
   run record), so rounds can compare vendors.
5. **Vendor facts to verify live** (`plan-vendor-integration-ranking.md`):
   whether Duet reuses the account's custom connectors (research preview),
   whether Dots and Spark can call tools on a schedule or only when spoken
   to, and the per-turn and per-day tool-call limits of each.

## Can Duet or Dots be the supervisor or the sprint manager?

**Supervisor: yes, and it fits well now.** The supervisor's job is the
person's layer of the chain of command: set and change priorities, answer
escalations, approve what is non-delegable, read the status. That is exactly
what an always-on assistant does for its person. Through the connector it
can already read `today` and `next_steps`, answer `approve` requests, post in
rooms and delegate tasks. Wiring: the person's assistant is the last link of
the approval chain before the person (as the approval-chain rules already
allow for an owner with no outpost), and sprint escalations route there.

**Sprint manager: yes, as a hybrid.** The conductor's work has two parts:

- **The loop:** hold the lease, check in every few minutes, dispatch
  workers, watch runs, run gates, merge, cascade pins. This needs a process
  that runs for hours and reaches the gate host. Always-on assistants act
  when spoken to or on vendor triggers, inside per-turn limits; they are not
  built to keep a multi-hour loop alive. So the loop stays on the outpost,
  run deterministically (`bashy sprint tick`, foreman) or by genie as the
  live agent.
- **The decisions:** what to dispatch next, whether a red is a defect or the
  venue, accept or send back, when to cut. An assistant can make these.
  `sprint tick` turns the state into a short brief, the assistant answers,
  and the outpost carries the answer out.

So the assistant is the named sprint manager and holds the decisions, while
the outpost runs the loop and keeps the lease alive on its behalf. The
non-delegable atoms (deploy, credentials, money, delete, access) still reach
the person, through the same assistant.

**Risks:**

- The hub is an untrusted relay for anything that executes. Every action
  stays a gateway call under the chain of command, sandboxed with no
  secrets; the assistant never gets a raw shell.
- Vendor limits: turn caps, waitlists and retiring features. The loop never
  depends on one vendor; any assistant, or genie, can take the decisions over.
- Reviewer independence: an assistant that manages a sprint must not also be
  the cross-vendor reviewer of its own workers' PRs (the `sdlc` lane already
  picks another vendor).

## Rounds

- **Sprint 841 round:** one bashy change end to end from each assistant
  that connects (Duet, Dots, Spark), through the route above, on the gate
  host with fakes first and then live; a blocker is filed as a gap with
  evidence, never worked around with the terminal. Gaps 1 and 2 first.
- **Sprint 842 round:** a vendor assistant as supervisor for the whole
  sprint (escalations and approvals through it); then a pilot with Dots or
  Duet as the named sprint manager in the hybrid form, on one small sprint.
- **Then:** the browser extension (shapeware epic, Sprints 828-831) as
  another front end on the same route.

## Acceptance

- A bashy change shaped from a vendor assistant is merged upstream through
  the `sdlc` lane, with the assistant recorded as the front end.
- A sprint completes with every escalation answered through a vendor
  assistant, and none through the terminal.
- In the hybrid pilot, the lease never lapses, the assistant's decisions are
  on the sprint thread, and the scorecard records no bypass.
