---
id: b44113aa521e
kind: feature
title: Connect the existing xterm.js terminal to the browser Bashy worker
seq: 3690
status: wontfix
priority: p1
labels:
    - browser
    - wasm
created: 2026-12-05T13:55:59.320454Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
closed: 2026-12-06T08:13:26.194528Z
---

Reuse the vendored xterm.js terminal and fit assets in yoke/pkg/webconsole/artifact/vendor, and reuse the existing terminal UI wiring where it applies. Attach terminal input, output and resize to the browser worker. The runtime endpoint is the local worker. Keep one session alive across commands.

Acceptance: in desktop Chromium, enter Bash and Bash# commands from the existing xterm.js surface, see ordered output, resize the terminal and interrupt a running command with Ctrl-C. Confirm the same session takes another command after interruption. The browser fetches static assets and executes commands locally, with no PTY WebSocket or execution server.

Rescope 2026-12-05: the native line editor has no js platform, so it is not part of this build. Line editing for this spike is done on the page side: printable input, backspace, Enter, Ctrl-C and Ctrl-D, and nothing more. History, completion and multi-line editing are out of scope; porting the line editor is a follow-up todo if the spike is kept.

Closed wontfix 2026-12-06 (owner decision): a shell running in the browser adds little to the primary goal, software shaping. An account with no outpost is already served by the hosted route and the trove (Sprint 691). Source findings from the review stay in this file for any later revisit.
