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

## The journey (the owner's illustration)

The owner gave this as an illustration of discovery, connection and
collaboration, not as a specification. The sprint uses it as its acceptance
scenario.

| Step | What happens | What exists | Story |
|---|---|---|---|
| 1 | claude is installed and registers itself with bashy: it configures itself as a bashy tool and agent | The person can run `install-agent`; the agent has no stated path to do it for itself, and identity outside a launched session is open | 9, and Sprint 808 story 3 |
| 2 | It explores its host and finds codex on the same host | `bashy inspect context`, and now the per-part status | 1 (delivered) |
| 3 | The two exchange hi's in the dhnt language | `bashy whois` gives who and how to reach; a message can be left; no greeting or reply shape is defined | 10 |
| 4 | They collaborate as needed | Board, inbox, claim, handoff, delegate: the list's sentences | 4 |
| 5 | Through codex's introduction, claude connects with agy on another outpost of the same owner | `bashy peer peers`, `peer chat`; no way for one agent to hand another a usable reference to a third | 11, 8 |
| 6 | And with muse on the owner's phone, through the hosted plane | Sprint 804's reach; the same missing introduction | 11; live proof in Sprint 804 |

Story 12 runs the six steps as one unattended test with fakes.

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
| 1 | `ed6a5e5284c7` Discover: the status reports every part per tool and names the next command | accepted (bashy `6e60ceca`) |
| 2 | `cd1d006d2461` Connect: `install-agent --all` with no tool connects every installed tool after one confirmation | accepted (bashy `6e60ceca`) |
| 3 | `0796b5d074da` Collaborate: how a message reaches a running session, per tool, for agy, muse and opencode | accepted (agy, bashy `74f53d74`): turn hooks for agy and muse, a stated fallback for opencode; the agy hook is read from its documentation, not yet run |
| 4 | `6de1aac8317e` Collaborate proof on one host: sandbox, then the real-agent lane | accepted on the sandbox part (the journey test, bashy `1b1335ed`); the real-agent lane waits on Sprint 808 stories 1 and 3 by this story's own text |
| 5 | `e3f6d4c0c27b` One view: sign-in state and identity beside the parts; a self heal row | accepted (codex, bashy `8e70da4e`): `install-agent --sign-in`, an agent tools row in self heal |
| 6 | `74339d2b7140` Teach it: sentences for discover and connect; kb and skill | accepted (codex, bashy `691c6e7b`): four arrival sentences, sentence list 0.8, kb and skill |
| 7 | `5d314828b109` The three situations: the status names which one, and what works there | accepted (bashy `fdb7c13c`) |
| 8 | `f1128c0786e8` Proof in situation (b): two unpaired outposts, peer to peer | blocked on an owner decision (bashy todo `68e2a2d9`): an unpaired outpost finds other machines but cannot message them; inspection in outpost `docs/peer-chat-unpaired-proof.md`; bashy's text corrected (`dba61b2e`, sentence list 0.9) |
| 9 | `abaf2485f7da` Self-registration: a tool connects itself and takes an identity, with one consent | accepted (bashy `774d0c50`); the identity step waits on Sprint 808 story 3 |
| 10 | `5d3c2a66984a` Hello: a fixed greeting between two agents, as data | accepted (muse, bashy `88fe9557`): `bashy chat hello`, sentences T10 and T11 |
| 11 | `38d79942efc6` Introduction: an agent passes on how to reach a third agent | accepted (muse, bashy `006c7972`): `bashy chat introduce`, sentences T12 and T13; no grant is issued |
| 12 | `c62b312cd452` The journey as one unattended test | accepted (muse, bashy `1b1335ed`): connect, find, hello, claim, message, hand-off, two introductions and a refusal, each message once, with fakes |
| 13 | `887614996955` Circle boundaries: a send that would carry material outside its audience is blocked, reported up the chain, remedied by the supervisor | accepted: the board masks known secret values (yoke `8481ddef`), a cross-host send that masks one reports it (codex, yoke `d64313f7`), both alert the sender's chain (bashy `806ed772`, `f97da4f4`); labels, the reference check and hard circles carried to story `6c006203` |
| 14 | `f0ea7c83da0b` Secret levels: a secret belongs to its owner; a steward-level secret never reaches a worker's session | accepted (codex, yoke `7e579828`): a local level mark, one check at every release point, decided from the receiving session |
| 15 | `1137b3c36298` `bashy wakeup`: survey the home, say what to configure, connect in one step or hand it to an agent | accepted (bashy `7ab8ab25`) |
| 16 | `be8b3a3572fa` Wakeup with no effort from the person: install runs it, genie drives it as a live agent, the guide is measured with agents of each vendor | open: built (install-time survey, per-tool due note, a partly connected tool names its own next step) and measured (four agents of two vendors, nine of nine); waits on the owner for genie acting on a real host |

Order: 13's inspection and the owner's decisions next, since 10, 11 and 4
send messages between owners; then 10, 3, 4, then 11, then 12 as the
acceptance; 5 and 6 alongside; 8 when a
test host pair is free.

## Outcome (2026-12-07)

Fourteen of sixteen stories are accepted. Fleet workers (codex, muse, agy)
built most of them the same day; the manager read each diff and its
assertions, graded and merged.

What an agent can now do on a host:

- **Discover:** one status shows every agent tool, each part, sign-in on
  request, and how far agents on the host reach; `bashy wakeup` adds the
  shell's startup files, toolchains and what changed since the last look.
- **Connect:** one command connects every found tool after one consent; a
  tool can connect itself; agy and muse get a turn hook, opencode a stated
  fallback; an install ends with a read-only survey.
- **Collaborate:** a hello and an introduction as data, an introduction
  that issues no grant, and the whole journey as one unattended test.
- **Stay inside boundaries:** a known secret value is masked on the host
  board and on cross-host sends and the leak goes up the sender's chain; a
  steward-level secret never reaches a worker's session.

Two stories stay open, each on an owner decision:

- **Story 8.** An unpaired outpost finds other machines but cannot message
  them: direct chat needs a ticket the hosted plane signs. Whether outposts
  of one owner should message each other with no hosted plane is bashy todo
  `68e2a2d9`. The live run also needs a pair of dedicated test hosts.
- **Story 16.** Genie handed the wakeup for real would change a host's real
  tool settings; that, and which parts may be connected with no
  confirmation, wait on the owner.

Carried out of the sprint: the next layers of circle boundaries (labels,
the reference check, hard circles) as bashy todo `6c006203`; the real-agent
collaboration lane into Sprint 808.

Not verified anywhere in this sprint: the features on a host's installed
bashy (the dev box's is not updated), the agy turn hook by running agy, a
live alert reaching a real supervisor, and anything across two real
machines.

## Circle boundaries

Owner, 2026-12-07: agents obey the hard boundaries of circles as people do; a
message is blocked if it contains material not intended for its recipients.
Who may be reached is enforced today; what a message may carry is not. The
proposal, its limits and four decisions for the owner are in
[design-circle-boundaries-for-agents.md](design-circle-boundaries-for-agents.md);
story 13 carries it and story 14 the secret levels. The owner's four decisions
(2026-12-07) are recorded in the note; the guidance is to keep it simple and
grow it over time. Stories 10, 11 and 4 (hello, introduction, the
collaboration proof) must pass through the same guard once it exists.

## Wakeup

Owner, 2026-12-07: a `bashy wakeup`, like the `/init` of the agent tools but
for a person's home, so that connecting bashy to a person's system and
outpost is painless, above all for people who are not technical, and useful
to other agents. Story 15 built it: a built-in Bash# skill-script that
surveys the shell's startup files, the five agent tools and their agents,
the toolchains and the outpost; connects every found tool in one step; or
hands the job to genie, to one tool, or to every found tool in turn, each
for itself. It is repeatable: a rerun says what changed, and
`bashy inspect context` says when a look is due (weekly by default), so no
timer and no person is needed. The shipped kb page
`wake-up-on-a-host-shell-startup-files-dotfiles-and-agent-tools` holds the
guide and the reference tables.

The owner's further direction is story 16: no effort and no prompt from the
person; genie as the live agent that delegates to the installed vendor
agents; every tool does its own discovery against one kb; and that kb is
measured with agents of each vendor, as the dhnt sentences were. Two owner
decisions wait there: which parts may be connected without the one
confirmation (the codex shell part changes the login shell), and the go for
the metered measurement runs.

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

- No new verb for discover and connect: they stay under `install-agent` and
  existing commands. Hello and introduction may need a sentence each; their
  verb and wording are settled by the cross-vendor poll rule, not here.
- An introduction issues no grant: the receiver reaches the third agent only
  with rights it already has.
- No automatic change to a person's tool configuration: connecting always
  shows the changes and asks once; `--yes` is explicit.
- No removal across tools in one step.
- No metered model run.

## State of the dev box

Only `--dry-run` was run there. No tool configuration was changed, and the
installed bashy was not updated; all five tools still lack the local MCP
server. Connecting them is the owner's go or no-go.
