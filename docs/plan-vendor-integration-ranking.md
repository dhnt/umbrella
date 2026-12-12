# Plan: identify, rank and integrate vendor tools and services

Status: draft for owner review, 2026-12-01. Backlog Sprint 771 filed with it; nothing starts before review.
Context: vendor assistant integration is P0 (owner, 2026-12-01); the default user is one consumer with one
laptop; diversity of vendors plays in dhnt's favor; dhnt stays a thin hub.

## Goal

A ranked, re-verified list of vendors, and for each one an integration plan and level, kept as data in one
place: the vendor catalog (bashy `internal/agentos/connect_recipes.yaml`, rendered at
`https://ai.dhnt.io/connect` and in the kb). Every integration uses standard protocols only (MCP, OAuth,
MCP Apps, sanctioned install links); vendor differences are catalog data, never code.

## Two classes of vendor

1. **Assistants**: what people talk to. Chat apps and their always-on agents (ChatGPT/dots, Claude/Duet,
   Gemini/Spark, Meta AI/Muse, Microsoft Copilot, Mistral Le Chat, Perplexity, Grok and others), desktop
   apps, and agent CLIs and IDEs (Claude Code, Codex, Gemini and Antigravity CLI, OpenCode, VS Code
   Copilot, Cursor, Goose, Kiro, Kilo, Cline).
2. **Services**: where the person's data and messages already live, used as sources and destinations by
   bashy (share-docs, rooms, notifications): Google (Gmail, Drive, Calendar), Microsoft (Outlook,
   OneDrive), Apple (iCloud), Dropbox, GitHub, and messengers only as optional bridges (WhatsApp,
   Telegram, Slack).

## Ranking criteria (score each 0 to 3, weights in parentheses)

| Criterion | What it measures |
|---|---|
| Reach (3) | How many consumers with a laptop use it, in our first markets |
| Openness (3) | Custom remote MCP with OAuth for individuals, local MCP in its desktop app, sanctioned install links, published terms that allow it |
| Free access (2) | Can a person with no subscription use it with dhnt (the catalog's `free_tier`) |
| Collaboration fit (2) | Can its users take part in cross-vendor circles: pull loop, rooms, approvals, MCP Apps cards |
| Effort (1, inverted) | Work to reach the next level, given no vendor-specific code |
| Risk (1, inverted) | Policy or ban risk, waitlists, region limits, retiring features |

Score = weighted sum; re-ranked each quarter and whenever a vendor ships or retires a relevant feature.
Every input fact carries a source and a `verified: live|docs YYYY-MM-DD` date in the catalog, as
`free_tier` and `automation` already do.

## Integration levels (per vendor)

| Level | Meaning | Evidence |
|---|---|---|
| L0 Catalog | Facts recorded: how to add a connector, free tier, automation terms, desktop app, install route | Catalog entry with sources and dates |
| L1 Connects | The person adds `https://ai.dhnt.io/mcp` and calls a tool | Live check (the step-5 `hosts` test) |
| L2 Zero-touch | An agent or the person connects in one step: install link, CLI command, plugin, or the guided sheet | Fresh-host run |
| L3 In-chat UI | MCP Apps cards render (shape preview, room, app) | Live render check |
| L4 Collaboration | Its users take part in cross-vendor circles: rooms, share-docs, approvals, `next_steps` | The V8 cross-vendor e2e on fake clients, then live (V12) |
| L5 Listed | In the vendor's own directory | Only with the owner's explicit approval, one at a time |

Services use L0 to L2 (a bashy source/destination verb with tests) plus "time-boxed reference": the
service can issue a read-only, expiring link, which the thin-hub rule prefers over moving bytes.

## Starting ranking (2026-12-01, from today's verified research; re-score in story P1)

| Rank | Vendor | Today | Next level and work |
|---|---|---|---|
| 1 | ChatGPT (dots, desktop, Codex) | L1 live (dots sees it); desktop runs local MCP | L3 cards; L4 dots pull loop (V6) |
| 2 | Claude (Duet, Desktop, Code, Cowork) | L1 live; Free plan has 1 custom connector | L3 cards; Duet live check (Duet left research preview 2026-12-10 for Pro, Max, Ultra and Team, not EEA/UK/CH; claude.com changelog; custom MCP in scheduled Duet runs unverified) |
| 3 | Gemini (Spark, desktop, Antigravity CLI) | L1 blocked until v0.18.84 (now live) | L1 re-check live; L2 for Antigravity CLI |
| 4 | OpenCode (free floor) | L2: `bashy opencode --model big-pickle`, no account | Keep the free models list current |
| 5 | VS Code Copilot, Cursor, Goose, LM Studio | L0 (install links known) | L2: one-click badges on /connect (O3 done; verify live) |
| 6 | Meta AI (Muse) | L0; connectors in early access (applied) | L1 when admitted |
| 7 | Microsoft Copilot (consumer) | not researched | P1: verify custom MCP support |
| 8 | Mistral Le Chat, Perplexity, Grok | not researched | P1: verify custom MCP, terms, free tier |
| — | Kiro, Kilo, Cline, Qwen, Kimi, Zhipu CLIs | partly researched (free tiers) | P1: decide by score |

Services: 1 Google (Gmail, Drive) via `bashy google`; 2 GitHub via `bashy gh`; 3 Microsoft (Outlook,
OneDrive); 4 Apple iCloud; 5 Dropbox. Messengers stay optional bridges.

## Cadence

- Monthly: re-verify every L1+ vendor's catalog facts (connector path, free tier, terms) with a dated
  live or docs check; a changed fact updates the catalog, the kb and /connect in one change.
- Quarterly: re-rank; pick the next three integrations.
- On a trigger (a vendor ships, changes or retires something relevant): re-check that vendor now.

## Stories (backlog sprint, owner review before start)

| ID | Scope |
|---|---|
| P1 (236e797c) | Research and score the top 20 assistants and top 8 services with the criteria; record facts with sources and dates in the catalog (new fields `rank`, `score`, `level`); unknowns stay `unknown` |
| P2 (c0bc18a8) | Catalog schema: `level` (L0 to L5) with evidence per vendor, `kind` (assistant, cli, ide, desktop, service), and a `bashy connect --list` view; /connect and the kb render from it |
| P3 (45b992a3) | Next three assistant integrations chosen by P1's score (candidates: Microsoft Copilot, Mistral Le Chat, Perplexity), each to L1 or the documented reason it cannot |
| P4 (5cd6e365) | Services: Microsoft (Outlook, OneDrive) and Apple iCloud as bashy sources/destinations for share-docs, with time-boxed references where the service supports them |
| P5 (ce62dcc8) | Re-verify cadence as a Bash# skill-script (`vendor-recheck`): per vendor, the live or docs checks, a dated report, and the catalog diff for review |

## Non-goals

Vendor-specific code paths; scraping or driving vendor UIs where their terms forbid it; directory listings
without the owner's approval; enterprise admin integrations (later, by pull).

## Updates

- 2026-12-11 (web research, Sprint 846 input): Claude Duet out of research preview 2026-12-10 (verified, claude.com changelog). Claude Code scheduled tasks can be woken by `POST /fire` (verified, code.claude.com docs); the only documented external wake among the vendor agents. ChatGPT dots: scheduled tasks at most hourly; full custom MCP reportedly Business/Enterprise only (unverified). Gemini Spark: custom MCP by URL for US 18+ English, every write needs a manual confirmation (verified, Gemini help); reported renamed "Tasks in Gemini" (unverified). Meta Muse: custom connectors unverified. None has a public assistant API. Re-score in the next quarterly ranking.
