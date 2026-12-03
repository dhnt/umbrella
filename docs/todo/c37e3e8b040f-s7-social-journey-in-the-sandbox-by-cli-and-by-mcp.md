---
id: c37e3e8b040f
kind: feature
title: 'S7: social journey in the sandbox, by CLI and by MCP: request write access, approve, visibility, card, embed, agent route, follow, sync, reach, chat'
seq: 3511
status: todo
priority: p1
labels:
    - hosted
created: 2026-12-03T20:40:19.296549Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
---

Owner 2026-12-03: every feature on niwota.info (the social network: profile, visibility, cards, embed, agent reach, contacts, sphere chat) has one-way parity: bashy must support every operation, via the bashy CLI or bashy MCP (owner, 2026-12-03: "via mcp or cli of bashy"), so the user's agent can do it. Users are not expected to turn things on by hand in a web page. Rule of record: one-way UI->CLI parity (every web action has a CLI path), applied to the social features.

Finding that motivated it (test by the Sprint 779 conductor, 2026-12-03): an agent on the owner's paired host could not publish the owner's card.
- `bashy profile show` with the host pairing token works (profile c06f0018..., visibility private, no card).
- `bashy profile visibility public` with the same token: 403 insufficient_scope. PUT /api/v1/profile requires profile:write (S777 decision).
- `bashy token create --scope profile:write` is impossible: minted scopes must be a subset of the caller's, and neither the pairing token nor the owner's vault token holds profile:write.
- The vendor-assistant gateway's profile tools are read-only.
Root cause: S777 made writes need profile:write, but gave agents no way to obtain that scope. The only path today is a human minting a token in the web console.

Inventory (2026-12-03): hosted routes GET/PUT /api/v1/profile, GET /api/v1/profiles[/:id], POST /api/v1/peer/chat-ticket. bashy verbs: profile show|set|visibility|card (set, agent)|embed; contacts add|export|list|log|reach|scope|show|sync; sphere chat. The verbs exist; the gap is authority, not commands.

Change:
1. Agent scope request with one owner approval. When a bashy social write gets a 403 for scope, bashy raises a request for exactly that scope through the existing approval chain (`bashy approve`: agent -> sprint manager/steward -> human; the owner approves in the console or notifications). On approval, a token limited to that scope is minted into the host's vault (never printed) and the write retries. Non-delegable tags stay with the human. The default stays private: nothing is published without the owner's yes. Do NOT give pairing tokens profile:write by default.
2. Agent-complete social journey: on a paired host, with only owner approvals, an agent can set visibility, set card fields, set the embed URL, add agent-reach entries, follow, sync, reach, and send a sphere chat message. The vendor-assistant gateway exposes the same operations (approval-gated writes), so a user can do it from their assistant.
3. Both surfaces: every social operation is a bashy CLI verb AND a typed bashy MCP tool (`bashy mcp tools`, served locally by `bashy mcp serve` and reachable from a vendor assistant through the gateway), with the same approval-gated writes. One implementation behind both; no second code path.
4. Parity guard: a test enumerates the hosted profile/contacts/chat routes (the route goldens) and fails when one has no bashy CLI verb or no bashy MCP tool, so a new social feature cannot ship web-only. New niwota pages (e.g. 40fd6233) add no web-only operation.

Accept: an A/O/C sandbox e2e (cloudboxfake, no LLM) where the owner's agent, once through the CLI and once through the bashy MCP tool, asks, the owner approves once, and the card is public at the profile origin; a hidden profile stays an identical 404; the parity guard test; and a live check on the next hosted train: the owner's agent publishes the owner's card on niwota.info (story 66dc8fe6's live row). Hosted changes ship with the train.
