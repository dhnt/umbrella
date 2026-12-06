---
id: b9c5c79adbfe
kind: enhancement
title: 'Account seat for every gateway caller: replace the merged home-outpost seat with product@<profile-id>'
seq: 3750
status: done
priority: p0
labels:
    - chat
    - mcp
created: 2026-12-06T06:36:06.014113Z
assignee: codex-gpt6.2-astra
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T15:27:34.513952Z
closed_by: claude-opus5.5
---

Owner decision 2026-12-05 night (recorded on 71b47dca, umbrella 2894e4017): every assistant reaching bashy through the dhnt gateway, with or without outposts, has the account seat product@<profile-id>; agents on an outpost keep agent@outpost; the home-outpost design (c) is withdrawn.

Design (c) is already merged: bashy 609d78d0/a746ebb0 (gateway chat calls bound to the owner's implicit home seat), bashy ca6809b3/8806fda3 (connector chat seats from per-product owner homes), yoke 9cb197e8/a0093e5d/c7d24172 (owner-card agent entries, product homes from the owner card). This story replaces that seat binding; read those commits first.

Change: (1) the gateway's acting seat is product@<profile-id> (product from the OAuth client, one seat per product per account); (2) one account branch in the existing bus resolver (IsRemoteAddress/Send, ResolveRemoteParticipant, admission): an account ID as host part is served through the delivery buffer (2ef7892d), never relayed; (3) admission only when the gateway sign-in owns that account and the account is in the room; (4) remove the per-product home entries from the owner card and their helpers unless another caller uses them (check with yc refs); (5) rooms display product and profile name, never the raw ID; (6) errors name cause and fix. Keep the tool names and the target-outpost parameter of run/delegate.

Acceptance: sandbox e2e with a fake connector: a phone-style caller of an account with two outposts, one offline, posts and reads with no home set; an account with no outpost does the same; a caller not owning the account is refused with cause and fix; existing gate cells stay green. Independent read by a different vendor before merge.
