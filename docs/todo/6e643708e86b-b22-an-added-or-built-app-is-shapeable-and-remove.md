---
id: 6e643708e86b
kind: bug
title: 'B22: an added or built app is shapeable and remove is a full undo: shape target registration, cold-adapter removal, approvals withdrawn on remove, sandbox switches for site and mcp (acceptance walk)'
seq: 3537
status: done
priority: p0
created: 2026-12-04T04:53:17.583766Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T05:34:29.29816Z
closed_by: claude-fable5.2
---

Found by the Sprint 781 acceptance walk (2026-12-03, macOS, scratch build of bashy 75616811, scratch home, fake owner). Owner rule: an app is shapeware-enabled and registered with bashy; a candidate that was added or built must be shapeable, and remove is a full undo. Fix in bashy (examples/apps first; core only where the cause is), a test per item that uses the REAL door.

1. A built or cli app cannot be shaped. 'apps shape NAME' calls 'bashy shape wish <command>' and shape answers that the command is not registered as a shape app; the skill reports 'door exited with status 1'. When apps add or apps build registers an app it must also make it a shapeable target the existing shaping workflow accepts (find what 'bashy shape' requires of a target: the existing 'bashy app add APP --type shaped --source SOURCE' kind, a lifted contract, or a registered command's shaping hook; read the shapeware lift runbook and examples/shaping; reuse, do not invent a second workflow). For a built api tool the shapeable source is its generated tool definition or skill-script with its contract; for a cli app it is the registered command's wrapper. Test: add a cli fixture app and build an api fixture app with a fake approval door, then 'apps shape NAME WISH' with a fake shaping agent produces a candidate, verify passes, approve makes it live, and the change is visible in a call; undo restores it.
2. 'apps remove' on a fresh home ends in 'error: source timed out' after the app is already removed: the first 'otel history-remove' call builds its adapter from source and exceeds the 8 second door limit. A removal must not fail on a cold adapter: give a door's first call on a machine its own limit, or do the history removal after answering with a note if it is slow; never report an error for a completed undo. Test from a cold scratch home.
3. Re-adding the same unchanged candidate after remove does not ask again, because the earlier approval for that digest still stands. Remove is a full undo: it withdraws the approvals this app's add, build and registration raised (through the real approve path's own revoke or forget, whatever exists: look first), so a later add asks again. Test: add, approve, remove, add again answers gated with a new approval.
4. The acceptance sandbox has no public network, and the real 'site attach' and 'toolbox add' doors want a public HTTPS site or server, so the site and mcp routes cannot be exercised end to end there. 'bashy site explore/attach' already has a logged --allow-private escape hatch (Sprint 781 B9). Make bashy apps pass that through only under an explicit test switch (an environment variable that the skill reads and that it reports in its answer and audit line, default off, refused together with any real approval from a non-fixture identity if that can be told), and give the toolbox door the same for a fixture server, so a sandbox can attach a fixture agent-ready site and a fixture MCP server over the sandbox's own network. Document the switch in the guide block as test-only. Test both with a local fixture.
5. The channel route depends on the secret store accepting a secret; on a machine with no hub it refused. Make the answer name the exact command that sets the secret up locally, and test the attach with the local secret store.

Verification: the examples/apps tests plus the new real-door tests; a walk from a cold scratch home with a fake owner: add cli, build api, shape each, check, remove each, add again asks again. Report what was not verified.

Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Small pushed steps: 'git fetch origin' in the bashy submodule of your run workspace, branch s781/b22-shape-remove from origin/main; after each item run the tests, regenerate the embedded mirror, commit and push. If you bump any yoke pin, bump it in every nested module and in internal/agentos/src_mount.go (the guard tests enforce both). No umbrella pin bump; no side clones; targeted tests only (never the whole agentos package); no live sign-ins, no paid runs; containers only on the bashy base image.
