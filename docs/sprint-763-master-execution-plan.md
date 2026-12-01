# Sprint 763 master execution plan

Mixed Bash# typed expressions produce their Go value or a positioned refusal. Deliver S1, S2, then S3. The linked stories carry the full acceptance criteria, including six S1 reproducers and seven S3 cases.

## Baseline

Fetch current heads for the product engine `bash`, `bashy`, `bashsharp`, and `bashsharp-tests`, check sibling dependency and umbrella pin drift, and record the exact candidate revisions. Replay the story probes against a current build. Record observed stdout, stderr, exit status, and root cause on each story before changing code. Measure interpreted and lowered routes on the claimed Linux gate host using equivalent Go expressions as the value oracle where applicable. Keep existing passes as controls.

The Linux amd64 baseline used Go 1.27.4, Bashy `48a29d8a6d76`, engine `5c52281f7136`, Bash# `4e6f132f11c1`, and fixtures `8b5b2152b485`. Standalone Bashy build SHA-256 was `fd6dc5b3eb1809abdaa08ad6e36adfe46fab25dc6cb2eddcee0f7fdecd459798`. Go delta passed 26/26. The sealed Classic gate passed 86/86 in each mode with zero skips and timeouts. Both modes used the same sorted fixture names, SHA-256 `ef314b731bf8400b5e1edd1bac0cea8d168869c2beee0120eeb208ee4d5003a9`.

The baseline transpiler emits Go that imports the Bash engine, while its generated standalone manifest points to the Bash# module at the engine revision. Preserve that failed standalone build receipt and measure emitted Go separately with an explicit requirement on the exact engine revision.

## Delivery order

1. **S1 (`cc701b1d76dd`, P0).** Repair the typed evaluation boundary in `bash` for selectors, out-of-range indexes, method bodies, unspaced literal arguments, integer division, and unknown or failed callees. Give each repro a fixture proving a correct value or a positioned nonzero failure. Classify the observed shell assignment into a typed binding before deciding if it belongs to this repair. Replace the existing M12 wrong-result expectation. Preserve ordinary shell `return N` and continuation after a failed typed statement without `set -e`.
2. **S2 (`4ce3d9cdfca1`, P1).** Use the product mixed-script `--check` path and reuse existing positioned AST checks where applicable. Independently reject an invalid typed initializer, wrong argument type, and undefined name in a typed function body. Assert line and column, nonzero status, and zero execution using side-effect controls. Preserve shell-only checking and runtime continuation. Record the verified S1/S2 candidate and evidence on this sprint. Sprint 761 closed K2 and K5 after the owner changed its scope.
3. **S3 (`65e0387dd6c6`, P2).** Support range in typed functions, union constraints, a multi-result return containing a call, spaced composite literal arguments, command substitution inside a call argument, top-level conversion expressions, and binary expressions in typed `var` initializers. Add positive fixtures for all seven and positioned refusals for malformed variants. Update M10/M11 and add five Go delta rows. Preserve the M09 refusal and workaround.

## Verification and release

Update the Go delta TSV, regenerate its Markdown with `go generate ./godelta`, and keep the fixtures in sync for each story. Run focused checks at each boundary. Use the existing Go delta runner for status, exact expected stdout, and diagnostic text. Assert positions and no execution in focused CLI checks. Integrate producer commits before consumer pins and umbrella gitlinks, with the required story trailers.

Freeze one integrated candidate on the Linux gate host. Record source revisions, binary identity, toolchain, and raw fixture results. Require the Go delta gate and Classic 86/86 with Bash# off and on, matching by fixture name with zero skips and timeouts. Preserve separate interpreter and lowered results. Accept the stories from verified evidence and close after checking integration and pin drift. Follow the product release runbook for any tag or publication. Official v1.0.0 requires POSIX certification and explicit operator release approval.

## S1 verification

The tested candidate used engine `380c765397ae`, Bash# `6cbac8c28063`, fixtures `59d200574a1c`, and Bashy `8c721d759901`. Linux amd64 Go 1.27.4 built Bashy with SHA-256 `0db4c9909b76395a550b339fb557e9c16bd7faf15f8679bf3c475ca492ea43a9`. Go delta passed 32/32. The sealed Classic gate passed 86/86 in each Bash# mode against the corresponding baseline fixture inventory, with no skips or timeouts.

The malformed slice argument probe produced a positioned diagnostic, left the result unset, and carried status 2 into the next shell statement. Its callee did not run. The separate lowered run produced `k=7` for the selector, `k=14` for the method, and four integer division results of `3`. It refused the unresolved callee, retained the native out-of-range panic, and retained the existing nil-slice static refusal for the indexed literal probe. Lowered builds used the explicit tested engine dependency because of the baseline standalone manifest defect.

Bashy main received a concurrent KB documentation commit during verification. The integrated build at `13b22402584b` was rebuilt and reran Go delta 32/32 and both sealed Classic modes at 86/86 with the same fixture names. Binary SHA-256 was `4b39d127b96aa6d27679b76964a72d4add265af1495971249f16a1891a65e6b5`. The umbrella pins are published at `a7adbee395c2`. Native Git applied the graded pins because the managed merge adapter does not support gitlinks.

S2 and S3 implementation can overlap on this accepted S1 base. S2 lands first. S3 rebases its engine and fixtures on S2 before the final integrated gate.
