---
id: 0924dc0c641f
kind: bug
title: 'tool install rewrites a running managed binary in place (text file busy): matrix-chat re-setup and collaboration-e2e red on rc.49 and rc.50'
seq: 4046
status: done
priority: p1
labels:
    - linux
    - release
created: 2026-12-11T01:38:51.663967Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-11T02:28:35.36205Z
closed_by: claude-opus5.5-s832
---

Pre-existing (also red on rc.49); found by the Sprint 832 S7 collaboration-e2e run (story b0e7c781). Not an rc.50 regression.

**Symptom.** collaboration-e2e fails with "matrix exited before concurrency barrier". Run alone, `examples/matrix-chat/e2e.py` stops at the second, idempotent `matrix-chat.bsh setup` (e2e.py:304). Everything before it passes: the first setup, the live tuwunel homeserver, register, room, invite/join, text, reply, and media upload.

**Root cause (product defect, Linux).** The second `setup` calls `bashy tool install tuwunel` while the homeserver is running from the managed binary. `yoke/pkg/fleet/clipin.go` `CopyToolPin` opens the destination binary in place to overwrite it, and Linux refuses that for a running executable:

    bashy tool: fleet: copy binary to ".../bashy-home/tools/tuwunel/1.9.4-bashy.2/tuwunel": open ...: text file busy

The trace came from a logging BASHY_REAL_BIN wrapper. The first install returned rc=0, and the second returned rc=1 while tuwunel was running.

**Evidence, on the gate host, Linux amd64 WSL lane, as the S7 test user:**
- rc.50 (bashy dda01aeb): FAIL, text file busy.
- rc.49 (bashy 92fb232f binary): FAIL, same error.
- `CopyToolPin` is unchanged between yoke 131464e7 and the current head.
- `examples/matrix-chat` is unchanged between 92fb232f and dda01aeb.
- The signed tuwunel 1.9.4-bashy.2 is installed through `bashy tool install tuwunel`; its sha256 matches the pinned linux/amd64 asset.

**Fix direction (not started).** `CopyToolPin` should skip the copy when the destination's sha256 already matches. Otherwise it should write a temporary file in the same directory and rename it over the destination; a rename works for a running binary.

Add a Linux regression test that reinstalls while the binary runs. Then rerun collaboration-e2e.

**Venue notes for this suite (not product):**
- Its offline `go build` of `examples/*/server` needs `GOWORK=off` under the umbrella go.work.
- The desk kit/chart modules must be published to the local module proxy (`examples/desk/register-modules.sh`).
- With both in place, whiteboard and brainstorm PASS. Brainstorm crashed once with "page closed" and passed on rerun, so it is flaky.
