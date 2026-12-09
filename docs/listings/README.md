# Listing pack — prepared packages and metadata (PREP ONLY)

Story B (`de8633e97b3e`), Sprint 819. One copy source feeds every package:
`docs/listing-copy-source.md` (name Bashy, publisher dhnt, subtitle
"Bashy: your tools, apps and team, the same in every AI assistant.").
Nothing in this directory was submitted, uploaded or published.
Submission waits for story C, the owner's go per store, and acceptance
of Sprints 820 and 821.

The store tracker that indexes this pack is in
`docs/sprint-819-master-execution-plan.md`.

## Packages

| Directory | Store / surface | Status |
|---|---|---|
| `claude-code/` | Claude Code plugin marketplace + Anthropic directory | prepared, not submitted |
| `claude-directory/` | Claude plugin directory (desktop via account sync) | prepared, not submitted |
| `claude-connector/` | Claude connector directory (browser, mobile) | prepared, not submitted |
| `chatgpt-codex/` | Universal plugin directory (ChatGPT + Codex) | prepared, not submitted |
| `antigravity-agy/` | Antigravity Marketplace | prepared; no public submission route (curated) |
| `gemini-connected-apps/` | Google Connected Apps preview | not eligible yet; application not filed |
| `muse-terminal/` | Muse Code terminal | none exists; local MCP metadata only |
| `muse-connector/` | Muse Connector Platform directory | prepared, not submitted |
| `meta-ai-connectors/` | Meta AI Connectors preview | not eligible yet; application not filed |
| `opencode/` | OpenCode ecosystem (community listing) | prepared, not submitted |
| `zcode/` | ZCode Plugin Marketplace | prepared; Personal-catalog route only |
| `mcp-registry/` | Official MCP Registry (`io.dhnt/bashy`) | prepared, not submitted |

`muse-terminal/` carries no listing copy by design: there is no store
to list in, so the subtitle rule does not apply there. Every other
directory carries the subtitle verbatim in its manifest or listing file.

The Sprint 772 hosted packages (`bashy/examples/vendor-gateway/plugin/`)
are brought to the approved pitch by the `listing.json` files in
`claude-connector/` and `chatgpt-codex/`: name Bashy, publisher dhnt,
subtitle as above. The checked-in skill identifier `bashy-shapeware`
is internal and unchanged.

## Validation (run 2026-12-09)

- `claude plugin validate --strict docs/listings/claude-code`:
  "Validation passed" (after adding the marketplace description and a
  512×512 `icon.png`; the validator's install-line advice is recorded
  in that directory's README).
- Every `*.json` file in this pack parses as valid JSON.
- `mcp-registry/server.json`: name matches the registry pattern and
  equals `io.dhnt/bashy`; `description` is 79 characters (limit 100);
  required fields `name`, `description`, `version` present.
- Stores with no local validator (OpenAI, Google, Meta, ZCode,
  OpenCode) were checked against the requirements in their vendor
  pages cited in the tracker; their portal-side automated checks run
  only at submission time in story C. If a portal check fails there,
  the fix is named in that store's README (for example the OpenAI
  `mcp_auth_incomplete` fix in `chatgpt-codex/REVIEW.md`).

## Vendor pages read (all read 2026-12-09)

- Claude: https://code.claude.com/docs/en/plugins/publish and
  https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy
- OpenAI: https://developers.openai.com/plugins/deploy/submission and
  https://developers.openai.com/plugins/build/plugins
- Google Antigravity: https://antigravity.google/docs/plugins/ and
  https://antigravity.google/docs/marketplace/
- Google Connected Apps: https://developers.google.com/connected-apps
- Meta Muse: https://platform.muse.ai/
- Meta AI: https://dev.meta.ai/products/connectors
- OpenCode: https://opencode.ai/docs/ecosystem/ and
  https://opencode.ai/docs/plugins/
- ZCode: https://zcode.z.ai/en/docs/plugin
- MCP Registry: https://registry.modelcontextprotocol.io/
