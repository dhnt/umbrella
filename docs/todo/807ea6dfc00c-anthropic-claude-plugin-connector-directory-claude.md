---
id: 807ea6dfc00c
kind: task
title: 'Anthropic: Claude plugin/connector directory (claude.ai) submission'
seq: 4076
status: todo
priority: p1
labels:
    - discovery
    - store
created: 2026-12-11T08:14:11.804768Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution across all vendors: Anthropic, OpenAI, Google, Meta, OpenCode, ZCode and the MCP Registry (public beta tracking)'
---

Held 2026-12-11: waits for the beta privacy notice (directory validator PRIVACY_URL_MISSING for a remote MCP server) and the owner's choice of claude.ai account (Submissions page open on an Ultra plan). Package: dhnt/claude-plugins (bashy@dhnt 1.0.0-rc.51), docs/listings/claude-directory, docs/listings/claude-connector. Route: hosted https://ai.dhnt.io/mcp, verified (docs/evidence/839-hosted-connector). Owner confirms the submit.

## 2026-12-11 submitted

Submitted to the Claude plugin directory as a plugin bundle from `dhnt/claude-plugins` (main 6d22df5); status "Submitted, security scan running", then Anthropic review. Validation passed with 4 warnings (directory-only listing fields privacyPolicyUrl, termsOfServiceUrl, supportUrl, documentationUrl). Data handling answered from the beta privacy notice: reads and stores personal data, no off-connector sends, retention longer than 30 days (12-month logs), not for under 18. The owner ticked the compliance attestations and submitted. The Claude GitHub app is installed on the dhnt org with only `dhnt/claude-plugins` selected. Remaining: act on review feedback, then publish.

## 2026-12-11 published

Anthropic review approved the plugin; the owner clicked Publish. Bashy is live in the Claude plugin directory (claude.ai/directory). Auto-publish of later versions stays off: each new version waits for the owner to publish.
