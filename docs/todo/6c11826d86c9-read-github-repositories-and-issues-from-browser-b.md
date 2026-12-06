---
id: 6c11826d86c9
kind: feature
title: Read GitHub repositories and issues from browser Bashy
seq: 3695
status: wontfix
priority: p3
labels:
    - browser
    - github
created: 2026-12-05T14:02:16.49775Z
closed: 2026-12-06T08:13:35.977408Z
---

Expose a local browser-profile command for GitHub. Reuse an existing GitHub connector or API adapter with a browser-compatible service transport. Use the existing authenticated gateway path if browser-origin requests are unavailable. Request only permissions needed for the tested read operations.

Acceptance: from xterm.js, list authorized repositories and read an issue from a test repository. Cover invalid authorization and a denied repository through a fixture service. GitHub writes and native git execution are outside this story.

Parked 2026-12-05 (Sprint 796 rescope, owner-approved): unlinked from the sprint. Correction 2026-12-06: the first parking note said no credential route exists for an account-only user. That was wrong. Sprint 691 built one: the credential and the trove layout live in the account vault, and the hosted route runs the trove mounts (`drive:`, `gh:`) for an account with no live host. What is still open is the venue, not the credential: this story as written runs the read in the browser, while the trove reaches Google and GitHub through external command-line tools that cannot run in a browser. Before this story returns to a sprint, choose one: (a) the browser shell is a thin client of the hosted route, or (b) a browser-native mount that calls the provider with a short-lived access token from the vault.

Closed wontfix 2026-12-06 (owner decision): a shell running in the browser adds little to the primary goal, software shaping. An account with no outpost is already served by the hosted route and the trove (Sprint 691). Source findings from the review stay in this file for any later revisit.
