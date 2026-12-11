# Listing copy — one source for every store

Story B (`de8633e97b3e`), Sprint 819. This file is the single source every
store package in `docs/listings/` is generated from. A store field that
cannot hold a value here verbatim takes the closest field below and says
so in that store's `README.md`. No store invents its own copy.

Approved pitch (owner, 2026-12-08, in `docs/plan-bashy-discovery.md`):

> **dhnt bashy: your tools, apps and team, the same in every AI assistant.**

## Canonical fields

| Field | Value |
|---|---|
| Name | dhnt bashy (official form, all lowercase; "DHNT Bashy" only where a field forces title case; owner 2026-12-11). Technical ids stay `bashy` and `io.dhnt/bashy` |
| Publisher | dhnt |
| Subtitle (the pitch, carried in every listing) | dhnt bashy: your tools, apps and team, the same in every AI assistant. |
| Short description (≤100 characters, for the MCP Registry) | dhnt bashy: your tools, apps and team, the same in every AI assistant. (public beta) |
| Beta note (every listing) | Public beta. |
| Certification note (every listing) | No POSIX certification claim is made. |

## Description (long form, for store pages that allow it)

dhnt bashy: your tools, apps and team, the same in every AI assistant.

Install once and Claude, Codex, agy, Muse, OpenCode, ZCode and the rest
all work with the same tools and the same shared work, on computers you
own. Switch assistants or use two, and nothing is lost. If something
doesn't fit, ask for a change: only your version changes, and undo is
one step.

Every vendor's built-in tools stay with that vendor. dhnt bashy is the part
that stays the same across them, which is the reason to install it from
a listing. Software shaping is the reason to keep it.

Public beta. No POSIX certification claim is made.

## First prompt (per audience, from the discovery plan)

| Audience | First prompt in the listing | What the user sees |
|---|---|---|
| Claude, Codex, agy, Muse, OpenCode and ZCode on the person's machine | "Set up bashy, then show me what my other agents on this machine are doing." | One shell that behaves the same on Windows, macOS and Linux, and agents of different vendors that see and message each other |
| ChatGPT and Claude app stores | "Show me my today." Then: "Put deadlines first." | One page of what needs them, then their own version of it |

## Rules carried into every package

- Say "public beta". Make no POSIX certification claim.
- Carry the subtitle in every listing; the name alone reads as a shell.
- State the cross-assistant team claim as fact only after one run on
  real accounts after go-live (story C); until then the description
  above is the approved wording.
- The Sprint 772 hosted packages (`bashy/examples/vendor-gateway/plugin/`)
  are renamed to this source at submission time in story C: product name
  dhnt bashy, publisher dhnt, subtitle as above. Their checked-in files keep
  the `bashy-shapeware` skill name, which is an internal skill
  identifier, not the listing name.
- Bare link every listing points agents at: "see dhnt.io".
