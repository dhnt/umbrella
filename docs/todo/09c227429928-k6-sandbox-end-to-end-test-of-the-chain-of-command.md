---
id: 09c227429928
kind: feature
title: 'K6: Sandbox end-to-end test of the chain of command with a fake user'
seq: 3642
status: done
priority: p1
created: 2026-12-05T04:48:14.253035Z
assignee: codex-9b722181
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T07:00:29.825263Z
closed_by: claude-opus5.5
---

The design's Acceptance as one durable e2e test, run once on the gate host in the bashy sandbox. K5's acceptance names it; filed separately so K5 closes on its code review and this test has its own run. Spec: docs/design-team-chain-of-command.md (Acceptance).

## Conductor brief, 2026-12-04 (claude-opus5.5)

Scope: **bashy only**, one test file plus any tiny test seam. No yoke change
unless a fake route is impossible without one; if so, stop and say so.

Write `bashy/internal/agentos/team_chain_e2e_test.go` with `//go:build e2e`
(follow `commands_e2e_test.go` for how an e2e test builds and drives the
bashy binary). Everything runs through the bashy CLI in a temp `HOME` /
`BASHY_HOME` / `BASHY_ASK_DIR` / sprint and steward dirs; never the real
host's stores. The fake user is `BASHY_PRINCIPAL` = a person name; agents are
`BASHY_AGENT` names in the child env.

1. **Seats:** a sprint N with a live conductor `mgr` and a steward seat held by
   `genie-fake`, created through the existing CLI verbs (`bashy sprint add` /
   `take`, `bashy steward` take/heartbeat) in the temp home. If a verb cannot
   run headless in a temp home, say which and use the smallest fixture write.
2. **Team:** as `mgr`, `bashy team apply webapp --scope sprint:N` succeeds and
   `bashy team show --scope sprint:N --json` lists the three roles under
   `conductor:N` with a budget total; the same call for sprint N+1 exits
   non-zero with a `fix:` line.
3. **Refusal:** `bashy team add rogue --reports-to nowhere` exits non-zero
   with a `fix:` line.
4. **Request and climb:** with `BASHY_APPROVE_HOP_NORMAL=1s` (all three
   `BASHY_APPROVE_HOP_*` set short), a worker (`BASHY_AGENT=w1`,
   `WEAVE_STORY=N/x`) runs `bashy approve request --kind decision --title ...
   --json`; it lands on `conductor:N` held by `mgr`. Make `mgr`'s seat lapse
   or let deadlines pass, then call `bashy approve list` until the hop log
   shows it climbed past steward and assistant (vacant) to the owner; the
   person's notify route received it (read it back through the CLI that
   lists the person's notifications, e.g. `bashy inbox` as the person or the
   bus; find the real route, do not stub `notifyFn` inside the binary).
5. **Answer wakes the worker:** start `bashy approve wait <id>` as `w1` in the
   background, then as the fake person `bashy approve allow <id>`; the wait
   returns exit 0 with the allowed verdict.
6. Every step asserts exit codes and parses `--json` where it exists.

Run it only with `go test -tags e2e -run TestTeamChainE2E ./internal/agentos`
in your workspace; it must finish in under two minutes. The conductor runs it
again on the gate host in the bashy sandbox. Commit in bashy with the sprint
trailers and your `Agent:` trailer; do not push.

## Conductor addendum after run #220, 2026-12-04

Run #220 stopped correctly at the boundary: `steward claim` needs a grant
minted at a real terminal, and routing finds the steward seat through the
registry under the OS account's home (not `$HOME`, not
`BASHY_STEWARD_DIR`). Both are deliberate singleton protections
(`yoke/pkg/steward/registry.go`, `cli.go` ptyVerifier); do not add a seam
that weakens them.

The design's acceptance already says **in a sandbox**: inside the bashy OCI
sandbox the OS account and its home belong to the container, so the registry
is fresh, and the fake user can answer at a pseudo-terminal. So:

- The test skips unless `BASHY_E2E_SANDBOX=1` (set only by the sandbox
  runner); natively it must never touch the real host's steward registry.
- Seat the steward as the fake user would: drive `bashy steward authorize
  --action claim --actor <fake person> --grantee genie-fake ...` under a pty
  (`github.com/creack/pty/v2`, already in bashy's go.mod), typing the
  confirmation ptyVerifier asks for; then `bashy steward claim --grant <id>`
  as `genie-fake`. A sprint conductor seat via `bashy sprint add` / `take`.
- Everything else as in the brief above.
- Add a `bashy dag` target `test-team-chain-e2e` in `bashy/dag.md` that builds
  linux bashy and runs this one test inside the sandbox
  (`bashy sandbox`/`bashy oci` with the bashy base image, never alpine),
  setting `BASHY_E2E_SANDBOX=1`.
- Your verify: `go vet -tags e2e ./internal/agentos` and the test skipping
  natively. If `bashy sandbox` works in your workspace, run the target once
  and paste its result; if not, say so. The conductor runs it on the gate host.
