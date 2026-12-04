---
id: 79c5c18f190a
kind: feature
title: 'U2: the board updates by a data stream with differential changes; the page shell paints at once and data follows'
seq: 3527
status: done
priority: p1
created: 2026-12-03T23:34:01.289174Z
assignee: muse-wonder
sprint: 784
sprint_id: da66c35a-e050-5bf9-ae67-cb2fe3a31686
sprint_title: 'Sprint board UI: the Needs-you card keeps what you type; live updates by stream instead of a page refresh'
closed: 2026-12-04T00:15:41.664677Z
closed_by: claude-fable5.2
---

THIS RUN (review 1, continue your own work): your two commits are pushed as yoke branch s784/u2-stream (4cc98588). In the yoke submodule of your run workspace check out that branch, rebase it on the current origin/main, and finish it. (1) Your caveat is a blocker, not a note: the existing verifydom board tests that intercept /api/sprint (initial loading, Needs-you answering, the U1 typing test board_needs_dom_test.go, collapse, filter) must work with the stream as the primary path. Make them stream-aware with the same wrapping your new tests use, without weakening what each asserts. (2) Venue rule, binding: do NOT launch Chrome on this machine: no 'go test -tags verifydom' here at all (each headless Chrome launch pops a keychain dialog on the owner's desktop; your last run broke this rule). On this machine run only: go vet -tags verifydom ./pkg/webconsole/ (must compile), node --check on the script, and the plain server tests (go test ./pkg/webconsole/ -run 'BoardStream|DiffBoard|Board'). The conductor runs the whole verifydom suite once on the gate host afterwards. (3) List in your result every verifydom test you changed and what each still asserts. Push to s784/u2-stream yourself; no pin bumps; no side clones.


Owner request 2026-12-03: replace the 15-second full re-render with streamed updates, which also makes the page appear immediately with data arriving after and later updates being differences. Behavior: the board shell (chrome, filter bar, empty columns) paints before any data request finishes; the first snapshot and later changes arrive over one stream from the local console (a WebSocket, or server-sent events if that is the smaller robust choice here: say which and why in the delivery); the server sends differences keyed by card, story, run and request id, and the page patches only the nodes that changed; on disconnect the page reconnects with backoff and resyncs from a snapshot; if the stream cannot be opened the existing poll is the fallback, never both at once; the same access checks as the existing board API; no new dependency unless the repository already carries it. Verification: DOM tests that a difference patches one card and leaves siblings (and any focused input) untouched; a server test that a state change produces one difference event and that an unauthorized client is refused; reconnect resyncs; the fallback poll starts only when the stream fails. Depends on U1's rule that an edited row is never replaced. Code: yoke pkg/webconsole (artifact/board.js, board.html, the board API in api.go; DOM tests beside them such as board_needs_dom_test.go). The board is served at /sprint/ on the local console. Existing front-end code stays JavaScript; any new server code is Go. In the yoke submodule of your run workspace, branch from the current yoke origin/main; push the branch yourself; no pin bumps; no side clones; targeted tests only: GOWORK=off go test ./pkg/webconsole/ -run '<yours>'. No Chrome or browser tests on this machine: use the existing DOM test harness.
