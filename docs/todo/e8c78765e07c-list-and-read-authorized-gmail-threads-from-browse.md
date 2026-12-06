---
id: e8c78765e07c
kind: feature
title: List and read authorized Gmail threads from browser Bashy
seq: 3696
status: todo
priority: p3
labels:
    - browser
    - gmail
created: 2026-12-05T14:02:17.07637Z
---

Reuse the existing email service door or gateway and its account authorization. Make the browser command invoke that service from the local shell. Use read scopes for the first Gmail workflow and keep provider credentials out of shell output and workspace state.

Acceptance: from xterm.js, list authorized fixture Gmail threads and open one thread. Automated browser tests cover the result and the disconnected or denied account path without a real mailbox. Sending email is outside this story.

Parked 2026-12-05 (Sprint 796 rescope, owner-approved): unlinked from the sprint. A person with no outpost has nothing on their side that holds this provider credential, and a browser page cannot be assumed to call the provider directly. Before this story returns to a sprint, name the existing credential route it would use for an account-only user, or record that none exists. The hub holding provider tokens is an owner decision, not an implementation detail.
