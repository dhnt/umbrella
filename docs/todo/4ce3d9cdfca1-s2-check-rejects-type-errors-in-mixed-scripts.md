---
id: 4ce3d9cdfca1
kind: enhancement
title: S2 --check rejects type errors in mixed scripts
seq: 3377
status: done
priority: p1
labels:
    - bashsharp
created: 2026-11-30T19:35:15.652804Z
assignee: codex-gpt6.2-astra
sprint: 763
sprint_id: 288c42d1-18e0-5939-a2fd-6adb6ee3db6c
sprint_title: 'Bash# mixed mode: correct value or refusal, never source text'
closed: 2026-12-01T01:25:34.601243Z
closed_by: codex-gpt6.2-sol
---

## Outcome
`bashy --bashsharp --check` reports type errors in mixed scripts before anything runs.

## Reproducer
`bashy --bashsharp --check -c` on a script holding `var n int = "hello"`, `func add(a int, b int) int { return a + b }` with `r := add("x", 2)`, and `func g() int { return y + 1 }` (y undefined) exits 0 with no output. At run time the first two print BASHPP-EASSIGN-TYPE and a parameter diagnostic; a package-led unit rejects the same declaration with file:line:col before running.

## Acceptance
- The three cases exit non-zero under --check with line and column; nothing is executed.
- Runtime defaults are unchanged: without `set -e` a failing typed statement still sets $? and the script continues (shell failure default, kept on purpose).
- A script with no typed constructs checks exactly as before.

Narrow slice of Sprint 610 S3/S4 (1915e8fd337b, e6fec3f6ecb7).

Probe build: installed bashy dev 345f01d (2026-11-27), 150 commits behind bashy HEAD at filing. Probes ran as `bashy --bashsharp -c`.
Code inspected: Bash# docs, the delta grammar (sh/grammar) and Go delta table, plus runtime probes only. The evaluator source in sh/interp was NOT read.
First step: reproduce on current heads and record the root cause on this story before any fix. The cause may be one fallback path or several.
Change lands in the product engine (bash, the module pinned by Bashy), fixtures in bashsharp-tests/tests/go-delta, table in bashsharp/godelta/go-delta.tsv.

## Pinned Linux baseline and implementation brief

The product route is `bashsharp/transpile.checkShell` → the Bash# parser → `lower.CheckBashSharp`. At engine 5c52281 with Bashy 48a29d8a, the three independent mixed `--check` probes exited 0 with no diagnostics and no side-effect files. On those same parsed ASTs, `CheckBashSharp` returned nil for all. `CheckProfile` already returns a positioned BASHPP-EASSIGN-TYPE for the initializer. `lower.Compile` additionally diagnoses the wrong argument (LOWER-ETYPE) and undefined typed expression name (LOWER-EUNDEFINED). Shell-only control passed every route. Reuse applicable static checks without imposing lowering-only requirements on accepted interpreted scripts or running any source.

Use the current pinned engine delivered by S1 and preserve its Go delta rows. Prove all three cases independently through the real product flag, including line and column, nonzero status, and absence of side-effect files, and keep the shell-only and runtime continuation controls. Update the Go delta fixtures and regenerate the table evidence with the existing runner where it fits. Use focused tests and report exact results. Commit submodules and pin them at the umbrella. Write the actual assigned BASHY_AGENT in an Agent trailer on every delivery commit, alongside the Sprint/Story/Story-ID trailers. Coordinate any module topic refs with the conductor, keeping main and tags untouched.

## Complete the candidate in one assignment

Keep code and test changes within this story. Give every delivery commit the exact Sprint, Story and Story-ID trailers and write the actual BASHY_AGENT as an explicit Agent trailer. After your focused checks pass, push only story topic refs named s763-s2-bash, s763-s2-bashsharp, s763-s2-bashsharp-tests and s763-s2-bashy for the modules you change. Producer commits go first. Update Bash# and Bashy go.mod and go.sum as needed to point at the exact new published sibling revisions. Verify GOWORK=off module resolution, leave unrelated requirements alone, and commit the exact changed gitlinks in your isolated umbrella branch. Keep the integration branches, tags, and deployment for the conductor. Report full source hashes and the focused gate evidence. The conductor will verify the exact pinned product on Linux.

S3 may be implementing its grammar/runtime changes in a separate workspace from the same accepted S1 base. S2 lands first. Reserve M24–M28 for S3. Use M29 and later IDs for any S2 Go delta rows so the final table can preserve both stories.

## Final narrow rework after Linux product gate

Import exact previous S2 commits from the public story topics (engine 97c06b8b4284e62ba3e6bf5208a14b786194a8e2, Bash# 66438a125b51d2ca885beb5fbce52b72e860ca3f, fixtures 653b7b45147e72615f6f3757f0d281011e3e278a, Bashy 8efd0ab1e4b40c5287c90e75b081122bafbd3003). Weave 56 is preserved. Continue from those original published topic commits and keep each next topic update fast-forward. Bashy topic includes current main d03f3d546ef7. The real Linux product already passed all 37 delta rows, six invalid check cases, shell-only, S1 typed controls and arithmetic binding.

One blocker remains: on a script with `func load() { eval "supplied=5"; }`, then `load()`, then `func g() int { return supplied + 1 }`, then `r := g()`, checking incorrectly refuses the name supplied. The same program checked and evaluated to 6 before S2. The current collector only treats eval's lexical function as dynamic, although shell assignment can escape. Make a conservative scoped correction for cross-function dynamic shell bindings, add this exact positive regression, and retain the three independent negative cases. Reuse existing machinery, avoid a new flow analysis, and report the new engine commit immediately after focused verification. The conductor publishes topics one at a time; obey the worker no-push contract. Then update local Bash#/Bashy pins to the exact updated topics and report each SHA for publication. Pin all four in your isolated umbrella commit. Preserve source authorship and include actual Agent and story trailers. No other edits.
