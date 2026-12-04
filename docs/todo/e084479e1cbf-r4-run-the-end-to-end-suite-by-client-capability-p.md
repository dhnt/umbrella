---
id: e084479e1cbf
kind: test
title: 'R4: Run the end-to-end suite by client capability profile'
seq: 3547
status: todo
priority: p1
reporter: claude-fable5.2
created: 2026-12-04T08:33:10.626156Z
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
---

Backlog; depends on R1, R2, R3 and Sprint 783 O2. The Genie suite takes capability profiles as data (form, URL only, none) and asserts bashy-only: no other install and no hand-edited config. Reuse 783 fixtures; no second suite. Acceptance: passes on three systems with fakes, in minutes.

## Worker brief (conductor, 2026-12-04)

Sprint 783 O2 has not merged. Its suite is one file,
`internal/agentos/genie_apps_e2e_test.go`, on bashy branch
`origin/s783/o2-genie` (three commits ahead of main). Stack on it; do not
copy or rewrite it.

1. In the bashy submodule: branch `s785/r4` from `origin/main`, then
   cherry-pick the three O2 commits from `origin/s783/o2-genie` unchanged
   (`git cherry-pick origin/main..origin/s783/o2-genie`). Your own work goes
   in separate commits on top, so the conductor can land only yours after O2
   merges.
2. Make the suite run once per capability profile. The profiles are data:
   read the distinct elicitation values from the `surfaces` rows of
   `internal/agentos/connect_recipes.yaml` (form, URL only, none) through the
   existing catalog loader. No vendor name in Go. Each profile is a subtest
   named by the profile, never by a vendor.
3. Per profile, the approval step must settle by the route that profile
   allows; a client that declares no elicitation uses the digest-bound
   approval fallback. If the product has no working route for a profile on
   current main, do not invent one and do not skip silently: record it in the
   test as an explicit, named gap and report it.
4. Add the bashy-only assertion: in the test's empty home, the agent is wired
   by `bashy install-agent AGENT --all --yes` alone, `--check` then passes,
   the test writes no agent config file itself, and nothing but the candidate
   bashy and the Genie fixture is on PATH for the agent steps.
5. Keep the pairing journey from `examples/vendor-gateway/pairing_test.go` as
   it is; reference it, do not duplicate it.
6. Same behavior on Windows, macOS and Linux: no shell-specific paths, use
   `filepath` and `os.PathListSeparator`. The whole suite stays in minutes and
   still skips without `GENIE_APPS_E2E_BIN`.

Verify on the dev box (compile and skip path only; the real run is the
conductor's, on the gate host):
`cd bashy && GOWORK=off go vet ./internal/agentos/ && GOWORK=off go test ./internal/agentos/ -run 'TestGenieApps|TestGatewayConnectCatalog' -count=1`

Report: which profiles have a working route, any named gap, and the commits
that are yours (not the cherry-picked three).
