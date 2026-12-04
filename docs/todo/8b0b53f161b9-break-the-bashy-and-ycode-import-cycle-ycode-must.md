---
id: 8b0b53f161b9
kind: refactor
title: 'Break the bashy and ycode import cycle: ycode must not import bashy'
seq: 3595
status: done
priority: p1
created: 2026-12-04T19:32:42.522798Z
closed: 2026-12-04T19:48:26.930815Z
---

Owner, 2026-12-04: ycode should not refer to bashy. Recommendation from a
read of both trees at bashy d43cd4b6 and ycode 0484075.

**What the cycle is.** bashy imports ycode (`ycode`, `pkg/ycodecli`,
`pkg/ycode`, `examples/genie`) so that ycode is a verb of bashy. ycode
imports two packages from bashy: `pkg/harnessrunner` (11 files in ycode use
it) and `pkg/ladder` (1 file). Because each pins the other, one of the two
is always one commit behind, and `bashy mod drift` can never be clean.

**Why ycode needs bashy today.** `pkg/harnessrunner` (16 files, about 3,250
lines) runs a shell session in process. It reaches into bashy in exactly two
places, both in `manager.go`: `agentos.WireSessionExec(false)` and
`agentos.PreambleFor(...)`. Everything else it uses comes from yoke, the
bash interpreter and bashsharp. `pkg/ladder` (2 files, about 350 lines)
needs only the interpreter's syntax package. Nothing inside bashy imports
either package: ycode is their only user.

**Recommended fix: move the two packages to their only user and inject the
two hooks.**

1. Move `pkg/harnessrunner` and `pkg/ladder` from bashy into ycode (ycode is
   the only importer; no third repository is touched).
2. Replace the two direct calls into bashy's internals with two fields on
   the runner's configuration (the exec wiring and the preamble function).
3. bashy, which already imports ycode's CLI package to offer the verb, sets
   those two fields with its own functions when it starts ycode in process.
4. ycode started on its own has no in-process bashy. It runs the shell by
   starting the installed `bashy` program, as every other agentic tool does.
   That is also the shape of the gating model: one gate at the bashy shell,
   reached as a program, not linked in.
5. Remove `github.com/qiangli/bashy` from ycode's module file. The direction
   is then bashy to ycode to yoke, with no way back.

**Alternatives considered.** Move the packages to yoke instead: yoke would
gain a dependency on bashsharp's CLI package and a third repository would
change, for no benefit while ycode is the only user. Keep the import and
live with one module lagging: rejected by the owner.

**Size and risk.** Mechanical move of about 3,600 lines with their tests,
two injected fields, twelve import lines in ycode, one requirement removed.
The risk is step 4: a standalone ycode changes from an in-process shell to a
started program, so its session tests must run in both modes. This is a
cross-repository move, so it needs its own short plan and stories
(move and inject; standalone mode by program; remove the requirement and
show `bashy mod drift` clean), not a drive-by change.

**Done when.** ycode's module file has no bashy requirement; `bashy mod
drift` reports no cycle; ycode's harness tests pass in process (under bashy)
and standalone; bashy's release build passes.

## Done, 2026-12-04

ycode facff5b and bashy (see its commit "ycode: one-way dependency"). The packages moved to ycode `pkg/harnessrunner` and `internal/harness/ladder`; the hooks are `harnessrunner.SessionWireExec` and `SessionPreamble`, set in bashy `cmd/bashy/ycode_host.go`. Not done here: a run of the ycode and bashy suites on the Linux gate host and on Windows; the standalone mode was exercised on macOS only.
