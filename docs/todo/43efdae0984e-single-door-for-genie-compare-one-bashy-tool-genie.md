---
id: 43efdae0984e
kind: feature
title: 'Single door for genie: compare one bashy tool, genie''s tool set, and tool calls rewritten to bashy commands'
seq: 4032
status: todo
priority: p1
labels:
    - agents
created: 2026-12-10T21:29:56.953071Z
---

Owner go, 2026-12-10: file the story and start with a 20-task run on the Bedrock GLM model.

Question: can genie use bashy as its single tool door? Proven if the single-tool arm is not inferior to the multi-tool arm.

Three arms, everything else held the same (harness genie, model, effort, budgets, timeouts, tasks, system prompt apart from the tool section):
- A. One tool: the bashy shell.
- B. genie's current tool set.
- C. (owner, 2026-12-10) The model sees the same tools as in B, but each call to tool X is carried out as the command `bashy X ARGS`. The model-facing surface stays; bashy is the only thing that runs. B against C measures whether bashy commands are faithful stand-ins for the tools; A against C measures the effect of the surface the model sees.

Tasks: sets with automatic graders and hidden checks (agent-bench packs, the spec-to-source drill, a Terminal-Bench subset). The mix includes what dedicated tools are supposed to help with: edits to large files, code search, long-running jobs, and non-coding bashy work.

Measures: pass rate (primary, graded by commands, never by a model); tokens and cost with and without the tool definitions; wall time; turns; peak context; failed tool calls; destructive commands attempted.

Rule fixed before running: paired comparison task by task; A is not inferior if its pass rate is not more than a stated margin below B's at 95 percent confidence; reported per model tier (a frontier model and a mid-tier one separately).

Run sizes: 20 tasks can show only a large gap (about 20 points). A 10-point margin needs about 75 to 150 paired runs per model; a 5-point margin 300 to 600.

Steps:
1. List exactly what arm B is (genie's tools, where each runs) and how each arm is selected without code changes. Record it here.
2. Build the comparison as a Bash# app under bashy examples/ whose arms are genie configurations (owner direction: no throwaway scripts).
3. 20 tasks, three arms, the Bedrock GLM model, on a test host. Report per-task results and the measures.
4. Decide on the larger run from that.

Guideline: the UNIX philosophy; the app is self-contained and optional. Background: docs/ref-freehand-2026-12.md (its ablation changed prompt and tools together, so it does not answer this).

## Step 1 result, 2026-12-10: what arm B is

Read from the code: genie already offers the model exactly one tool, named
bashy ("Execute a shell script through the governed Bashy harness"; arguments
script, timeout_ms, digest). The provider sends only that tool, any other
tool name is a protocol error, and the ycode rules forbid a second tool
registry (ycode internal/harness/provider/provider.go, internal/harness/bashy/
executor.go, examples/genie/agent.yaml). There is no separate read, edit,
search, web or todo tool, and no hook that rewrites a call before it runs.

So genie is arm A by design. The question becomes whether that design costs
anything, and arm B has to come from a harness that does offer many tools,
on the same model. That comparison also differs in prompt and loop, not only
in tools; the report must say so.

Revised arms for the first run (same model, the Bedrock GLM binding; same 20
tasks, agent-bench pack l2: short terminal tasks, native temp folders, hidden
cases, results as JSON lines with points and seconds):
- A. genie (one bashy tool).
- A2. Freehand on bashy (one bash tool, a different harness): shows how much
  of any gap is the harness.
- B. A multi-tool harness on the same model (the opencode binding).
- C. The multi-tool harness with its tools served by bashy commands (each
  tool X run as bashy X). Needs a way to switch the harness's own tools off
  and bashy's MCP tools on; to be verified before it is promised.

Runner: agent-bench's own `bashy dag bench AGENT=... PACK=l2 RUNS=...`, which
already drives any registered bashy agent. No new app is needed for A and B.

## Owner intent behind "X is bashy X", 2026-12-10

The alias is the basis for a client/server mode for tool calls: start one
bashy server (command line or MCP) and send every tool call to that same
instance. The same route can then reach beyond the local host: a remote
outpost through sphere or the hosted relay.

What exists (read from the code and measured on the dev box):
- `bashy serve [socket]`: a warm session. One started process serves
  repeated `bashy -c "..."` calls over an owner-only local socket with a
  peer-uid check; a missing or dead session falls through to a normal run.
- `bashy mcp serve`: stdio or loopback HTTP, with shell sessions
  (shell_open, shell_exec, shell_close) and one tool per command.
- Start-up cost per call: bashy as `bash -lc true` 68 ms against 28 ms for
  GNU bash; a front-door verb such as `bashy todo --help` about 500 ms.

Gaps for the intent:
- Only the plain `bashy -c STRING` form is routed to the warm session; a
  harness that runs `bash -lc`, or a front-door verb, is not.
- The MCP server and the warm session are separate instances.
- State rules are undecided: a fresh process per call keeps nothing; one
  instance can keep working directory, environment and once-per-session
  memory. Which of these a caller gets must be explicit.
- No remote target: nothing routes a call to another host's instance yet.

For the benchmark this adds a measure, not an arm of its own: the same
harness and tasks with and without the server, comparing results (must be
identical) and time per call.

Benefits named by the owner, 2026-12-10:
- Separation: the AI tool need not run where the shell is. The model side
  can run in the cloud and reach a local outpost through the tunnel.
- Performance: no new process per command, so the start-up cost is paid
  once.
- It may serve the vendor assistant surfaces better (the desktop, chat and
  small-screen ones) in their integration with an outpost: those surfaces
  cannot run a local shell, and a call sent to one bashy instance on the
  person's outpost is the same path for all of them.

Constraints already decided that this must keep: the hub is an untrusted
relay for anything that executes on a machine; calls arriving from chat
pass the single gate (no PATH lookup, caps follow children, dry run before
approval); consent stays with the person.

## Result, single-tool arm, 2026-12-10

genie (one tool, `bashy`) on the Bedrock GLM model, the agent-bench `l2`
pack, one run a task, on the gate host: 39 of 40 points over 20 tasks; 19
tasks at full marks, one with partial credit. The malformed tool name seen
in the earlier smoke run (todo `47474d24`) did not recur.

Not done: the many-tools arm on the same tasks and model (the comparison
this story asks for), the Freehand arm, and the alias arm (X read as
`bashy X`). Until the many-tools arm runs there is no comparison, only one
side of it.
