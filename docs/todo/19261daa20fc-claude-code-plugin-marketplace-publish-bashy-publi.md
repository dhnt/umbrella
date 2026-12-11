---
id: 19261daa20fc
kind: task
title: 'Claude Code plugin marketplace: publish bashy (public beta) and submit to the Anthropic directory'
seq: 4069
status: todo
priority: p1
labels:
    - discovery
    - store
created: 2026-12-11T07:47:34.743824Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution: bashy MCP in Claude Code, OpenCode and the MCP Registry (public beta); other stores held'
---

Package docs/listings/claude-code. Route decision pending (local bashy MCP vs hosted ai.dhnt.io/mcp); the front door proved only the local route (rc.50, docs/evidence/833-front-door/claude.md). Anthropic directory submission needs the owner's signed-in claude.ai (paid plan) in bashy browser live; owner confirms the submit.

## 2026-12-11

- Self-hosted marketplace PUBLISHED: https://github.com/dhnt/claude-plugins (public, owned by the dhnt org; created by the org admin account). Plugin `bashy@dhnt` 1.0.0-rc.51, remote MCP https://ai.dhnt.io/mcp; README added. `claude plugin validate --strict` PASS. Clean Claude Code 2.1.331 profile: `claude plugin marketplace add dhnt/claude-plugins` + `claude plugin install bashy@dhnt` PASS (enabled; MCP shows 'Needs authentication', the OAuth flow verified in docs/evidence/839-hosted-connector).
- Anthropic directory: NOT submitted. `--profile directory` fails only on PRIVACY_URL_MISSING: the plugin reaches a remote MCP server and dhnt has no privacy policy page (ai.dhnt.io/privacy renders the SPA 404). Writing a privacy policy is a legal/owner decision (legal Sprint 509 deferred). Submissions page open in the owner's claude.ai (Ultra plan).
