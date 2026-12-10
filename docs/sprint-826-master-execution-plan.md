# Sprint 826 — red mains and dev box disk: master execution plan

Filed 2026-12-10 at the owner's request ("file a new sprint for the bugs")
after Sprint 825. Backlog; no manager yet. Bug fixes only: root cause first,
fix where the cause lives (umbrella CLAUDE.md, "Root cause before any fix").

## Primary goal

yoke's two gates are green on main again (crossvet for every OS it covers,
and the package suite), and the dev box stops running out of disk.

## Stories

| Order | Story | Todo | Repo | Priority |
|---|---|---|---|---|
| 1 | yoke crossvet is red on main for windows, linux and aix | `f2382040` | yoke (forks under `external/`, `pkg/telemetry`) | p1 |
| 2 | yoke `pkg/kb` TestSearchJSONIsTokenLean is red on main | `e6d350e2` | yoke `pkg/kb` | p1 |
| 3 | Dev box disk fills with leftover go-build temp dirs | `546792e4` | bashy or yoke (an existing scheduled job), weave teardown | p1 |

The three are independent and can run in parallel.

## Facts recorded so far (2026-12-10)

- **Crossvet.** `GOWORK=off scripts/crossvet.sh` on yoke b5f3656d (before
  Sprint 825) and on 4a67b443 gives identical error lines; darwin passes.
  - windows: the podman fork's `pkg/util/rlimit.go` (`unix.Rlimit`,
    `unix.Getrlimit` undefined);
  - linux: gpgme build constraints exclude all files;
  - aix: the go-billy fork's `unix.Flock`, and `pkg/telemetry` symbols
    without an aix variant (`looksLikeSecretValue`, `allowedVerb`,
    `allowedStage`, `allowedDoor`).
  Likely separate causes per OS. While red, yoke merges are effectively
  gated on macOS only; Sprint 825 vetted its packages per OS by hand.
- **kb test.** The test writes one page into a `t.TempDir()` kb, so host
  data is not involved. `kb search --json --full` returns 4500 B for a
  2000 B body, where the test requires less than the body. It is not in
  `test/known-failures.txt`.
- **Disk.** The macOS temp folder held 60G, including 70 `go-build*`
  trees, about 26G, untouched for 3h or more. Go removes its work dir when
  a build ends, so these come from killed builds (weave timeouts, test
  deadlines, killed shells). The Go build cache reached 28G and refilled
  within hours of a cleanup.
  - Steward correction (mb:17632): a top-level mtime is not proof a build
    ended. Any prune must check every file in the tree and open handles.

## Per story: method and acceptance

1. **Crossvet.** Find the last green crossvet per OS, bisect, and classify
   each cause (fork defect, missing build-tag variant, dependency).
   - Fix where each cause lives: a build-tag file in yoke, or a fork patch
     carried in the fork.
   - Never skip or exclude an OS to get green.
   - Acceptance: `GOWORK=off scripts/crossvet.sh` passes for windows, linux,
     darwin and aix on yoke main, and `go test` is unchanged.
2. **kb test.** Bisect to the commit that turned it red (last touched by
   `3fa07647 recall: query-conditioned multi-hop walk`), then decide:
   product defect (the `--full` body cap is gone) or test defect (the
   bound no longer fits a richer payload).
   - Acceptance: the test passes with its original intent kept (`--full`
     stays bounded below the raw body), and the root cause is recorded on
     the todo.
3. **Disk.** The smallest lasting fix that adds no new daemon:
   - Prune `go-build*` and known test-home prefixes older than a day from
     the system temp folder. Do it only when no file in the tree is newer
     than the cutoff and no process holds a cwd or open file inside.
   - Run the prune from an existing scheduled job, and report it in
     `bashy resources` or `bashy doctor`.
   - Weave's run teardown removes the go-build dirs of processes it kills.
   - Acceptance: a test with fixture trees (old and idle, old with a fresh
     nested file, old with an open handle) removes only the first; the
     report shows what was freed; nothing outside the listed prefixes is
     touched.

## Hosts and rules

- Unit tests run on the dev box per package. Heavy suites go to the remote
  test host. Never podman or containers on the dev box.
- yoke changes pass `go test` and `scripts/crossvet.sh` (story 1 restores
  the latter).
- Pins: a yoke → bashy bump moves every module that pins yoke plus
  `srcModulePins`. A bashy `examples/*` change regenerates
  `internal/agentos/adapterembed` in the same commit. No coreutils or sh
  pin moves without the release manager.

## Non-goals

- No new features and no refactoring beyond the fixes.
- No cleanup of other sessions' data.
- No change to the Go build cache policy beyond reporting its size.
  Clearing it stays a manual, announced step.

## Budget, risks, rollback

- Three small-to-medium stories, about half a day of agent time.
- Risk: a fork patch for crossvet drifts from upstream. Mitigation: carry
  it as a separate, documented commit in the fork.
- Risk: the disk prune deletes a live tree. Mitigation: the three-way check
  above, dry run first, and the test.
- Rollback: each story is its own commit or commits.

## Manager

Not seated. The owner names the manager when the sprint is started.
