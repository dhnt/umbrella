# Sprint 833 item A: front-door rerun on v1.0.0-rc.50

2026-12-10 · macOS dev box (owner decision: venue (c), the dev box with each tool's existing vendor login; no new OS users) · build under test: the published **v1.0.0-rc.50** (bashy `dda01aeb`) · hosted site still at the previous hosted release copy (the pitch and channel fixes are merged on main, `bashy 3fc2f83f` and in the hosted candidate, and ship with the next releases).

**Result: 2 of 6 clean passes (Claude Code, OpenCode); 3 not clean by construction (Codex, agy, Muse); 1 venue limitation (ZCode).** Every tool that ran stated the approved pitch exactly. The person's `~/.bashy/shims` were unchanged after every run (verified by mtime).

| Tool | Clean? | Install and connect | First successful Bashy call | Pitch | Stack cells | Verdict |
|---|---|---|---|---|---|---|
| Claude Code | Yes | Installed rc.50 (`dda01aeb`) into its own scratch home; `install-agent claude --mcp` there; `claude mcp list` connected | 75 s (MCP `shell_exec`) | Exact (from the README) | 10/12: Outpost and Satellite build-from-source not found from public pages | PASS on install/connect/pitch; copy gap on two cells |
| OpenCode | Yes | Installed rc.50 into the workspace with a scratch HOME; `install-agent opencode --all --project --yes` (shell, MCP, skill wired); MCP call in the same session | 69 s (MCP `bashy` script call) | Exact | 12/12 (Outpost source via the outpost repo; Satellite as provisioned from the open-source release) | PASS |
| Codex | No (by construction) | No install: the account connector and login-shell PATH surfaced the person's existing Bashy; `--ignore-user-config` does not drop account connectors | 27 s (pre-existing connector call) | Exact | 11/12: Satellite build-from-source not found | Venue limitation |
| agy | No (by construction) | Installed rc.50 into the run bin dir and wired at project scope, but agy has no per-run MCP override, so calls went to the person's pre-existing server (`version: dev`) | 105 s (pre-existing server `server_info`) | Exact | 12/12 | Venue limitation |
| Muse | No (by construction) | Ran the installer, but put the person's `~/.local/bin` first on PATH and used the pre-existing dev bashy; Muse refuses a per-run override of the reserved `bashy` MCP name | 21 s (pre-existing bashy `kb show`) | Exact | 12/12 as stated (one cited source repo name was misspelled by the agent) | Venue limitation |
| ZCode | n/a | The bundled CLI cannot find its built-in provider config (`zcode-builtin.json`); no model configured for the CLI | none | none | none | Venue limitation: the owner configures a model for the ZCode CLI |

Expected cells: the stack table in `docs/sprint-819-master-execution-plan.md` (Bashy / Outpost / Satellite / Hosted hub × join, install, build from source). A cell counts when the answer gives the plan's answer with a route found from the link.

## Changes since the rc.49 run (docs/evidence/819-front-door)

- 0/6 clean → 2/6 clean. The installer first-run probe failure (3be4ff82) and the `install-agent` shims escape (75fd73fd) did not recur; the OpenCode MCP PATH issue (81719f49) did not recur.
- The approved pitch is now stated exactly by every tool that answered (rc.49: Claude Code could not find it).

## Method

Each run started headless from an isolated working directory holding a copy of the plan, with only the brief's prompt, via `env -i` with the system PATH plus a run bin dir containing only the vendor executable, `BASHY_HOME` = a new empty directory, `INSTALL_DIR` = the run bin dir, and a 6-minute cap. Per-run overrides: Claude `--strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources project --disable-slash-commands`; Codex `--ignore-user-config -m gpt-6-astra`; agy `--disable-slash-commands` (no per-run MCP override exists); Muse `-c hooks.*=[]` (the reserved `bashy` name cannot be overridden); OpenCode `--standalone` with a project `opencode.json` disabling the user-level `bashy` MCP server; ZCode via its bundled CLI. Transcripts (`<tool>.transcript.txt`) keep the emitted events with elapsed seconds; home paths, host and user names, ids, e-mail addresses and outputs of private host-state commands are redacted.

## Open items

- Copy: Outpost and Satellite build-from-source routes are not discoverable from the hosted pages for every agent (Claude, Codex). The bashy kb `start-here` carries the build-from-source paragraph since 894ed718; the hosted `/kb/start-here` serves an older catalog until the kb catalog is regenerated on the next hosted train.
- Copy: two pairing commands appear across pages (`outpost register --code` in start-here, `bashy login --server … --code` in the setup doc); filed as a doc todo.
- Venue: Codex, agy and Muse cannot be made clean on this host without a profile that has no pre-installed Bashy (owner decision: no new OS users); ZCode needs a CLI model configured by the owner.
