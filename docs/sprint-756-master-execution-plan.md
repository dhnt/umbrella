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

Shaping hook: the address is the extension point, and the top-50 alias file
is plain data an owner edits; a missing row is one `toolbox add`, never code.

## Stories (3)

| # | Story | Delivers |
|---|---|---|
| F1 `b77105107fc9` | toolbox MCP client | `add` for an MCP URL or local command, `list`, `call`; served through `bashy mcp serve` |
| F2 `f3fdfdb16f90` | toolbox add by address | detection for repo / URL / skill → existing verbs; MCP manifests route to F1 |
| A1 `4f0c1c347b5e` | acceptance run (F3 + F5 merged) | top-50 dry run → alias data + refusals; real adds on fresh hosts |

Cut by owner 2026-11-29: F4 `fba8f4796ded` and F6 `894029c9975c` deferred
off-sprint (future input); F5 `139a0a0d3084` merged into A1; F7
`97c633a374da` won't do (mysql is an A1 row, not a story).

## Order

0. **Preflight (conductor):** `sprint take 756`; check peers; bump bashy/yoke
   to heads, `bashy mod drift` clean; re-inspect F1/F2 notes at head (stories
   inspected at bashy `41d2d05c`); commit the top-50 list as
   `bashy/examples/toolbox/top50.yaml` (name, address, kind; exclusions
   Vercel and Sequential Thinking with reasons). **Blocker: the comparison
   list is not in any repo — the owner supplies it.**
1. **Wave 1, parallel:** F1 and F2 against the fixed contract
   `bashy toolbox call NAME TOOL [JSON]`. Unit tests only: in-process fake
   MCP server over stdio and HTTP; fixture repositories per detection case
   plus the no-manifest refusal; un-granted effect refused; pinned commit in
   the record.
2. **Wave 2, A1** after both merge to main: dry run over the top 50 →
   `aliases.yaml` + refusal list; real adds on fresh hosts, new HOME, only
   the candidate installed, Windows first; a cross-OS mismatch is a failure.
   Repairs go into F2 detection, never a per-vendor record. A1 is the sprint
   acceptance — no separate verifier.
   A1 also runs the two-agent check: agent B connected to `bashy mcp serve`
   before agent A runs `bashy toolbox add`; B sees the new tool without a
   restart and calls it, and a shell agent runs it as `bashy NAME`.
3. **Close:** one evidence record, checkpoint, announce.

## Not in MVP

OAuth browser flows (bearer token only), MCP resources and prompts, exposing
each upstream tool as its own MCP tool, lazy start / idle stop of proxied
servers, dependency pre-install and runtime-range policy, auto-update,
search/evaluate/approve (F6).
