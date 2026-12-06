---
id: 44e3db924c1f
kind: bug
title: 'dag effect cap: browser openers (open, xdg-open, start) classify as unknown'
seq: 3777
status: todo
priority: p3
labels:
    - dag
reporter: claude-opus5.5
created: 2026-12-06T20:48:41.980452Z
---

A dag step that opens a URL in the browser (`open "$URL"` on macOS, `xdg-open` on Linux, `cmd.exe /c start "" URL` on Windows) with `Effects: read, exec` prints: `dag: effect cap: target "open": "open" needs unknown not in Effects: exec,read`. No declarable effect covers it, so a correct step always warns, and an agent reading the warning cannot fix it. Expected: classify the platform openers (exec, or a ui/net effect) so `Effects: read, exec` passes clean; the warning names the effect to declare. Seen on bashy rc.47 (macOS) writing the `open` step of a team-app dag.md.
