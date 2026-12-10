# Sprint 836: Bash# manifest fence

Owner go, 2026-12-10: fix the defect found while building examples/freehand
(Sprint 834), before the next licensed POSIX run so the engine does not
change after it. Todo `b9e5d7ea`.

## Goal

A manifest fence call (`~~~pyproject as py`, cargo, gomod, cmake, makefile,
package) behaves like a command.

## Stories

The fence story is in the engine bashy builds against, the `bash` repository
(polyglot, lower, the Bash# interpreter path). A second story, the
`bashy serve --help` defect (todo `76350fae`), is in bashy.

Written and expected, with a fence aliased `fh`:

1. `fh.run("tool", "--version")` as a statement: today "package fh is not
   imported"; expected: it runs.
2. `fh.run("python", "${args[@]}")`: today the elements are joined into
   one argument; expected: one argument per element.
3. A call whose result is not captured: today stdout and stderr are held
   until the tool exits; expected: they pass through as produced. A
   captured call (`out := fh.run(...)`) keeps returning stdout.
4. A tool that exits non-zero: today the script ends with "foreign call
   failed"; expected: the status is in `$?` for a statement call (so
   `set -e`, `||` and `if` work), and the existing error value for a
   two-value assignment.

## Acceptance

One test per item with a stub processor (no network, no real toolchain),
plus the existing polyglot and lower tests green. Then examples/freehand in
bashy drops its workaround in a follow-up commit by the conductor.

## Rules

- Bash# paths only. No change to POSIX or Bash 5.3 behaviour: the classic
  shell must not see a difference, and nothing outside the fence call path
  is touched. Record the root cause of each item before changing it.
- Targeted tests only on the dev box (`go test ./polyglot/... ./lower/...`
  and the interpreter tests that cover fence calls).
- Lands on sh main; the pin bump into bashy follows the pin rules and the
  release manager's timing.

## Record, 2026-12-10

- **Conductor error, with its cause.** The fence story was first dispatched
  to the `sh` repository. The engine was relocated from `sh` to `bash`, and
  bashy main requires `bash`; this was not checked against bashy's go.mod
  before dispatch (the umbrella layout text still calls `sh` the engine).
  Found when a bashy built with the candidate still showed the defect. The
  work in `sh` (branch `review/s836-fence`, tests green, no new failure
  against its base on the gate host: the same 97 venue failures by name) is
  kept as reference only and is not merged. The story was redone from the
  current head of `bash`, because the patch does not apply there.
- **`bashy serve --help`:** delivered on bashy main `288fc7eb`.
- **Fence story delivered** on the engine's main branch, `bash` `4c21dd2`.
  Verified on the gate host: the same 7 failing tests by name on main and on
  the candidate; the four new tests and the import-layering test pass; a
  bashy built against the candidate runs the real script in all four
  shapes; a classic script gives identical output on base and candidate.
  bashy's pin to the engine is not bumped yet.
- **New defect found by that check:** `bashy uv` loses the tool's exit
  status (todo `6f55ce87`), so a failing tool still reports 1 through the
  fence.
- **Second conductor error.** Worker briefs told workers to run targeted
  tests on the dev box, against the owner's rule of 2026-12-10 (no tests
  there; a watchdog kills them). Corrected: briefs now allow vet and build
  only, and the conductor runs tests on the gate host.
