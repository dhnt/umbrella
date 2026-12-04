---
id: 9bcb748f57e5
kind: bug
title: 'B16: a skill-script with a Go fence must run from the installed binary: the embedded mirror lacks its module file (bashy apps fails outside a source checkout)'
seq: 3528
status: done
priority: p0
created: 2026-12-03T23:44:15.298923Z
assignee: codex-gpt6.2-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T00:25:40.880895Z
closed_by: claude-fable5.2
---

Found by the gateway acceptance run on the gate host (2026-12-03, bashy main 625a75c6): apps_host_list failed with 'apps.bsh: polyglot: Go source fence requires a nearest go.mod (or a ~~~gomod fence in the unit)'. Reproduced on the dev box: copy examples/apps/apps.bsh alone into an empty directory with a scratch home and run 'bashy ./apps.bsh list --json': same error. Root cause (product defect): the embedded mirror (internal/agentos/adapterembed, sync.go) carries only the .bsh file, while the skill's Go fence needs the module file that sits beside it in the source tree. So bashy apps works from a source checkout and fails from an installed binary or any staged adapters root. examples/toolbox has the same layout (Go fence, go.mod beside it): verify whether bashy toolbox has the same defect from the embedded mirror and say so.

Fix, smallest robust form; verify the mechanism before choosing:
1. A skill-script with a Go fence must run from the embedded mirror with no source tree: either the mirror carries go.mod and go.sum beside each .bsh that has a Go fence (sync.go, the embed directive, and whatever materializes the adapters root must all include them), or the unit carries its module as a gomod fence (see sh polyglot and examples/manifests/gomod). Pick the one that keeps a single source of truth and say why. The dependency versions stay pinned; first use must not need more network than the fence's own declared dependencies.
2. examples/apps/go.mod grew from one requirement (yaml) to about ninety lines in the last fix, because testdata/engine_test.go imports yoke pkg/ask and pkg/fleet to drive the real remote-approval path. That now becomes a first-use download for every person. Restore the module to its runtime dependencies only. Keep the real-path approval test, but move it where yoke is already a dependency (bashy internal/agentos, driving the embedded script through fake doors) or into its own nested test module; it must still feed the real gated answer's approval_id and digest through ask.ApplyRemote and see one registration and a refused changed tool.
3. A regression test that fails on today's main: materialize the embedded mirror into an empty directory with a scratch home and no source tree, and run each Go-fence skill there (apps list --json; toolbox with its cheapest read verb): exit 0 and valid JSON. Add a guard that every mirrored .bsh containing a Go fence has what it needs to build beside it or in it.
4. If the release packaging or the adapter cache (BASHY_ADAPTERS_ROOT, BASHY_ADAPTER_CACHE) needs a matching change, make it in bashy; if the hosted fleet harness needs to copy an extra file, say exactly which, and do not edit the hosted repository.

Verification: the new regression test, red on origin/main and green on your branch (show both); the examples/apps and examples/toolbox module tests; the moved approval test. Report what was not verified, in particular Windows.

Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Containers, if any are needed: the bashy base image, never alpine. In the bashy submodule of your run workspace, branch s781/b16-fence-module from the current origin/main; regenerate the embedded mirror (cd internal/agentos/adapterembed && GOWORK=off go run ./sync.go); push the branch yourself; no pin bumps; no side clones; targeted tests only (never the whole agentos package).
