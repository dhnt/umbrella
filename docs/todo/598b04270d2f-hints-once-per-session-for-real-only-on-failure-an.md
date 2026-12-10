---
id: 598b04270d2f
kind: bug
title: 'Hints: once per session for real, only on failure, and drop the ones nobody follows'
seq: 4025
status: done
priority: p1
labels:
    - hints
created: 2026-12-10T20:25:21.058192Z
assignee: claude-fable5.2
sprint: 835
sprint_id: 1982f398-c952-5aa0-a90e-45c59bb55f4c
sprint_title: 'Cut agent-facing overhead: hints, MCP tool list, skill text'
closed: 2026-12-10T21:45:46.989565Z
closed_by: claude-fable5.2
---

Seen 2026-12-10 in one Claude Code session on the dev box: the cd hint printed on about ten commands, the unread-mail hint repeated, and the "--json is not supported" hint printed for bashy's own "commands --json" and "mcp tools --json", both of which work. In a harness whose only tool is the shell, every such line is paid context.

Causes (read from the code):
1. The nudger remembers "once per tool per session" only in process memory (advisor_memory.go), and one agent call is one bashy process (adoption_live.go says so), so the hint fires on every call.
2. The declared --json and --dry-run rows match the shape of the arguments only; they never check that the command failed, and bashy itself counts as a foreign command (nudge_declared.go). Existing todo 2424445bf84e reports the same false positive for skill-scripts.
3. The unread-mail hint is deduplicated by a fingerprint of the mail stores, so each new arrival prints it again before any bashy verb; in Claude Code a session-start hook already reports the same count.
4. Counters for hint shown and hint followed are written to the execution log, and no analysis of them was found.

Smallest change, in order:
1. Keep the nudger's memory in the same state file the mail hint already uses, keyed by session, so "once per session" holds across processes.
2. A hint tied to a command prints only when that command failed, and never for a bashy verb that supports the flag.
3. The unread-mail notice prints once per session; the count stays available where it is asked for (inspect context, inbox, today).
4. Report shown against followed per hint kind from the existing counters, and remove any kind that is almost never followed.

BASHY_HINTS=off stays the one switch.

Guideline (owner, 2026-12-10): the UNIX philosophy. Self-contained, composable, optional; bashy enforces no form on any project. Background: docs/ref-freehand-2026-12.md.

Owner, 2026-12-10: the "preview with dry run" hint for cp, mkdir and rm stays removed (shown 6,883 times and followed zero times on the dev box). Delivered on bashy main 724fd69f.
