# Sprint 740: TaaS usage ledger for payment calculation

*Master execution plan · rescoped 2026-12-03 (operator). Replaces the 2026-11-27 SGI
plan (credits, receipts, bidding, budgets, verified delivery, store), which stays in
git history (`git show 3f7770543:docs/sprint-740-master-execution-plan.md`).*

## 1. The gap

The operator wants cloudbox to keep a ledger of the usage metrics of every offered
tool (TaaS, Sprint 739), so that the owner can query each tool's usage by CLI and
MCP and calculate payments. Nothing else is in scope.

Code inspected 2026-12-03 (yoke `b57e9f3f`, bashy `1a1c697c`, hosted plane
inspected privately):

| Need | State |
|---|---|
| Per-call metering on both sides | **Done (739 T1).** The door appends one record per call to `<bashy-home>/broker/audit.jsonl` with `tool`, `offer_class`, `unit`, `units`, `digest` and the caller `principal` (`yoke/pkg/broker/audit.go:22-69`, `offer_usage.go:103-122`). The caller appends `{time, host, tool, class, unit, units, digest}` to `<bashy-home>/remote-usage.jsonl` (`offer_usage.go:301-334`). |
| Local rollups | **Partial.** `bashy offer usage --by member\|tool` and `bashy remote usage --by host\|tool` (`yoke/pkg/offer/usage.go:109-178`) have no period or caller filter, though `broker.RollupUsage` supports `Since` and `Principal`. |
| Owner query by MCP | **Missing.** No usage tool; only indirectly through the `bashy` script tool. |
| Cloudbox ledger | **Missing.** Nothing ships usage records to cloudbox (no endpoint, no client, nothing in `cloudboxfake`). Peer-direct calls never pass through cloudbox, so it cannot observe them; the hosts must report. |

## 2. Design (minimum)

- **Hosts report hourly totals, not calls.** A row is the total of one closed UTC
  hour for one key: `{hour, side, host, tool, offer_class, unit, digest,
  counterparty, calls, units}`.
  - `side=offerer`: reported by the door's host (the long-running broker) from
    `audit.jsonl`; `counterparty` is the caller principal (`member:EMAIL`,
    `peer:NAME`, `owner`).
  - `side=caller`: reported by the caller's host from `remote-usage.jsonl`;
    `host` is the offerer host; cloudbox knows the caller from the token.
  - Only closed hours are reported (the hour ended more than 5 minutes ago). A
    cursor file per side (`<bashy-home>/usage-ledger/<side>.cursor`) records the last
    reported hour, so a host reports each hour once and resends after an outage.
- **The ledger is append-only and idempotent.** Cloudbox stores each row as an
  entry keyed by (reporting account, side, host, hour, tool, digest, unit,
  counterparty). The same totals again → unchanged. Different totals → a new entry
  that supersedes the old one (`seq`, `supersedes`); nothing is edited or deleted.
- **Both sides report; cloudbox reconciles.** In a ledger query each row carries the
  offerer's figures, the caller's figures and a `status`: `matched`, `mismatch`,
  `offerer_only` or `caller_only`. A `peer:NAME` caller (peer-direct, no cloudbox
  identity) is always `offerer_only`.
- **Owner-only reads.** The ledger of a host's offers is readable only by the
  account that owns the host. A caller reads only its own caller-side rows.
- **Totals only** (relationship-data rule): no arguments, results, per-call times
  or prices reach cloudbox.
- **Deferred, not in this sprint:** Merkle log, signatures, hash chains, prices,
  credits, settlement. The row format leaves room to add them later.

## 3. Public wire (`dhnt-usage-v1`)

Account bearer token (`BASHY_FLEET_TOKEN`), master API.

`POST /api/v1/usage/reports` (scope `usage:write`)

```json
{"schema":"dhnt-usage-report-v1","side":"offerer","reporter_host":"c-host",
 "rows":[{"hour":"2026-12-03T17:00:00Z","host":"c-host","tool":"transcribe",
          "offer_class":"tool","unit":"call","digest":"sha256:…",
          "counterparty":"member:o@example.test","calls":3,"units":3}]}
```

Response `{"schema":"dhnt-usage-report-result-v1","accepted":N,"unchanged":N,"corrected":N}`.
Refusals: 400 bad row (hour not on the hour, hour not closed, unknown side or
unit, negative counts); 403 `side=offerer` for a host the account does not own.
`side=caller` with a `host` cloudbox does not know is accepted (stored for later
matching).

`GET /api/v1/usage/ledger?since=&until=&host=&tool=&counterparty=&by=tool|member|hour|host`
(scope `usage:read`; `by` default `tool`)

```json
{"schema":"dhnt-usage-ledger-v1","since":"…","until":"…","by":"tool",
 "rows":[{"host":"c-host","tool":"transcribe","offer_class":"tool","unit":"call",
          "digest":"sha256:…","counterparty":"member:o@example.test","hour":"",
          "calls":3,"units":3,"caller_calls":3,"caller_units":3,"status":"matched"}]}
```

Grouping (clarified 2026-12-03 after G4 found three divergent readings): every
row keeps `tool`, `offer_class` and `unit` (the ledger is per tool, and units never
mix); `by` adds one dimension: `member` → `counterparty`, `host` → `host`, `hour` →
`hour`, `tool` → nothing more. Every other key (`digest`, and the dimensions `by`
does not name) is an empty string, so a definition change does not split a tool's
totals. Reconciliation runs per hourly key before grouping; a group is `matched`
only when all its hourly keys match, else `mismatch`, `offerer_only` or
`caller_only` as the plan's status rules say (a group mixing kinds is `mismatch`). Default window: the last 30 days. Rows only for hosts the
token's account owns (offerer view); `?side=caller` returns the token account's own
caller-side rows instead.

## 4. Stories

| Story | What | Repo |
|---|---|---|
| **L0** seam (conductor) | `yoke/pkg/usageledger`: wire types and the HTTP client for §3 (`Report`, `Ledger`), plus `Aggregate` (records → hourly rows). | yoke |
| **L1** reporting and the fake ledger | <ul><li>The broker reports offerer rows hourly (and once at start).</li><li>The caller flushes its rows after each `bashy remote call` / `llm call --host`, best effort and never failing the call.</li><li>`bashy offer usage --report` and `bashy remote usage --report` send now.</li><li>Local `offer usage` gains `--since/--until/--peer`.</li><li>`cloudboxfake` implements §3, including the owner check and the reconciliation.</li></ul> | yoke |
| **L2** owner query by CLI and MCP | <ul><li>`bashy offer ledger [--host] [--tool] [--peer] [--by tool\|member\|hour\|host] [--since/--until] [--side caller] [--json]` over the client.</li><li>A typed `offer_ledger` MCP tool in the default tool set, with the same parameters.</li></ul> | yoke `pkg/offer`, bashy `internal/agentos` |
| **H1** hosted side (private, cloudbox todo `9f1df0f63224`) | Implements §3 in the hosted plane: an append-only table, both endpoints, the owner check, scopes. Ships with the next release train; the live check is a train item. | cloudbox |
| **G4** acceptance | A/O/C sandbox e2e (below). | bashy |

**Order:** the L0 seam first. Then L1, L2 and H1 run in parallel against the seam. G4 runs after L1 and L2 have merged.

## 5. Acceptance (G4)

Sandbox, `cloudboxfake`, fake providers, no LLM for A/O, gate host, within the e2e
minutes budget:

1. C offers `llm` (token), `transcribe` (call) and a folder `files-NAME` (bytes).
   O calls each a few times; A calls `transcribe` once.
2. After `bashy offer usage --report` on C and `bashy remote usage --report` on O and A,
   `bashy offer ledger --json --by member` on C shows, per tool and caller, the same
   calls and units as C's local `bashy offer usage`, all `matched`.
3. The `offer_ledger` MCP tool on C returns the same rows.
4. A second `--report` changes nothing (`unchanged`); a hand-edited caller total
   shows `mismatch`; a peer-direct call shows `offerer_only`.
5. O querying C's ledger gets no C rows; `--side caller` on O shows O's own calls.
6. An offerer report for a host O does not own is refused (403).

## 6. Non-goals

Prices, credits, receipts, bidding, budgets, verified delivery, the store, the owner
web page, a Merkle log, signatures, payouts, and live hosted deploys. The closed
stories are recorded `wontfix` (commit `3f7770543`).

## 7. Risks and rollback

- **Self-reported figures.** Both sides report and mismatches are visible; there is
  no proof of honesty beyond that (signatures deferred).
- **Reporting must never break a call.** Reporting is best effort and asynchronous,
  with the cursor for retry; tests cover an unreachable cloudbox.
- **Rollback:** the reporter is off when no cloudbox base or token is configured, and
  `BASHY_USAGE_REPORT=off` disables it.
