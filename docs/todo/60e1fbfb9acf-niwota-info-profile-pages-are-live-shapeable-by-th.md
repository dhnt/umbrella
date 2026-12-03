---
id: 60e1fbfb9acf
kind: feature
title: 'niwota.info profile pages are live-shapeable by their owner through their agents (outpost or vendor assistant): wish, preview, approve, undo; thin hub, digest-pinned'
seq: 3512
status: todo
priority: p1
labels:
    - hosted
created: 2026-12-03T20:48:14.455745Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
---

Owner 2026-12-03: a user's profile page on niwota.info (niwota.info/<id>) is live-shapeable by the user, through their own agents, when they have an outpost or a vendor assistant connected. Software shaping (wish -> candidate -> preview -> approve, undo) applies to the person's own public page, in line with "bashy is for agents": the user's agent does the work; the user only approves.

Who and how:
- A user with an outpost: their agent shapes the page with bashy (`bashy shape`, or the shaping MCP tools on the paired host).
- A user with a vendor assistant connected to the gateway: the same operations through the shaping-only MCP profile (/mcp/shape), as for other shapeable pages.
- Users with neither keep the default niwota page (40fd6233 chrome and card); nothing changes for them.

Constraints (decide the details in the Sprint 782 plan):
- Thin hub: cloudbox stores no page content. The shaped page is the user's artifact, kept on their host or their own storage, and the profile records only a reference to the approved version (URL plus content digest), like the card's embed URL. niwota.info serves only an approved, digest-matching version.
- Safe by construction: the shaped page renders only the user's own public card data and the approved artifact, inside the niwota chrome (dhnt mark, header, footer, Sign in), sandboxed (strict CSP, no third-party scripts, no access to session cookies). Visibility rules are unchanged: a private or unknown id is still the identical 404, never a shaped page.
- Live: an approved shape is visible at niwota.info/<id> within seconds; undo restores the previous approved version. When the user's host is unreachable, the page falls back to the default rendering of the public card (no hosted copy of the content).
- Agent-first parity (c37e3e8b): every shaping operation on the profile page is a bashy CLI verb and a typed MCP tool; the owner approves through `bashy approve` or the assistant's approval prompt, never by editing in a web form.

Depends on: c37e3e8b (scope request + owner approval; profile writes by agent) and 40fd6233 (the niwota page chrome).

Accept: an A/O/C sandbox e2e (cloudboxfake, fake model): C's agent shapes C's profile page from a wish, previews the candidate, C approves, niwota/<C> shows the shaped page with the digest checked; undo restores the previous version; the same journey through the /mcp/shape tools as a vendor assistant would call them; an unreachable host falls back to the default page; a hidden profile stays the identical 404; a tampered artifact (digest mismatch) is not served. Live check on the next hosted train: the owner's agent shapes the owner's niwota page.

## Showcase (owner 2026-12-03)

Owner: "this is a relatively simple and yet could demo shapeware feature". It's the flagship shaping demo of the social layer: a person asks their agent to restyle their own public page, approves the preview, and it's live on niwota.info. So:
- Priority p1; sequence it right after the minimum it needs from c37e3e8b (the owner-approval scope path) and 40fd6233 (the chrome), not after all of c37e3e8b's journey legs.
- Keep the MVP small: the shaped artifact is one self-contained static page (HTML+CSS, no scripts) built from the public card fields; one wish -> one candidate -> approve -> live; undo = previous approved version. Anything richer (multiple pages, media, layouts per circle) is a follow-up.
- Make it demo-ready: a short scripted demo (wish text, expected before/after screenshots, the commands or assistant prompts) in the delivery note, usable for the showcase. Claim only what ships.
