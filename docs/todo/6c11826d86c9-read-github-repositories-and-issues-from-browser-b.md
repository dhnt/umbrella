---
id: 6c11826d86c9
kind: feature
title: Read GitHub repositories and issues from browser Bashy
seq: 3695
status: todo
priority: p3
labels:
    - browser
    - github
created: 2026-12-05T14:02:16.49775Z
---

Expose a local browser-profile command for GitHub. Reuse an existing GitHub connector or API adapter with a browser-compatible service transport. Use the existing authenticated gateway path if browser-origin requests are unavailable. Request only permissions needed for the tested read operations.

Acceptance: from xterm.js, list authorized repositories and read an issue from a test repository. Cover invalid authorization and a denied repository through a fixture service. GitHub writes and native git execution are outside this story.

Parked 2026-12-05 (Sprint 796 rescope, owner-approved): unlinked from the sprint. A person with no outpost has nothing on their side that holds this provider credential, and a browser page cannot be assumed to call the provider directly. Before this story returns to a sprint, name the existing credential route it would use for an account-only user, or record that none exists. The hub holding provider tokens is an owner decision, not an implementation detail.
