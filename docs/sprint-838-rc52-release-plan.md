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
