---
id: 67c01e6871bf
kind: enhancement
title: 'B18: stage statistics as a bashy default: every command and skill stage is traced and timed at negligible cost, with history used for progress estimates; bashy apps is the first consumer'
seq: 3531
status: assigned
priority: p1
created: 2026-12-04T00:38:33.959549Z
weave: 180
assignee: codex-gpt6-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Owner direction 2026-12-03, widening this story: stage statistics are part of bashy's default support, not a feature of one skill, so that the metrics can later serve training, debugging and anomaly detection; on the condition that the impact on performance is negligible. bashy apps is the first consumer, not the owner of the mechanism.

Part A, the default (core change in bashy and yoke; authorized). Inspect first and reuse: the telemetry spool, yoke pkg/telemetry, pkg/stats, pkg/otelquery and the request-progress design already exist; add only what is missing and say what you found.
A1. Any registered command and any skill-script gets, with no code of its own: one trace per invocation, a duration, an exit status, and a bounded local history of those per command and verb on the machine. A skill declares named stages with one small call (or a declarative line in its guide block), and each stage becomes a span with its own duration history. No skill has to import a telemetry package to be measured.
A2. Estimates for free: for any command or stage with history, bashy can answer the expected duration with a range (median and 90th percentile of recent runs), 'no history yet' otherwise; the existing progress channel reports step progress against it at no model cost.
A3. Negligible cost, proven: recording is asynchronous, bounded in memory and on disk, and drops under contention instead of blocking (the spool already drops observably: keep that, and count the drops as a metric). A benchmark compares a trivial command with recording on and off and fails if the overhead exceeds a stated budget; propose the budget from the measurement (my starting point: under one percent of a typical command and under one millisecond added to the fastest builtin; the owner's word is 'negligible'), and state it in the delivery. An off switch exists and is documented.
A4. Safe by construction: attributes are a fixed allow-list (command, verb, stage name, route or door id, counts, sizes, exit status, cache hit, duration, OS and bashy version). Never an argument value, a path, a query text, a profile field, a token or a digest. A test plants a secret and a personal value in arguments, environment and a profile and scans everything recorded.
A5. Usable later for training, debugging and anomaly detection: the history is queryable through the existing stats and telemetry query verbs in a stable, documented shape (per command, verb and stage: runs, durations, failures, timeouts, last run), and exportable as JSON lines. A simple, cheap anomaly flag is in scope: a run slower than a high percentile of its own history, or a failure rate above its history, is marked in the record and shown by the stats view. Model training itself is not in scope.
A6. Local by default: the history stays on the machine and leaves it only through the telemetry export the person has already configured.

Part B, bashy apps as the first consumer (unchanged from the first filing):
Behavior, reusing what exists (bashy's telemetry spool and yoke pkg/telemetry, pkg/stats, pkg/otelquery; the request-progress design in yoke docs/request-progress-reporting.md; no new store and no new dependency):
1. Each stage of bashy apps is one trace with a span per step: discover (profile read, inventory, each door and each query, site probes, rank), build (reference fetch, contained agent run, the tool's own test, conform lint, approval wait, register), run of a registered app (the call, under the existing tool-call spans). Attributes are safe by construction: route kind, door id, counts, sizes, exit status, cache hit, duration; never a query text, a profile field, a candidate address with a path or query string, a token or an approval digest. A test scans the exported spans for the fixture profile's values and for a planted secret.
2. Metrics per stage and per door: duration, requests sent, failures and timeouts, cache hits, candidates found and how many rose above guide, builds started, passed and registered.
3. Estimates from history: before a stage starts, bashy apps reads the recorded durations for the same stage and door set on this machine and reports an expected duration with a range (for example the median and the 90th percentile of the last runs), and says 'no history yet' on a first run. While it runs it reports step progress against that estimate on the existing progress channel, at no model cost. The --json answer carries the estimate, the actual, and per-step timings; --dry-run shows the estimate without running.
4. The gateway tools pass the estimate through, so a vendor assistant can tell the person how long apps_discover or apps_build is likely to take, and the live-route time limit is chosen from the estimate rather than a fixed 25 seconds (hosted side: public contract wording only, filed in the hosted store).
5. bashy apps stats (or the existing stats verb, if it fits better: say which) summarizes the history: per stage and per door, runs, median, 90th percentile, failure rate, last run.
6. History is local to the machine, bounded in size, and removed by bashy apps remove only for the app removed; it is never sent to the gateway except as the estimate numbers.

Verification: unit tests with a fake clock for the spans, the metrics and the estimate (first run, then a run with history, then an outlier); the leak test in item 1; a test that a slow door shows up in the per-step timings and in stats. Report what was not verified.

Depends on B17 (same files): start from the bashy origin/main that contains it. Design: docs/design-portal-discovery.md (privacy rule: the profile stays on the machine). Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Branch s781/b18-apps-telemetry in the bashy submodule of your run workspace; regenerate the embedded mirror; push the branch yourself; no pin bumps; no side clones; targeted tests only; containers only on the bashy base image.
