---
id: 79105d3c2230
kind: feature
title: 'bashy serve: client/server mode, one instance for every tool call, local first and then remote'
seq: 4035
status: todo
priority: p1
labels:
    - serve
created: 2026-12-10T21:48:57.778444Z
---

Owner, 2026-12-10. A tool call X and the command `bashy X` are the same thing under bashy. On that basis: start one bashy server and send every tool call to that same instance, from the command line or over MCP. The same route then reaches beyond the local host: a remote outpost through sphere or the hosted relay.

Benefits named by the owner:
- Separation: the AI tool need not run where the shell is. The model side can run in the cloud and reach a local outpost through the tunnel.
- Performance: no new process per command, so the start-up cost is paid once.
- One path for the vendor assistant surfaces that cannot run a local shell (desktop, chat, small-screen), in their integration with an outpost.

What exists (read from the code and measured on the dev box, 2026-12-10):
- `bashy serve [socket]`: a warm session. One started process serves repeated `bashy -c "..."` calls over an owner-only local socket with a peer-uid check; a missing or dead session falls through to a normal run (bashy internal/agentos/session, agentos.go case serve).
- `bashy mcp serve`: stdio or loopback HTTP, with shell sessions (shell_open, shell_exec, shell_close) and one tool per command.
- Start-up cost per call: bashy as `bash -lc true` 68 ms against 28 ms for GNU bash; a front-door verb such as `bashy todo --help` about 500 ms.

Gaps:
1. Only the plain `bashy -c STRING` form is routed to the warm session. A harness that runs `bash -lc`, and a call to a front-door verb (`bashy X ARGS`), start a new process each time.
2. The MCP server and the warm session are separate instances; "the same instance for every call" needs them to be one, or to share one.
3. State rules are undecided. A fresh process keeps nothing; one instance can keep working directory, environment and once-per-session memory. What a caller gets must be explicit and selectable per call (a named session, or none).
4. No remote target: nothing routes a call to another host's instance.

Smallest steps, in order, each useful alone:
1. Local, command line: route every call shape to a running local instance (the `bash -lc` form and front-door verbs), results identical to a normal run, falling through when no instance runs. Measure time per call before and after.
2. Local, one instance: the MCP server and the warm session share the instance; a call may name a session to keep state, and keeps none by default.
3. Remote: a call names a target (an outpost the person owns) and is carried over the existing sphere or relay path to that host's instance. Design note first; this step crosses the public wire contract.

Constraints already decided that every step keeps: the hub is an untrusted relay for anything that executes on a machine; calls arriving from chat pass the single gate (no PATH lookup, caps follow child processes, dry run before approval); consent stays with the person; no automatic start of a server (today's rule in the session package) unless the owner changes it.

Acceptance per step: results identical with and without the server on the same commands (the Freehand app's selftest and smoke, and the agent-bench l2 pack, run both ways); time per call reported; a dead or absent server never breaks a call.

Related: story 43efdae0 (single door for genie) uses this as a measure; defect 76350fae (serve --help starts a server). Guideline: the UNIX philosophy; self-contained, composable, optional.
