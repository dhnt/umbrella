---
id: ff3e4bc316a9
kind: bug
title: 'B21: bashy apps calls doors that do not exist as written: the build lint, apps check parsing, apps remove history; real-door smoke tests (acceptance prep)'
seq: 3536
status: done
priority: p0
created: 2026-12-04T04:19:00.793766Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T04:39:29.465751Z
closed_by: claude-fable5.2
---

Found while preparing the Sprint 781 acceptance scenario (2026-12-03), on macOS with a scratch build of bashy fc41bd19 and a scratch home. Each one stops the path from a candidate to a registered, removable app, and each was missed because the unit tests fake the door that fails. Fix in bashy (examples/apps and, for item 3, the pinned module versions), a test per item that calls the REAL door, not a fake.

1. Build lint door. After the contained build, apps build calls 'bashy conform spec DIR'. That is not a conform command: the command is 'bashy conform spec check DIR' and it expects a features.yaml. Every real build stops there with 'door exited with status 2'. Call the real command with what it needs (the built tool must carry whatever the lint requires, or use the lint that fits a generated tool: read bashy conform's help and the lift runbook, and say which you chose and why). Test: run the real conform command against the fixture built tool.
2. apps check reports a healthy cli or api app as failed with 'invalid source data': it parses 'bashy commands verify' output as a JSON object and that output is not one. Read what commands verify really prints (with --json if it has it) and parse that. Test against the real commands verify on a command registered in a scratch home.
3. apps remove removes the command and the app record and then ends in error at 'bashy otel history-remove': that subcommand (added in Sprint 781 B18 in yoke) is missing from the yoke version pinned by bashy's optional adapters module (optional/go.mod or whichever module builds the otel adapter). Bump every yoke pin in bashy's nested modules to the yoke commit the main go.mod pins, add a guard test that all nested go.mod files pin the same yoke version as the root, and make apps remove treat a missing history verb as 'nothing to remove' with a note, not an error. Test: real remove in a scratch home ends ok and is a full undo.
4. While there: every other door call in apps.bsh that the unit tests only fake (approve show, commands add, commands rm, secret, site attach, toolbox add/call/rm, shape, genie contained build) gets one smoke test that invokes the real command with --help or its cheapest read form and checks the invocation shape the script uses is accepted (exit 0 or a usage-valid refusal, never 'unknown command' or a usage error). This is the class of defect behind items 1 to 3.

Verification: the examples/apps tests; the new real-door tests; from a scratch home with a fresh build: add a cli candidate with a fake approval door, check reports ok, remove ends ok. Report what was not verified.

Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Work in small pushed steps: 'git fetch origin' in the bashy submodule of your run workspace, branch s781/b21-real-doors from origin/main; after each item run the tests, regenerate the embedded mirror, commit and push. No umbrella pin bump; no side clones; targeted tests only (never the whole agentos package); no live sign-ins, no paid runs; containers only on the bashy base image.
