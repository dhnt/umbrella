# Sprint 749 handoff: minimal stable core (after M0a)

Written 2026-11-28 by the conductor, claude-opus5.5, for the next agent. The plan
is [sprint-749-minimal-core-plan.md](sprint-749-minimal-core-plan.md): the owner
ruling, its two amendments, decisions D1–D5 and stories M0a–M4. Read it first.
The sprint card (`bashy sprint show 749`) is the authority; this note is the
resume brief.

## State

- Sprint 749 (uuid `4c411c90-8521-5bd7-bafd-25fd2c4ef4cf`) is `doing`, with a
  12 h box ending 2026-11-29 01:18 PST. 1/6 stories done.
- Every repo it touched is clean and merged on its default branch. No branches,
  worktrees, lane directories or claims are left.

| Repo | Head | What |
|---|---|---|
| yoke | `9a8cf9c7` | nested module `github.com/qiangli/yoke/pkg/core`: `CoreVerbs`, the bash builtin table, `IsCoreVerb`, `IsBuiltin`; `pkg/src` delegates to it |
| bashy | `eed3b512` | yoke pins at 9a8cf9c7 (root + nested `yoke`, `custom`, `optional`, `toolchain` + `internal/agentos/src_mount.go`); B-01 `TestCoreModuleWithinBashSharpGraph`; command-kinds 0.3.0 + evidence |
| ycode | `38cece7` | follows bashy eed3b512 (release order) |
| umbrella | `594b6726b` | pins; `go.work` uses `./yoke/pkg/core` with the zero-version replace |

## Stories

| Story | Id | State |
|---|---|---|
| M0a core module + ratchet + cache check | `0341c7477c14` (#868) | done |
| M0b fleet record CRUD + resolver/registered exec into the core | `99381938bc0b` | todo, next |
| M1 core verbs = agent model tool commands help; core-contract surface | `3e2c4ff166f0` | todo |
| M2 help reads data; `--version` on the core verbs via cobra `Version` | `5c260398c214` | todo |
| M3 `custom/` holds adapters only | `2acc0cc42eeb` | todo |
| M4 lockstep release rule + release-pins surface | `791735df2789` | todo, needs gate 1 |

Order: M0b, then M1, then M2 and M3 in parallel, then M4.

## Carried over from M0a (open, do first in M0b)

The plan's M0a also moves yoke `pkg/assetring` (698 lines) and `pkg/ref`
(1196 lines) into `pkg/core`. **That move was not done**; M0a was accepted on the
core-verb/builtin move, the ratchet and the cache check. Both packages are
standard-library only. They have 51 and 129 importing files across yoke and
bashy, so either update the callers in the same commit or leave thin aliases
(plan M0a: "one implementation"). The B-01 ratchet covers them automatically
once they live under `pkg/core`.

Also, the plan's cache check asks for `go test` to say `(cached)`. M0a measured
compile actions with `go build -x` only. Add the `go test` form when M0b reruns
the probe.

## How M0a was run (reuse it)

- **Method**: kb `shapeware-issue-to-spec`. File the feature `tbd`, take it to
  gate 1 (the owner), build the candidate, then commit a spec change (status
  verified, version bump, `reference-commit` = candidate). The gates are test,
  cert, mutate and alone. The spec change and candidate are approved and
  undone as one unit.
- **Venue**: the Windows test host's Linux lanes, never the dev box. Run a
  foreground script from a background task: `ssh <host> 'wsl -d Ubuntu-24.04
  -- bash -s' < script`, which sources `/root/lanes/gate-lane.sh env`. Claim the
  lane first (`bashy claim host:<host>-laneN --intent ...`), then release it.
  The M0a script cloned yoke and bashy on the story branch and ran these steps
  in order:
  1. unit;
  2. a negative probe (a forbidden import added to a clone of `pkg/core` must
     fail B-01 and name the module);
  3. the cache probe;
  4. the dag gates;
  5. full `pkg/src`, `pkg/fleet`, `internal/agentos` (`-json`, compared by
     name) and `cmd/bashy`;
  6. mutate and alone last.
- **Wall clock**: about 85 min, of which mutate took 55 min (conform todo
  `1fe89580`).
- **Evidence**: `bashy/shapeware/command-kinds/evidence/`. The dag writes
  `*-cert.json` and `*-mutate.log`. Copy the `*-gate.log` files from the step
  logs and scrub paths to `<implementation>`, `<scratch>` and `<home>`.

## Traps

- **Pin bumps.** A yoke bump in bashy touches the root and all four nested
  go.mod/go.sum files, plus the pin in `src_mount.go`
  (`TestSrcPinsMatchLinkedModules`). Bump only real requires (yoke,
  external/otel, pkg/llmgw, pkg/oci, pkg/provider, pkg/core). Never bump the
  replace-target forks (errwrap, multierror, runewidth, securejoin, go-billy).
- **The `cmd/bsh` module.** bashsharp `cmd/bsh` is its own module, so B-01
  derives its allowed set from the import closure of bsh main's nine entry
  packages. If bsh's main gains an import, update `bshEntryImports` in
  `internal/agentos/core_module_test.go`.
- **Nested module checks.** `go list -m all` fails in the nested
  custom/optional/toolchain modules, on main too. Check them with
  `go build ./...`.
- **Cache probe.** It must *upgrade* a module the core does not link.
  Downgrading below yoke's requirement drops yoke, and the control silently
  shows 0 compiles.
- **Pre-existing failure.** The yoke `pkg/atlas` census fails on `pkg/offer`
  and `pkg/sharedfiles` (todo `5f0279c455c0`). Don't count it against a story.
  A new package under `pkg/core` needs its census entry in
  `pkg/atlas/packages.go`.
- **Identity.** Commits need `Sprint: #749`, `Story:`, `Story-ID:` and
  `Agent:`. A claim taken without `BASHY_AGENT` is held as `claude`, so release
  it the same way. `bashy mb post` needs `--as <agent>`.
- **Release order** (M4): bump the siblings into bashy, then ycode to that
  bashy, then bashy's ycode pin, then tag. `bashy mod drift` shows bashy → ycode
  as `cycle` (pinned 2c7c7cf, ycode head 38cece7). That is expected until the
  tag step.

## Owner rulings that bind the rest

- Move, never invent. Everything the core needs already exists.
- No new commands, verbs or options. Version is the existing `--version`;
  discovery is the existing `commands --json` (`commands` is canonical).
- The core may depend only on the standard library, the Bash# module graph and
  `gopkg.in/yaml.v3` (D1, records stay YAML).
- Each new feature goes through shapeware gate 1 before build.

## Related todos

- `bea57ff62d9b`: `bashy command` alias help bug.
- `df4ee785c7b7`: ycode TUI PTY tests on the headless lane.
- `936f3ad394b3`: first-run adapter cache unpack cost.
- `eecddf98a8b0`: pure-Go ar, nm, strip, ex, vi, ctags.
- `5f0279c455c0`: the pre-existing census failure.
