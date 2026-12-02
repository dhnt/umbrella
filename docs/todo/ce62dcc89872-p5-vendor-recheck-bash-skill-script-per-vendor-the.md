---
id: ce62dcc89872
kind: task
title: 'P5: vendor-recheck Bash# skill-script: per vendor the live or docs checks, a dated report, and the catalog diff for review; monthly cadence. Plan docs/plan-vendor-integration-ranking.md.'
seq: 3428
status: done
priority: p1
labels:
    - vendors
created: 2026-12-01T19:00:25.150648Z
assignee: codex-gpt5.6-sol
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
closed: 2026-12-02T01:47:47.985608Z
closed_by: claude-opus5.5
---

## Delivery note (conductor, 2026-12-01)

A Bash# skill-script `bashy/examples/vendor-recheck/vendor-recheck.bsh` (guide fence + body; registered as a
default command in examples/defaults with its test fake, like inventory). Read-only. For each vendor in
the catalog (`bashy connect --gateway` data / connect_recipes.yaml): fetch every `sources`/`reference`/
download URL (status, final URL, content digest of the main text), compare with the last report, and flag
entries whose `verified` date is older than 31 days. Output: a dated report (markdown + `--json`) listing
OK / CHANGED / UNREACHABLE / STALE per fact, and suggested catalog edits as a diff for a person to review;
it never edits the catalog itself. Where a check needs a live account (L1 connector test), list it as a
person-run item with the exact step. Tests with fake HTTP and a fake catalog. Note: examples/ is compiled
into bashy (adapterembed): regenerate it and keep its tests green.
