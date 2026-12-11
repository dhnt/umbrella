---
id: e78a4e636b18
kind: feature
title: 'owner content store: outposts push today (and later page/teamspace) to the hub; dhnt.io serves it instantly; push on change'
seq: 3866
status: done
priority: p1
labels:
    - cloudbox
    - outpost
    - today
created: 2026-12-09T04:14:30.087732Z
assignee: codex-gpt5.6-sol
sprint: 816
sprint_id: 6986b26b-dd96-57e0-a10b-58a6609e2f36
sprint_title: 'today, wave 3: chat by intent, shopping, tasks on today'
closed: 2026-12-09T09:38:43.537708Z
closed_by: claude-opus5.5
---

Owner decisions 2026-12-08 (while testing today on dhnt.io): today must answer within 3s, must never need a hub deploy to change, and is each person's own content. Push model, push on change.

Hub (one release, then stable):
- Table owner_contents: owner (lowercased email), kind (today; later page, teamspace, ...), key (optional sub-key, e.g. a group; default ""), content_type (application/json | text/html), body (cap 256 KiB), digest, host (pushing outpost), updated_at. Unique (owner, kind, key).
- PUT /api/v1/content/{kind}[/{key}] with the owner's outpost token. Push on change: the request carries the digest; same digest = 200 unchanged, no DB write. Rate limit 1 push/min per (owner, kind, key): 429 + Retry-After. GET for the owner (agents, MCP today reads it instantly).
- dhnt.io signed-in root: fixed top layout in a <div>, then the stored today. The push decides how it is shown: data (dhnt.today/v1 JSON) renders inline in the hub's fixed default layout; HTML renders in the sandboxed frame (opaque origin; owner: security is not a concern for one's own content, the frame keeps a compromised machine off the dhnt.io session). Nothing pushed yet: "not pushed yet" with the fix command. Live query stays only as a fallback (or goes).
- Supersedes the pull-frame in a hosted release candidate (built, NOT deployed) and the hub-drawn page.

Outpost / bashy:
- bashy today push [--html]: posts today --json (or the app's page.html render) with its digest; skips when unchanged locally.
- The outpost runs it every minute (and a 15 min heartbeat so the page can say "last updated").

Cost (estimate, current plan: one small hub instance and the smallest hosted database plan assumed): today summary is ~2 KB (1 KB gzip). Always-push 1/min fits ~5-10k people (DB writes are the limit); push-on-change ~20k+ (hub requests are the limit). No extra cost within those; beyond, add hub instances, then raise the database plan.

Acceptance: an outpost push appears on dhnt.io and in MCP today within one push interval without contacting the machine; an unchanged push writes nothing; the 61st push in a minute gets 429; HTML push renders framed, JSON inline; offline outpost still shows its last push with its time. Gate host tests + one live check on the dev box.
