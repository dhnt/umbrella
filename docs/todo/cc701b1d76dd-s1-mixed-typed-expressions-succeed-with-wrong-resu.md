---
id: cc701b1d76dd
kind: bug
title: S1 Mixed typed expressions succeed with wrong results
seq: 3376
status: done
priority: p0
labels:
    - bashsharp
created: 2026-11-30T19:35:15.340764Z
assignee: claude-sonnet5.5
sprint: 763
sprint_id: 288c42d1-18e0-5939-a2fd-6adb6ee3db6c
sprint_title: 'Bash# mixed mode: correct value or refusal, never source text'
closed: 2026-12-01T00:45:25.620881Z
closed_by: codex-gpt6.2-sol
---

## Outcome
A typed expression in a mixed script yields its Go value or a positioned refusal with non-zero status. It never succeeds with source text or a wrong number.

## Reproducers (each exited 0)
1. Selector (M12, documented defect): `type Job struct { ID int }` / `func key(j Job) int { return j.ID }` / `j := Job{ID: 7}` / `k := key(j)` prints `k=j.ID`; expected 7.
2. Out-of-range index: `func f() int {` / `a := []int{1, 2}` / `return a[3]` / `}` / `r := f()` prints `r=a[3] status=0`; expected an index-out-of-range failure. The same code in a package-led unit panics correctly.
3. Method body: `func (j Job) Key() int {` / `return j.ID * 2` / `}` / `k := j.Key()` prints `return: too many arguments` and an empty k; expected 14.
4. Unspaced composite literal as an argument: `sum([]int{1,2,3})` where sum adds its slice prints 1001 with a range loop body and 233 with an indexed loop body; expected 6. Bound first (`xs := []int{1,2,3}`) the literal projects correctly as [1,2,3].
5. Integer division: `c := 7 / 2` prints `7/2`; `func q() int { return 7 / 2 }` returns `7/2`; `func d(a int, b int) int { return a / b }` with `d(7, 2)` returns `7/2`; `var x int = 7` then `s := x / 2` fails with BASHPP-EEXPR-CONVERT "cannot convert Float to int". Expected 3 in every case; a package-led unit prints `3 3 3.5` for `7/2, x/2, 7.0/2`. `+`, `*` and `%` gave correct results.
6. Unknown or failed callee: `r := nosuch(3)` binds the text `nosuch(3)` with status 0. The same happens after a declaration is refused: a non-exhaustive enum switch reports BASHPP-EENUM-NONEXHAUSTIVE, then `n := name(Blue)` binds the text `name(Blue)` with status 0.

Also observed, to classify at root-cause time (defect or intended boundary rule): after `var n int = 5`, the shell assignment `n=hello` succeeds with status 0 and the typed binding then holds a string; the failure appears only at the next typed use.

## Acceptance
- One fixture per reproducer; each prints the Go value or a positioned refusal and non-zero status.
- M12 fixture (currently expecting k=j.ID) and the Go delta table regenerated from source.
- Ordinary shell `return N` behaviour and Classic 86/86 in both gate modes preserved, compared by fixture name.

Supersedes Sprint 610 S2 (bc046b6bf7fc).

Probe build: installed bashy dev 345f01d (2026-11-27), 150 commits behind bashy HEAD at filing. Probes ran as `bashy --bashsharp -c`.
Code inspected: Bash# docs, the delta grammar (sh/grammar) and Go delta table, plus runtime probes only. The evaluator source in sh/interp was NOT read.
First step: reproduce on current heads and record the root cause on this story before any fix. The cause may be one fallback path or several.
Change lands in the product engine (bash, the module pinned by Bashy), fixtures in bashsharp-tests/tests/go-delta, table in bashsharp/godelta/go-delta.tsv.



## Final S1 integration over concurrent Bashy documentation

All S1 code and fixtures passed the exact Linux gate and independent grade in Weave 51. Production source is already published at engine 380c765397ae97a7105049421b3721f2bcd04271, Bash# 6cbac8c280635a1c4f0859f35fac48371d5b02e5, and fixtures 59d200574a1c17667f0316e595d9a02f505af997. Do not edit code, tests or those three modules. Fetch exact main refs into your submodules and check out those commits for the umbrella gitlinks.

Bashy main advanced with Sprint 762 KB documentation b9677d72 during the Linux gate. Fetch its latest canonical origin/main, check out that current base, and cherry-pick the published S1 pin-only Bashy commit 8c721d7599017cc04c8fd82cddad0887a2ebad17 onto it. Keep its authored provenance and both histories. Verify GOWORK=off resolves the exact proposed engine/Bash# versions. Push only the resulting Bashy commit to topic s763-s1-bashy-rebase, then commit the exact four gitlinks in the fresh umbrella Weave workspace and report the new Bashy and root SHAs. Write an explicit Agent trailer with your actual BASHY_AGENT alongside Sprint/Story/Story-ID on the umbrella commit. Leave main, tags and deployment for the conductor. The conductor runs the final Linux gate.
