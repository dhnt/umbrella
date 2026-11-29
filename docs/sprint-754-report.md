# Sprint 754 report: one shaping workflow (validation)

Sprint UUID: `3eb18571-f8ea-5e1d-9113-328c469005cf`. Run 2026-11-29 by the manager seat `claude-fable5.2`. Plan: `sprint-754-master-execution-plan.md`.

## Result

The claim holds on both cases. A one-file Bash# app and a surface built from two repositories were each taken to a passing contract, a clean three-run cert and a full mutation kill with the same judge and the same lifecycle steps. Nothing in `conform` or the engine changed.

| Story | Case | Contract | Cert (3 runs) | Mutation | Venue |
|---|---|---|---|---|---|
| V1 | one-file `hello` (bashy `examples/shapeware/one-file/`) | 4 of 4 | PASS, no noisy assertion | 8 of 8 | development machine (a script and the judge; no build) |
| V2 | `bsh-run`: `github.com/bashsharp/bashsharp@v0.0.0-20261128190146-b379d8d92232`, engine in module `github.com/qiangli/bash` | 3 of 3 | PASS, no noisy assertion | 6 of 6 | gate lane 2 on the Windows test host, Go 1.27.4, under a claim |

## What each story measured

**V1, one file.** The spec's hello example as one file with four fences (skill, lifecycle, features, contract). Expanding it twice gives identical bytes; `conform spec check` reports nothing; `dag` source, build and test pass in the expansion. `selftest.sh` repeats all six checks. Delivered in bashy `5e979758`.

**V2, module version as the address.** From a folder with no checkout around it:
- `go mod download -json MODULE@VERSION` resolved the implementation with no git clone. The copy is read-only and has no `.git`.
- `GOWORK=off go build` inside that read-only directory worked.
- `go install PKG@VERSION` was refused because the module's `go.mod` has `replace` lines. The same command worked for `conform`, which has none.
- That the engine comes from a second repository was read from `go list -deps` at the same commit (`github.com/qiangli/bash v0.0.0-20261122134408-5c52281f7136`), not from the built binary: the lane log kept only the main module line.

**V3, sources.**
- A file that is executable upstream reads `-r--r--r--` in the module cache (`golang.org/x/sys@v0.50.0`, `unix/mkall.sh`; its upstream mode is from memory, not re-checked).
- `go mod tidy` removed a require that nothing imported, and kept it once a `pkg.go` blank-imported a package of the dependency.
- `go mod download` and `go list -m -f '{{.Dir}}'` worked with the require alone.
- The `~~~gomod` fence offers `tidy`, `build`, `vet`, `test` and `run`; calling any other verb fails with "unknown function".

**V4, spec.** `shapeware-spec-v0.md` gained §2a (the one-file form and the pinned-only source rule), the module-version address in §4.3a, the `go.mod` default in §11, and the changed "not in MVP" line in §16. `conform spec check` still passes on the V1 expansion (the self-test).

## Gaps found (not in MVP; filed 2026-11-29 as Sprint 755, backlog, stories G1 to G7)

1. The `~~~gomod` fence has no verb to download a module or print its directory, so a script that is not Go cannot reach a pinned dependency through the fence.
2. `features` and `contract` are not built-in fence types; each one-file app carries a three-line text runner.
3. The pinned-only source rule has no lint yet.
4. The expander and the generic acceptance checker are example files, not bashy verbs.
5. `go install PKG@VERSION` cannot build bashy, outpost or bashsharp (they have `replace` lines); the working route is download, then build in the module directory.
6. A module copy has no git history, so a candidate still needs a clone. A change that edits two repositories remains the pin-line proposal (§4.3c) with its four open questions.
7. Composition (an app made of one-file sub-apps) and an archive as a container are recorded in §2a as sizes of the same spec; neither was exercised.

## Observations outside the sprint

- On the gate lane, `bashy conform run` answered `unknown command "run" for "conform"` with the lane's bashy (`9db42aa8`), while the development machine's bashy runs it. V2 used the standalone `conform` 0.1.1 built on the lane. Not investigated.
- A `dag.md` step that runs `chmod` reports that it needs the `priv` effect; the one-file example declares it.

## Evidence

Kept on the conductor's machine under the bashy evidence folder for `s754`: the lane script, the lane log and the V1 cert record. The umbrella pin for bashy was not moved by this sprint.
