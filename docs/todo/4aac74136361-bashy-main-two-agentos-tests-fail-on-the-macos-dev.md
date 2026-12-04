---
id: 4aac74136361
kind: bug
title: 'bashy main: two agentos tests fail on the macOS dev box before any change (mcp skill golden, pinned adapter source fetch)'
seq: 3594
status: todo
priority: p2
created: 2026-12-04T19:20:25.196125Z
sprint: 790
sprint_id: 106604b3-d324-531c-b894-93c89303d44b
sprint_title: 'Green suites after the pin sync: reviewed Go toolchain, two bashy tests, gate-lane leftovers'
---

Found 2026-12-04 during a pin sync, macOS dev box, bashy main b0bc77cc,
`GOWORK=off go test ./internal/agentos -run '<name>' -count=1`. Both fail
identically on unchanged main and on the pin-bumped tree, so the bump caused
neither.

1. `TestSkillHelpGoldens/mcp`: the generated help for `bashy mcp` no longer
   matches `testdata/skillhelp`. The visible difference includes
   `--app-approval-user USER` in the serve usage, a flag added in Sprint 783.
   Probable cause, not yet confirmed: the golden was not regenerated with
   that change (`BASHY_UPDATE_SKILL_GOLDEN=1`). Confirm by diffing the golden
   against the commit that added the flag before regenerating.
2. `TestResolveGoAdapterFetchesPinnedSourceBeforeEmbeddedFallback`: the
   resolver returns the embedded-adapter cache under the home directory
   where the test expects the path under its temporary source checkout.
   Cause not established: it may read the developer's real cache (a venue
   leak in the test) or the resolver's order may have changed. Run it on the
   Linux gate host at the same commit to tell which.

## Sprint 790 story F2

Priority p2. Repository: bashy. Depends on: none; can run beside F1. Confirm each cause before changing anything (root cause first). For the golden: diff it against the commit that added the flag, then regenerate. For the adapter fetch test: run it on the Linux gate lane with an empty cache to tell a test that reads the developer's real cache from a change in the resolver's order. Acceptance: both tests pass on the dev box and on the gate lane, with the cause of each written here.
