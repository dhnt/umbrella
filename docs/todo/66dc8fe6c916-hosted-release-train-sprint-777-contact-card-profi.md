---
id: 66dc8fe6c916
kind: task
title: 'Hosted release train: Sprint 777 contact card (profile API + niwota.info page), on hosted dev since this note. Train checklist: niwota.info DNS + app domain/ingress active; session cookie domain; live: owner sets visibility public and a card, anonymous GET niwota.info/<id> shows only the public card, hidden id and unknown id return identical 404, bashy profile show/set and contacts sync with the paired host token, PUT needs a profile:write token. Not live until the train.'
seq: 3491
status: todo
priority: p1
labels:
    - release-train
created: 2026-12-03T07:54:10.19709Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
---

Also on hosted dev (6b4ea92): POST /api/v1/peer/chat-ticket for Sprint 777 sphere chat (story 6). Train live check: two members' outposts exchange a sphere chat message; a non-member gets the same 404 as an unknown id.

## Added to Sprint 779 (2026-12-03)

Release-train story for Sprint 777 (contact card + sphere chat). Hosted dev 6b4ea92 carries the
profile API, the niwota.info page and the chat ticket; public side is pinned at umbrella 4065710c0
(yoke b576479a, bashy bef9a273, outpost 4456ba1). Gate-host e2e passed 10/10 in 152 s.

Acceptance:
1. niwota.info DNS and the app domain/ingress are active; the session cookie domain is set.
2. The live checklist in the title passes (public card only, identical 404 for hidden and unknown
   ids, bashy profile/contacts with the paired host token, PUT needs profile:write).
3. Two members' outposts exchange a sphere chat message; a non-member gets the same 404 as an
   unknown id.
4. The owner's live check passes: Muse <-> dots through the contact card. Then Sprint 777 closes.
Owner: sprint manager with the owner, at the release train; no worker.

## DNS for niwota.info (2026-12-03, owner: not done, configure it)

State checked 2026-12-03: niwota.info is on the registrar's default DNS (Google Domains / Squarespace name servers) and resolves to the registrar's parking addresses, not to the front door. dhnt.io uses the same registrar with apex A records to the App Platform front door and www CNAME to the app's default domain.

Step now (before the train; harmless before the deploy, and lets the certificate issue at once at the deploy):
1. At the registrar's DNS for niwota.info: replace the parking A records at @ with the same two front-door A records dhnt.io uses (copy them from dhnt.io's apex A records in the same DNS console); optionally www CNAME to the same app default domain dhnt.io's www uses. Keep the existing site-verification TXT.
2. Verify: `dig +short A niwota.info` shows only the two front-door addresses.
At the train (release playbook): add the reviewed niwota.info domain and host ingress rule from the hosted app spec to the saved live spec in the same deploy; verify TLS and an unknown-id 404 on niwota.info in the smoke check.

## DNS done (2026-12-03)

Registrar DNS for niwota.info updated by the operator with an agent driving the logged-in browser: the four parking A records at @ replaced by the two front-door A records dhnt.io's apex uses. Owner then asked to remove the `*` wildcard A (parking): deleted; unknown subdomains now answer NXDOMAIN. Kept unchanged: www/test CNAMEs (Google Sites), MX, the site-verification TXT, presets. Verified the same day: the authoritative server and two public resolvers answer `dig +short A niwota.info` with exactly the two front-door addresses. Acceptance 1 remaining at the train: app domain + ingress in the live spec, session cookie domain, TLS and unknown-id 404 smoke.

## Train 2 result (2026-12-03, conductor claude-opus5.5)

Done on hosted v0.18.88 (deployment 6fce861e, record cloudbox docs/releases/v0.18.88.md):
- niwota.info DNS points at the front door (apex A records), the domain and ingress are in the live spec, and TLS is valid (CN=niwota.info, to 2027-03-03). No session cookie domain: the reviewed docs name none.
- Unknown and hidden ids return identical 404s.
- The chat ticket route and the profile API are deployed.

Not done, moved to Sprint 782 (owner rule "bashy is for agents"): the rows that need the owner's agent to act. Publishing a public card by agent fails today. `bashy profile` doesn't use the paired machine's token, a write needs profile:write that no agent can obtain, and a contact-sync read and the chat ticket are refused for a pairing-only token. 782 T1/T2 fix these, and 782 T4's live check covers this story's remaining rows: a public card visible, `bashy profile/contacts` working with the paired host, the chat between two members' outposts, and the owner's Muse<->dots check.
