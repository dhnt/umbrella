---
id: cfe46ce67b71
kind: feature
title: 'G0: Native Windows shell part for install-agent (agy, antigravity, muse)'
seq: 3590
status: todo
priority: p0
created: 2026-12-04T18:58:46.63679Z
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
---

Added at the 2026-12-04 triage of Sprints 786, 787 and 788. M3 (Muse) and G3
(Google) both change the same installer file and both planned to do these
three things; done once here, first, so the two can then run side by side
touching only their own agent's rows.

1. Approval-user slot in the writers table. `--app-approval-user` works for
   one agent today (bashy cd092812). Make it a slot any agent's writer can
   fill, with no branch on an agent name. M3 and G3 then add their row.
2. Native Windows shell part (closes todo 7cc0a76e0df5, which has the
   reproduction and a practice note). On Windows the path shim is a POSIX
   script, so `--all --check` reports `shell: missing` for agy, antigravity
   and muse after a successful install. First establish how each of those
   agents starts a command on Windows; then either write a native launcher
   or report the part as not applicable. Remove the Windows skip in
   `checkGenieAppsBashyOnlyInstall`.
3. Real-executable install case (closes todo ae456f9950d2). The suite skips
   every agent whose server is registered through the agent's own CLI. Sprint
   785 found a real defect that way: the unit test's fake CLI hid it (bashy
   406286ba). Add one case that, when the agent's executable is on the path,
   runs check, install, check from two directories, uninstall, check in a
   throwaway home, and is skipped with a logged reason when it is not.

Repository: bashy. Depends on: none. Acceptance: InstallAgent unit tests
pass; the Genie suite's bashy-only case passes on Windows, macOS and Linux
with no Windows skip; no Go names a vendor.

## Rescope, 2026-12-06: the native Windows shell part only

Part 2 is all this story now is: on native Windows `--all --check` reports the shell part missing for agy, antigravity and muse after a successful install (reproduction on todo 7cc0a76e0df5; not re-run today). Establish how each agent starts a command on Windows, then write a native launcher or report the part as not applicable, and remove the Windows skip in the suite.

Moved out: part 1, the approval-user slot, goes to G4 (2b6a64e24816) because it is about approvals, not about connecting an agent. Part 3, the real-executable install case, is done per agent by G3 (85bfbf8fd13d) and Sprint 786 story M3 (77268b53b1d9), which no longer wait on this story.

## Probe, 2026-12-07 (Sprint 801 manager)

First step, which shell each agent uses for a command on native Windows. Evidence so far:

- Muse 1.4.4 Windows build (vendor URL, checksum matches the fleet manifest), run natively on the Windows test host: `--help` describes command execution as "the managed platform shell", with `--enable-shell-tool` as "the legacy shell tool", and the binary's strings name `powershell.exe`. This points to Muse using its own platform shell on Windows, not a `bash` found on PATH. In that case its shell part should be reported as not applicable rather than missing. Not yet proven: the echo provider does not run a command, so a real turn is needed. That means a signed-in Muse turn on the Windows host, or a provider stand-in that returns a shell tool call.
- agy: strings are inconclusive. Owner 2026-12-07: agy is set aside (out of quota), so agy's Windows row waits.

Next step: a stand-in model provider that returns one shell tool call (the shared fake gateway's pattern), driven through `muse exec` on the Windows host. It records which process starts the command. Then either mark the shell part not applicable per agent as catalog data, or write the `.exe` launcher. Remove the Windows skip in `checkGenieAppsBashyOnlyInstall` either way.

## Can Muse use bashy as its shell? Investigation, 2026-12-07 (Sprint 801 manager, at the owner's request)

**Through the command line: no, not on Windows.** Muse's documentation (dev.meta.ai/docs/muse-code/permissions) says: "On Windows, agent-run commands go through PowerShell rather than Bash." Neither the settings reference nor the CLI help offers a setting to choose the shell program or its path. Per its changelog, a tool call's `shell` argument picks only bash, zsh or sh, or PowerShell or pwsh on Windows. On macOS and Linux the binary reads `$SHELL`, which is why the path shim works there. A `bash` shim on PATH is therefore never consulted on native Windows, and Muse's shell part there should read "not applicable", not "missing".

**Through MCP: yes, proven.**
- Native Windows, gate host, throwaway home. `bashy.exe install-agent muse --mcp` (candidate from bashy 75928d0e) wrote the stdio entry. `muse.exe exec --provider echo --disable-shell` (Muse 1.4.4) then started `bashy.exe mcp serve`: `outcome="ready" tool_count=65`.
- macOS, one real model turn, Muse 1.4.3 with its own shell disabled (`--disable-shell`). The model was told to use bashy's tools. It called `mcp__bashy__shell_open`, `shell_exec` and `shell_close`, and the command printed `BASHY_ROUTE_OK 5.3.0(1)-bashy`, so the command ran in bashy.
- The gap is discovery. In a first turn without that instruction, the model answered that it had no command tool. The local server registers `shell_open`/`shell_exec`/`shell_close` at start, but `bashy mcp tools` does not list them, and nothing tells the agent that these are its shell.

**Proposed G0 scope (small):**
1. Muse's shell part is reported "not applicable" on native Windows, as catalog data with no vendor branch, and the Windows skip goes away.
2. Make the MCP shell discoverable. The server's initialize instructions, and the bashy skill that `install-agent --all` installs, should say: when the built-in shell is disabled, or commands should run in bashy, use `shell_open`/`shell_exec`. `bashy mcp tools` should list the session tools too.
3. Optional, to check first: a Muse preset or toolset (`run.toolset`, `--preset`) that leaves out the built-in shell and keeps `mcp__bashy__shell_*`. This would be a persistent form of `--disable-shell`, written by `install-agent muse --all` on request. It is documented for MCP tools but not proven for removing the built-in shell.
