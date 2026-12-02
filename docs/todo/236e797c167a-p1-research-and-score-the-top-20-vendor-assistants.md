---
id: 236e797c167a
kind: task
title: 'P1: research and score the top 20 vendor assistants and top 8 services with the ranking criteria (reach, openness, free access, collaboration fit, effort, risk); record facts with sources and verified dates in the vendor catalog (new fields rank, score, level); unknowns stay unknown. Plan docs/plan-vendor-integration-ranking.md.'
seq: 3424
status: done
priority: p1
labels:
    - vendors
created: 2026-12-01T19:00:23.985089Z
assignee: claude-opus5
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
closed: 2026-12-02T01:47:45.311514Z
closed_by: claude-opus5.5
---

## Delivery note (conductor, 2026-12-01)

Output: `docs/vendor-ranking-2026-12.md` (umbrella, public: no hostnames or private data) with one scored
row per vendor (reach, openness, free access, collaboration fit, effort, risk; weights per the plan), the
facts behind each score with source URLs and `verified: docs|live YYYY-MM-DD`, and the starting level
(L0-L5). Assistants: at least ChatGPT/dots, Claude/Duet, Gemini/Spark/Antigravity, Meta AI/Muse,
Microsoft Copilot (consumer), Mistral Le Chat, Perplexity, Grok, DeepSeek, Qwen, Kimi, OpenCode, VS Code
Copilot, Cursor, Goose, Kiro, Kilo, Cline, Codex CLI, Claude Code. Services: Google, GitHub, Microsoft
(Outlook/OneDrive), Apple iCloud, Dropbox, Notion, Slack, WhatsApp. Verify from official vendor pages;
mark secondary sources; unknown stays unknown. Then add or update vendor catalog entries in bashy
`internal/agentos/connect_recipes.yaml` using the EXISTING fields only (settings, steps, free_tier,
automation, desktop, reference, cli) for assistants that support a custom connector, with the catalog
tests passing; rank/score/level fields are P2's. Commit trailers Sprint 771 / Story P1.

## Review (conductor, 2026-12-01)

Delivered by run 86 (claude-opus5): `docs/vendor-ranking-2026-12.md` (21 assistants, 8 services; facts
sourced and dated; unknowns kept; secondary sources flagged). Accepted on content. Catalog entries are bashy
commit 56b09e35, parked on branch `s771-p1-catalog` while bashy main is frozen for rc.42; merge after the tag
together with V17 and P5, then land the umbrella doc with the bashy gitlink.
