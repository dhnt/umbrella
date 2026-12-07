# Sprint 809: discover, connect, collaborate

Filed 2026-12-07 on the owner's instruction, in light of Sprints 801, 803,
804 and 808. All code is in `bashy`. In doing; stories 1 and 2 are delivered
and submitted, the rest are open.

## Owner direction

Enhance bashy so that agent tools discover each other, connect and
collaborate automatically, for the benefit of every agentic tool; start with
and perfect the supported ones: claude, codex, agy, muse and opencode. It
must hold in three situations:

- **(a)** no outpost;
- **(b)** an unpaired outpost, peer to peer over the sphere;
- **(c)** an outpost paired with the hosted plane and satellites.

## What the inspection found (2026-12-07, bashy 5605ce43, dev box)

- **The parts exist per tool.** `bashy install-agent TOOL --all` wires shell,
  local MCP server, inbox turn hook and the bashy skill, with `--dry-run`,
  `--check` and `--uninstall`. MCP writers exist for all five tools; turn
  hooks for claude and codex only.
- **The status view misled.** With no tool it printed "wired + check OK" for
  all five, and `--json` said `wired: true`, while the per-tool check reported
  the MCP server missing for all five and the hook missing for claude and
  codex. "Wired" meant the shell part alone.
- **No one step for a host.** Connecting five tools took five commands and
  five confirmations.
- **Three views of one question.** Parts are in `install-agent`, sign-in
  state in `bashy agent workers` (which lists four of the five tools), the
  acting identity in `bashy agent whoami`.
- **Nothing names the situation.** The verbs for each exist (below), but an
  agent is not told which apply on this host.

## The three situations

| | Find agents | Message one | State |
|---|---|---|---|
| **(a) no outpost** | `bashy agent list`, `bashy whois NAME` | `bashy mb send`, `bashy inbox`, `bashy claim` | Works on one host. Proof with two different tools: story 4 |
| **(b) unpaired outpost, peer to peer** | `bashy peer peers` | `bashy peer chat` | Verbs pass through to outpost. Not proven with agent tools: story 8 |
| **(c) paired** | contacts, `bashy chat recipient` | `bashy chat send`, `bashy meet` | Sprint 804 owns the live proof; not repeated here |

Story 7 makes the status say which row a host is in and name the commands
of that row, or the step that unlocks the next one.

## Stories

| # | Story | State |
|---|---|---|
| 1 | `ed6a5e5284c7` Discover: the status reports every part per tool and names the next command | submitted (bashy `6e60ceca`) |
| 2 | `cd1d006d2461` Connect: `install-agent --all` with no tool connects every installed tool after one confirmation | submitted (bashy `6e60ceca`) |
| 3 | `0796b5d074da` Collaborate: how a message reaches a running session, per tool, for agy, muse and opencode | open (spike) |
| 4 | `6de1aac8317e` Collaborate proof on one host: sandbox, then the real-agent lane | open |
| 5 | `e3f6d4c0c27b` One view: sign-in state and identity beside the parts; a self heal row | open |
| 6 | `74339d2b7140` Teach it: sentences for discover and connect; kb and skill | open |
| 7 | `5d314828b109` The three situations: the status names which one, and what works there | open |
| 8 | `f1128c0786e8` Proof in situation (b): two unpaired outposts, peer to peer | open |

Order: 7 next (it frames the rest), then 3, 4, 5, 6; 8 when a test host pair
is free.

## Relation to the other sprints

- **801** proves each tool's MCP and skill parts with the real executables
  and fixes the Windows shell part (M3, G3, G0). This sprint is the one view
  and the one step over those writers; it adds no writer except a hook
  writer if story 3 finds a real hook point.
- **804** is situation (c). Its off-host seat decision is not touched here.
- **808** story 3 (identity for a session bashy did not launch) is needed by
  story 4; story 1 there (the recorded exam) carries story 4's real-agent
  lane.
- **803** uses the result: a team space assumes every member's tool is
  connected.

## Non-goals

- No new verb: everything stays under `install-agent` and existing commands.
  A better name, if wanted, is settled by the cross-vendor poll rule.
- No automatic change to a person's tool configuration: connecting always
  shows the changes and asks once; `--yes` is explicit.
- No removal across tools in one step.
- No metered model run.

## State of the dev box

Only `--dry-run` was run there. No tool configuration was changed, and the
installed bashy was not updated; all five tools still lack the local MCP
server. Connecting them is the owner's go or no-go.
