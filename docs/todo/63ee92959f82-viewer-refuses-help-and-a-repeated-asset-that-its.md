---
id: 63ee92959f82
kind: bug
title: viewer refuses --help and a repeated --asset that its own usage documents, and cannot find a running viewer it did not start
seq: 3895
status: done
priority: p0
labels:
    - viewer
    - desk
    - cli
created: 2026-12-09T14:31:52.76801Z
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
---

Found 2026-12-09 while publishing a chat/meet explainer (bashy examples/desk/viewer/cli.go). (1) 'bashy viewer --help' exits 2 'unknown flag --help' although the usage lists '--help=mcp' under Common; --help is legitimate for every tool. (2) Usage shows '[--asset FILE]...' (repeatable) but a second --asset fails 'flag --asset supplied more than once'. (3) With a viewer already serving on 127.0.0.1:18096 (started by the console, --dir under the bashy home), 'bashy viewer add/list' fail 'no running instance recorded' and 'bashy viewer serve' fails with address in use; only VIEWER_ADDR+VIEWER_DATA works. Fix: accept --help (and --help=mcp), accept repeated --asset, and discover a live viewer on its default port (or record it) before refusing; the error should name the env vars as the fix. Tests per flag.

2026-12-09 fixed in bashy 6a2db314 (operator chose a bashy-only fix; the engine binder stays at its frozen baseline). Root cause: the engine's registered-command schema has single-value flags and no help passthrough; a hand-started viewer writes no console runtime record. Fix: the `bashy NAME` front door passes -h/--help/--help=X to the command and accepts repeated declared flags (extras type-checked by the engine binder, order kept); viewer serve records its address and data dir and the CLI falls back to it after a /healthz check. Smoke through a dev build: viewer --help prints help, two --asset files land on one page, add/append find a hand-started viewer. Remaining limit: in-shell `viewer --help` (without the bashy prefix) still goes through the engine binder and refuses; that needs the engine change.
