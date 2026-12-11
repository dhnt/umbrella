---
id: e7e1a49744cf
kind: feature
title: 'Run Freehand with bashy as its bash: compatibility first, then a paired benchmark against GNU bash'
seq: 4022
status: done
priority: p1
labels:
    - agents
created: 2026-12-10T20:18:01.536091Z
assignee: claude-fable5.2
sprint: 834
sprint_id: 2c495592-59b7-5067-8d84-1f7743735179
sprint_title: 'Freehand on bashy: compatibility and a paired pilot against GNU bash'
closed: 2026-12-11T03:51:19.663458Z
closed_by: claude-fable5.2
---

Source: study of github.com/microsoft/FreeHand, 2026-12-10; record in docs/ref-freehand-2026-12.md.

Freehand is an agent harness that gives the model one bash tool and nothing else. In such a harness the shell is the whole tool surface, so it is the most direct outside test of bashy's fitness for agents. Freehand finds its shell by looking up bash on PATH and runs each command as bash -lc with output to a file, no terminal, stdin closed; detached jobs use nohup CMD > LOG 2>&1 &; a timeout kills the process group.

Steps, smallest first:
1. Compatibility, no model cost: put bashy first on PATH as bash and run Freehand's own offline test suite (it uses scripted fake model APIs) on macOS and on Linux. Every failure that passes with GNU bash is a bashy defect, filed by name.
2. Live smoke: a handful of small real tasks with bashy as the shell.
3. Paired benchmark: the same tasks, model and settings with GNU bash and with bashy inside the task containers (Freehand's Harbor adapter). For each task that passes with GNU bash and fails with bashy, read the log and classify the cause (bashy defect, missing applet or flag, noise).
4. Later, separate story: native Windows, where Freehand refuses to start today because it requires a POSIX bash.

The outcome is a list of bashy defects found by a real agent workload and one parity figure, not a leaderboard entry. Benchmark runs go on the test hosts, never the dev box. Guideline: self-contained and optional; nothing in bashy changes to accommodate the harness beyond fixing real defects.

Owner, 2026-12-10: Bedrock is the preferred model route for these runs (AWS credits). Use a direct vendor API key only if the benchmark adapter cannot use Bedrock; confirm that in the setup step before the pilot spends money.
