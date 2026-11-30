# Sprint 756 master execution plan — one front door (the rod)

Owner review 2026-11-29: cuts approved; KISS/MVP, rod not fish.

## Goal (owner, 2026-11-29)

Once an agentic tool knows how to run bashy, it never adds another tool,
skill or MCP server itself. Every capability is added by extending bashy;
what one agent adds, every other agent on the host can use at once, with
no config change and no restart.

Code inspected 2026-11-29 (bashy origin/main, yoke): the sharing half
already exists. Registered commands are one host ring (`commands add`);
`bashy mcp serve` watches the ring (`watchMCPRegistered`,
`internal/agentos/mcp_registered.go`) and sends
`notifications/tools/list_changed` through `yokemcp.NotifyToolsChanged`, so
a connected agent sees a new command live; a shell agent reaches it as
`bashy NAME`. The gap is only the adding: one command that turns an
address into a ring entry.

## The rod

One example command, `bashy toolbox`, under `bashy/examples/toolbox`
(Bash# skill-script, Go fence with its own `go.mod` where Go is needed,
registered with `bashy commands add`). Every tool it reaches stays external.

```
bashy toolbox add ADDRESS [--name N] [--dry-run]   # repo, URL, skill, or MCP server
bashy toolbox add NAME -- CMD ARGS...              # a local MCP server command
bashy toolbox list [NAME]                          # attached servers / their tools
bashy toolbox call NAME TOOL [JSON]                # call one tool, JSON out
bashy toolbox find QUERY                           # search GitHub, add the pick on approval
bashy toolbox serve NAME                           # HTTP endpoint for one tool (run by a service unit)
```

- `ADDRESS` is a git repository, a release or skill URL, or an MCP endpoint
  URL. `add` detects what it is and registers it through the existing verbs
  (`bashy commands add`, `bashy skill add`); it never writes a second registry.
- An attached MCP server becomes an ordinary registered command whose body is
  `bashy toolbox call NAME ...`.
- **Proxy:** the agentic tool connects only to `bashy mcp serve`. Its default
  profile already serves registered commands, so every attached server and
  added tool is reachable through that one connection, under the same effect
  policy, `--allow` grants and output cap. No core change.
- Pinned commit and artifact hash recorded; no effects granted by default;
  tokens only from the secret store; `--dry-run` prints the record.

### Run by the outpost, shared like an app (owner rulings 2026-11-29)

Vocabulary: app = a tool with a UI; every app is a tool, and the tool is the
unit of sharing (bashy `docs/commands-utils-tools.md`, bashy `bbab2bc7`).

- **A tool is an app.** `toolbox add` writes a `bashy service` unit for any
  tool that runs locally: `bashy supervisord` keeps it up (restart, health,
  boot), and `expose.app` (with `require_login`) publishes it as an outpost
  app while active. A stdio MCP server runs behind `toolbox serve NAME`, a
  stdio-to-HTTP bridge holding one child for all sessions; a CLI tool or
  skill-script runs behind the existing
  `bashy mcp serve --transport http --tools NAME`.
- **One share list.** Sharing a tool is `outpost apps share NAME --email M`
  or `--circle C`: the same share rules as any app, enforced by the outpost
  proxy. No second list, no per-tool code. The unit of sharing is the tool.
- **Member side.** A member attaches a shared tool with
  `bashy toolbox add NAME -- bashy mcp connect https://SATELLITE/matrix/h/HOST/app/NAME/mcp`;
  `mcp connect` already does the satellite token exchange and refuses an
  unshared app. Their agents still connect only to their own bashy.
- **Hosted MCP endpoints** (Figma, Notion, …) are not re-shared: each person
  attaches them with their own token.

### Find on GitHub

`toolbox find QUERY` searches GitHub with the managed `gh`, prints candidates
(licence, last push, archived, owner), and adds the chosen one with
`toolbox add` only after the person approves through `bashy approve`
(Sprint 745). F2 detection decides tool, skill or MCP server from what the
repository offers.

Shaping hook: the query and the address are the extension points. No name
list is kept: a person asks for a name (say, notion), `toolbox find` searches
GitHub, the person picks one, and `toolbox add` registers it. A "top 50" is
just a `find` query result (owner ruling 2026-11-29), never a committed file.

## Stories (4)

| # | Story | Delivers |
|---|---|---|
| F1 `b77105107fc9` | toolbox MCP client + bridge | `add` for an MCP URL or local command, `list`, `call`, `serve`; served through `bashy mcp serve` |
| F2 `f3fdfdb16f90` | toolbox add by address | detection for repo / URL / skill → existing verbs; writes the service unit with `expose.app`; MCP manifests route to F1 |
| F3 `894029c9975c` | toolbox find | GitHub search → candidates → `toolbox add` on approval |
| A1 `4f0c1c347b5e` | acceptance run | `find` a few popular names → pick → `add` on fresh hosts; two-agent and share checks |

Cut by owner 2026-11-29: F4 `fba8f4796ded` off-sprint (keep-alive now comes
from `supervisord`); F6 `894029c9975c` returns trimmed as F3 `toolbox find`; F5 `139a0a0d3084` won't do (no alias list: names resolve through
`find`); F7 `97c633a374da` won't do (`toolbox find mysql` covers it).

## Shapeware workflow (owner, 2026-11-29)

The sprint follows the shapeware workflow standard
(`docs/shapeware-workflow-standard.md`, a new app via the instructions step):

1. **Stage 1, spec from instructions:** done. bashy main `8c13b73c`,
   `examples/toolbox/` spec v0.2: SKILL.md with decisions and the owner
   review, features.yaml (8 features, all `tbd`), CONTRACT.md (15 offline
   assertions), dag.md, four fixture folders. Shapeware is detected first;
   every other route follows today's conventions (owner).
2. **Stage 2, compile:** `bashy conform spec check examples/toolbox`: three
   `example-unreferenced` findings from one judge gap (a fixture folder
   named by its folder path), conform todo `5813a99b5b6f`. Fix the judge,
   not the spec, before the build.
3. **Gate 1, owner review:** done 2026-11-29: all 8 recommendations
   accepted; spec merged to bashy main.
4. **Stage 3, first build** against the visible contract (an engineering
   run): F1 to F3 are built from the spec alone; the first passing build the
   owner keeps is the reference. Then hidden cases by a judge of another
   vendor, `conform cert` and `conform mutate`.
5. **A1** stays the network and fresh-host proof (stages 5 to 7).

## Order

0. **Preflight (conductor):** `sprint take 756`; check peers; bump bashy/yoke
   to heads, `bashy mod drift` clean; re-inspect F1/F2 notes at head (stories
   inspected at bashy `41d2d05c`). No blocker.
1. **Wave 1, parallel:** F1, F2 and F3 (F3 calls F2's `add`, so it codes against the same CLI) against the fixed contract
   `bashy toolbox call NAME TOOL [JSON]`. Unit tests only: in-process fake
   MCP server over stdio and HTTP; fixture repositories per detection case
   plus the no-manifest refusal; un-granted effect refused; pinned commit in
   the record.
2. **Wave 2, A1** after F1–F3 merge to main: `toolbox find` for a handful of
   popular names spanning the kinds (an MCP server such as notion, a skill, a
   release-binary CLI, a Node or Python package), pick one each, `toolbox add`
   it and call it; refusals recorded with the reason; on fresh hosts, new HOME, only
   the candidate installed — Windows native first, then macOS, then Linux,
   all three required (owner 2026-11-29); a cross-OS mismatch is a failure.
   Repairs go into F2 detection, never a per-vendor record. A1 is the sprint
   acceptance — no separate verifier.
   A1 also runs the two-agent check: agent B connected to `bashy mcp serve`
   before agent A runs `bashy toolbox add`; B sees the new tool without a
   restart and calls it, and a shell agent runs it as `bashy NAME`. And the
   share check in the sandbox with fake accounts: the owner adds and shares
   one tool; a member on another outpost attaches and calls it; an unshared
   member is refused; the tool survives a restart of its unit.
3. **Close:** one evidence record, checkpoint, announce.

## Not in MVP

OAuth browser flows (bearer token only), MCP resources and prompts, exposing
each upstream tool as its own MCP tool, lazy start / idle stop of proxied
servers (supervisord keeps them up), re-sharing hosted endpoints with the
owner's token, sharing single tools inside one MCP server, the deeper F6
repository evaluation (install-script, hook and injection scan), dependency pre-install and runtime-range policy, auto-update.
