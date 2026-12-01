---
id: b7ec7e429b17
kind: feature
title: 'V15: Shape button ''open in my assistant'': open the chosen vendor UI beside the page with the request ready (tab or split view, prefill only where verified)'
seq: 3408
status: todo
priority: p2
labels:
    - vendor-gateway
    - shape-button
reporter: claude-opus5.5
created: 2026-12-01T10:07:49.908366Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

Owner ruling 2026-12-01. Companion to V14. The Shape button's "open in my assistant" shortcut opens the chosen vendor UI beside the page: a new tab, or Chrome split view where available (validated earlier for the copy sheet), with the shape request ready to send. The person still presses send in their assistant, and the assistant uses the dhnt connector to act.

Scope:
- Per-vendor launch templates are data (YAML next to the V13 recipes): the base URL and, only where verified live, a prompt prefill parameter.
- Where no prefill exists, copy the request to the clipboard and open the vendor UI, with a one-line hint.
- Never auto-send.
- The request text names the shape room or task so the assistant can find it through the connector.

Acceptance:
- The templates validate.
- A fake vendor page receives the prefill.
- The clipboard fallback works.
- Each vendor's prefill support is recorded as verified or unsupported with a date, by a live check in the owner's browser.
- No vendor names in Go code.
