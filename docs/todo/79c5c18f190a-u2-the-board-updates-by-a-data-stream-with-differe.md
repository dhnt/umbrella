---
id: 79c5c18f190a
kind: feature
title: 'U2: the board updates by a data stream with differential changes; the page shell paints at once and data follows'
seq: 3527
status: assigned
priority: p1
created: 2026-12-03T23:34:01.289174Z
weave: 174
assignee: muse-wonder
sprint: 784
sprint_id: da66c35a-e050-5bf9-ae67-cb2fe3a31686
sprint_title: 'Sprint board UI: the Needs-you card keeps what you type; live updates by stream instead of a page refresh'
---

Owner request 2026-12-03: replace the 15-second full re-render with streamed updates, which also makes the page appear immediately with data arriving after and later updates being differences. Behavior: the board shell (chrome, filter bar, empty columns) paints before any data request finishes; the first snapshot and later changes arrive over one stream from the local console (a WebSocket, or server-sent events if that is the smaller robust choice here: say which and why in the delivery); the server sends differences keyed by card, story, run and request id, and the page patches only the nodes that changed; on disconnect the page reconnects with backoff and resyncs from a snapshot; if the stream cannot be opened the existing poll is the fallback, never both at once; the same access checks as the existing board API; no new dependency unless the repository already carries it. Verification: DOM tests that a difference patches one card and leaves siblings (and any focused input) untouched; a server test that a state change produces one difference event and that an unauthorized client is refused; reconnect resyncs; the fallback poll starts only when the stream fails. Depends on U1's rule that an edited row is never replaced. Code: yoke pkg/webconsole (artifact/board.js, board.html, the board API in api.go; DOM tests beside them such as board_needs_dom_test.go). The board is served at /sprint/ on the local console. Existing front-end code stays JavaScript; any new server code is Go. In the yoke submodule of your run workspace, branch from the current yoke origin/main; push the branch yourself; no pin bumps; no side clones; targeted tests only: GOWORK=off go test ./pkg/webconsole/ -run '<yours>'. No Chrome or browser tests on this machine: use the existing DOM test harness.
