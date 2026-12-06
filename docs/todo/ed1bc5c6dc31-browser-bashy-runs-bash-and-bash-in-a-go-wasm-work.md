---
id: ed1bc5c6dc31
kind: feature
title: Browser Bashy runs Bash and Bash# in a Go Wasm worker
seq: 3689
status: wontfix
priority: p1
labels:
    - browser
    - wasm
created: 2026-12-05T13:55:58.753748Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
closed: 2026-12-06T08:13:24.715756Z
---

Build a dedicated js/wasm entry point from the existing Bash interpreter and Bash# front end. Keep a deliberately small coreutils set registered in-process. Reuse the existing interpreter I/O and filesystem hooks for a browser-local working directory. Add in-process streams and descriptor handling for this profile where the existing runner needs os.Pipe for stdin, pipelines or here-strings. No Linux image, native helper, external process execution or remote runner in this sprint.

Acceptance: from one browser session, run a Bash script with expansion, command substitution, a pipeline using registered utilities and a here-string. Run a Bash# script that exercises Bash# syntax and calls a registered command. Preserve stdout, stderr and exit status. Use fixture-backed local files to exercise ordinary reads and redirects.

Rescope 2026-12-05 (source check at the current heads):
- The engine packages (syntax, expand, interp) already compile for js/wasm standalone.
- About ten non-test os.Pipe call sites in the interpreter (pipelines, here-strings, command substitution and similar) fail at run time in a browser. The replacement goes in files built only for js/wasm. The native build paths stay byte-for-byte as they are, and the sealed both-mode Bash gate must stay 86/86 with the same fixture names.
- 17 of 162 coreutils packages do not compile for js/wasm today, among them ls, du, df, dd and env. Register only utilities that compile unchanged, and list the excluded ones in the profile's command discovery notes. Porting a utility is not in this story; file one todo per utility that the smoke run needs.
- The Bash# CLI package does not compile for js/wasm because the line editor has no js platform. This story uses the front end and evaluator packages directly, not the CLI package.

Closed wontfix 2026-12-06 (owner decision): a shell running in the browser adds little to the primary goal, software shaping. An account with no outpost is already served by the hosted route and the trove (Sprint 691). Source findings from the review stay in this file for any later revisit.
