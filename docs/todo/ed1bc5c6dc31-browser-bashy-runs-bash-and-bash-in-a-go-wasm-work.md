---
id: ed1bc5c6dc31
kind: feature
title: Browser Bashy runs Bash and Bash# in a Go Wasm worker
seq: 3689
status: todo
labels:
    - browser
    - wasm
created: 2026-12-05T13:55:58.753748Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
---

Build a dedicated js/wasm entry point from the existing Bash interpreter and Bash# front end. Keep a deliberately small coreutils set registered in-process. Reuse the existing interpreter I/O and filesystem hooks for a browser-local working directory. Add in-process streams and descriptor handling for this profile where the existing runner needs os.Pipe for stdin, pipelines or here-strings. No Linux image, native helper, external process execution or remote runner in this sprint.

Acceptance: from one browser session, run a Bash script with expansion, command substitution, a pipeline using registered utilities and a here-string. Run a Bash# script that exercises Bash# syntax and calls a registered command. Preserve stdout, stderr and exit status. Use fixture-backed local files to exercise ordinary reads and redirects.
