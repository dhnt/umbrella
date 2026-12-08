---
id: ec13f74dddb3
kind: bug
title: 'coreutils crossvet red at HEAD: posix_manifest_test fails (alias: shell routing evidence is unavailable or unfocused)'
seq: 3850
status: done
priority: p1
labels:
    - release
    - posix
created: 2026-12-08T17:13:48.707687Z
closed: 2026-12-08T17:46:29.010662Z
---

2026-12-08, dev box, coreutils abfd1572 clean worktree: 'py -m unittest scripts/posix_manifest_test.py' => FAILED (failures=31, errors=8); first error 'alias: shell routing evidence is unavailable or unfocused' (scripts/posix_manifest.py:698). The manifest points at shell-routing evidence in the sibling bashy repo that no longer resolves. crossvet stops there (set -e), so its cross-OS go vet never runs. The umbrella hooks path does not run crossvet on push, so this went unnoticed. Root cause first: which bashy evidence path or test ID moved, and since which bashy commit.

Root cause (test evidence drift): dev-box ManifestValidationTest.test_canonical_manifest_and_generated_document fails first on alias (31 failures, 8 errors). Git pickaxe and the parent/child boundary identify bashy 9a6d5824: the CLI moved to BashSharp, deleting internal/cli/{profile_b_routing_test.go,main_test.go,profile_b_sh_entrypoint_unix_test.go}. All 24 named tests still exist with identical IDs under BashSharp cli/ at bd42f054. Checking with the pre-move files exposed the next blocker: coreutils 19b6077d replaced the ps -x rejection test when it added the BSD/procps extension, leaving the ledger stale.


Fixed 2026-12-08, coreutils 8396787d. Root cause: bashy 9a6d5824 moved the CLI and its tests to bashsharp (cli/); the POSIX manifest still named the removed bashy internal/cli test files; the ps -x row named the test replaced in 19b6077d. scripts/crossvet.sh passes end to end (windows linux darwin js/wasm wasip1/wasm aix).
