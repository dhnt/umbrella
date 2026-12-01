---
id: dd5dcc93f2ee
kind: bug
title: weave start --resume on a submitted run hangs silently instead of relaunching the worker or refusing
seq: 3389
status: todo
priority: p2
labels:
    - weave
created: 2026-12-01T01:53:04.025517Z
---

Found in Sprint 762 (2026-12-01): after 'sprint reject' returned story 0b45062de0a5 to doing, 'bashy weave start --resume --run 52 --tool codex-gpt6.2-astra </dev/null' ran for minutes with no output and no codex session; weave status 52 still said submitted. Expected: relaunch the worker in the existing workspace with the rejection feedback, or refuse and name the supported route. Workaround used: the binding's pinned CLI run directly in the workspace.
