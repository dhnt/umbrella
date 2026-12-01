---
id: 3df13882b716
kind: task
title: 'Vendor listing submissions (PoC): Meta Muse Connector Platform and Google Connected Console'
seq: 3404
status: assigned
priority: p2
labels:
    - vendor-gateway
    - owner-run
reporter: claude-opus5.5
created: 2026-12-01T06:40:45.450802Z
assignee: qiangli
---

Owner-run (authorized 2026-11-30, PoC level). Not a developer story; the sprint manager tracks it only.
Packs: docs/muse-connector-submission-pack.md (section 7 addendum) and docs/google-connected-apps-submission-pack.md. The final test does NOT need either listing: both Muse and Gemini/Spark accept a custom connector by URL (https://ai.dhnt.io/mcp); listings are for reach.
Steps (owner, signed in with own accounts; accepting each vendor's developer terms is the owner's act):
1. Meta: muse.ai/platform -> Submit a connector (work email) -> Overview, Technical specs, Review, with the pack values; business verification; data questionnaire; reviewer test account (credentials via the portal only). Expect weeks.
2. Google: Google Connected Console -> register a cloud-hosted MCP server, test with MCP Inspector and Gemini developer mode, choose Gemini (Search off), submit. Record GOOG-LC-01..04.
3. Record submission dates, ids and reviewer feedback here (no tokens, no account ids in this public file; private details go to the private docs repo).

Deferred by the owner 2026-11-30: like a browser extension, list only after bashy is validated through MCP custom connectors. Starts after the final test V12 (ed458cabd7f8) passes at PoC level; until then nothing is submitted. Off the sprint, backlog. The packs stay ready.
