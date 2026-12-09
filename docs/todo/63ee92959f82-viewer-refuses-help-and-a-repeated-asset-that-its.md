---
id: 63ee92959f82
kind: bug
title: viewer refuses --help and a repeated --asset that its own usage documents, and cannot find a running viewer it did not start
seq: 3895
status: todo
priority: p0
labels:
    - viewer
    - desk
    - cli
created: 2026-12-09T14:31:52.76801Z
---

Found 2026-12-09 while publishing a chat/meet explainer (bashy examples/desk/viewer/cli.go). (1) 'bashy viewer --help' exits 2 'unknown flag --help' although the usage lists '--help=mcp' under Common; --help is legitimate for every tool. (2) Usage shows '[--asset FILE]...' (repeatable) but a second --asset fails 'flag --asset supplied more than once'. (3) With a viewer already serving on 127.0.0.1:18096 (started by the console, --dir under the bashy home), 'bashy viewer add/list' fail 'no running instance recorded' and 'bashy viewer serve' fails with address in use; only VIEWER_ADDR+VIEWER_DATA works. Fix: accept --help (and --help=mcp), accept repeated --asset, and discover a live viewer on its default port (or record it) before refusing; the error should name the env vars as the fix. Tests per flag.
