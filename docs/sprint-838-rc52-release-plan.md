# Sprint 838: rc.52 release plan

Owner, 2026-12-11: "review sprint 838 and build the new release ... add the
yoke test failure to sprint 838. fix and tag a new release." This overrides
directive #1 (defer until the shapeware epic, Sprints 828-831): rc.52 is cut
now, from the Sprint 845 baseline (`baseline-2026-12-11c`, umbrella
0928f787), and ships the Sprint 845 shaping route (dhnt/bashy rename, starter
lineage, `src fetch --from`, `shape push --to fork`, the sdlc PR lane) with
the security fixes. The next rounds are Sprints 841/842 (shaping bashy
itself); cloudbox shaping waits.

## Scope (three stories)

| Goal | Story | Work |
|---|---|---|
| G1 | 92fbc7a9 | Go 1.27.5 (toolchain lines, build image + image.lock, productgo overlay source hash, gate-lane Go); go-jose v4.1.6, x/net v0.64.0, pkg/sftp v1.13.13, pion/dtls v3.1.14 in yoke, bashy (root and nested), outpost, ycode; empty `vuln-ignore`; revert the rc.51 waiver-scope change in `scripts/govulncheck-release.sh`; cloudbox checked for the same advisories |
| G2 | 12ca60b6 | Release deploy preflight: the hosted deploy step refuses a candidate whose required secrets or settings are missing on the target, naming the key and the command that sets it |
| G3 | f0d6e1fd | yoke `TestS525A10ProductionGateCLI`: root-cause the failure as the test user (it passes as root with root's HOME), fix where the cause lives |

## Order

1. G3 and G2 in parallel (workers); G1 by the conductor (mechanical bumps).
2. One pin cascade, producer first; `bashy mod drift` 0.
3. Gates on the gate host at the frozen candidate: six-starter table, bash
   5.3 gate both modes, unit suites, govulncheck receipt with an empty
   `vuln-ignore`.
4. Release (one GitHub build): `v1.0.0-rc.52-dev` tag, `release.yml`, tier
   smoke on the three OS hosts, QA refs, promote. POSIX gates no release.
5. Umbrella pins, release tags recorded, report.

## Rules

No tests, containers or VMs on the dev box. Root cause before any fix. A yoke
change takes the full pin cascade. Every local gate green before the release
tag; GitHub builds the release once. Hosted (cloudbox) deploys stay on the
release train: G2 is merged and verified, not deployed per sprint.

## Final gate findings (root causes, 2026-12-12)

Found by the full gate on the gate host as the non-root test user; each was
reproduced at both bisect endpoints before the fix.

| Failure | Cause | Class | Fix |
|---|---|---|---|
| bash `TestLexicalValuesCompiledArtifact` (`y := x / 2`) | Sprint 763 `ccbf4c2` made integer division integral in the interpreter only; the compiled runtime kept the exact rational and failed the int narrowing | product | bash `c5a3398` |
| bashy `TestSelfInstallDefaultsOfflineRegistersEmbeddedClub` | `self install` inside a bashy script inherited its `BASHY_SCRIPT_PATH`, defeating the embedded-defaults fallback | product | bashy `53a895b8` |
| bashsharp `cmd/bsh` build, then `TestProductGoByteIdenticalToGoReference` | the go1.27.5 bump missed one test file, and the nested `cmd/bsh` module still pinned bash `9b47c19`, whose reference productgo requires go1.27.4 | change defect (Sprint 838) | bashsharp `1643de8`, `bd34ece` |
| bashy `TestYAMLAgentFenceCompilerRunner`; ycode `TestInvalidToolCallIsDeniedNotFatal`, `TestHeadlessOneShotAssembledPromptInstructsActingNotAsking` | the tests point HOME at a TempDir; a real Go child (the bashy adapter build) writes Go's read-only module cache under it, so TempDir cleanup fails. Timing-dependent in ycode (only when the build reaches module extraction inside the test) | test | ycode `d1a8cc3`, bashy `52bfaf81` |
| yoke `TestPromptReachesSteadyCeilingOverLongHistory` (`meter busy`) | foreman tests used the account's LLM budget meter, whose lock is shared with every package of a parallel test run (5 s wait) | test | yoke `ec001597` |

Inherited reds ship as known limits and are fixed in Sprint 847 (owner
decision): the bash interp Bash# Go-interop failures and the 30-minute
package timeout, `TestToolShortcutE2E`, `TestForeignErrorOptInGeneratedShape`,
the `TestConcurrencyScheduleMatrix` flake and the yoke doc-client flake.
