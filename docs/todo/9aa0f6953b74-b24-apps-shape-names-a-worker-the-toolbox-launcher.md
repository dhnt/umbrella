---
id: 9aa0f6953b74
kind: bug
title: 'B24: apps shape names a worker, the toolbox launcher ships in the embedded copy, remove is complete on a cold home, the channel attach, and door failures say why (acceptance runs)'
seq: 3540
status: done
priority: p0
created: 2026-12-04T06:23:24.332135Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T07:55:57.106944Z
closed_by: claude-fable5.2
---

Found by the Sprint 781 acceptance runs (2026-12-03, gate host run 3 on bashy f5da1ea4 and a macOS walk on c2212387). Fix in bashy, a test per item through the REAL door; small pushed steps.

1. 'apps shape NAME WISH' makes no candidate at the machine ('door exited with status 1'), while the same app shaped through the gateway shape_wish works. Read the door's real output first. Expected cause from the code: apps shape runs 'bashy shape wish APP WISH' with no shaping agent, and shape wish has no default. Fix where it belongs: shape wish (and so apps shape) uses the machine's preferred worker when none is named (the same preference bashy already uses to pick a worker elsewhere: find it, do not invent one), and when none is configured it answers with the exact command that sets one, exit status as other 'next step' answers, never a bare door failure. Test with a fake shaping agent on PATH configured as the preferred worker: apps shape yields a candidate, verify, approve, live, undo.
2. The toolbox launcher is not in the embedded copy: examples/toolbox/bin/toolbox exists in the source tree but the embedded mirror carries only the script and its module files, so an installed bashy (and the acceptance stage, which copies the mirror) cannot run the toolbox door added in B23: 'cannot locate the toolbox launcher'. Add it as a companion in internal/agentos/adapterembed/layout (with its executable bit restored at materialization), extend the mirror guard test so a skill-script that references a sibling launcher or helper file must list it as a companion, and extend the scratch-home regression (B16) to run a real toolbox call from the materialized mirror. Check the other mirrored skills for the same class (a script that executes or reads a sibling file not in the mirror) and list what you found.
3. 'apps remove' of a site app on a cold home timed out ('source timed out') and LEFT THE SITE ATTACHED: not an undo. Remove must be complete or say exactly what is left and how to finish; a slow door (cold adapter, first site call) gets its own first-call limit, as B22 did for the history adapter; apply that one rule to every door apps remove calls, not door by door. Test from a cold scratch home: remove of a site app, an mcp app, a cli app and a built app each end ok and leave nothing registered, attached or approved.
4. The channel route: with a secret available, add went to approval, was approved, and then the attach failed with 'door exited with status 1'. Reproduce with the feed channel adapter door the skill calls, read its real output, and fix the invocation or the answer; if the adapter needs something the skill does not provide (a target, a transport), the add must say so as a next step before raising the approval, not fail after it. Test with a fixture adapter configuration and the local secret door.
5. A bare 'door exited with status N' must not be an answer anywhere in apps: every door failure carries the door's name, the command line shape (no secrets) and the first line of its own error output, capped. One helper, used by all doors, with a test.

Verification: the examples/apps tests plus the new real-door tests in a clean environment (env -i with HOME, PATH, TMPDIR only); the toolbox suite; the mirror guard. Report what was not verified.

Real-door tests in this module run the bashy found on PATH, which may be older than the tree. Make them build the tree's own binary once per test run (cached in the test's temp dir) and use that, falling back to PATH only when a build is not possible, and say so in the test log.

Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. 'git fetch origin' in the bashy submodule of your run workspace, branch s781/b24-shape-launcher-remove from origin/main; after each item run the tests, regenerate the embedded mirror, commit and PUSH the branch. If you bump any yoke pin, bump it in every nested module and in internal/agentos/src_mount.go. No umbrella pin bump; no side clones; targeted tests only (never the whole agentos package); containers only on the bashy base image.
