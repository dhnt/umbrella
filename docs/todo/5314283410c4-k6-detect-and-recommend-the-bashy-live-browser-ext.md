---
id: 5314283410c4
kind: task
title: 'K6: detect and recommend the bashy live browser extension. Today it talks only to 127.0.0.1 (store promise), so ai.dhnt.io and the gateway cannot see it. Three privacy-minimal signals: (1) extension v0.13.0 adds externally_connectable for https://ai.dhnt.io/* and https://dhnt.io/* and answers a page ''ping'' with only {name, version, connected_to_bashy}; it never initiates network to dhnt (store description stays true); the landing O2 section shows Installed + version + connected, or the Install button; the owner re-publishes v0.13.0 to the Chrome Web Store (owner action). (2) A signed-in page that detects it records {browser, version, seen_at} on the person''s own account (page-initiated), so gateway next_steps (K5) lists it under have. (3) Fastest, no store release: outpost adds the local hub''s extension state (as bashy inventory reads from bashy browser --mode live status) to its host status report; cloudbox stores it per host; next_steps reads it. Recommend: once a host is paired and no signal shows the extension, next_steps and bashy inventory recommend it (optional, saves time on online forms) with the store link, after pairing and the connector, before desktop apps; blocked when no Chromium browser. Repos: yoke (extension), outpost (report), hosted (store field, next_steps, landing). Tests per repo; extension e2e for the ping. Plan docs/sprint-770-plan.md.'
seq: 3418
status: todo
priority: p0
labels:
    - onboarding
    - extension
created: 2026-12-01T17:42:25.467613Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---

## Priority order (owner 2026-12-01: once outpost is installed, detection is easier)

Primary path: outpost runs `bashy inventory --json` (bashy 2026-12-01, schema bashy-inventory-v1: the
extension row is installed-vs-connected from the local profiles and hub) and includes it in its host
status report; cloudbox stores the latest per host; gateway `next_steps` (K5) merges it with account state
and recommends exactly: not installed -> install (store link), installed but not connected -> start the hub
and Connect this tab. Signals (1) page ping and (2) account record are for people without outpost yet;
they need extension v0.13.0 and the owner's store re-publish, so they come after.
