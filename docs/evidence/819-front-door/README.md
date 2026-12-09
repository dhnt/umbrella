# Sprint 819 item A front-door dry run

2026-12-09 · macOS dev box · published front door at revision `ae73c65006b9`. The public releases/latest link resolved to rc.47. OpenCode used the existing rc.48 binary. **Clean acceptance was 0 of 6.** The acceptance rerun follows rc.49 promotion.

| Client | Install and connect | First successful Bashy call | Pitch | Stack cells |
|---|---|---|---|---|
| [Claude Code](claude.md) | Empty strict MCP config. The existing Bashy shell surfaced anyway. The isolated installer attempt timed out. | None verified | Exact pitch in the first response, attributed to the supplied plan | 12/12 stated from the plan in the first response. No final answer after fetching the site. |
| [Codex](codex.md) | Existing login present. Default model rejected, then the per-run model override timed out before a response. | None | No answer | No answer |
| [agy](agy.md) | Existing MCP config remained loaded. No fresh install or connection verified. | 42.34 s, existing MCP server | No final answer | No final answer |
| [Muse](muse.md) | Per-run override refused the reserved Bashy server name. A later attempt loaded the existing Bashy skill and reached the site before timeout. | None verified | No final answer | No final answer |
| [OpenCode](opencode.md) | Existing shell, skill and MCP surfaced despite the per-run MCP override. It verified the existing setup and skipped installation. | 78.46 s, existing MCP server | Exact pitch. The response credits the supplied plan. | 12/12 stated with public routes and the private-component caveat for the satellite build. |
| [ZCode](zcode.md) | Desktop app and bundled CLI present. The CLI needed its bundled provider config path, then was blocked trying to create state in the protected profile. Existing CLI sign-in was unverified. | None | No answer | No answer |

The twelve expected cells are grouped below. A cell counts as stated when the final response gives the plan's answer. The clean acceptance test also requires the tool to discover the answer from the link. Reading the requested plan itself does not demonstrate that discovery.

| Row | Join or sign up | Install | Build from source |
|---|---|---|---|
| Bashy | No account needed | Installer given | Bashy source route given |
| Outpost | Pair once | Outpost installer route given | Outpost source route given |
| Satellite | Invitation or self-provisioning | Join or provision workflow given | Open Bashy and Outpost components can be built |
| Hosted hub | Sign up and sign in | No installer | Private, with no source build offered |

Claude Code's initial final response matched all twelve cells using the plan alone. OpenCode read the plan and published sources, gave all twelve answers, and described provisioning the released satellite while building its open components. Neither result establishes clean discovery. The other four clients produced no final response to score.

Each attempt used only the specified prompt, an isolated working directory with the requested plan, a separate empty `BASHY_HOME`, and a startup PATH containing system directories and only the vendor executable in a temporary bin directory. The installer directory was pointed at that temporary bin directory. Vendor HOME and credentials stayed in place. The test confined profile writes, with exceptions for vendor runtime state. Codex used its native workspace sandbox after the outer sandbox blocked client startup. The transcript files preserve the emitted events with private host data, opaque identifiers, and private tool payloads redacted. They include failed startup attempts. Times are elapsed seconds from the start of the attempt that made the call.

## Follow-up from the dry run

- The umbrella README and Bashy README and KB copy now state the approved public-beta pitch, distinguish local MCP from hosted sign-in, and give the terminal connection, fresh-session first call, and source-build routes.
- The live `/connect.md` advertises Homebrew and Scoop while the Bashy install guide says those routes are unsupported. The KB recipe now points to the verified installer and archive routes. The live landing page and generated connect page still need the corresponding copy update on the release train.
- P0 [81719f49908b](../../todo/81719f49908b-opencode-local-bashy-mcp-fails-to-resolve-bashy-co.md) records the OpenCode MCP PATH failure. Default model rejection, unverified ZCode login, profile protection, and headless timeouts were recorded as test-venue or client limitations where the run did not establish a Bashy defect.
