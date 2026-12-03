# Shared context and memory for named bashy agents

Sprint 776, story S7 (`dd130156c875`). Status: design, for operator review.

## Problem

A conversation or a job belongs to a *name* (`steward`, the manager of
sprint 776, the fleet agent `muse-wonder`, or a person's private chat with the
steward). Today it is stored under the *backing binding* instead. When the
tool or vendor behind that name changes, the context is gone:

| Store | Keyed by | Survives a switch? |
|---|---|---|
| meet private chat `dm-<seats>` (`yoke/pkg/meet/room.go`) | the concrete agent | no |
| chat transcript `~/.bashy/sessions/logs/<h>.log` (`yoke/pkg/chat`) | the agent claim id; kept 7 days | no |
| kb agent ring `<YCODE_DATA_DIR>/kb` (`yoke/pkg/recall`) | `kb.ToolID()`; ycode only | no |
| fleet instance UUID (`yoke/pkg/fleet/instance.go`) | the instance; within one frozen set of bindings | partly |
| handoff record `~/.bashy/handoff/<id>.json` (`yoke/pkg/handoff`) | project roots, with an optional `Role` | yes, but only read by `resume` |
| steward journal `~/.bashy/steward/<scope>` | machine and account | yes, steward only |
| sprint card continuity plus lease (`yoke/pkg/weave/weave_story.go`) | the sprint | yes, sprint only |

The two use cases the operator named:
1. **The steward's private chat survives a switch of backing agent.**
2. **Sprint-manager handover:** a new manager takes the seat by reading the
   role's memory, without needing a fresh briefing.

## Decision: one key, a thin index, existing stores

**Memory key.** A stable name, independent of any binding:

| Kind | Key | Example |
|---|---|---|
| a role on the host | `role:<address>` | `role:steward`, `role:conductor:776` |
| a fleet agent | `agent:<name>` | `agent:muse-wonder` |
| a private chat with a role | `dm:<human>:<role>` | `dm:<operator>:steward` |

Role addresses reuse meet's existing role vocabulary (`isRoleAddress`,
`steward`, `conductor:N`). The address `conductor:N` is already how the board
names the manager of sprint N, so no new name is invented.

**Location.** `~/.bashy/agents/<key-slug>/`, mode 0700 (the directory is new and
nothing else uses the name). It holds only two things:

- `notes.md`: durable facts the name has learned, such as preferences, standing
  instructions and pitfalls.
  - It is plain Markdown that a person can read and edit.
  - It is capped at 16 KiB. Past the cap, the next checkpoint asks the holder to
    rewrite it shorter. Nothing is truncated silently.
- `index.json`: pointers, not copies. It records:
  - the meet room id(s) bound to the key;
  - the latest handoff record id written for the key;
  - for a `conductor:N` key, the sprint uuid, whose card holds the continuity
    record and lease.

Everything else stays where it lives now: transcripts in meet, continuity in
handoff records and on the sprint card, the steward's history in its journal.
This adds no second copy of the truth (the same rule as `handoff.Record.Continuity`).

**Write paths**, mostly existing:
- **On switch, stop or handoff:** the outgoing holder already writes a handoff note
  (`stewardWrapUp`, `sprint handoff`). Setting `Role` to the key and recording
  its id in `index.json` is the only change.
- **During work:** a new `bashy memory note KEY "fact"` appends to `notes.md`.
  The holder of the key may write it, and the owner always may.
- **Sprint checkpoint:** `sprint checkpoint` already writes the card's continuity
  record. It also touches `index.json` for `role:conductor:N`.

**Read path: one assembler, injected at launch.** `agentmem.Brief(key)` returns
a bounded block, at most 24 KiB, built from:
1. `notes.md`;
2. the continuity and next action of the latest handoff record for the key;
3. for `conductor:N`, the sprint card's continuity record (a pointer, read live);
4. the last 20 turns, at most 8 KiB, of the bound meet room.

It is prepended to the instruction wherever a holder takes a seat:
- `steward start` and `steward switch`, replacing the separate handoff-note
  injection inside `stewardBootstrapBrief`;
- `sprint take`, `sprint start` and the first turn of a sprint-assigned manager;
- each turn of a role-keyed private chat (`dm:<human>:<role>`), routed to the
  current holder of the role.

This injection is about identity, not retrieval, so it is on by default and does
not depend on the `BASHY_KNOWLEDGE` experiment.

**Privacy.**
- `dm:` keys are read only when serving that person. They are never merged
  into a `role:` brief.
- Directories are 0700 and owned by the host account.
- When S583.5 (circle-isolated knowledge) lands, keys carry the circle and the
  same filter applies.
- Before a brief crosses a host, it goes through the existing handoff redactor
  (`handoff/redact.go`).

**Not used:**
- ycode memex is not wired in anywhere: `Prewarm` is never called and the
  `yc remember` verb does not exist.
- kbmemory needs a database target. That is too heavy for an identity brief.

Either can index `notes.md` later; neither is needed now.

## Sprint-manager handover with this design

1. The outgoing manager runs `sprint handoff 776 -m …`. The handoff record is
   written with `Role=role:conductor:776`, and `index.json` points at it.
2. The incoming manager runs `sprint take 776 --owner NEW`. Its first
   instruction begins with `Brief(role:conductor:776)`: notes plus the latest
   handoff plus the card's continuity plus the tail of the sprint's meet room.
3. Nothing is re-briefed by hand. The lease and epoch work exactly as today.

## Stories (proposed; small, in order)

| # | Story | Module |
|---|---|---|
| M1 | `pkg/agentmem`: key parse and slug, directory, `notes.md` read and append with cap, `index.json`, `Brief(key)` assembler from handoff, card and room (each source behind a small interface for tests) | yoke |
| M2 | `bashy memory show\|note\|edit KEY` verb (a thin adapter over M1) | bashy |
| M3 | Inject `Brief` at `steward start/switch` and at `sprint take/start`; handoff writes set `Role` and update `index.json` | bashy, yoke |
| M4 | Role-keyed private chat: `dm:<human>:steward` room; turns route to the current role holder; `Brief` on each turn (replaces S7's original DM change) | yoke meet |

The acceptance tests are unit tests per story, plus one gate-host scenario:
1. Chat privately with the steward.
2. Run `steward switch codex`.
3. Ask "what did I tell you earlier?", which codex answers from the brief.
4. Hand sprint 776 to another manager, who names the next action without being told.

## Non-goals

- Vector search over memory.
- Syncing memory across hosts. The cloud stays a thin hub, and cross-host reads
  are a later story.
- Replacing the steward journal, handoff records or the sprint card.
