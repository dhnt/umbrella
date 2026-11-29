# Sprint 754: one shaping workflow (validation)

Sprint UUID: `3eb18571-f8ea-5e1d-9113-328c469005cf`. Epic: software-shaping.
Status: reviewed with the operator 2026-11-29 and approved to start.
A validation sprint: it proves or refutes a claim on two cases and writes the
result into the spec. It is not a migration and converts no existing example.

## Claim

A Bash# skill-script, an app or tool in one repo, and an app built from several
repos are shaped by one workflow (`docs/shapeware-workflow-standard.md`). The
subject is a surface, not a repository. The three differ only in three
lifecycle targets:

| Target | One-file script | App in one repo | App over several repos |
|---|---|---|---|
| `source` | the file is the source | enclosing repo, or URL + commit (§4.3a) | `module@version` |
| `build` | parse check, write a launcher | compile, write a launcher (§4.3b) | compile at the pinned set |
| `install` | `skill add`, `commands add` | `commands add` / `app add` | as an app |

## Operator rulings (2026-11-29)

1. **`go.mod` is the one dependency manifest** for bashy shapeware. It is the
   mechanism that already makes bashy and outpost specs work across repos: each
   spec names one repo and one commit, and that repo's `go.mod` pins the rest.
2. **A missing `go.mod` means no dependencies.** It is written only when the
   project first takes a dependency. No file is required for a script that has
   none.
3. **Pinned sources only in a published release:** a repo at `module@version`,
   a URL with `sha256`, or embedded fences. A local folder or an unpinned link
   is for development and fails the spec lint for a release.
4. **One file is a valid release, and it grows.** A new app starts as one
   `.bsh` whose spec parts are fences. Folders and repos are added as shaping
   develops. This reverses spec §2 and §16 ("projecting the single `.bsh` is
   not in the MVP").
5. No unified package or unit record, no merge of registries, no repo record
   as a precondition (declined before: todos `dd119b50aa15`, `d3989b118dd7`).

## Code inspected (2026-11-29)

- Spec: `docs/shapeware-spec-v0.md` §1, §2, §4.3a to §4.3c, §5a, §11, §13, §16,
  Appendix A (the hello example).
- Fences: `bashsharp-tour/08-text-fences/` (`~~~skill`, `~~~dag`, and
  `~~~TYPE as ALIAS !runner` for any other text); bashy `CLAUDE.md` and
  `bashy/examples/manifests/gomod/build.bsh` (`~~~gomod` is an existing
  manifest fence, Sprint 238). So a fenced `go.mod` needs no new fence kind.
- Existing one-file convention: example scripts print their own `~~~skill as
  guide` fence for `--skill` by cutting it out of the file
  (`bashy/examples/shape-feed/shape-feed.bsh`).
- Judge: `conform` 0.1.1 (`run`, `cert`, `mutate`, `spec check`); it reads a
  folder, not a file.
- Lifted specs: every folder under `bashy/shapeware/` and
  `outpost/shapeware/member-access` names one repo URL and one commit; builds
  run `GOWORK=off go build` in the resolved repo. Neither repo has submodules.
- `yoke/pkg/gomod` runs the `go` command (`gocmd.go`, `bootstrap.go`), so
  module resolution needs the provisioned Go toolchain.

## Stories

| Id | Story | Done when |
|---|---|---|
| V1 | One-file app | A one-file `hello` with fenced skill, lifecycle, features and contract expands to the §2 folder twice with identical bytes; the expansion passes `conform spec check`, its own `dag` steps, `conform cert` with 3 runs and no noise, and `conform mutate` with every mutant killed. No change to `conform` or the engine. |
| V2 | Multi-repo surface from `module@version` | One surface whose implementation spans two repos is resolved with the module tooling (no git clone, no sibling checkout), built with `GOWORK=off`, and passes its contract from a folder standing alone. Recorded: what `go install pkg@version` does when the module has `replace` lines. |
| V3 | Sources | A one-file app with a `~~~gomod` fence resolves a pinned module; recorded as measured: file modes in the module cache, and what `go mod tidy` does to a require nothing imports. |
| V4 | Spec changes | Each generic change is written into `docs/shapeware-spec-v0.md`, tied to V1 or V2. The rest is listed as not in MVP. |

Order: V1, then V3 (same file), V2 on a gate host, V4 last.

## Venues

- V1 and V3 run a script and the judge on a tiny app: a development machine is
  enough. No Go build of a product.
- V2 compiles a Go program: gate host only, under a claim, never the dev box.

## Not in MVP

- A candidate that edits two repos (§4.3c pin lines and its four open questions).
- One registration source for command, skill and app records.
- A `repo` or `project` fleet record.
- Converting the existing examples (todo `ceefd8477e5a`).
- Teaching `conform` to read the one file directly; the expansion is the bridge.
- Files that Sprint 749 is moving (fleet record files, `custom/` adapters).

## Risks

- **The expansion drifts from the file.** Mitigation: it is a pure function of
  the file's bytes, checked by expanding twice.
- **Ceremony.** If a one-file app needs more boilerplate than its code, the
  finding is a missing default, recorded in V4, not a second workflow.
- **Sprint 749 overlap.** This sprint adds one example folder and edits one
  umbrella doc; it touches no file 749 is moving.
