---
id: 69cfb0912080
kind: bug
title: 'U1: the Needs-you card keeps what the person types across updates, and each request has a chat link to its asker'
seq: 3526
status: done
priority: p0
created: 2026-12-03T23:34:00.81846Z
assignee: muse-wonder
sprint: 784
sprint_id: da66c35a-e050-5bf9-ae67-cb2fe3a31686
sprint_title: 'Sprint board UI: the Needs-you card keeps what you type; live updates by stream instead of a page refresh'
closed: 2026-12-03T23:46:10.581093Z
closed_by: claude-fable5.2
---

Owner report 2026-12-03: the new Needs-you card is not usable when its optional input box is used, because the page re-renders every 15 seconds (board.js setInterval(load, 15000); renderNeeds rebuilds the card) and anything typed is cleared. Fix: an update never replaces a Needs-you row the person is typing in or has typed in: keep the input's value, focus and caret, and the chosen option, across any number of updates; rebuild a row only when its request is gone or answered; the same rule the filter bar and open cards already follow. Second: on each Needs-you row, next to 'from AGENT' (as in 'open · normal · asked 48m ago · from AGENT'), add the same chat link the sprint card already has beside the manager's name (conversationLink('dm', agent, ...)). Verification: a DOM test types into the input, runs several refreshes with changed and unchanged data, and finds the text, focus and option intact; a row whose request was answered elsewhere disappears without touching the others; the chat link is present with the asker's name and absent when the asker is unknown. Code: yoke pkg/webconsole (artifact/board.js, board.html, the board API in api.go; DOM tests beside them such as board_needs_dom_test.go). The board is served at /sprint/ on the local console. Existing front-end code stays JavaScript; any new server code is Go. In the yoke submodule of your run workspace, branch from the current yoke origin/main; push the branch yourself; no pin bumps; no side clones; targeted tests only: GOWORK=off go test ./pkg/webconsole/ -run '<yours>'. No Chrome or browser tests on this machine: use the existing DOM test harness.
