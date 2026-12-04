---
id: bd8d4071f62d
kind: feature
title: 'G2h: Hosted gateway accepts the Google OAuth redirects (Gemini per-user, Antigravity local and remote)'
seq: 3591
status: todo
priority: p1
created: 2026-12-04T18:58:46.956708Z
sprint: 787
sprint_id: dd73f5d9-4779-5a23-b8e7-0b8f100871d0
sprint_title: 'Google native pilot: bashy gateway behind Antigravity and Gemini'
---

Split out of G2 at the 2026-12-04 triage. G2 planned to queue a hosted
change "if needed". It is needed: the Gemini per-user redirect was rejected
live on 2026-12-01. The Gemini web and mobile apps are the surfaces most
people will use, and this change is the only thing between them and bashy,
so it is a story of its own and starts as soon as G2's fake-gateway test
names the exact redirect shapes.

Scope: the hosted gateway's OAuth redirect allowlist accepts the Gemini
per-user redirect pattern and both Antigravity callbacks (local app and
remote agents), by pattern where the vendor issues one per user, with no
wider match than the documented shapes. Public wire contract only in this
repository; the change itself is filed in the hosted service's own store.

Repository: hosted service. Depends on: G2. Acceptance: merged to the hosted
dev branch and verified on the gate host against the three redirect shapes,
plus a refused look-alike; ships with the next release train. Live sign-in
is a train item, not sprint acceptance.
