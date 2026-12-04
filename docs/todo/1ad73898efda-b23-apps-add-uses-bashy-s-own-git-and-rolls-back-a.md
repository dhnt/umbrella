---
id: 1ad73898efda
kind: bug
title: 'B23: apps add uses bashy''s own git and rolls back a half registration; site and mcp routes reach their real doors against sandbox fixtures under the test switch (acceptance prep)'
seq: 3538
status: done
priority: p0
created: 2026-12-04T05:41:27.652025Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T06:15:46.491015Z
closed_by: claude-fable5.2
---

Found by the Sprint 781 acceptance worker (2026-12-03, macOS, scratch build of bashy f5da1ea4), before the next gate-host run. Fix in bashy examples/apps, a test per item with the REAL door; small pushed steps.

1. 'apps add' needs an external git. Making the app shapeable (B22) shells out to 'git'. With no git on PATH the add fails with 'shape source git:' AFTER the command is already registered; no app record is written and a retry fails the same way. A bashy installation is the dependency, not the host's git: call bashy's own git through the door the skill uses for every other bashy command (bashy git ...), never the external binary. And make add and build atomic about this step: if making the app shapeable fails, roll back the command registration and the app record, answer with the reason, and leave nothing half-registered; a retry must then work. Test: a PATH with no git; add succeeds; and a forced failure of the shapeable step leaves no registered command.
2. With the test-only switch BASHY_APPS_TEST_ALLOW_PRIVATE=1, the site route still cannot end at the real 'site attach' against a sandbox fixture, because the cached record is rejected first as 'invalid app record' for a loopback or private address. Under the switch only (and reported in the answer and the audit line), record validation accepts a private or loopback HTTPS or HTTP fixture address for the site and mcp routes; with the switch off nothing changes. Test both ways with a local fixture agent-ready site: off refuses, on attaches through the real door.
3. With the same switch, the mcp route's real registration fails in a home where toolbox is not a registered command ('door toolbox is not registered', and from the embedded example 'cannot locate the toolbox launcher'). The toolbox door must resolve like every other door (B20: registered command first, then the embedded example script, run so that it can find its own launcher). Test from a scratch home with no defaults applied: mcp add of a local fixture MCP server registers its tool through the real toolbox door, check reports ok, remove undoes it.

Verification: the examples/apps tests plus the new real-door tests; from a cold scratch home with no external git on PATH and no defaults applied: cli add, site add and mcp add against local fixtures (switch on), check ok, remove each. Report what was not verified.

Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. 'git fetch origin' in the bashy submodule of your run workspace, branch s781/b23-git-and-fixtures from origin/main; after each item run the tests, regenerate the embedded mirror, commit and PUSH the branch (push it yourself; the conductor cannot review unpushed work). Real-door tests must set their own caller identity (BASHY_PRINCIPAL) and not rely on the developer's environment. If you bump any yoke pin, bump it in every nested module and in internal/agentos/src_mount.go. No umbrella pin bump; no side clones; targeted tests only (never the whole agentos package); containers only on the bashy base image.
