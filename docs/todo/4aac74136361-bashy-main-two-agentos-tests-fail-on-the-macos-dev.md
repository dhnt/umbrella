---
id: 4aac74136361
kind: bug
title: 'bashy main: two agentos tests fail on the macOS dev box before any change (mcp skill golden, pinned adapter source fetch)'
seq: 3594
status: done
priority: p2
created: 2026-12-04T19:20:25.196125Z
assignee: muse-wonder
sprint: 790
sprint_id: 106604b3-d324-531c-b894-93c89303d44b
sprint_title: 'Green suites after the pin sync: reviewed Go toolchain, two bashy tests, gate-lane leftovers'
closed: 2026-12-04T23:20:56.740633Z
closed_by: claude-opus5.5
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

## Work brief for F2 (written so any agent can pick it up)

Repository `bashy`, package `internal/agentos`. Reproduce both, on the dev
box, with the 1.27.4 toolchain first on the path:

    cd bashy
    GOWORK=off go test ./internal/agentos -run '^TestSkillHelpGoldens$' -count=1
    GOWORK=off go test ./internal/agentos -run '^TestResolveGoAdapterFetchesPinnedSourceBeforeEmbeddedFallback$' -count=1

### 1. `TestSkillHelpGoldens/mcp`

- Test: `internal/agentos/skillhelp_test.go` (comparison at about line 235;
  the update switch is read at lines 88 and 224).
- Golden: `internal/agentos/testdata/skillhelp/mcp.skill`.
- What changed: `bashy mcp serve` gained `--app-approval-user USER` in
  commit `4609e0f9` (2026-12-04, Sprint 783). The generated help now shows
  it; the golden does not.
- Confirm the cause before regenerating:
  `git show 4609e0f9 --stat` should not list the golden, and
  `git diff 4609e0f9~1 4609e0f9 -- internal/agentos/` should show the usage
  line change. Then regenerate only this golden:
  `BASHY_UPDATE_SKILL_GOLDEN=1 GOWORK=off go test ./internal/agentos -run '^TestSkillHelpGoldens$' -count=1`
- Review the diff of `mcp.skill` line by line. It must contain only the new
  flag and its help text. If any other golden changes, or the diff shows
  something else, stop: that is a second cause.
- Done when the test passes without the switch and the diff is only that flag.

### 2. `TestResolveGoAdapterFetchesPinnedSourceBeforeEmbeddedFallback`

- Test: `internal/agentos/adapter_dispatch_test.go`, about lines 66 to 100.
- Code: `resolveAdapterScript` in `internal/agentos/adapter_dispatch.go`
  (line 442). The branch under test is the one guarded by
  `embeddedAdapterBuildsGo(relSlash)` (about line 485): for an adapter that
  compiles Go beside its wrapper, fetch the pinned source first, and only
  otherwise use the embedded copy.
- Cause, established 2026-12-04 by reading the tree at `d0dddee0`: the test
  uses `yoke/sprint` as its example of such an adapter.
  `embeddedAdapterBuildsGo` returns true only when the embedded script
  contains `gomod="$here/go.mod"` and does not contain
  `# bashy-inproc-fallback`. Commit `0661e0ea` (2026-12-03, "no self-clone
  and no go download on a fresh HOME") changed
  `internal/agentos/adapterembed/yoke/sprint/sprint.bsh`: it now carries
  `# bashy-inproc-fallback` and no `gomod` line. So the resolver, correctly,
  never fetches for it and returns the embedded copy. The product is doing
  what that commit intended; the test's example is stale. This is a test
  defect, not a venue problem (it fails the same on macOS and Linux).
- Also established: no embedded adapter currently has the `gomod` marker
  without the fallback marker
  (`grep -rl 'gomod="$here/go.mod"' internal/agentos/adapterembed | xargs grep -L bashy-inproc-fallback`
  prints nothing). So the fetch-first branch has no real adapter exercising
  it today.
- Fix options, choose one and record why:
  1. Keep the branch and test it honestly: make `embeddedAdapterBuildsGo` a
     package variable (as `adapterSourceFetch` and `adapterCandidateRoots`
     already are), set it to return true in this test, and keep the rest.
  2. If the owner of `0661e0ea` confirms that no adapter will build Go that
     way again, remove the branch and this test together. Ask on the board
     first; do not remove on your own reading.
  Option 1 is the default.
- Add the mirror case either way: for `yoke/sprint` as shipped, the resolver
  returns the embedded copy and makes zero fetches.
- Done when both cases pass on the dev box and the Linux gate lane.

### Deliver

One commit per test, each naming its cause. No pin changes are needed. Run
`GOWORK=off go test ./internal/agentos -run 'SkillHelp|ResolveGoAdapter|AdapterScript' -count=1`
before pushing.

## Conductor notes for the F2 worker (Sprint 790, 2026-12-04)

- Repository `bashy` only. One commit per test, each naming its cause, with
  this story's trailers. Rebase onto the current `origin/main` of `bashy`
  and push it yourself.
- Part 2: take option 1 (package variable for `embeddedAdapterBuildsGo`,
  plus the mirror case for `yoke/sprint` as shipped). Do not remove the
  branch.
- Dev box venue rule: only the targeted tests in this brief. No full
  suites, no `bashy dag build`.
- Verify before submitting:
  `cd bashy && GOWORK=off go test ./internal/agentos -run 'SkillHelp|ResolveGoAdapter|AdapterScript' -count=1`
