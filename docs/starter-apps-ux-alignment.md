# Starter apps against the dhnt user-experience model

Audit, 2026-12-10. It compares the shipped starters (`bashy/examples/{artisan,
professional,storefront,household,club,today}`) with the owner's model of the
dhnt experience, and lists the gaps that the alignment sprint closes.

## The model

1. **The vendor assistant is the UI.** bashy (CLI, with MCP implied) is the
   only tool a person needs, and it is enough. "see dhnt.io" connects bashy to
   the assistant once.
2. **Tool as a service.** Every app is a tool offered as a service. It has an
   owner/member facet and a producer/consumer perspective, and is shaped from
   either side.
3. **Data first.** Every operation is a CLI verb with data output, and that
   verb is also an MCP tool. A UI for a person is optional. It can be composed
   on the fly from the data or the CLI, at the person's request or to suit the
   context.
4. **A circle of owners.** Agents work inside a circle of owners, talk to each
   other and work together. Work is delegated and escalated through the
   built-in chain of command (`bashy team chain`, `bashy approve request`,
   `bashy today answer`, cross-owner `--ref owner:ID` over chat).
5. **New apps on the fly.** A new starter can be made from a brief quickly,
   using the kb recipe `create-a-shapeable-app-from-a-brief` and the shipped
   samples.
6. **Open, not closed: the rod, not the fish.** bashy is a toolkit that grows,
   not a fixed product. Any person or agent adds, shapes or replaces a command
   by registering it (`bashy commands add`, CRUD on the command registry) and
   shapes it with `bashy shape`. A starter is a sample to copy and extend.
   It is not a sealed app.
7. **People are spoken to in dhnt-lang.** When a person is involved, the
   agent uses the common dhnt sentences: the fixed, numbered phrasebook, its
   four question forms for a person (for example P1
   `bashy approve request`), and words with a precise meaning. The official
   list is `dhnt/dhnt` `sentences.md`, carried in kb
   `dhnt-sentences-the-fixed-commands-agents-say`.
8. **Third parties through Bash# skill-scripts, at every tier.** An outside
   service or tool is reached only through a registered command whose
   skill-script wraps it in a Bash# fenced block. That holds on every tier:
   userland, workplace, sandbox, sphere, cluster and cloud.

9. **Go for services; `go.mod` pins everything.** Bash# can run fences in
   many languages, but an app's server or service is written in Go. Every
   package, Go or not, that a fence uses is pinned by the app's `go.mod` and
   `go.sum`. Bash# requires this, and it is how versions are managed. Today
   every starter server is Go, with a stdlib-only `go.mod` (no `go.sum`
   needed); a third-party sample (S8) must add its pin there.

## Matrix

Legend: **ok** means the code meets the principle, with evidence; **gap**
means it does not; **n/a** means the principle does not apply. Paths are under
`bashy/examples/`.

| Principle | artisan | professional | storefront | household | club | today |
|---|---|---|---|---|---|---|
| Data file is the source of truth | ok `studio.json` | ok `practice.json` | ok `catalog.json` | ok `household.json` | ok `club.json` | n/a (combiner) |
| Agent document `/<app>.json` | ok `agent.go` | ok `agent.go` | ok `/catalog.json` | **gap**: none, only `/api/state` | ok `agent.go` | ok `dhnt.today/v1` |
| `/today.json` row feed | ok | ok | ok | ok | ok | n/a |
| Owner/member facets as data | ok `facets.json` | ok | ok | ok (see S3 note) | ok (reference) | scope split (`--group`) |
| Producer/consumer perspective declared | **gap**: implicit | **gap** | **gap** | **gap** | **gap** | n/a |
| Visitor options (curated consumer shaping) | ok | ok | ok | **gap**: `[]`, no `options` verb | ok | n/a |
| A CLI verb for every operation | partial | **gap**: brief/profile edit | **gap**: no update | ok add/done/remove | ok add/update/remove | ok |
| Verb = MCP tool | ok | ok | ok | ok | ok | ok |
| Behaviour contract (conform) | **gap** | **gap** | **gap** | **gap** | **gap** | partial (`testdata/contract_test.go`) |
| View composed on the fly | handwritten `pages.html` | same | same | same | same | ok (`show-app`) |
| Owner decisions go through the chain | **gap** | **gap** | **gap** | **gap** | **gap** | ok (cross-owner approvals) |
| Delegate a decision to a role facet | **gap** | **gap** | **gap** | **gap** | **gap** | n/a |
| Tests | Go + CLI | Go + CLI | Go + CLI | Go + CLI | Go + CLI | Go + contract + acceptance |
| Extend by registering a verb (rod not fish) | partial: kb route B registers with `commands add`; README never says how to add a verb | same | same | same | same | n/a |
| Person-facing text and questions in dhnt sentences | **gap**: refusals are free text, no P-form question | same | same | same | same | partial (`today answer`) |
| Third-party integration sample (Bash# fence, per tier) | **gap** | **gap** | **gap** (payment, pickup notice) | **gap** | **gap** (announcement to email or chat) | n/a |

**Onboarding from "see dhnt.io".** This is already specified and outside the
sprint. The kb page `use-dhnt-from-your-vendor-assistant` has the path for an
agent given only the link. Sprint 819 tracks the front-door check. The MCP
Registry entry `io.dhnt/bashy` waits for Sprint 820.

**New app from a brief.** The kb runbook `create-a-shapeable-app-from-a-brief`
(13-item starter bar; routes B copy-a-starter, A blank, C spec-first) was
validated in Sprint 823. Its bar does not yet ask for a contract, a verb for
every operation, a declared perspective, a free on-the-fly view or decisions
through the chain. A new app inherits only what its starter has.

## What already exists for the chain (checked at source)

- `bashy approve request` routes a typed decision up the team chain. A hop
  deadline makes it climb; risk tags (money, delete, access and so on) go to
  the final stop. See `docs/design-team-chain-of-command.md` §2.
- Cross-owner approvals (Sprint 816): the requester raises
  `bashy approve request --ref owner:<profile-id>`. The addressee answers once
  with `bashy today answer ID allow|deny`, and the answer travels back over
  chat (`today/runner/engine.bsh`, wire prefixes
  `[[bashy-approval-request]]` / `[[bashy-approval-answer]]`).
- None of the starters raises such a request. A visitor's request, booking or
  join becomes a record plus a `/today.json` row, which is something to read,
  not a decision routed to the owner's agent. A role facet such as organizer,
  sitter or staff controls rights only and is not a link in a chain.

## Gaps and the stories that close them

| # | Gap | Story |
|---|---|---|
| 1 | No conform `CONTRACT.md` in any starter; `starter.yaml` has no `base_contract` | S1 |
| 2 | Operations that exist only over REST (storefront update, professional brief edit) | S2 |
| 3 | Household: no agent document and no visitor options. The `sitter` falls back to `visitor`; confirm whether that is intended before changing it, because a private household may mean it | S3 |
| 4 | Producer/consumer perspective is not declared in data | S4 |
| 5 | Only `today` has an on-the-fly view; others need a fallback through the desk viewer | S5 |
| 6 | The kb recipe and starter bar do not carry 1–5 and 7 to new apps | S6 |
| 7 | Owner decisions and delegation do not go through the chain of command | S7 |
| 8 | Starters do not show how to extend them (register a verb), how to speak to a person in dhnt sentences, or how to integrate a third party through a Bash# skill-script on a tier | S8 |

The generic "views.json presenters" idea (todo `c0753c515485`) stays wontfix.
S5 reuses the existing desk viewer (data, then schema, then template, then
the kit page) and builds no new renderer.

## Out of scope

- Onboarding itself (Sprint 819 and 820).
- Restructuring `today`.
- New starters.
- Hosted deploys, which go out with the next release train.
