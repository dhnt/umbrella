---
id: 01a230d5-abbc-71f4-af3e-7e5d90299ac0
seq: 34
form: page
type: runbook
title: Connect any vendor agent UI to bashy shapeware and probe the gateway
description: 'WHEN a user wants to reach bashy shapeware from Claude, ChatGPT, Gemini or any MCP client, or a connector fails to add: probe the gateway (discovery, 401 challenge, tools/list), print the per-vendor checklist, install the bashy-shapeware skill and plugin; with the exit codes, the token rule and the directory-submission rule'
tags:
    - shapeware
    - vendor-gateway
    - mcp
    - skill
scope:
    repos:
        - bashy
        - umbrella
status: candidate
evidence: Sprint 767 V5 Linux amd64 gate host, Go 1.27.4. Bashy package 59bda05b728a28ff46ee07550d674afddd7163cf, runtime rebuilt from ccb952c534712dba7dd9fb85ff405c98c209f39f. All 11 example tests and both gateway unit test packages passed. The Agent Skills reference validator and the published Agent Plugins 1.0 manifest and MCP configuration schemas passed. The isolated Sprint 646 fleet mirror served the Sprint 697 index and the linked skill. The advertised SHA-256 matched the fetched bytes and packaged skill (bc70487765b1ff82a28084d990eb1b2c9d8e634b3fee383b5166e57c20049aac). The manifest matched the package and the MCP configuration named the mirror endpoint. The authenticated Bash# probe passed discovery, the anonymous Bearer challenge, and tools/list. The full Sprint 646 regression passed 192 of 192 assertions, exit 0.
source:
    tool: claude-fable5.2-s
    episode: ep-750cd764102eea69
    parent_episode: ep-90865e79986cbf8f
created: "2026-12-01T09:00:39Z"
updated: "2026-12-01T09:43:13Z"
---

One gateway URL serves every vendor agent UI. The verbs below live in the
bashy repository under `examples/vendor-gateway`.

## The verbs

Run each as `bashy --bashsharp connect.bsh VERB` from that directory.

| Verb | Use it to |
|---|---|
| `checklist [claude\|chatgpt\|gemini\|any\|all] [--origin ORIGIN]` | print the connect steps for one vendor or all; every vendor gets the same URL, `ORIGIN/mcp` |
| `probe ORIGIN` | check a gateway before or after adding a connector: discovery, the 401 challenge, `tools/list` |
| `index` | print the bashy-shapeware entry for a site's `/.well-known/agent-skills/index.json` |

## Discover and install the plugin

Fetch `/.well-known/agent-skills/index.json` on the gateway origin and find
the entry named `bashy-shapeware`. Follow its `url` and compare the SHA-256
of the returned bytes with the entry's `digest`. The skill response links
the Agent Plugins 1.0 `plugin.json` and `mcp.json`. The MCP configuration
contains the gateway's literal endpoint.

For a client that imports an Agent Plugins directory, put the two JSON files
at its root and put the verified skill at `skills/bashy-shapeware/SKILL.md`.
For a client with a custom connector UI, use the vendor checklist below.
The client handles the OAuth consent.

## Procedure

1. Probe first, without a token: `bashy --bashsharp connect.bsh probe https://ORIGIN`. Exit 3
   with steps 1 and 2 ok means an agent UI can discover the gateway and start
   the sign-in. Exit 1 names the failing step; fix that before touching any
   vendor settings page, because the connector will fail the same way.
   - step 1 fails: `/.well-known/oauth-protected-resource` is not served or
     does not name `resource` and `authorization_servers`.
   - step 2 fails: `POST /mcp` with no token must answer 401 with
     `WWW-Authenticate: Bearer`; a 200, a 403 or a missing header means the
     client never learns where to sign in.
2. Print the vendor's checklist with the real origin and follow it:
   `bashy --bashsharp connect.bsh checklist claude --origin https://ORIGIN`. The full guides are
   `docs/client-setup-claude.md`, `docs/client-setup-chatgpt-work.md` and
   `docs/client-setup-gemini.md`. Vendor settings pages change; when a click
   path differs, follow the vendor's page and record the difference.
3. Complete the round trip with a token:
   `BASHY_GATEWAY_TOKEN=... bashy --bashsharp connect.bsh probe https://ORIGIN`. Exit 0 lists the
   gateway tools and counts the typed `shape_*` tools. Zero shape tools means
   the gateway predates them and shaping goes through `run ["shape", ...]`.
4. In the agent UI, ask "what hosts are reachable on my gateway?". That is a
   read call and needs no approval.
5. Use the installed skill for the shaping lifecycle: `shape_wish`, `shape_verify`, `shape_diff`, `shape_preview`,
   then `shape_approve` settled by the owner with the approval id and digest,
   and `shape_undo` to step back.

## One-click installs and the admin route

Clients with a sanctioned install link need no settings automation:
`bashy connect --gateway <vscode|cursor|goose|lmstudio> --install-link`
prints the prefilled link (`vscode:mcp/install?…`,
`cursor://anysphere.cursor-deeplink/mcp/install?…`,
`goose://extension?…type=streamable_http`, `lmstudio://add_mcp?…`); the
person confirms in that app and clicks OAuth consent. The public plugin
package serves every format from one place: Claude Code `.mcp.json`,
Gemini CLI `gemini-extension.json`, and Agent Plugins 1.0 `plugin.json`
plus `mcp.json` with `skills/bashy-shapeware/SKILL.md`. For a workspace,
the admin adds it once: Claude Team/Enterprise under Organization
settings, Connectors; ChatGPT Business/Enterprise by publishing the
plugin for the workspace. Members then connect and consent individually.

## Guardrails

- Pass the token in `BASHY_GATEWAY_TOKEN`. A `--token` argument shows in the
  process list. The probe never prints the token.
- The origin is a public HTTPS origin with no path. Plain http is accepted
  for loopback test gateways only.
- A refusal is an answer. Report the status and the challenge; do not retry
  with variations.
- Submitting the connector to a vendor directory is outward-facing. Each
  submission needs the owner's explicit approval and is not part of
  connecting.
- After editing `SKILL.md`, rerun `bashy --bashsharp connect.bsh index`: the digest in a served
  index must match the served file or clients reject the skill.
