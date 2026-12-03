# Always-on steward: one seat, a switchable backing agent, one way to chat

## Why

Every outpost host should have one agent that is always on. People reach it
by one address, `@steward`, and can switch the agent that does the work
(claude, codex, muse, agy, zcode, ycode) at any time without losing context.
For a person who does not use a vendor assistant, the steward stands in for
one.

## What already exists

- **The seat:** `bashy steward start` / `stop` (`bashy/internal/agentos/steward.go`).
  - It chooses an agent (`steward_select.go`), runs it in the background under
    a pty, and a supervisor keeps it going (`steward_supervise.go`).
  - `--force` replaces the agent after collecting a handoff note.
- **The room:** meet has a built-in permanent `steward` room
  (`yoke/pkg/meet/permanent.go`). `PermanentRoomConfig.Agent`, `Band` and
  `AutoStart` can be set in `rooms.json`.
- **Triage:** a cheap mediator sorts what reaches the steward
  (`steward_mediator.go`). It is a function, not a second seat.
- **Agent registry:** `yoke/pkg/fleet/baseline/{tools,agents,rosters}`, resolved
  by `Catalog.Binding`.
- **Private chats:** `dm-<human>-<agent>` rooms, with app-pair scopes
  (ask, control, approve) (`yoke/pkg/meet/relay_dm.go`, `dm_frontdoor.go`).
- **Tray:** `bashy/examples/tray`. Extra menu items come from
  `~/.config/bashy/tray.yaml`.

## Gaps

1. Nothing starts the steward automatically.
2. No saved agent choice and no verb to switch the agent.
3. Private chats are keyed by the concrete agent, so switching the agent loses
   the history.
4. The gateway `delegate` directive hard-codes claude, codex, agy and muse.
5. genie is not the front.
6. The tray has no built-in way to chat.

## Decision

Use the same meet room, not a new chat UI. Everything goes to `@steward`.
- Host matters go in the shared `steward` room.
- Personal conversations go in a private chat with the steward
  (`dm-<human>-steward`), keyed by role.
- A switch is an event in the timeline, with the handoff note.

genie is the front function: it triages, answers simple requests on a local
model, and routes the rest. It is not a second seat. When the steward stands
in for a vendor assistant, the genie front and a daily budget cap are required.

## Stories

| # | Story | Module |
|---|-------|--------|
| S1 | Auto-start: `steward.yaml` service unit (off by default); `steward start` reads `rooms.json` `steward.agent`, falls back to selection | yoke, bashy |
| S2 | `bashy steward switch <agent>`: validate with `Catalog.Binding`, save, `--force` handoff, post the switch to the room | bashy |
| S3 | Owner-only `@steward switch <agent>` in the room maps to S2 | yoke, bashy |
| S4 | Gateway `delegate` worker list from the catalog/roster, so zcode and ycode are accepted (login probe kept) | yoke |
| S5 | genie front: `steward.front: genie` replaces the mediator call; daily budget cap | bashy, ycode |
| S6 | Tray "Chat with steward": opens the private chat (`?dm=steward`) in the tray window; enabled only while meet answers | bashy |
| S7 | Shared context/memory for named agents under `~/.bashy/`, so any role or private chat survives an agent switch (design first) | yoke, bashy |

Order: S6 and S7 (design) first, then S1, S2, S4, S3, S5.

## Non-goals

A new chat UI; a second seat; outpost code changes; a hosted deploy (hosted
parts ride the release train).

## Verification

- Unit tests per story, run in the touched packages.
- End-to-end on the gate host:
  1. Turn the unit on, then post to `@steward`.
  2. `steward switch codex`: the handoff note shows in the room, and the
     next reply comes from codex.
  3. Restart: the saved agent comes back.
  4. Tray item: disabled while meet is down, opens the private chat when it
     is up, and a second click focuses the existing window.
