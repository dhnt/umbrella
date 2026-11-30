---
id: 00e0e742fb88
kind: bug
title: 'W2: on Windows, a script found through PATH is not found in a pipeline stage'
seq: 3362
status: done
priority: p1
labels:
    - windows
created: 2026-11-30T09:46:35.49913Z
assignee: claude-fable5.2
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T17:59:42.609856Z
closed_by: claude-opus5.5
---

DECISION (conductor, owner delegated, 2026-11-30): keep the frozen engine (bash module) and the Bash# CLI (bashsharp/cli) unchanged. Fix at the boundary bashy owns: in cmd/bashy, before cli.Main() (cmd/bashy/main.go:95), on Windows only, re-spell an inherited Path variable as PATH in the process environment (take the value of the first case-insensitive match, unset that spelling, set PATH), so the engine sees PATH and every pipeline stage and & job resolves commands. Put the logic in a small pure function over an env slice with an injected goos, called from a windows build-tagged file; unit tests: Windows-style env with Path=... becomes exactly one PATH=...; an env already spelled PATH is unchanged; non-windows goos is unchanged. Verify: GOWORK=off go test ./cmd/bashy/ -run <your test names> (focused, no full suite). The conductor confirms on the Windows host with a rebuilt candidate (s756hi | cat prints hi; toolbox T-17). Also file a backlog todo (no sprint, --sprint 0) for the engine: expand.ListEnviron.Each does not upper-case names on case-insensitive systems as its doc says (bash/interp/vars.go:27 newOverlayEnviron copies them case-sensitively).

Found 2026-11-30 by the Sprint 756 conductor (A1, Windows test host, candidate bashy built from 9a2415b7, toolbox T-17). With an extensionless sh script s756hi in a PATH folder: bashy -c 's756hi' prints hi, but bashy -c 's756hi | cat' says 'bashy: line 1: s756hi: command not found'. Same for the toolbox launcher. Expected: a pipeline stage resolves commands exactly as a plain command does. Task: (1) root-cause it: find the layer that resolves a plain command (bashy's own exec/lookup handler) and the one a pipeline stage uses on Windows, and why they differ; record the cause on this story. (2) If the defect is in bashy's own command layer (internal/agentos or yoke), fix it there with a regression test that runs on every OS (inject the goos/lookup), keeping non-Windows behaviour identical. (3) If the cause is inside the frozen shell interpreter (the bash engine module) or coreutils, do NOT patch it: stop, record the cause, and report on conductor.756. Owner go-ahead for a core change in bashy's own layer was delegated to the conductor for this bug only. Verify: the focused package tests on this machine (no full suites); the conductor reruns the toolbox contract on Windows. Commit in bashy, trailers Sprint: #756, Story: #<seq>, Story-ID: <id>, Agent: <binding>.

## Root cause (2026-11-30) — product defect in the frozen engine; NOT patched (task rule 3)

Classification: product defect, engine module `bash` (pin 5c52281), env-name
case handling. Not in `internal/agentos`, yoke or coreutils. No fix committed.

Both a plain command and a pipeline stage use the SAME resolver: the engine's
`DefaultExecHandler` -> `LookPathDir(dir, hc.Env, name)` (`bash/interp/handler.go:273`).
bashy's own exec ring (`internal/agentos` WireExec middlewares) passes an
unknown name through untouched in both cases. What differs is the ENVIRONMENT
the lookup reads `PATH` from:

1. On Windows the process environment spells the variable `Path`. It reaches
   the runner through `expand.ListEnviron` (`bash/expand/environ.go:481`),
   whose `Get` is case-insensitive (`:542`) but whose `Each` yields the names
   as spelled. Its doc comment, and the comment on `overlayEnviron.normalize`
   (`bash/interp/vars.go:156`), both say the names arrive upper-cased; the
   code never upper-cases them.
2. Top-level runner and a `( )` / `$( )` / last-pipeline-stage subshell keep
   that list as the overlay's PARENT, so `Get("PATH")` falls through to the
   case-insensitive list and finds `Path`. Plain command: found.
3. Every non-last pipeline stage (`r.subshell(true)`, `bash/interp/runner.go:6898`)
   and every `&` job gets a BACKGROUND env: `newOverlayEnviron(parent, true)`
   (`bash/interp/vars.go:27`) copies the parent by `Each` into a case-sensitive
   map with no parent. The key is `Path`; `Get("PATH")` misses; PATH is empty;
   only the cwd is searched -> `command not found` (127).

Nothing here is specific to scripts or extensions: any PATH-resolved external
in a non-last stage or a `&` job fails when the inherited name is not spelled
`PATH` and the script has not assigned PATH itself. In-process applets are
unaffected, which is why it went unseen.

Evidence (fresh, dev box, engine at pin 5c52281, scratch test not committed):
a runner whose Env has case-insensitive `Get` and the single name `Path`,
PATH holding a folder with executable `s756hi`:

    PATH  s756hi          -> hi        Path  s756hi          -> hi
    PATH  s756hi | cat    -> hi        Path  s756hi | cat    -> not found
    PATH  cat x | s756hi  -> hi        Path  cat x | s756hi  -> cat not found, then hi
    PATH  (s756hi)        -> hi        Path  (s756hi)        -> hi
    PATH  s756hi & wait   -> hi        Path  s756hi & wait   -> not found
    PATH  echo $(s756hi)  -> hi        Path  echo $(s756hi)  -> hi

Not yet confirmed on the Windows host itself. One-line confirmation there:
`bashy -c 'export PATH="$PATH"; s756hi | cat'` must print hi (the assignment
creates a `PATH` key in the overlay, which the background copy carries).

Where a fix lives (owner decision; none is in agentos/yoke):
- engine: `expand.ListEnviron` upper-cases names when case-insensitive, as
  its doc already promises (one place, fixes every embedder); or
- the CLI boundary: `bashsharp/cli` `shellStartupEnv` (windows) re-spells the
  inherited `Path` as `PATH` before `ListEnviron`.
Regression test for either runs on every OS with the shape above.

Interim workaround for the toolbox contract on Windows: `export PATH="$PATH"`
before the pipeline, or launch bashy with the variable spelled `PATH`.
