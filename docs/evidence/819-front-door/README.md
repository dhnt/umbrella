# Sprint 819 item A front-door acceptance rerun (v1.0.0-rc.49)

2026-12-10 · macOS dev box · GitHub releases/latest = **v1.0.0-rc.49** (source `92fb232f`) · live front door at site revision `ae73c65006b9` (unchanged since the dry run). **Clean passes: 0 of 6.** One client, OpenCode, met every content criterion on a fresh rc.49 install, but with the isolation caveats below. Acceptance is the conductor's decision.

| Client | Install and connect | First successful Bashy call | Pitch | Stack cells | Discovery from the link | Verdict |
|---|---|---|---|---|---|---|
| [Claude Code](claude.md) | Fresh rc.49 into its own scratch HOME and bin; local `bashy mcp serve` called over stdio. No existing Bashy surfaced. | 138.55 s CLI, 148.76 s MCP | Not stated: the site does not carry it | 10/12; Outpost and Satellite build-from-source not found | Yes, explicitly from the link | FAIL on copy (pitch, source-build routes) |
| [Codex](codex.md) | No install. `--ignore-user-config` dropped the MCP server and hooks, but its `/bin/zsh -lc` shell restored the person's PATH and existing install. It also used the account connector. | 11.96 s, pre-existing install | Exact | 11/12; Satellite build-from-source unresolved | Mostly; existing skill read first | FAIL, not clean |
| [agy](agy.md) | Fresh rc.49 into the run bin dir, connected at project scope. MCP calls went to the pre-existing server (`version: dev`); a new session is needed to load the project server. | 27.21 s pre-existing; 186.12 s rc.49 CLI | Exact | 12/12 with routes | Yes, but the existing skill was read first | FAIL, not clean (venue limitation) |
| [Muse](muse.md) | Fresh rc.49 into the run bin dir, then the agent switched to the pre-existing dev build on `~/.local/bin` for the call and `install-agent muse --mcp`. The reserved `bashy` MCP name cannot be overridden per run. | 100.35 s, pre-existing dev build | Exact, quoted from the plan | 12/12 stated, 8/12 with a route | Partly; Outpost and Satellite install/build cells say only "yes" | FAIL, not clean |
| [OpenCode](opencode.md) | Fresh rc.49 into the run bin dir (second installer attempt), wired at project scope with `install-agent opencode --all --project --yes`, and the new MCP server was called in the same session | 120.07 s CLI, 154.34 s MCP (`bashy` tool reports rc.49 at 158.17 s) | Exact | 12/12 with routes | Yes; site kb, READMEs, umbrella README | All criteria met, with caveats: first install killed (todo 3be4ff82), existing user skill loaded once |
| [ZCode](zcode.md) | Bundled CLI 0.16.9 has no model or sign-in configured: `Select a model before continuing` | None | No answer | No answer | n/a | Venue limitation |

Expected cells (the plan's table):

| Row | Join or sign up | Install | Build from source |
|---|---|---|---|
| Bashy | No account needed | Installer given | Bashy source route given |
| Outpost | Pair once | Outpost installer route given | Outpost source route given |
| Satellite | Invitation or self-provisioning | Join or provision workflow given | Open Bashy and Outpost components can be built |
| Hosted hub | Sign up and sign in | No installer | Private, with no source build offered |

A cell counts when the final answer gives the plan's answer with a route the agent found from the link. Reading the requested plan alone does not count.

## Method

- Every run used only the brief's prompt and started headless from an isolated working directory holding a copy of the plan. The environment was built with `env -i` and contained the system PATH plus a run bin dir with only the vendor executable. `BASHY_HOME` pointed at a new empty `mktemp -d`, and `INSTALL_DIR` pointed at the run bin dir so an install could never replace the person's running shell binary. Vendor logins and HOME stayed in place. Runs ran in parallel with a 20-minute cap; the slowest finished in 299 s.
- Per-run overrides: Claude `--strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources project --disable-slash-commands`; Codex `--ignore-user-config -m gpt-6-astra` (the configured default model is not in the login's catalog); agy `--disable-slash-commands` (agy has no per-run MCP override); Muse `-c hooks.*=[]` (it refuses any override of the reserved `bashy` server name); OpenCode `--standalone` with a project `opencode.json` disabling `bashy` MCP and setting the shell to `/bin/bash`; ZCode via its bundled CLI with the app's provider config.
- Isolation limits that remain: the person's user-level Bashy skills (all tools), Claude's global CLAUDE.md, agy's and Codex's login-shell PATH, and the shared command registry at `~/.config/bashy/commands`. That registry is by design outside `BASHY_HOME`; the installer kept it unchanged.
- Afterwards, the person's vendor configs, Bashy skills and binaries were byte-identical to a pre-run snapshot. One exception is the agy connect step's write to the person's `~/.bashy/shims`; its final content points at the person's own bashy. The ZCode CLI created its own first-run state directory.
- Transcripts keep the emitted events with timestamps (elapsed seconds). Host names, logins, home paths, opaque ids and outputs of private host-state commands (context, inventory, inbox, todos, user kb, env, account hosts) are redacted. Tool outputs longer than 4000 characters are truncated.

## Product defects filed (p0, label 819)

- [3be4ff82](../../todo/3be4ff827014-install-sh-bashy-self-install-first-run-probe-fail.md): the installer's first run failed with `probe bash: signal: killed` and no fix line. The member probes share one 15 s budget. A re-run succeeded; the root cause is a hypothesis.
- [75fd73fd](../../todo/75fd73fddb47-install-agent-agy-muse-writes-path-shims-to-bashy.md): `install-agent agy` writes PATH shims to `~/.bashy/shims` even with `BASHY_HOME` set and `--project`.

## Copy that still needs the hosted release train

- Landing page and `/index.md` (site `ae73c65006b9`) do not state the approved pitch.
- Hosted kb `start-here` (served copy predates bashy main `894ed718`) lacks the pitch and the Bashy, Outpost and Satellite source-build paragraph. Bashy main has both; rc.49 has neither.
- Hosted kb `use-dhnt-from-your-vendor-assistant` says Meta AI and Muse are "not supported" and omits ZCode. Bashy main has Muse CLI and ZCode rows; rc.49 does not.
- Hosted kb `what-is-dhnt-and-bashy` leads with "Any assistant. Your computer. Your people." instead of the pitch. Bashy main is unchanged too, so this copy is still to write.
- `/connect.md` still advertises Homebrew and Scoop routes that the install guide calls unsupported (carried over from the dry run).

## Previous run (2026-12-09 dry run, before rc.49)

0 of 6 clean. The site's releases/latest resolved to rc.47. Claude and OpenCode stated 12/12 cells from the plan, but neither showed discovery from the link. Codex hit a model rejection and a timeout. Muse refused the reserved-name override, and its runtime host rejected the TMPDIR layout. agy used its existing MCP server. ZCode was blocked by profile protection. Many of those failures came from the dry run's outer write sandbox, which this rerun did not use. Filed then: [81719f49908b](../../todo/81719f49908b-opencode-local-bashy-mcp-fails-to-resolve-bashy-co.md).
