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
