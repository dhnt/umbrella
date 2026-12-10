# Reference: Microsoft Freehand, a one-tool agent harness, and its bearing on bashy

Study record, 2026-12-10. Reference only. One story was filed from it
(todo `e7e1a497`); a benchmark sprint is proposed separately and is not
authorized by this document.

## What it is

Freehand (github.com/microsoft/FreeHand, MIT, Python, about 9.7k stars
three weeks after its first commit; paper arXiv 2612.02442) is an agent
harness from Microsoft Research. Its rule: "give the model a shell, its own
memory, and a meter, and let it decide everything else."

- **One tool.** `bash`, with `command`, `timeout_s` (1 to 86,400 seconds,
  default 120) and a short `description`. No file, search, plan, todo or
  sub-agent tools.
- **A descriptive prompt** of about 200 words with no rules.
- **Model-managed context.** The conversation is a file, `transcript.json`,
  that the model may edit; an edit the model API rejects is reverted to the
  last accepted copy with a note. Automatic compaction is off by default and
  runs only as a last resort at the edge of the context window.
- **A meter.** After each turn one line gives the turn number, context
  size, tokens in and out (with the cached share), cost and elapsed time.
- **No sandbox and no approval prompt.** The only policy point is a
  `pre_bash` hook whose non-zero exit refuses a command.
- **MCP through the shell.** Servers are reached with
  `freehand mcp tools|call`; "No MCP schemas become model tools".
- **Skills** are listed by name, description and path; the model reads the
  file itself when a task matches.

## How the shell is used

- The shell is found with a lookup of `bash` on PATH (falling back to `sh`)
  and run as `bash -lc COMMAND`: a fresh login shell per call, nothing kept
  between calls, working directory fixed by configuration.
- Output: stdout and stderr combined into a file, no terminal, stdin closed.
  The model sees the output, cut in the middle above 40,000 characters with
  the path of the full file, then one line: `[exit 0, 0.3s]` or
  `[killed after Ns timeout]`.
- A timeout kills the whole process group at once.
- Detached work uses the idiom in the tool description:
  `nohup CMD > LOG 2>&1 &`, then read the log later.
- The runtime uses no shell options, no `setsid` or `timeout` binaries and
  no `/proc`. Snapshots for undo need git.
- Native Windows is refused at start: "it requires POSIX bash". The other
  POSIX-only pieces are process-group kill, a file lock, Unix sockets and
  the terminal code. Two community pull requests were open, one for Git
  Bash and one for PowerShell, with no maintainer reply.

## The evidence, and its limits

- Claim: across 11 settings (five benchmarks, three frontier models)
  Freehand scores 5.1 points above each vendor's own harness at 45% lower
  mean cost. On Terminal-Bench 4: 57.1% at 3.34 dollars a task with one
  frontier model, 61.9% at 3.38 with another.
- With weaker models the order reverses on Terminal-Bench 4 (the vendor
  harness leads by 5 to 7 points).
- Limits read from the paper: 9 of 42 score comparisons survive
  correction; the prompt and the tool suite were only removed together; the
  meter and fixed timeouts were not isolated; self-managed context changes
  cost (5 to 18% lower) and not accuracy; there is no limitations section
  and nothing on shell quality, output size or tool error messages.
- Behaviour reported: on one benchmark 85% of calls were multi-stage
  pipelines or scripts the model wrote itself; one call waited up to 24
  minutes where a fixed 30 second limit forced 334 polls.

## Bearing on bashy

1. **Support for the thesis.** One shell as the whole tool surface, and
   MCP reached as commands, are the bashy positions ("bashy is all you
   need", the CLI is the base and MCP comes with it). In such a harness a
   refused legitimate flag costs a whole step, which raises the weight of
   the rule that such a refusal is a top-priority defect.
2. **The opening.** Freehand needs little from its shell and does not run
   natively on Windows for want of one. bashy is a Bash 5.3 in pure Go,
   native on Windows. Running Freehand on bashy is also the most direct
   outside measure of bashy's fitness for agents.
3. **Where it cuts against bashy.**
   - The bashy MCP server offers a tool per registered command (about 170
     in the session that made this study). Freehand's result argues for the
     shell tool plus discovery as the default surface.
   - The bashy skill prescribes commands to open and close every session.
     Freehand describes the runtime and prescribes nothing.
   - Hint lines printed with command output are paid context in a one-tool
     harness.
   - Caveat: weaker models do better with structure, and dhnt runs mixed
     fleets. The lesson is to make guidance optional by model tier, not to
     remove it.
4. **What Freehand lacks.** A sandbox, approvals, dry run and Windows.
   bashy's dry run, effect caps, container sandbox and approval chain
   compose with the `pre_bash` hook with no change to Freehand.

## Guidelines the reading was checked against

Owner, 2026-12-10: KISS/MVP and high-value stories only; rod, not fish;
every bashy feature self-contained, composable and optional; the UNIX
philosophy.

## Sources and gaps

- The repository: README, the prompt, agent rules, the usage,
  configuration, security, container, ACP and benchmark docs, the
  changelog and release notes for 0.1.2 to 0.1.5, about twenty issues, and
  the runtime source (agent loop, compaction, shell environment, hooks,
  MCP client, snapshots, session).
- The paper, versions 1 and 2, and the project page.
- Gaps: the provider code and the web interface were not read; the paper's
  front matter was read only in version 1; no Freehand run was made.
