# Sprint 788 master execution plan — tool as a service: one inbound gate

Owner 2026-12-04: filed in backlog. Not started; review and rescope before a
manager is assigned. Reference model: `gating-model.md` (the Unix shell and
file system; answer every access question as Unix does unless that page
records a difference). Design and the owner's rulings:
`design-agent-identity-chain-taas.md`.

## Goal

Every bashy service is reached as a registered tool, by the owner's agents
and by members' agents, through one check. A person shares a tool by setting
its mode, and a caller is allowed or refused by who they are to the owner
and what the tool permits, with nothing issued per request.

## The gap

Today a shared tool is on the share list or it is not. There is no per-tool
scope by relation, no single place where every inbound call is decided, no
rule for a tool that calls another tool, and no limit on what a tool does
inside its own script for a caller who may only read.

Alternatives rejected by the owner on 2026-12-04: tokens minted per request
or per agent; keys per agent instance; a new naming for agents; separate
access lists, roles or a policy language.

## Rulings this sprint builds (owner, 2026-12-04)

1. Identity is the existing entity references (uuid, slug, relative-path
   name) with the hub's authoritative stamp. Nothing else.
2. Authorization is owner, group, world, as on a file system: owner is the
   same outpost or account, group is a circle, world is any member. It is
   implied by membership and the scope set on the tool.
3. One gateway check for all inbound traffic, whatever the channel, hub
   relay or peer-direct.
4. The check is made at the bashy shell, in a subshell, for registered
   tools. `bash` and the core utilities are not gated one by one.
5. A tool that calls another tool loops back through the same check; inside,
   only registered tools can be called.
6. Three conditions: only registered tools are reachable from outside, and a
   tool that runs arbitrary commands is owner-only and cannot be widened;
   caller input arrives as arguments checked against the tool's declaration,
   as MCP does, never as shell text; the subshell runs under an effect cap
   taken from the gate's decision.
9. Every app, service or anything else that can be called is a registered
   tool, and gating and metering are identical for all of them.
10. Any container and its contents are modeled as a directory and its
    files, with the same owner, group and world permissions.
8. A meeting is a tool: a room is served by a registered tool, so the same
   gate covers it and no tool gets handling of its own.
7. The chain of command sits above the mode: non-delegable actions reach the
   person whatever the mode says.
11. One circle per member (owner, 2026-12-04, later the same day). For any
    owner, a member belongs to exactly one circle, so an owner's circles
    never overlap. The gate decides the group relation from that one circle,
    as stamped by the hub, and from nothing else. Apps are not limited by
    this: groups, meeting rooms, teams, classes and the like are app-level
    features, a member may be in many of them, and an app may grant access
    to several. All of them resolve to the member's one circle at the gate;
    none decides, widens or stands in for the relation there. A person who is in two of the owner's sets (say family and
    coworker) gets a circle of their own kind, named by the owner, which
    inherits nothing from either. This is the data boundary between circles
    and is enforced strictly: a caller with no single stamped circle does
    not get the group relation.

## Scope

T0 comes first and may shrink or merge the stories after it. Its findings
are recorded here before T1 starts.

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| T0 | Survey at source: where inbound calls enter an outpost on each channel; what the hub stamps today; where the share list is kept; which registered tools have no argument declaration; whether an effect cap can be set on a subshell; every place an inbound decision is made on a group or an email without a circle (a share rule with an empty circles list is one), and whether the hub refuses a second member row for the same owner and email | bashy, yoke, outpost | none | Findings written into this plan; stories T1 to T8 confirmed, cut or merged, with reasons |
| T1 | Mode on a registered tool: owner, group (one or more circles), world; a container and what it contains are a directory and its files along the entity's existing relative-path name, each node with its own mode and the file-system rules unchanged (list, add or remove, pass through; reach an entry only through its containers; no inheritance); a new tool is owner-only; set and shown through the existing tool and share verbs; existing shares keep working as group read and act | bashy, yoke | T0 | Unit tests; an existing share behaves as before; mode is data, no tool named in Go |
| T2 | The gate: one check at the bashy shell for an inbound call to a registered tool: relation from the stamp, mode against the call's declared effect, arguments against the tool's declaration; refuse by default with one next step | bashy, yoke | T1 | Table test: owner, group and world callers against read, change and act; undeclared or mistyped argument refused |
| T3 | Every channel through the gate: hub relay and peer-direct arrive at the same check; a caller with no hub stamp has its relation looked up from the hub | outpost, bashy | T2 | Test per channel with a fake hub; no inbound path reaches a tool without the check |
| T4 | Tool-to-tool: an inner call loops back through the gate with the original caller carried by the shell; a tool cannot set the caller; a tool that runs arbitrary commands is owner-only and its mode cannot be widened | bashy, yoke | T2 | A member calling tool A that calls tool B gets the member's rights on B; widening a command-running tool is refused |
| T5 | Effect cap on the subshell from the gate's decision, using the effect classes commands already carry | bashy, yoke, sh | T2 | A read-only caller cannot make a tool delete or overwrite; the known bypasses in `bashy-agent-permissions.md` are covered or listed as open |
| T6 | Hub side: stamp every forwarded request with the caller's reference and relation, and strip anything stamp-like the caller sent | hosted service | T0 | Filed in the hosted service's own store against the public wire contract; merged to its dev branch and verified on the gate host; ships with a release train |
| T7 | Chain of command above the mode: a call with a non-delegable tag, or one the owner's policy says to ask about, becomes a pending approval bound to the exact request, through the existing approval path | bashy, yoke | T2 | A world caller with full mode still cannot deploy, spend, delete or touch credentials without the person |
| T9 | Metering at the gate: every allowed call, for every tool alike, writes one signed usage record at the point of the check (caller reference, relation, tool, operation, units, request id so a retry is not counted twice); the hosted side stores the records as an append-only ledger, sets no prices and moves no money | bashy, yoke; hosted service | T2, T6 | Unit test: one record per allowed call, none for a refused call, a retry counted once; the hosted part is filed in the hosted store and rides a release train |
| T8 | End to end with fakes on Windows, macOS and Linux: member read allowed, member change refused, non-member refused and cannot list, tool-to-tool does not borrow rights, undeclared argument refused, text meant as a command stays an argument; one case uses the room tool (join, read, post, and a commit that must be asked about) to show a meeting needs no handling of its own | bashy, gate host | T1 to T5, T7, T9 | Passes on three systems in minutes; no live account |

Shaping hook: a tool's mode, effect per operation and argument declaration
are data on its registration, so an owner or agent changes access by data.

## Non-goals

Pricing, invoicing and payment, which belong to applications. Room features of their own (facilitator,
budget). Limiting which paths a tool may touch. Capping programs that
are neither shell built-ins nor core utilities. Fixing agent attribution on
the sprint board. Each is in the design note and is later work. No release
or deploy.

## Compatibility and migration

Existing shares must keep working unchanged; T1 maps them. No stored data is
rewritten in bulk. The gate ships refusing nothing new until a tool has a
mode set, then becomes the default; the switch and its override are logged.

## Order

T0. Then T1, T2. Then T3, T4, T5 and T7 in parallel. T6 alongside, on the
hosted side. T9 after T2. T8 last.

Owner decision, 2026-12-04: messages before tool calls. The room tool is the
first registered tool put through the gate, T3 takes the message channels
first. Member tool calls come after on the same gate. The chat and meet
work built on the gate is Sprint 789
(`sprint-789-master-execution-plan.md`).

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean.
- Reuse first: the share list, effect classes, approval path and MCP
  declarations exist. A story that finds its mechanism already present
  reduces to tests and says so.
- New code is Go; skills are Bash# skill-scripts; data is YAML. A change to
  the shell interpreter or core utilities beyond a hook: stop and ask first.
- Windows native first; the same behavior on all three systems.
- Every guard has an explicit, logged override.
- Public repository rules: hosts by role; no hosted internals.

## Owners, hosts, budget

Conductor: not assigned. Workers: the Meta and OpenAI coding agents by
default. Tests: targeted unit tests on the branch; the end-to-end run once
on the gate host. No paid vendor runs.

## Risks and rollback

- The shell hook is in the most used path: a mistake there affects every
  command. T2 and T5 are behind a switch that is off until T8 passes.
- A registered tool with no argument declaration cannot be checked. T0
  counts them; they stay owner-only until declared.
- The hub's stamp is trusted. Non-delegable actions still need the person on
  the host's own approval channel.
- Rollback: turn the switch off; modes are data and are ignored when off.

## Review, triage and handoff, 2026-12-04

Shared rules for Sprints 786, 787 and 788 are in
`sprints-786-787-788-coordination.md`.

**Review.** This sprint is the other half of the same strategy: Sprints 786
and 787 let a vendor's assistant reach bashy; this one decides what any
caller may do once it has. It shares no files with them. Three points of
contact, each now written on a story:

| Story | Added | Why |
|---|---|---|
| T3 | The vendor doors (the local server and calls relayed by the hosted gateway) are inbound channels: listed in T0, routed here | otherwise the most used inbound path would be outside the gate |
| T7 | Owns the risky-effects rule that Sprints 783 and 785 left open and that 786 M4 and 787 G4 were each going to decide | one rule, decided once |
| T8 | One run of the shared Genie suite with the gate switch on, on three systems | shows the vendor doors still work through the gate |

**State at handoff.** Nothing started. The reference is `gating-model.md`;
answer any access question as Unix does unless that page records a
difference. Messages come before tool calls (owner, 2026-12-04): the room
tool is the first tool through the gate, and Sprint 789 builds on it.

**First moves for the manager.**
1. T0 now. It needs nothing from another sprint and may cut or merge the
   stories after it. Include the vendor doors in the survey.
2. T1 and T2, then T3, T4, T5 and T7 side by side. File T6 in the hosted
   store early; it rides the same release train as Sprint 787's G2h.
3. Keep T2 and T5 behind the switch, off, until T8 passes.

**What you owe other sprints.** No change in behaviour while the switch is
off: Sprints 786 and 787 test with it off. Announce on the board before
merging anything in the shell's command path. Publish T7's rule text early
so M4 and G4 can point to it.

**What you need from them.** Nothing to start. For T8: the shared suite as
it stands on main after G0.

**For the owner, go or no-go only.** Nothing expected. A change to the shell
interpreter or core utilities beyond a hook is a stop-and-report to the
owner under this plan's own rules.

## Survey findings and rescope, 2026-12-06

Holds over every section above. The owner asked which stories are required
to support chat, meet and software shaping with a vendor's assistant as a
person's primary interface, as for Sprints 786 and 787. T0's survey was run
at source for bashy, yoke and outpost (bashy 9c8e130e); the hosted side was
not read and stays T0's remainder.

**What source already has.**

| Planned | State | What exists |
|---|---|---|
| T1 mode by owner, group, world | partly | A share admits a member to an app or does not. Only shaped apps have scopes (view, edit, shape). A share rule with no circle listed matches any circle; a rule with nothing listed admits every active member. |
| T2 one gate | absent | Each channel checks for itself: the local server trusts the local user; the outpost-fronted server verifies the outpost's signature and the stamped user; the hosted mode verifies a signed identity per call; the app route uses the host's grants; offers verify a signed member relationship; peer-direct chat verifies a signed ticket and membership; room intake checks the seated sender. |
| T3 every channel through it | absent | Follows from T2. |
| T4 tool-to-tool with the original caller | absent | The caller is carried into the child only in hosted mode and is not re-checked anywhere. |
| T5 effect cap on the subshell | absent | The cap is the server's `--allow` set (destroy, spend, credentials, privilege). It ignores who is calling and checks the tool called, not what runs inside it. |
| T7 non-delegable actions reach the person | partly | Digest-bound approvals exist on the hosted mode, the pull route and a trusted local client. The non-delegable tags and the chain of command apply to questions only, not to inbound calls; the app route and the offer door have neither. |
| T9 one usage record per allowed call | partly | The offer door writes one per request and reports totals. Other doors write an audit record only. |
| Arguments against a declaration | partly | Typed where a tool declares arguments; passed through unchecked where it does not. On the dev box 53 of 63 registered commands declare none. |

**Two findings that matter for chat, meet and member calls today.**

1. On the outpost-fronted server, the chat, room, contacts and shape tools
   check who the caller is; the tools that run a command or a script do not.
   A member admitted to that app can reach them.
2. A directed message in a shared room is put into the addressed agent's turn
   when the host runs `meet dispatch`. The guard recorded on Sprint 789,
   that another owner's text is filed as data and cannot start a turn, holds
   for contact chat but not for a dispatched room.

Neither affects a person using their own assistant with their own bashy:
that caller is the owner on every door.

**Required, and all that stays open.**

| Story | Now |
|---|---|
| T0 `189b55f891ad` | bashy, yoke and outpost surveyed (above). Remainder: the hosted side, read in its own repository: what the hub stamps today, whether a stamp sent by the caller is removed, whether a second member row for one owner and email is refused. |
| T2 `32f8064df067` | reduced to finding 1: on every door that carries a caller's identity, a tool that runs arbitrary commands is owner-only and cannot be widened (ruling 6), decided by one function those doors share, with a table test. No hook in the shell's command path. |
| T7 `5938223933fc` | the risky-effects rule as text first (Sprint 786 M4 and Sprint 787 G4 point to it), then one mapping from the effect names to the non-delegable tags so an inbound call with such an effect becomes a pending approval. |

Finding 2 is not assigned here: it is a decision on rooms (Sprint 795
decided on 2026-12-05 that a turn may run the room's own commands) and goes
to the owner as a question, not as work.

**Closed wontfix with no work done:** T1, T3, T4, T5, T6, T8, T9. None is
required for chat, meet or shaping, and none changes what a person's own
assistant can do. The rulings and the design stay in
`design-agent-identity-chain-taas.md` and `gating-model.md`; refile from
them when members calling an owner's tools is taken up as its own goal.
T6's one open question moved into T0's remainder.

## Closed, 2026-12-06

Merged into Sprint 801 at the owner's word (`sprint-801-master-execution-plan.md`). The open stories moved there unchanged; this plan stays as their evidence record.
