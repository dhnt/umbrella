---
id: 4aac74136361
kind: bug
title: 'bashy main: two agentos tests fail on the macOS dev box before any change (mcp skill golden, pinned adapter source fetch)'
seq: 3594
status: todo
priority: p2
created: 2026-12-04T19:20:25.196125Z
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
