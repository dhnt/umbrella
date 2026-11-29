# Sprint 749 M1 — gate-1 review packet (prep only, not built)

> **Owner rulings 2026-11-29:** §2 and the `command-kinds` amendment are approved ahead (see [handoff-sprint-749.md](handoff-sprint-749.md) §9). The `core-contract` surface in §4 moved out of M1 to bashy todo `9c5f2bb8`. `self` stays out of the core.

Written 2026-11-29 by claude-sonnet5 (story `3e2c4ff166f0`, sprint #749, workspace
`umbrella#19`) under the operator's parallel-triage directive: gate-1 preparation
only, no implementation, no build, no test run on the dev box. Code inspected at
yoke `9a8cf9c7` and bashy `57155416` (the checked-out heads used for this review).
M0b (`99381938bc0b`, fleet record CRUD + resolver/registered exec into
`yoke/pkg/core`) is in progress in a sibling workspace (`umbrella#18`,
agy-gemini4-hydrogen) and is **not yet merged**; everything below is proposed
against M0a heads and must be re-diffed onto M0b's result before a candidate is
built. Plan of record: [sprint-749-minimal-core-plan.md](sprint-749-minimal-core-plan.md)
§M1; resume brief: [handoff-sprint-749.md](handoff-sprint-749.md) §5 "M1: the
five core verbs".

## 1. What M1 changes, mechanically

`CoreVerbs()` (`yoke/pkg/core/core.go:12`) goes from the locked 14-verb list to
5: `agent model tool commands help`. The other 10 (`skill self src git dag
inspect secret ask claim resource`) drop out of the core verb set. Nothing else
about them changes — no file moves, no behavior change, no new command. They
stay exactly as implemented today; only their `ClassOf` result changes.

### 1.1 Verified: what each dropped verb reclasses to

`src.ClassOf` (`yoke/pkg/src/class.go:86`) checks, in order: core-verb-or-builtin
→ POSIX/GNU/provider-front → atlas `OriginExternal` → else `skill`. I traced this
for all 10 dropped verbs against the live atlas (`yoke/pkg/atlas/atlas.go`):
every one of them is registered with `addVerb(name, …)`, and **no `addVerb` call
in the whole file sets `Entry.Origin`** (only `RegistryEntry`, used for
declarative managed-external CLIs like `gh`/`kubectl`, sets
`Origin: OriginExternal`). So `atlas.Lookup(v).Origin` is the zero value `""` for
every one of the 10, which never equals `atlas.OriginExternal`. **All 10 fall
through to `ClassSkill`** — matching the plan's "dropped verbs classify skill
(builtin optional) and stay linked" exactly, mechanically, with no code change
needed beyond shrinking `CoreVerbs()`.

One loose end: `yoke/pkg/src/class_test.go`'s `TestClassDerivation` carries the
comment `"git": ClassCore, "locked core verb beats managed-external origin"` —
implying `git`'s atlas origin is external today. It verifiably is not (see
above); the comment is stale prose, not a derivation that will actually fire.
Harmless, but the replacement test case (§2.2) should not repeat the claim.

### 1.2 Verified: `help` needs no `ClassOf` change, but is not atlas-visible

`help` is already a bash 5.3 builtin (`core.go`'s `bashBuiltins` map), so
`ClassOf("help")` is already `core` via the builtin branch, independent of
`CoreVerbs()` membership. Adding it to `CoreVerbs()` is correct for the
"5 core verbs" prose and for `core.IsCoreVerb("help")` as a direct call, but:

- `bashy help` (`internal/agentos/agentos.go:796`, `dispatchHelp`) is a
  **separate, hardcoded front-door interception** — not an `atlas.addVerb`
  entry, and not in any of `alwaysShimVerbs` / `directFrontDoorVerbs` /
  `agentModeShimVerbs` (`agentos.go:115-140`). `commandsCatalog()`'s `verbs`
  slice is built from exactly those lists plus the registry and the operator's
  ring, so **`help` is absent from it**; `commandsCatalog()`'s `core` slice
  (`tool.Names()`) doesn't carry it either.
- Net effect: `bashy commands help --json` today reports (and will keep
  reporting after M1) the **builtin** shadow — `dispatch_class: "builtin"`,
  `origin: "bash"` — never the front-door `dispatchHelp`. The introspection
  surface cannot currently distinguish "the `help` builtin" from "the `bashy
  help` verb"; they share a name and the builtin always wins the report.
- This does not break any existing or proposed ratchet (`TestCommandKindCoreVerbsMatchDoc`
  only checks `kind == util`, which holds either way — a builtin is always
  `util`). It is a documentation/introspection gap, not a test failure. Flagged
  as **open choice 1** below because the plan's core-contract surface (§4)
  wants to assert `help` behaviorally, and "which `help` are we asserting" is
  worth the owner's explicit answer before the surface is written.

## 2. Exact proposed diffs

All of these are small, mechanical, and independent of M0b's file moves (M0b
touches `types.go catalog.go write.go setpath.go overlay.go resolve.go
kind_records.go kind_verbs.go commands.go` plus `dagmake.go`/`registered.go`;
none of the files below are on that list). Still subject to a rebase onto
M0b's landed commit before a candidate is built.

### 2.1 `yoke/pkg/core/core.go`

```go
func CoreVerbs() []string {
	return []string{"agent", "model", "tool", "commands", "help"}
}
```
(Doc comment above it updated from "the agent-model-tool-skill identity plane
plus the supply-chain and coordination verbs" to name the Sprint 749 M1 record
instead of Sprint 458 M0.)

### 2.2 `yoke/pkg/src/class_test.go`

- `TestCoreVerbSetLocked`: `want` becomes the 5-item list; rename/re-comment
  from "the Sprint 458 M0 record" to "the Sprint 749 M1 record".
- `TestClassDerivation`: the four cases naming now-dropped verbs as `ClassCore`
  (`dag`, `git`, `src`, `resource`) become `ClassSkill`, with `why` text
  updated (drop "beats managed-external origin" for `git` — see §1.1). Add one
  case for `skill` itself (`{"skill", src.ClassSkill, "dropped from the core
  verb set in M1"}`) since it's both a dropped verb name and the class-value
  string, which is a reader trap worth pinning explicitly.
- `TestEveryAtlasCommandHasClass`: no change — it iterates `AtlasCommands()`
  and `CoreVerbs()` generically, self-adjusting to the new 5-item list.

### 2.3 `bashy/internal/agentos/atlas_views_test.go`

`TestAtlasViewInvariantClass`: `len(src.CoreVerbs()) != 14` → `!= 5`. The loop
below it (`for _, name := range src.CoreVerbs()`) needs no change — it already
iterates the live list.

### 2.4 `bashy/internal/agentos/commandkind_test.go`

No change needed. `TestCommandKindCoreVerbsMatchDoc` reads the doc block and
compares against `src.CoreVerbs()` dynamically; it will pass against the new
5-verb doc block (§2.5) with zero edits, which is exactly what the ratchet is
for. `TestCommandKindByClass`'s fixed example (`"commands": kindUtil // core
verb`) is still valid — `commands` stays a core verb.

### 2.5 `bashy/docs/commands-utils-tools.md`

The ` ```text core-verbs ``` ` block (line 54-56) becomes:
```text core-verbs
agent model tool commands help
```
The explanatory table (lines 58-67) collapses from 8 rows to naming only the
kept 4 verbs' reasons, plus a new row explaining where the 10 dropped verbs
now live:

| Verbs | Why they are built in |
|---|---|
| `agent` `model` `tool` | the blank fleet: noun CRUD is built in, the records are data |
| `commands` | the registry; every tool is a record here |
| `help` | reads its topics from registry and config data (M2); already a bash builtin too |

Add a line after the table: "`skill self src git dag inspect secret ask claim
resource` were core verbs through Sprint 748; Sprint 749 M1 reclasses them
`skill` (builtin optional) — unchanged behavior, still linked, just no longer
part of the immutable set." (Exact wording is the implementer's call; the
content obligation is to not leave the doc silently describing a smaller set
with no explanation of where the other 10 went, since a reader who remembers
the 14-verb era will otherwise read this as a regression.)

### 2.6 `bashy/docs/bashy-invariant-core.md`

Line 8 ("…the 14 verbs required to run and repair Bashy") → "…the 5 verbs
required to run and repair Bashy". Lines 13-14 (the literal 14-name sentence)
→ the 5-name sentence. No other changes; the class/protection prose below is
unaffected.

### 2.7 `yoke/pkg/src/source.go`

No functional change. `coreVerbSource` (line 32) is a flat lookup table keyed
by literal name, consulted directly by `Source()` — **not** iterated from
`CoreVerbs()`, so `src show git` keeps working unchanged after M1 (`git`
still resolves to `{"managed", "managed:git"}`, now just reported with class
`skill` instead of `core` via `Show()`'s separate `ClassOf(cmd)` call). Only
the doc comment at line 29 ("hand-maps the 14 locked core verbs") is stale
after M1 and should read "hand-maps the historical core/kept-linked verb set"
or similar — **open choice 2**: keep all 14 entries in the table (simplest,
correct, and matches "stay linked" — a dropped verb still needs a source
record) vs. splitting the map into "core" and "skill-but-still-curated"
sub-tables for clarity. I recommend keeping one table and just fixing the
comment; splitting it buys nothing since `Source()` doesn't branch on class.

### 2.8 `bashy/shapeware/command-kinds/` (recertify, not just amend)

- `CONTRACT.md` line 30 and the `SKILL.md` line 46: "the 14 core verbs" → "the
  5 core verbs". **No assertion (C-01..C-10, K-01..K-12, B-01) names a
  now-dropped verb as its example** — the fixture names are `cd shopt awd cat
  base64 jq posix-providers commands sprint nope-xyz`, and `commands` is kept.
  So the contract's *behavior* (every `console` block, every expected JSON)
  is unchanged by M1; only the prose definition of the core-verb set moves.
  This is the main cost-reduction finding of this packet: recertifying
  `command-kinds` for M1 is a prose-only contract edit, not a rewritten
  assertion set.
- `SKILL.md` metadata: bump `version: "0.3.0"` → `"0.4.0"` (prose-only spec
  change, same convention as other amendments) and update `reference-commit`
  to the M1 candidate SHA once built.
- Still requires a full re-run of the gate sequence (`source build test cert
  mutate alone`) per the plan's "amend and recertify" instruction, because
  `conform spec check` verifies the contract hash against evidence and the
  skill's `reference-commit` must point at a commit that actually contains
  the M1 change. **Cost note for the owner**: M0a's own evidence recorded
  mutate at ~55 min of an ~85 min total wall time (conform todo `1fe89580`,
  not yet fixed). Expect a similar order of magnitude for M1's recertification
  even though the diff is small — mutate's cost is a function of the contract
  size, not the diff size.

## 3. Conflicts / sequencing with M0b

- **No file-level conflict.** M0b's file list (`yoke/pkg/fleet/{types,catalog,
  write,setpath,overlay,resolve,kind_records,kind_verbs,commands}.go` into
  `yoke/pkg/core`, plus bashy's `commandResolverFor`/`registeredHandler` into
  the core) does not touch `core.go`, `class.go`, `class_test.go`,
  `source.go`, or any of the bashy test/doc files listed in §2. M1's diff
  applies cleanly before or after M0b lands.
- **Real dependency is build-order, not text-conflict.** M0b's acceptance
  requires "the full `pkg/fleet`, `internal/agentos` and `cmd/bashy` packages
  pass, compared test by test" against the M0a baseline. If M1's `CoreVerbs()`
  shrink is applied to a tree that doesn't yet have M0b's moves, that's a
  valid, independently-testable state (M1 doesn't need M0b's record-CRUD move
  to be correct) — but the plan's stated order (M0a → M0b → M1) and the
  story's own "Depends on M0a and M0b" are there because **M1's shapeware
  recertification (§2.8) needs a stable reference commit**, and building that
  commit before M0b lands would mean recertifying twice (once now, once after
  M0b reshuffles files under `yoke/pkg/core`, which could change the
  B-01 `TestCoreModuleWithinBashSharpGraph` dependency surface the
  `core-module-boundary` feature already certifies). So: **the mechanical
  diffs in §2 can be drafted and reviewed now (this packet); the candidate
  must be built on top of M0b's merged result, not before.**
- **Shared test file risk.** `bashy/internal/agentos/atlas_views_test.go` and
  `commandkind_test.go` (M1) live in the same package as `dagmake.go` and
  `registered.go` (M0b's move targets). No overlapping edits, but after M0b
  lands, `internal/agentos` will have fewer lines (resolver/handler code
  moved out) — re-run `go vet ./internal/agentos` after rebasing M1's test
  edits onto M0b's result, not just a visual diff check.
- **M3 (muse-spark1.2, `umbrella#20`, custom/ → optional/ tool-adapter move)
  is unrelated** to any file M1 touches; no sequencing concern there.

## 4. The `core-contract` surface: draft and open choices

The plan (M1) and handoff (§5 M1) ask for a **new** shapeware surface — "a
spec, not a command" — asserting the agent-facing minimal set on linux/darwin/
windows: bash builtins, the POSIX names (six are provider-backed per D5),
Bash# fences, `commands` add/show/set/remove, `model` `tool` `agent`, `help`
and `--version`. Gates: test, cert, mutate, alone. This is new ground (no
existing surface covers cross-platform behavioral assertions the way
`command-kinds` covers one introspection call), so unlike §2 this section is a
**skeleton plus a short list of decisions the owner should make before anyone
builds it**, not a ready diff.

### 4.1 Proposed shape (follows the `command-kinds` folder convention)

New folder `bashy/shapeware/core-contract/`: `SKILL.md`, `CONTRACT.md`,
`features.yaml` (one feature, `status: tbd`, filed through kb
`shapeware-issue-to-spec` per the sprint's dogfooding rule), `dag.md`,
`judge.sh`, `evidence/`. Draft `features.yaml` stanza:

```yaml
- id: core-contract-minimal-set
  effort: 8
  status: tbd
  intent: Rely on a fixed, agent-facing minimal set working the same way on linux, darwin and windows without probing: bash builtins, the POSIX-required names (six guaranteed only after install, D5), Bash# fences, commands add/show/set/remove, model/tool/agent, help, and --version.
  acceptance:
    - "M-01..M-0n: TBD per §4.3 — one assertion per minimal-set item, run on each of linux/darwin/windows."
    - session gotest ./internal/agentos TestCoreModuleWithinBashSharpGraph => PASS TestCoreModuleWithinBashSharpGraph
```

### 4.2 What's genuinely reusable from `command-kinds`

The `source`/`build`/`check`/`cert`/`mutate` dag targets and `judge.sh`
pattern transfer directly (clone at a pinned commit, build `bashy`, write a
`session` launcher, grade console-block assertions). The one structural
difference: `command-kinds` certifies a single **introspection** call
(`commands NAME --json`) that behaves identically regardless of OS; a
behavioral minimal-set contract must run its `test`/`cert` steps **three
times, once per OS**, which `command-kinds`' `dag.md` has never had to do.

### 4.3 Open choices for the owner (gate 1)

1. **What does "help" mean in this surface?** (§1.2.) Assert only
   `bashy help commands` (the front-door `dispatchHelp`
   behavior M2 will make data-driven), or also assert the bash builtin
   `help` works inside a `bashy` interactive/script session? They're
   reachable by the same word through different paths. Recommend: assert
   the front-door `bashy help ...` behavior (that's what the plan's prose
   about "help reads from registry data" is about) and note the builtin
   shadow exists but is out of scope, rather than silently conflating them.
2. **Cross-OS lane availability.** The M0a evidence and the handoff's §6
   "Venue" section describe one Linux lane (the Windows test host's WSL
   Ubuntu-24.04, three sub-lanes). Does a native-Windows (non-WSL) and a
   native-macOS gate lane exist and get claimed the same way
   (`bashy claim host:<host>-laneN`), or does "windows" here mean the WSL
   Linux lane cross-compiled as `GOOS=windows` and run some other way (the
   existing B-01/command-kinds evidence only cross-**builds** for windows/
   darwin, it never cross-**runs** them)? This surface is the first one in
   the sprint that needs to actually *execute* on three OSes, not just
   compile for them — worth confirming lane inventory before filing the
   `tbd` feature, since "no lane" would make the acceptance line
   unsatisfiable as written.
3. **Fence scope.** "Bash# fence support" in the plan's bullet list almost
   certainly means the core engine fences (`` ```bash ``/`` ```sh ``/
   `` ```bashpp `` — in-process child interpreters, no external toolchain),
   **not** the optional per-language fences (`py`/`ts`/`rs`/`c`/`cxx`/`go`/
   `powershell`/`csharp`), which each require their own external toolchain
   (python/node/rustc/cc/go/pwsh) and are explicitly *not* in the core's
   allowed dependency set (D1: stdlib + Bash# graph + yaml.v3 only).
   Recommend the feature's acceptance line say so explicitly, so a future
   reader doesn't read "fence support" as "every fence bashy ships."
4. **D5's "guaranteed after install" state.** The six POSIX names served by
   pinned external providers (`ar nm strip ex vi ctags`) need an assertion
   that's honest about pre-install vs. post-install state. I did not find an
   existing `commands NAME --json` field that reports "available after
   install" as distinct from "available now" — worth confirming during the
   build step whether such a field already exists (it would live near
   `atlas.Subclass`/`SubclassProvisioner` in `yoke/pkg/atlas/atlas.go`) or
   needs to be read off the provider-front mechanism instead of invented.
   This packet does not add a new field — D4 forbids new commands/options,
   and a new JSON field on an existing `--json` output is a smaller but
   still real surface change that should get its own gate-1 sentence rather
   than being assumed.
5. **Relationship to `command-kinds`.** Confirm the plan's intent of a
   *separate* folder (my assumption in §4.1) rather than a new feature
   inside `command-kinds/features.yaml`. The two check different things
   (introspection-without-running vs. actually-running-across-OSes), so a
   separate surface seems right, but it's cheap to confirm in the same
   owner pass as the rest of this packet rather than assume.

None of these block drafting the mechanical M1 diffs in §2; they only gate
writing `core-contract`'s `CONTRACT.md` assertions (§4.3 items 1-4) and
choosing its folder boundary (item 5).

## 5. Acceptance lines for this story, restated as checkable items

Per the plan's story text and the sprint card's acceptance line, M1 closes
when:

- [ ] `src.CoreVerbs()` (yoke) returns exactly `agent model tool commands
      help`, and `TestCoreVerbSetLocked` pins it.
- [ ] `TestClassDerivation` (yoke) reflects the 10 reclassed verbs as `skill`.
- [ ] `TestAtlasViewInvariantClass` (bashy) checks `len(...) == 5` and the
      per-verb `core` class loop still passes.
- [ ] `TestCommandKindCoreVerbsMatchDoc` (bashy) passes unmodified against the
      new doc block.
- [ ] `docs/commands-utils-tools.md`'s `core-verbs` block and table match.
- [ ] `docs/bashy-invariant-core.md`'s verb count and list match.
- [ ] `command-kinds` SKILL.md/CONTRACT.md prose updated to "5 core verbs";
      full gate sequence (`source build test cert mutate alone` +
      `conform spec check .`) re-run and evidence recorded under
      `bashy/shapeware/command-kinds/evidence/`, version bumped.
- [ ] `core-contract` filed as a `tbd` feature via kb `shapeware-issue-to-spec`
      with the open choices in §4.3 resolved by the owner; **gate 1 on that
      feature is a second, separate owner review** before anyone builds it
      (this packet is not that review — it only prepares the questions).
- [ ] No full-package regression: `yoke pkg/src pkg/atlas`, bashy
      `internal/agentos` and `cmd/bashy`, compared test-by-test against the
      M0a/M0b baseline, no new failures.
- [ ] `bashy mod drift` clean on the final candidate.

## 6. Risk / cost notes for the owner

- The mechanical diff (§2) is small and low-risk: no behavior change for any
  of the 10 reclassed verbs, confirmed by tracing `ClassOf` against the live
  atlas rather than assuming the plan's prose. The only genuine subtlety
  (§1.2, `help`'s dual identity) doesn't block M1 itself, only informs
  `core-contract`'s wording.
- The recertification cost (§2.8) is dominated by `mutate` (~55 min in M0a's
  evidence) regardless of diff size, and that's a pre-existing conform tool
  cost (todo `1fe89580`), not something M1 can avoid by writing a smaller
  diff.
- `core-contract` (§4) is the real new-work item in this story and the one
  that most needs the owner's gate-1 answers before a time estimate is
  meaningful — it's a new cross-platform behavioral surface, not an amendment
  to an existing one.
