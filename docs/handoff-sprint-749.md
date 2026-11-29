# Sprint 749 handoff: minimal stable core (after M0a)

Written 2026-11-28 by the outgoing conductor (claude-opus5.5) for the incoming
conductor, the live codex session `codex-85af6304` started by the operator. From
this handoff on, **you own Sprint 749**: conducting it, building M0b–M4, keeping
the card current, and reporting to the operator. The sprint card
(`bashy sprint show 749`) is the authority; the plan is
[sprint-749-minimal-core-plan.md](sprint-749-minimal-core-plan.md) (ruling,
amendments, decisions D1–D5, story text). This note is the resume brief: read
it, then the plan, then start M0b.

## 1. What the sprint is for

The owner ruled on 2026-11-28 that bashy's core must be minimal and stable like
bash and Bash#. The core changes only when the bash or Bash# contract changes,
and bash, Bash# and the core-only bashy are tagged at the same version. Adding
or changing a tool needs no core change.

- **Core**: the blank fleet nouns (`model`, `tool`, `agent`), command CRUD
  (`commands`, the canonical name; `command` is an alias), `help`, and the
  existing `--version` flag. Help reads from config and registry data.
- **Everything else is optional**:
  - builtin optional: stays linked for performance; the existing invariant
    class `skill`;
  - external optional: downloaded and exec'd; class `external`.
- **`custom/`** holds only the adapter mechanism, never actual tools.
- **Amendment 2**: core packages may depend only on the standard library, the
  Bash# module graph and `gopkg.in/yaml.v3` (D1). The reason is that a pin bump
  or edit in a non-essential package must never rebuild the core or invalidate
  its build/test cache. The owner's framing: "all these efforts delineating
  the pkgs to modularize and reduce the impact on each other."
- **Why agents care**: bashy is for agents. Agents on every OS must be able to
  count on a minimal set without probing:
  - bash builtins;
  - the POSIX-required coreutils (ar, nm, strip, ex, vi and ctags are
    "guaranteed after install", D5);
  - Bash# fenced code;
  - `commands` CRUD;
  - `model`, `tool` and `agent`;
  - `help` and `--version`.

## 2. Binding owner rulings (do not relitigate)

- **Move, never invent.** Everything the core needs already exists; the sprint
  only moves code to cut the core's dependencies.
- **No new commands, verbs or options.**
  - Version is the existing `--version` (bashsharp `cli/version.go`
    `versionBanner()`, answered by the shell layer, not cobra).
  - Discovery is the existing `commands --json`.
  - Cobra gives `--version` only when `Command.Version` is set. M2 sets it on
    agent/model/tool to the same banner; `commands` has its own parser.
- **Dogfood shapeware for every new feature.** Use kb `shapeware-issue-to-spec`:
  1. file the feature as `tbd` in the surface's `features.yaml`;
  2. run `conform spec check`;
  3. **gate 1: owner review before building**;
  4. build the candidate on a branch;
  5. commit the spec change (status `verified`, version bump,
     `reference-commit` = the candidate SHA);
  6. run the gates: test, cert, mutate, alone.

  The spec change and its candidate are approved and reverted as one unit.
  That is the undo story the operator asked for ("we could revert easily if
  shapeware really works").
- **Lockstep release order (M4)**:
  1. bump the siblings into bashy;
  2. bump ycode to that bashy;
  3. bump bashy's ycode pin;
  4. tag.

  "The ycode thing needs to be fixed or the versioned bashy would break."

## 3. State at handoff

- **Sprint 749**: uuid `4c411c90-8521-5bd7-bafd-25fd2c4ef4cf`, status `doing`,
  12 h box ending 2026-11-29 01:18 PST (the box keeps running; extend or
  re-box with the operator if needed). The conductor lease is released: take
  it. 1/6 stories done.
- **Clean tree**: every repo is clean and merged on its default branch. No
  branches, worktrees, lane directories or claims are left.

| Repo | Head | What |
|---|---|---|
| yoke | `9a8cf9c7` | nested module `github.com/qiangli/yoke/pkg/core` (`core.go`: `CoreVerbs`, the 61-name bash builtin table, `BuiltinNames`, `IsBuiltin`, `IsCoreVerb`); `pkg/src/class.go` delegates; census entry in `pkg/atlas/packages.go` |
| bashy | `eed3b512` | yoke pins at 9a8cf9c7 in root and nested `yoke`, `custom`, `optional`, `toolchain` go.mod/go.sum + `internal/agentos/src_mount.go`; B-01 `internal/agentos/core_module_test.go`; command-kinds 0.3.0 + evidence |
| ycode | `38cece7` | follows bashy eed3b512 |
| umbrella | see `git log` | pins; `go.work` uses `./yoke/pkg/core` with the zero-version replace; this note |

### Stories

| Story | Id | Pri | State |
|---|---|---|---|
| M0a core module + ratchet + cache check | `0341c7477c14` (#868) | p1 | done (with carry-over, §4) |
| M0b fleet record CRUD + resolver/registered exec into the core | `99381938bc0b` | p1 | todo, **next** |
| M1 core verbs = agent model tool commands help; core-contract surface | `3e2c4ff166f0` | p1 | todo |
| M2 help reads data; `--version` on the core verbs via cobra `Version` | `5c260398c214` | p2 | todo |
| M3 `custom/` holds adapters only | `2acc0cc42eeb` | p2 | todo |
| M4 lockstep release rule + release-pins surface | `791735df2789` | p3 | todo, needs gate 1 |

Order: M0b, then M1, then M2 and M3 in parallel, then M4. The card says
PRIORITY-FIRST.

## 4. Carried over from M0a (do first, inside M0b)

1. **Move yoke `pkg/assetring` (698 lines, 2 files) and `pkg/ref` (1196
   lines, 6 files) into `pkg/core`.**
   - Both are standard-library only. They have 51 and 129 importing files
     across yoke and bashy.
   - They must move first: the fleet record files M0b moves (`types`,
     `catalog`, `write`, `resolve`) import both.
   - Either retarget the callers in the same commit or leave thin aliases in
     the old paths. Either way there is one implementation (plan M0a).
   - Check the census entries in `pkg/atlas/packages.go`: a moved or alias
     package keeps or gets an entry.
2. **Cache probe, the `go test` form.** M0a measured compile actions with
   `go build -x`. The plan also asks that `go test` of the core say `(cached)`
   after the non-essential touch and pin bump. Add that line to the probe.

## 5. Next stories in detail (from code inspection at handoff)

### M0b: records and their CRUD move into the core

- **Move** these files from yoke `pkg/fleet` into `pkg/core` (or a sub-package
  of it), about 5.5k lines. Line counts are at 9a8cf9c7:

  | File | Lines |
  |---|---|
  | `types.go` | 1569 |
  | `catalog.go` | 705 |
  | `write.go` | 338 |
  | `setpath.go` | 507 |
  | `overlay.go` | 362 |
  | `resolve.go` | 193 |
  | `kind_records.go` | 455 |
  | `kind_verbs.go` | 688 |
  | `commands.go` | 645 |

  Their imports are stdlib, `gopkg.in/yaml.v3`, `assetring` and `ref`. So once
  §4 is done, B-01 should stay green; a failure names the leak.
- **The binmgr leak**: `types.go`, `commands.go`, `clipin.go`, `managed.go` and
  `service.go` reference `binmgr`. The `download.url` field stays as data in
  the core. Installing moves behind an interface that `binmgr` implements
  outside the core, through the existing option and interface points; invent
  none.
- **bashy side**: move `commandResolverFor` (`internal/agentos/dagmake.go:437`)
  and `registeredHandler` (`internal/agentos/registered.go:331`) into the core,
  or behind core-owned interfaces.
  - These take `interp` types. `github.com/qiangli/bash/interp` is in the
    Bash# graph, so it is allowed.
  - Optional extensions register at init in today's middleware order.
- **Unchanged**: behaviour and on-disk files.
- **Acceptance**: the full `pkg/fleet`, `internal/agentos` and `cmd/bashy`
  pass, compared test by test with the baseline (use `-json` and diff the
  failing names); B-01 green; the cache probe green; drift clean.
- **Shapeware**: the boundary already has feature `core-module-boundary`
  (B-01). M0b adds no feature by itself, unless you want an assertion that the
  record CRUD is in the core. If you do, it is a new feature and needs gate 1
  first.

### M1: the five core verbs

- `CoreVerbs()` (yoke `pkg/core/core.go:12`) becomes
  `agent model tool commands help`. The ten dropped verbs classify `skill` and
  stay linked.
- Tests that pin the list:
  - yoke `pkg/src/class_test.go`;
  - bashy `internal/agentos/atlas_views_test.go`;
  - bashy `internal/agentos/commandkind_test.go`
    (`TestCommandKindCoreVerbsMatchDoc` reads the `core-verbs` block of
    `bashy/docs/commands-utils-tools.md`).
- Amend and recertify `command-kinds`: C-/K- outputs that list the core verbs
  change. Use the full method in §2 with gate 1.
- Lift a new `core-contract` shapeware surface (kb `shapeware-lift-app`). It
  asserts the agent-facing minimal set from §1 on Linux, macOS and Windows.

### M2: help reads data

- Make `versionBanner` reachable through an exported bashsharp function. Set
  cobra `Version` on agent/model/tool; the `commands` parser also takes
  `--version`.
- `bashy help` topics come from records and name `commands --json` as the
  discovery entry.
- Ratchet: a tool registered in a temporary ring shows in
  `commands --json` and in `help commands`, with no file under `yoke/pkg/core`
  changed.
- Note: the bashsharp change means a bashsharp → bashy → ycode pin chain
  (release order).

### M3: custom/ = adapters only

- `custom/` today holds 47 tool adapters: act, act-runner, agent-cli, agy,
  aider, aws, az, claude, codex, doctl, dsh, gam, gcloud, gh, gitea, glab,
  govulncheck, grype, gws, helm, karmadactl, kcat, kopia, kubectl, loom, m365,
  mongosh, mosquitto, muse, opencode, osv-scanner, otel, podman, psql,
  rabbitmqadmin, rclone, rg, seaweedfs, sf, slack, snow, stripe, tofu,
  twilio, valkey-cli, zcode, zot.
- `git mv` each to `optional/<tool>`. Keep `custom/internal/adapter`,
  `custom/internal/toolshortcut` and the README. Names and dispatch are
  unchanged.
- Add a test that `custom/` holds no tool. Check with `go list -deps` that
  nothing outside bashy imports the moved paths.
- This story may go to a worker.

### M4: lockstep rule + release-pins surface

- Write the rule in bashy docs, citing the M0a cache check and the M2 ratchet.
- Lift `bashy/shapeware/release-pins` with feature `release-pins-consistent`
  (`tbd`, **gate 1 first**). Acceptance:
  `session gotest . TestSiblingPinsAgree => PASS`. With `GOWORK=off` at a fixed
  commit, ycode's version of every shared sibling (bash, bashsharp, coreutils,
  yoke, yoke `pkg/core`) must be no older than bashy's.
- `bashy mod drift` shows bashy → ycode as `cycle` (pinned 2c7c7cf, ycode head
  38cece7). That is expected until the tag step.

## 6. How to work

### Every story

1. **Start on current heads** (umbrella CLAUDE.md): fetch, run
   `bashy mod drift`, and check `bashy weave list`, `bashy claim list` and
   `bashy inbox`.
2. **Claim and work in a worktree.** Take a story claim. Work in a git worktree
   under `.agents/` off `origin/main` for each repo, never in the shared
   checkout.
3. **Commit trailers**: `Sprint: #749`, `Story: #<seq>`, `Story-ID: <id>`,
   `Agent: <your name>`. The commit-msg hook is fail-closed. Umbrella commits
   use a pathspec (`git commit -- paths`); never `git add -A` at the root.
4. **Merge in this order**: push the producer before the consumer (yoke →
   bashy → ycode → umbrella pins). Fast-forward main; rebase if main moved.
5. **Close the story**:
   - `bashy sprint submit <id> -m "<evidence>"`, then
     `bashy sprint accept <id> -m "verified: …"`;
   - commit the updated `docs/todo` story file;
   - announce with `bashy mb post --as <you> "…"`;
   - `bashy sprint checkpoint 749 -m "…"` after each step.

### Venue

There are no builds or tests on the dev box. Use the Windows test host's Linux
lanes (`lane1`–`lane3`):

1. Claim the lane: `bashy claim host:<host>-laneN --intent "..."`.
2. Run a foreground script from a background task:
   `ssh <host> 'wsl -d Ubuntu-24.04 -- bash -s' < script > out`. The lane job
   dies with the ssh session.
3. The script sources `/root/lanes/gate-lane.sh env` and runs under
   `/root/lanes/laneN/<dir>`.
4. Remove that directory and release the claim after.

The script used for M0a is in the appendix. Reuse it with the branch names and
probes changed.

### Gates and evidence

- **Gates**: `bashy dag -f dag.md source|build|test|cert|mutate|alone` in
  `bashy/shapeware/command-kinds`, plus `conform spec check .`. Run source and
  build with the lane's installed bashy, then test onward with the freshly
  built `.shapeware/bin/bashy`.
- **Wall clock**: M0a took about 85 min, of which mutate took 55 min (conform
  todo `1fe89580`). Run mutate and alone last.
- **Evidence** goes in `bashy/shapeware/<surface>/evidence/`:
  - the dag writes `*-cert.json` and `*-mutate.log`;
  - copy the `*-gate.log` files from the step logs and scrub paths to
    `<implementation>`, `<scratch>` and `<home>`;
  - the README gives the result table, probes, regression and undo steps (see
    the M0a README).

### Root cause before any fix

A red test that was green gets named, venue-checked, bisected and classified
(product, test or environment) before any change. Record the cause on the
story or todo.

## 7. Traps learned in M0a

- **Pin bumps.** A yoke bump in bashy touches the root and all four nested
  go.mod/go.sum files, plus the pin in `src_mount.go`
  (`TestSrcPinsMatchLinkedModules` fails otherwise). Bump only real requires
  (yoke, external/otel, pkg/llmgw, pkg/oci, pkg/provider, pkg/core). Never bump
  the replace-target forks (external/errwrap, multierror, runewidth,
  securejoin, go-billy): a broad `go get` adds wrong requires.
- **The `cmd/bsh` module.** bashsharp `cmd/bsh` is its own module that bashy
  does not require, so B-01 derives its allowed set from the import closure of
  bsh main's nine entry packages (`bshEntryImports`). If bsh main gains an
  import, update that list.
- **Nested module checks.** `go list -m all` fails in the nested
  custom/optional/toolchain modules, on main too (zero-version oci/llmgw).
  Check them with `go build ./...`.
- **Negative probe.** Use an absolute `-modfile=$PWD/x.mod`; a relative path
  breaks the test's own `go list`.
- **Cache probe.**
  - It must *upgrade* a module the core does not link (M0a used
    `ProtonMail/go-crypto` 1.4.1 → 1.5.2; core 0 compiles, `pkg/fleet` 54).
    Downgrading below yoke's requirement drops yoke, and the control silently
    shows 0.
  - Pick the control package by its imports.
  - Capture build errors instead of piping them into `grep -c`.
- **Census.** The yoke `pkg/atlas` census fails on `pkg/offer` and
  `pkg/sharedfiles`. It is pre-existing (todo `5f0279c455c0`), so don't count
  it against a story. Any new package needs a census entry.
- **Text tools.** BSD `sed -i ''` fails in the bashy shell: use python or
  GNU-style `sed -i`. The shell's `git` is pure Go and limited: use
  `/usr/bin/git`.
- **Identity.**
  - A claim taken without `BASHY_AGENT` is held as `claude`, so release it the
    same way.
  - `bashy mb post` needs `--as <agent>`.
  - Sprint verbs need your agent identity (`BASHY_AGENT`).
- **Renamed story files.** When a story title is renamed, the old tracked file
  can linger: `git rm --cached` it.

## 8. Conductor practices (learned 2026-11-29)

The sprint stalled from 21:46 to 00:24 PST on 2026-11-28/29: 1/6 stories,
nothing merged after M0a. A review against Sprint 743, which delivered with
the same bashy tools and shapeware procedures, put the cause in how the sprint
was conducted, not in the tools (bashy `docs/todo`, Sprint 753 stories closed
`wontfix` with evidence). Follow these:

1. **Stay in a wait loop.** Between actions, block on `bashy mb --wait <dur>`
   or `weave wait <ids>`; never end a turn and wait for the operator to
   type "status". A lane job you start must end in a post to the board, or
   you must poll its output on a schedule. The STAGNANT line on
   `bashy sprint show` means you have stopped moving.
2. **Read the send result.** `bashy mb send` reports
   `delivery UNVERIFIED — no read cursor yet` when nobody is reading. Treat
   that as "the recipient is gone": check `weave status <run>` and reassign
   the story, do not wait for a reply.
3. **Push producer candidates.** Per §6, push the producer first. Push each
   candidate to a named branch (`s749-<story>-<agent>`), pin the consumer to
   it by pseudo-version and verify with `GOWORK=off`, no `GOFLAGS`, no local
   replaces. Telling workers not to push forced the M0b worker into
   `-modfile` and `go.work` workarounds: about 1 h and 41 false failures.
4. **Workers commit inside their weave workspace.** Do not send them to a
   separate worktree: weave then cannot count, salvage or pull the work (run
   #21 showed `no-op` with a finished commit).
5. **Recover from analysis, not from a diff.** When a run dies (agy ends at
   40 min), start the next run from a clean base with the dead run's notes as
   context. Do not hand on its uncommitted diff: the #18 snapshot moved 50+
   files, and copying it carried that scope into M0b. Give agy stories under
   30 min.
6. **Answer a scope flag before the worker goes on.** Rule in one message:
   which files move, which stay. Reject a delivery only for what the ruling
   said.
7. **Do not cap parallelism without a reason.** Independent stories (M3 next
   to M0b) run at once; one worker per vendor is a budget rule only when the
   operator sets it.
8. **Check identity on every worker commit.** `Agent:` must name the worker,
   not the conductor. Reject a mismatch at review until Sprint 753 story
   `d5131dc3` finds and fixes the cause.
9. **Put gate-1 packets to the owner.** A ready packet (M1, since 19:06 PST)
   is a question for the operator, asked as plain text with the open choices,
   not a note on the card.

State after the stall (see the card's continuity for updates): M3 candidate
bashy `77d1f077` (on `84915e26`) has two `agentos` regressions to classify
(`TestStage0StatsAdapterEndToEndParity`: otel still resolves `custom/otel`;
`TestToolShortcutE2E`: agy timeout) and needs an `optional` `go.mod` update.
M0b candidates yoke `41f00415` and bashy `ae045cd1` are held for scope and
attribution. Restarting M0b from yoke `3e94ae7c` with the nine named files is
likely cheaper than narrowing them.

## 9. Owner rulings 2026-11-29 (gate 1, scope, staffing)

Decided by the owner in a review session with claude-opus5.5 after the stall.
They bind the rest of the sprint, like §2.

**Box.** Extended by 12 h to 2026-11-29 13:18 PST. Midpoint check: if M3 and
M0b are not both accepted by 07:00 PST, stop new dispatch, checkpoint and
report to the owner instead of pushing on.

**Order.** M3 (classify and fix its two `agentos` regressions, the `optional`
`go.mod` update), then M0b redone from yoke `3e94ae7c` with the nine named
files and pushed candidate branches, then M1 and M2 on M0b's merged result,
then M4.

**M1 scope.**
- The core verbs are five: `agent`, `model`, `tool`, `commands`, `help`;
  version stays the existing `--version` flag (D4). The ten dropped verbs
  (`skill self src git dag inspect secret ask claim resource`) only change
  class to `skill`: no code moves, same behaviour, still linked. The exact
  diffs are in the review packet,
  [sprint-749-m1-gate1-review-packet.md](sprint-749-m1-gate1-review-packet.md)
  §2.
- **`self` stays out of the core.** It is 14 subcommands (fetch, install,
  build, fixed-point, OCI images, recovery archives, offline seal); in the
  core it would break the D1 dependency boundary (B-01) and change with every
  release. Instead, add to `bashy/docs/commands-utils-tools.md`: "`self` is an
  optional tool that ships in every full release build. A core-only bashy is
  installed and repaired from outside, through the install script or a full
  bashy."
- **Add a protection check.** Path protection comes from the `pkg/src`
  manifest (`PathClass`), not from the command class. Add one test that the
  manifest keeps the source paths of `src`, `secret` and `self` core or
  protected, and word the `skill` class in `docs/bashy-invariant-core.md` so
  it does not imply those three are freely editable.
- **`core-contract` is out of M1** (not in the MVP; the card's acceptance
  does not ask for it). Filed as bashy todo `9c5f2bb8` (p3, no sprint) with
  the five open choices.

**Gate 1, approved ahead.** Valid only while the filed spec matches; any other
change comes back to the owner.
- `command-kinds` amendment: prose "14 core verbs" → "5 core verbs", version
  0.3.0 → 0.4.0, `reference-commit` = the M1 candidate. No assertion changes.
  Full gate run still required (test, cert, mutate, alone; mutate about 55
  min).
- M4 `release-pins-consistent`: exactly as the plan's M4 text. The check fails
  today (ycode gap, todo `da93e20e0f6a`): close it inside 749 with pin bumps in
  release order (siblings into bashy, ycode to that bashy, bashy's ycode pin).
  **No tag**: tagging is a release-train step.

**Staffing.** The one-worker-per-vendor cap (directive #1) is lifted: use the
full fleet where stories are independent and the lanes can take the load
(three Linux lanes; claim each). Keep agy stories under 30 min, review every
delivery yourself, and follow §8.

## 10. Related todos (filed, not in this sprint unless a story needs them)

- `bea57ff62d9b`: `bashy command` alias help bug.
- `df4ee785c7b7`: ycode TUI PTY tests fail on the headless lane.
- `936f3ad394b3`: first-run adapter cache unpack (about 100 MB, about 1 GB RSS).
- `eecddf98a8b0`: pure-Go ar, nm, strip, ex, vi, ctags (D5 follow-up).
- `5f0279c455c0`: the pre-existing census failure.
- conform `1fe89580`: mutate wall time.

## Appendix: the M0a lane script

Run from a background task as described in §6. Change the branch names,
probes and logs per story.

```bash
#!/usr/bin/env bash
# Sprint 749 M0a gates on lane1. Sequential on purpose: no concurrent heavy jobs.
set -uo pipefail
. /root/lanes/gate-lane.sh env
export GOWORK=off GOPRIVATE='github.com/qiangli/*,github.com/bashsharp/*' GONOSUMDB='github.com/qiangli/*,github.com/bashsharp/*'
R=/root/lanes/lane1/s749
rm -rf "$R"; mkdir -p "$R/logs"; cd "$R"
L=$R/logs
step() { local name=$1; shift; local t0=$(date +%s); ( "$@" ) >"$L/$name.log" 2>&1; local rc=$?; echo "STEP $name rc=$rc wall=$(( $(date +%s)-t0 ))s"; return 0; }

git clone -q -b s749-m0a https://github.com/qiangli/yoke.git yoke
git clone -q -b s749-m0a https://github.com/qiangli/bashy.git bashy

# A. unit
step yoke-vet bash -c 'cd yoke && go vet ./pkg/src && cd pkg/core && go vet ./... && go build ./...'
step yoke-unit bash -c 'cd yoke && go test -count=1 ./pkg/src ./pkg/atlas'
step bashy-vet bash -c 'cd bashy && go vet ./internal/agentos ./cmd/bashy'
step bashy-boundary bash -c 'cd bashy && go test -count=1 -v -run "TestCoreModuleWithinBashSharpGraph|TestCommandKind|TestAtlasViews" ./internal/agentos'
step bashy-xbuild bash -c 'cd bashy && for os in linux darwin windows; do CGO_ENABLED=0 GOOS=$os GOARCH=amd64 go build -o /dev/null ./cmd/bashy || exit 1; echo "$os ok"; done'
step bashy-nested bash -c 'cd bashy && for d in yoke custom optional toolchain; do (cd $d && go build ./... ) || { echo "$d FAIL"; exit 1; }; echo "$d ok"; done'

# B. negative: a forbidden import in the core must fail the boundary test, naming it.
step negative bash -c '
  set -e
  cd yoke/pkg/core
  printf "package core\n\nimport _ \"github.com/google/uuid\"\n" > forbidden.go
  go get github.com/google/uuid@v1.6.0 >/dev/null 2>&1; go mod tidy >/dev/null 2>&1 || true
  cd ../../../bashy
  cp go.mod neg.mod; cp go.sum neg.sum
  go mod edit -modfile=neg.mod -replace github.com/qiangli/yoke/pkg/core=../yoke/pkg/core
  set +e
  GOFLAGS=-modfile=$PWD/neg.mod go test -count=1 -run TestCoreModuleWithinBashSharpGraph ./internal/agentos
  echo "negative-exit=$?"
  rm -f neg.mod neg.sum'

# C. cache: non-essential changes must not recompile the core; a control must.
#    (M0a's final probe UPGRADED a module only pkg/fleet links; see section 7.)
step cache bash -c '
  set -e
  cd bashy
  cp go.mod c.mod; cp go.sum c.sum
  go mod edit -modfile=c.mod -replace github.com/qiangli/yoke=../yoke
  export GOFLAGS=-modfile=$PWD/c.mod
  go build github.com/qiangli/yoke/pkg/core github.com/qiangli/yoke/pkg/fleet
  echo "// cache probe" >> ../yoke/pkg/fleet/types.go
  echo "after-touch core=$(go build -x github.com/qiangli/yoke/pkg/core 2>&1 | grep -c "/compile " || true)"
  go get github.com/ProtonMail/go-crypto@latest
  out=$(go build -x github.com/qiangli/yoke/pkg/core 2>&1); echo "after-bump core rc=$? compiles=$(grep -c "/compile " <<<"$out")"
  out=$(go build -x github.com/qiangli/yoke/pkg/fleet 2>&1); echo "after-bump fleet rc=$? compiles=$(grep -c "/compile " <<<"$out")"
  rm -f c.mod c.sum; git -C ../yoke checkout -q -- pkg/fleet/types.go'

# D. shapeware gates
cd "$R/bashy/shapeware/command-kinds"
step sw-source /root/lanes/bin/bashy dag -f dag.md source
step sw-build /root/lanes/bin/bashy dag -f dag.md build
B=$(pwd -P)/.shapeware/bin/bashy
step sw-check "$B" conform spec check .
step sw-test "$B" dag -f dag.md test
step sw-cert "$B" dag -f dag.md cert
cd "$R"

# E. full packages (regression, compared by name)
step yoke-full bash -c 'cd yoke && go test -count=1 ./pkg/src ./pkg/atlas ./pkg/fleet 2>&1 | tail -20'
step bashy-agentos-full bash -c 'cd bashy && go test -count=1 -timeout 30m -json ./internal/agentos > '"$L"'/agentos.json; rc=$?; grep "\"Action\":\"fail\"" '"$L"'/agentos.json | grep -o "\"Test\":\"[^\"]*\"" | sort -u; exit $rc'
step bashy-cmd-full bash -c 'cd bashy && go test -count=1 -timeout 30m ./cmd/bashy'

# F. mutate + alone last (long)
cd "$R/bashy/shapeware/command-kinds"
step sw-mutate "$B" dag -f dag.md mutate
step sw-alone "$B" dag -f dag.md alone
cp -R evidence "$L/evidence" 2>/dev/null || true
echo DONE
```
