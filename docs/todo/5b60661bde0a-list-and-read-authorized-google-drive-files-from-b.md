---
id: 5b60661bde0a
kind: feature
title: List and read authorized Google Drive files from browser Bashy
seq: 3697
status: todo
priority: p3
labels:
    - browser
    - gdrive
created: 2026-12-05T14:02:17.651597Z
---

Reuse the existing drive service door or gateway and its account authorization. Make the browser command invoke that service from the local shell. Use the smallest scopes that support listing and reading the authorized fixture files.

Acceptance: from xterm.js, list files in an authorized Google Drive folder and read a fixture file. Automated browser tests cover the result and the disconnected or denied account path without a real Drive account. Upload, delete, and sync are outside this story.

Parked 2026-12-05 (Sprint 796 rescope, owner-approved): unlinked from the sprint. Correction 2026-12-06: the first parking note said no credential route exists for an account-only user. That was wrong. Sprint 691 built one: the credential and the trove layout live in the account vault, and the hosted route runs the trove mounts (`drive:`, `gh:`) for an account with no live host. What is still open is the venue, not the credential: this story as written runs the read in the browser, while the trove reaches Google and GitHub through external command-line tools that cannot run in a browser. Before this story returns to a sprint, choose one: (a) the browser shell is a thin client of the hosted route, or (b) a browser-native mount that calls the provider with a short-lived access token from the vault.
