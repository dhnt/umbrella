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

Parked 2026-12-05 (Sprint 796 rescope, owner-approved): unlinked from the sprint. A person with no outpost has nothing on their side that holds this provider credential, and a browser page cannot be assumed to call the provider directly. Before this story returns to a sprint, name the existing credential route it would use for an account-only user, or record that none exists. The hub holding provider tokens is an owner decision, not an implementation detail.
