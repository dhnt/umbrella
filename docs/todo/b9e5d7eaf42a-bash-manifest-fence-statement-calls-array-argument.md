---
id: b9e5d7eaf42a
kind: bug
title: 'Bash# manifest fence: statement calls, array arguments, streamed output and a status for a failed call'
seq: 4031
status: done
priority: p1
labels:
    - bashsharp
created: 2026-12-10T20:56:43.335255Z
assignee: claude-fable5.2
sprint: 836
sprint_id: cbbf005b-677f-5cfa-ad10-74568f28fbbd
sprint_title: 'Bash# manifest fence: arguments, statement calls, streamed output, status'
closed: 2026-12-10T23:00:29.492296Z
closed_by: claude-fable5.2
---

Wish, as an agent wrote it while building examples/freehand (Sprint 834), with a pyproject fence aliased fh. Written and expected: (1) fh.run("freehand", "--version") as a statement: got 'package fh is not imported'; only 'out := fh.run(...)' works. (2) fh.run("python", "${args[@]}"): expected each element as its own argument; got the elements joined into one string. (3) a long run: expected output as it is produced; stdout and stderr are held until the tool exits. (4) a tool that exits non-zero: expected a status the script can test; the call ends the script with 'foreign call failed'. Workaround used: ask the fence for BASHPP_FENCE_FILE once and call uv run --project DIR directly. Nothing is built on one sighting; this records the wish.
