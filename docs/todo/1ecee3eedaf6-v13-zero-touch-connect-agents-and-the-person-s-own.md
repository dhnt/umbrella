---
id: 1ecee3eedaf6
kind: feature
title: 'V13: zero-touch connect: agents and the person''s own browser add the cloudbox/bashy MCP connector to any vendor UI'
seq: 3406
status: done
priority: p0
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T08:57:40.419515Z
weave: 79
assignee: codex-gpt6.2-sol
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T09:04:49.282985Z
closed_by: claude-opus5.5
---

Owner requirement (2026-12-01): no person should have to set up the connection between their agentic tool and cloudbox/bashy by hand. Connecting must be as close to zero-touch as the vendor allows.

Problem: today a member copies https://ai.dhnt.io/mcp into each vendor's connector settings by following the docs/client-setup-*.md guides. That is a manual step for every vendor and every device.

Reuse (do not rebuild): Sprint 697 (done) already gives every shapeware site an in-page agent block, Markdown-first serving, /.well-known/mcp/server-card.json, /.well-known/agent-skills/ and an owner-set site MCP endpoint, and bashy `skills add` from a URL. Sprint 680 live mode drives the person's own logged-in browser; the browser extension is its human door. V5 provides the skill and the plugin manifest.

Scope: one generic connect path with three doors, tried in order.
1. Agent self-connect. The agent block and server card on ai.dhnt.io, dhnt.io and every shapeware site carry the master gateway URL and a short "connect" section. An agent given only that URL can tell the endpoint, the auth (OAuth 2.1; CIMD after V4) and the skill. A CLI agent that can change its own MCP config (claude mcp add, codex, opencode, gemini, muse) adds itself after asking its person once.
2. Browser-assisted. For hosted UIs that cannot add connectors themselves (Claude, ChatGPT, Gemini, Muse, dots, Duet, Spark), `bashy connect <vendor>` (working name) runs in the person's own logged-in browser through live mode, the hub or the extension. It opens the vendor's connector settings, fills in the URL and stops at the vendor's OAuth consent, which the person clicks. Per-vendor steps are DATA (a YAML recipe: settings URL, field and button selectors, and any install deep link the vendor offers, checked live), never Go branches. A recipe that no longer matches the page falls back to door 3 and reports the drift.
3. Guided fallback. A one-page connect sheet per vendor, generated from the same recipe data, with a copy button and the exact clicks.

Rules: consent is never automated. The OAuth consent and any vendor permission prompt are clicked by the person (one consent gate). No credentials are stored or typed by the agent. Follow vendor terms: where a vendor forbids automating its settings UI, its recipe is door 3 only. ai.dhnt.io and dhnt.io are on the hosted plane, so their change ships with the release train (public wire contract only here).

Acceptance:
- A fake agent given only https://ai.dhnt.io (fleet mirror) finds the gateway, auth and skill from the block or server card.
- A fake CLI agent's config gains the server after one confirmation.
- `bashy connect` drives a fake vendor settings page from a recipe up to a fake consent screen and stops there. A drifted recipe falls back to the sheet with a drift report.
- No vendor name in Go code (reviewers refuse it).
- Unit tests plus a V8 leg.
- Live per-vendor runs belong to the owner's V12.

codex-gpt6.2-astra rejected story 1ecee3ee: Public CLI, packaged extension and template delivery reviewed. The submission verifies a fixture; the release-train gateway and portal discovery wiring is still described as future setup. Complete the hosted dev integration (or prove existing integration) for both logical origins using the actual server handlers and candidate dependencies. Run the existing public discovery probe against each on the fleet mirror, following the served card and V5 digest. Provide the private candidate and gate verdict without deploying production. Keep the V13 public producer and its passing fake-settings, consent and drift results.

Amendment (owner, 2026-12-01): the per-vendor recipes become one **vendor assistant catalog**, one public data file with one entry per assistant (see docs/comms-strategy.md, "the term 'vendor assistants'"). Each entry records:
- the connect method;
- the settings path;
- the person's consent steps;
- the ladder steps supported;
- prompt prefill;
- status, with the date it was last verified live.

The landing page list (hosted assistant-connections data), the V15 launch templates and the kb page `connect-vendor-agent-uis` are generated from or checked against it.

Seed entries with the 2026-12-01 live results:
- ChatGPT/dots: works;
- Claude: works; Duet waitlisted;
- Gemini/Spark: works after the DCR callback fix ships;
- Meta AI/Muse: early access applied.

Acceptance addition: a catalog schema check, and a test that the landing list and the catalog agree.
