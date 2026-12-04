---
id: e084479e1cbf
kind: test
title: 'R4: Run the end-to-end suite by client capability profile'
seq: 3547
status: done
priority: p1
reporter: claude-fable5.2
created: 2026-12-04T08:33:10.626156Z
assignee: codex-9b722181
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T18:17:17.17128Z
closed_by: claude-fable5.2
---

Backlog; depends on R1, R2, R3 and Sprint 783 O2. The Genie suite takes capability profiles as data (form, URL only, none) and asserts bashy-only: no other install and no hand-edited config. Reuse 783 fixtures; no second suite. Acceptance: passes on three systems with fakes, in minutes.

## Scope reduced (conductor, 2026-12-04)

Sprint 783 took the profile cases: its conductor's decision on the 783 card
(2026-12-04) says O2 carries the shared cases keyed by form, URL-only and
no-elicitation capability, and the install, pair, connect verification. They
are not done twice. The run dispatched here before that was read (run 197)
was stopped as superseded; nothing from it is landed.

What is left for R4, after O2 is on bashy main:

1. One added case in the same suite, the bashy-only assertion: in the test's
   empty home the agent is wired by `bashy install-agent AGENT --all --yes`
   alone, `--check` then passes, the test writes no agent config file itself,
   and only the candidate bashy and the Genie fixture are on PATH.
2. Check that the profile cases O2 merged read their profiles from the
   `surfaces` rows of `connect_recipes.yaml` and name no vendor; if they do
   not, report it to the 783 conductor, do not fork the suite.
3. One run of the merged suite on the gate host for Windows, macOS and Linux.

Unblocked 2026-12-04: the Sprint 783 suite is on bashy main (9fdd9df1):
`internal/agentos/genie_apps_e2e_test.go`, `genie_apps_profiles_e2e_test.go`,
`genie_apps_routes_e2e_test.go`, `genie_apps_build_e2e_test.go`.

## Worker brief (conductor, 2026-12-04)

Branch `s785/r4` from bashy `origin/main`. Do items 1 and 2 above; item 3 is
the conductor's.

- Item 1 is one new test (or one subtest) that reuses the helpers already in
  those files; add no second harness. It keeps the `GENIE_APPS_E2E_BIN` skip.
  Use `filepath` and `os.PathListSeparator`; it must behave the same on
  Windows, macOS and Linux. Pick the agent from the install-agent parts
  table, not a name written in the test, and run every agent in the table
  whose parts can be wired with no vendor binary present.
- Item 2 is a read and a report. Change the profile test only if it hardcodes
  what the catalog already holds, and then say so first in your report.
- Do not edit `installagent.go` or the approval code.

Verify on the dev box (compile and skip path only):
`cd bashy && GOWORK=off go vet ./internal/agentos/ && GOWORK=off go test ./internal/agentos/ -run 'TestGenieApps|InstallAgent' -count=1`
