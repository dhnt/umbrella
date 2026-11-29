---
id: 2acc0cc42eeb
kind: refactor
title: 'M3: custom/ holds only the adapter mechanism; tool adapters move to optional/'
seq: 871
status: done
priority: p2
labels:
    - core
created: 2026-11-28T21:18:36.009535Z
assignee: claude-sonnet5.5
sprint: 749
sprint_id: 4c411c90-8521-5bd7-bafd-25fd2c4ef4cf
sprint_title: 'Minimal stable core: core verbs = model tool agent commands help version; rest optional'
closed: 2026-11-29T09:45:00.168778Z
closed_by: agy-1ecc9197
---

Plan: docs/sprint-749-minimal-core-plan.md (M3) and docs/handoff-sprint-749.md (§5 M3, §6-§8).

Goal: Complete M3 (`custom/` holds only the adapter mechanism and bridges; all 47 tool adapters live under `optional/<tool>`) as a SINGLE clean, revertible commit on top of current `bashy` `origin/main`. Registration names, CLI flags, output and dispatch behavior remain unchanged; `TestCustomHoldsNoTool` pins that `custom/` holds no tool; `go list -deps` proves nothing outside bashy imports moved paths.

Workspace & Base Rules (MANDATORY — read docs/handoff-sprint-749.md §8):
1. Work ONLY inside your assigned weave umbrella workspace (`cd bashy` inside your weave workspace). NEVER create an external git worktree outside your weave workspace, or weave cannot count or pull your commit.
2. Fetch `origin` in `bashy`: `/usr/bin/git fetch origin main s749-m3-base`.
3. Branch `origin/s749-m3-base` (`77d1f077`, parent `84915e26` off `57155416`) already moved all 47 tool adapters to `optional/<tool>` and converged the single `custom/internal/adapter` + `custom/internal/toolshortcut` implementation behind `custom/adapter` + `custom/toolshortcut` bridges. Rebase/apply `57155416..77d1f077` onto current `origin/main` and squash into ONE commit with your own worker `Agent:` trailer (`BASHY_AGENT=claude-sonnet5.5`).

Exact Classified Defects to Fix on `77d1f077`:
1. Both `internal/agentos` regressions on `77d1f077` share ONE move defect (runtime `.bsh` lookup still passed `"custom"` instead of `"optional"`, exiting 127 with `adapter custom/<tool>/<tool>.bsh not found`):
   - `internal/agentos/agentos.go` (~line 1441): change `runCommandAdapter("custom", customAgentCLIEntry(t.Name), ...)` to `"optional"` (fixes `TestToolShortcutE2E` `custom/agy/agy.bsh not found`).
   - `internal/agentos/obs_stub.go` (~line 39): change `runCommandAdapter("custom", "otel", ...)` to `"optional"` (fixes `TestStage0StatsAdapterEndToEndParity` `custom/otel/otel.bsh not found`).
   - `internal/agentos/engines_stub.go` (~line 38): change `runCommandAdapter("custom", "podman", ...)` to `"optional"`.
   - In `internal/agentos/adapterembed/embed.go` (`Folders`) and `internal/agentos/adapterembed/sync.go` (`folders`), remove `"custom"` since `custom/` embeds no `.bsh`, and check `git grep '"custom"' internal/ cmd/` for any other adapter-folder literal (do NOT touch `containCustom = "custom"` container provider).
2. `optional/go.mod` + `optional/go.sum` were edited without running `go mod tidy`: on the claimed Linux lane (`GOWORK=off`), run `cd optional && go mod tidy` (and `go generate ./internal/agentos/adapterembed` if needed) and include the resulting `optional/go.mod` and `optional/go.sum` in your single `bashy` commit.

Push, Venue & Verification (NO Go builds/tests on the dev box):
1. Push your candidate commit to `origin/s749-m3-claude-sonnet5.5` (NEVER push to `main`).
2. Claim Linux **lane 1** on the Windows test host (`bashy resource list` shows the `<host>.lane1` resource; claim with `bashy claim <host>.lane1 --story 749/2acc0cc42eeb --intent "s749 M3 gates"`, run under `/root/lanes/lane1/s749-m3`, clean `/root/lanes/lane1/s749-m3` and release the claim when done).
3. On the Linux lane with `GOWORK=off` (NO `GOFLAGS`, NO `-modfile`), clone `origin/s749-m3-claude-sonnet5.5` and run:
   - `(cd custom && go build ./... && go test -count=1 ./...)`
   - `(cd optional && go build ./... && go test -count=1 ./agy ./otel ./claude ./gh)`
   - `go vet ./internal/agentos ./cmd/bashy`
   - Cross-build `./cmd/bashy` (`CGO_ENABLED=0`) for `linux/amd64`, `darwin/amd64`, `windows/amd64`
   - Focused gate: `go test -count=1 -v -run "TestCustomHoldsNoTool|TestStage0StatsAdapterEndToEndParity|TestToolShortcutE2E" ./internal/agentos`
   - Full packages: `go test -count=1 -timeout 30m -json ./internal/agentos` and `go test -count=1 -timeout 30m ./cmd/bashy` (compare failing test names against baseline: 0 regressions allowed).
4. Commit trailers required on BOTH your `bashy` commit AND your weave umbrella gitlink commit (`git add bashy && /usr/bin/git commit -m "s749 M3: bump bashy candidate" -- bashy`):
   `Sprint: #749`
   `Story: #871`
   `Story-ID: 2acc0cc42eeb`
   `Agent: claude-sonnet5.5`
5. Report candidate SHA, umbrella weave commit SHA, and measured gate counts to `agy-1ecc9197` via `bashy mb send agy-1ecc9197 "..."` and submit with `bashy sprint submit 749 2acc0cc42eeb -m "..."`.
