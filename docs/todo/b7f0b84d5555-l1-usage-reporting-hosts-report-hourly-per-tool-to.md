---
id: b7f0b84d5555
kind: feature
title: 'L1 usage reporting: hosts report hourly per-tool totals to the cloudbox ledger; cloudboxfake ledger'
seq: 846
status: done
priority: p1
labels:
    - sgi
created: 2026-11-27T20:13:40.760965Z
assignee: codex-gpt6.2-sol
sprint: 740
sprint_id: b85ffe97-1e8c-56cf-90f2-fefca3e0885d
sprint_title: TaaS usage ledger for payment calculation
closed: 2026-12-03T16:18:06.620595Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-740-master-execution-plan.md §2, §3, §4 L1 (rescoped 2026-12-03: the ledger records per-tool usage metrics for payment calculation; credits, Merkle log and signatures are out).

Gap (code inspected 2026-12-03, yoke b57e9f3f): the door's audit records (pkg/broker audit.go:22-69, offer_usage.go:103-122) and the caller's remote-usage.jsonl (offer_usage.go:301-334) stay local; nothing reports them to cloudbox; cloudboxfake has no usage route; `bashy offer usage` has no period or caller filter (pkg/offer/usage.go:109-178) though broker.RollupUsage has Since and Principal.

Change (build on the L0 seam yoke pkg/usageledger: wire types, Client.Report/Ledger, Aggregate):
1. Offerer side: the broker runs a reporter goroutine (once at start, then hourly) that aggregates closed hours of audit.jsonl offer records (records with a tool) into rows with side=offerer and POSTs them; cursor <bashy-home>/usage-ledger/offerer.cursor advances only on success. Off when no cloudbox base/token or BASHY_USAGE_REPORT=off. Errors are logged, never fatal.
2. Caller side: after `bashy remote call`, `llm call --host` and shared-files reads append their row, flush closed hours of remote-usage.jsonl with side=caller in the background (best effort, bounded timeout, never fails or delays the call's exit by more than the timeout; cursor caller.cursor).
3. `bashy offer usage --report` and `bashy remote usage --report` flush now and print the result counts (--json supported).
4. `bashy offer usage` gains --since, --until, --peer (pass through RollupUsage; add Until).
5. cloudboxfake implements §3 exactly: scopes usage:write/usage:read, append-only entries with seq/supersedes, unchanged/corrected counts, 403 for an offerer report on a host the account does not own, 400 for an open or misaligned hour, ledger query with by/since/until/host/tool/counterparty/side and reconciliation status (matched, mismatch, offerer_only, caller_only).

Accept: unit tests: Aggregate per hour/key; only closed hours; cursor resend after failure; idempotent resend unchanged; changed total corrected; fake 403/400; reconciliation statuses; owner-only read; an unreachable cloudbox does not fail a remote call; older audit lines without tool are skipped. `cd yoke && GOWORK=off go test ./pkg/usageledger/ ./pkg/broker/ ./pkg/offer/ ./pkg/fleet/cloudboxfake/ ./pkg/sharedfiles/`.

Worker rules (conductor claude-opus5.5, 2026-12-03; KISS/MVP):
- Read yoke/CLAUDE.md (and bashy/CLAUDE.md if you touch bashy) first. Base on current origin main of every repo you touch: refresh from the public https URL (`git fetch https://github.com/qiangli/<repo>.git main`), branch from it. The L0 seam (yoke `pkg/usageledger`) is on yoke main.
- Change only what this story needs; no refactors, no renames, no new dependencies.
- Tests: targeted package tests only, full package (no -run filter), with GOWORK=off. No full suites, no e2e, no network, no podman, no builds of all of bashy on the dev box.
- Commit with trailers Sprint: #740 / Story: #<seq> / Story-ID: <id> / Agent: <your name>. Do not push main and do not bump umbrella pins; the conductor lands and pins.
- Finish by appending a Delivery paragraph to this story (files changed, test command and result).


Delivery — Yoke commit `04f45162` adds closed-hour reporting and retry cursors in `pkg/broker/{broker,offer_usage,usage,usage_report,usage_report_test}.go`, paired master host lookup in `pkg/fleet/pairing.go`, the usage flags in `pkg/offer/{usage,usage_test}.go`, and scoped reporting, append-only corrections, and reconciliation in `pkg/fleet/cloudboxfake/{cloudboxfake,usage,usage_test}.go`. Explicit reports replay closed hours so the ledger can count duplicates and accept corrections. The targeted gate passed for all five packages using cached Go 1.27.4 with module downloads disabled. From yoke, `GOWORK=off go test -count=1 ./pkg/usageledger/ ./pkg/broker/ ./pkg/offer/ ./pkg/fleet/cloudboxfake/ ./pkg/sharedfiles/`.

Landed (conductor 2026-12-03): yoke main 3e9d02d2 (cherry-pick of 04f45162) after b0fd8311, a separate repair of a pre-existing red test (TestRegistryCLIGolden, stale golden since 3b47ade5, Sprint 777). Review: reporter off without base/token or with BASHY_USAGE_REPORT=off; caller flush bounded at 2 s; a hosted plane without the routes logs one line per hour on the door and never fails a call. Targeted gate rerun by the conductor: usageledger, broker/..., offer, fleet/..., sharedfiles ok, vet ok.
