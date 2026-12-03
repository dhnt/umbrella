# Sprint 784 master execution plan — sprint board UI: keep what is typed; live updates

Filed 2026-12-03 from an owner report. Epic: sprint-board.

## Goal

A person can answer a Needs-you request on the sprint board without losing
what they typed, and the board updates by a data stream with differential
changes instead of re-rendering every 15 seconds.

## The gap

The board page (`yoke/pkg/webconsole/artifact/board.js`) reloads all data and
re-renders every 15 seconds. The new Needs-you card has an optional input box;
each refresh rebuilds the card, so anything typed is cleared. The owner could
not use it. The filter bar and open cards already survive a refresh; the
Needs-you rows do not.

The Needs-you row also names the asker ("open · normal · asked 48m ago · from
AGENT") with no way to reach them, although the sprint card already carries a
chat link beside the manager's name.

## Stories

| # | Story | Depends on | Acceptance |
|---|---|---|---|
| U1 `69cfb0912080` | The Needs-you card keeps what the person types across updates (value, focus, caret, chosen option); a row is rebuilt only when its request is gone or answered. Each row has the existing chat link beside the asker's name | none | A DOM test types, runs several refreshes with changed and unchanged data, and finds text, focus and option intact; an answered row disappears without touching the others; the chat link is present with the asker's name and absent when the asker is unknown |
| U2 `79c5c18f190a` | The board updates by one data stream with differences keyed by card, story, run and request; the page shell paints before data arrives; reconnect with backoff and resync; the existing poll is the fallback only | U1 | DOM tests that a difference patches one card and leaves siblings and any focused input untouched; a server test that a state change produces one difference event and that an unauthorized client is refused; reconnect resyncs; the poll starts only when the stream fails |

U2 chooses between a WebSocket and server-sent events by the smaller robust
change in this code, and says which and why in its delivery. Updates flow one
way, server to page, so either fits.

## Non-goals

A redesign of the board. New board features beyond the chat link. A new
front-end framework or dependency. Any release.

## Order

U1 first, small and urgent. U2 after it, on the rule U1 sets: an edited row is
never replaced.

## Rules

- Start on current heads; rebase before submitting.
- Existing front-end code stays JavaScript; new server code is Go.
- The same access checks as the existing board API.
- Targeted tests with the existing DOM test harness; no browser tests on the
  dev box.

## Owners, hosts, budget

The Sprint 781 conductor conducts. One worker per story. The dev box for
targeted tests. No paid runs.

## Risks and rollback

- U2 touches how every card updates. The fallback poll stays, so a stream
  fault degrades to today's behavior, with U1's fix.
- Rollback: both changes are confined to the board page and its API.
