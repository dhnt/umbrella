---
id: 6f55ce8789bf
kind: bug
title: 'bashy uv loses the tool''s exit status: uv run exits 3, bashy uv exits 1'
seq: 4037
status: done
priority: p1
labels:
    - applets
created: 2026-12-10T22:50:37.552135Z
assignee: claude-fable5.2
sprint: 836
sprint_id: cbbf005b-677f-5cfa-ad10-74568f28fbbd
sprint_title: 'Bash# manifest fence: arguments, statement calls, streamed output, status'
closed: 2026-12-10T23:16:32.280705Z
closed_by: claude-fable5.2
---

Measured 2026-12-10 on the gate host with a bashy built from main: 'uv run -q --project DIR python -c "import sys; sys.exit(3)"' exits 3; the same through 'bashy uv run ...' prints 'Error: exit status 3' and exits 1. A front door must pass the tool's own exit status through unchanged, and add no line of its own to stderr when the tool merely exited non-zero. Found through the Bash# pyproject fence, which runs 'bashy uv': after the fence fix a failing tool still reports status 1 in place of its own. Check the other front doors built the same way (cargo, npm, cmake, go and the rest of the registry of external tools) and fix the shared code, not one verb. Test with a stub tool that exits 3 and 0, and one killed by a signal.
