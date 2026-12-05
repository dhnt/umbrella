---
id: 09c227429928
kind: feature
title: 'K6: Sandbox end-to-end test of the chain of command with a fake user'
seq: 3642
status: todo
priority: p1
created: 2026-12-05T04:48:14.253035Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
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
