---
id: 01a23cd2-5cec-77e7-b7ca-1c4fcf9dda75
seq: 37
form: page
type: runbook
title: 'Squarespace DNS: point a domain at the front door (live browser)'
description: 'Changing DNS records at the Squarespace registrar (ex-Google Domains), e.g. a new app domain such as niwota.info for a release train: replace parking A records, keep TXT/MX, drive the logged-in browser with bashy browser live'
tags:
    - dns
    - squarespace
    - registrar
    - domain
    - browser
    - release-train
status: validated
evidence: used end to end for niwota.info 2026-12-03; dig on authoritative + two public resolvers
source:
    tool: claude-c81c0715
created: "2026-12-03T16:52:29Z"
updated: "2026-12-03T16:52:35Z"
---

Point a Squarespace-registered domain (ex-Google Domains) at the hosted front door, with an agent driving the operator's logged-in Chrome via `bashy browser --mode live`.

## Before
- Record current state with `dig +short` for A, AAAA, CNAME www, TXT, MX, NS on the target domain AND on a sibling domain already served (copy its apex A records and www CNAME; never type addresses from memory).
- `bashy claim chrome-browser`; page URL: `https://account.squarespace.com/domains/managed/<domain>/dns/dns-settings`. Address the tab with `--url <domain>/dns/dns-settings` (the number in `tabs` output is a list index, not a tab id).

## Steps
1. The DNS page has Presets (Domain Connect, Domain Forwarding) and Custom records. Google parking A records were Custom records here; check both sections.
2. Row buttons (edit/see/delete) are hidden until hover: `extract --include-hidden`, then pick the button whose selector has `...div:nth-of-type(3) ul li ... tbody tr:nth-of-type(N) td:nth-of-type(5)` (the Custom records table). Map rows with `text` first.
3. The first edit asks for a 2FA code: the human enters it, then the agent goes on.
4. Edit in place rather than add: open a parking `@` A row, `type --index <IP ADDRESS input>` (type replaces the value), confirm with `extract`, click SAVE. Repeat for the second address, then delete the remaining parking `@` rows.
5. Delete = row `delete record` button, then `click --text Delete --scope '[role=dialog], [role=alertdialog]'`. The dialog does not name the row: re-read the rows after each save because the table re-sorts.
6. Keep: site-verification TXT, MX, named CNAMEs (www, mail, calendar, docs), presets. The `*` wildcard A also points at parking: remove it only on the owner's word (then unknown subdomains are NXDOMAIN).
7. `bashy claim release chrome-browser`.

## Verify
`dig +short A <domain> @<authoritative ns>` then against two public resolvers (Google, Cloudflare): exactly the front-door addresses. TXT and MX unchanged. Squarespace changes were visible on public resolvers within a minute.

## Guardrails
- Before the deploy, DNS to the front door is harmless: the domain is not served until the hosted deployment carries the domain + ingress at the release train; then TLS issues at once.
- Public repo: record the change on the story without IP addresses or account names.
- `bashy browser eval` is blocked by Squarespace's CSP; use `extract`/`text`/`click`/`type`.
