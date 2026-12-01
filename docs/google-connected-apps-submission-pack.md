# Google Connected Apps submission pack (Gemini app and Spark), PoC

Status: prepared 2026-11-30 for the owner to submit. This is the companion to
`muse-connector-submission-pack.md`. The PoC level is approved by the owner. The connection steps are in
`client-setup-gemini.md`.

## Two routes, and which one the final test needs

| Route | What it is | Review | Needed for |
|---|---|---|---|
| **Custom app** | A Gemini user adds our MCP server URL under Settings → Connected Apps | None. Google does not control or secure third-party MCP servers | The owner's final test (Sprint 767 V1 and V12). Requires a personal Google Account, not a work or school account |
| **Listed app** | Register, test and submit through the Google Connected Console (Connected Apps Platform, preview since 2026-10-28). Choose Gemini, Search or both | Google's approval and rollout requirements | Reaching Gemini and Spark users without manual setup |

Spark's third-party integrations run over MCP through the same connected-apps route. No separate
application for Spark was found. Confirm this in the console.

## Registration fields (draft answers)

| Field | Value |
|---|---|
| Integration type | Cloud-hosted MCP server |
| MCP endpoint | `https://ai.dhnt.io/mcp` (Streamable HTTP) |
| Auth | OAuth 2.1 with PKCE. Protected-resource metadata is at `/.well-known/oauth-protected-resource`, authorization-server metadata at `/.well-known/oauth-authorization-server`. Dynamic client registration now; Client ID Metadata Documents after Sprint 767 V4. If the console needs a pre-registered client, the owner creates one with the gateway's token or client verb and enters its ID |
| Display name and description | dhnt / bashy: shape your apps, chat in shared rooms, and open shared apps and tools on your own machines |
| Surfaces | Gemini app (Spark included). Search off for the PoC |
| Privacy policy | `https://tessaro.sh/privacy` |
| Terms of service | `https://tessaro.sh/terms` |
| Support | The owner's support address (filled in at submission time, not recorded here) |
| Example prompts | "Show what changed in my notepad and propose a cleaner layout." "Open the team brainstorm and add three ideas." "Post to the planning room that the form is ready, then show me the form." "List the tools my circle shares and transcribe this recording." |
| Data use | As in section 4 of the Muse pack: data minimisation, no training or secondary use, retention and deletion, incident response. Data loads from the member's outpost, and the model receives summaries |

## Tool classes for review

These come from bashy effects, the same classification as section 2 of the Muse pack:

- **Read-only:** `hosts`, `task`, `shape_show`, `shape_diff`, `room_list`, `room_brief`, `room_read`, `apps_list`.
- **Write, needing user intent:** `room_post`, `shape_wish`, `app_call`.
- **Consequential:** `approve`, `shape_approve`, `shape_undo`, `delegate`. These always settle through the digest-bound approval.

## Test plan for review and the PoC

1. Inspect with MCP Inspector: discovery, the 401 challenge, OAuth, `tools/list`, one read call.
2. Add as a custom app in the Gemini app (personal account): consent, then the same calls.
3. Use Gemini developer mode, once access is granted, before submitting.
4. Record evidence without tokens on Sprint 767 V1 (3fc5f21fac12).

## Open live checks (Google)

| ID | Check |
|---|---|
| GOOG-LC-01 | Whether the Connected Console accepts dynamic client registration or requires a pre-registered client |
| GOOG-LC-02 | Whether Spark sees a custom app added in Connected Apps, or only listed apps |
| GOOG-LC-03 | MCP Apps (in-chat card) support in the Gemini app and Spark, and which ladder steps work (fullscreen, embed, open-link) |
| GOOG-LC-04 | Account eligibility for the owner's account (personal, region, age, Keep Activity) |

## Sources

- Google Connected Apps Platform announcement: https://blog.google/innovation-and-ai/technology/developers-tools/connected-apps-one-place/
- Connected Apps and MCP overview: https://eseospace.com/blog/google-connected-apps-platform-mcp/
- Spark app connections: https://www.techrepublic.com/article/news-gemini-spark-app-integrations/
