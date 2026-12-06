# Sprint 787 master execution plan — Google native pilot: bashy gateway behind Antigravity and Gemini

Filed 2026-12-04 from an owner-requested audit of Google agentic tools against Sprints 783 and 785. Plan only; backlog. Not started; review again before a manager is assigned. Sister to Sprints 783, 785 and 786 in epic `app-bridge`. Sprint uuid `dd73f5d9-4779-5a23-b8e7-0b8f100871d0` (787 is this host's local label).

## Goal

A person who has paired an outpost with cloudbox adds bashy once to Google's native non-IDE agentic tools — **Antigravity** (`agy` CLI, Antigravity App desktop, Antigravity Web) and **Gemini** (Web, Mobile, Desktop and Spark) — and reaches their apps from every supported surface on macOS, Linux, Windows and mobile, through bashy alone.

Same two claims under test as Sprints 785 and 786 (owner, 2026-12-04):

1. A vendor's agentic tool is the user interface, on any platform.
2. bashy is the only tool required for third-party integration.

Sprint 785 named Google (`agy` and `Gemini`) and Meta (`Muse`) as the next verifications of the rod, "each as one pilot that follows R7's page with no new code". As with Meta in Sprint 786, that assumption does not hold yet for Google (findings below); this sprint is the smallest set of data rows and shared-table repairs that makes it true, while recording non-MCP or closed Google surfaces honestly.

## Owner rulings for scope (2026-12-04)

- **Only Google's latest durable native tools**: favor tools unlikely to be phased out soon. Disregard legacy `@google/gemini-cli` (superseded by `agy`).
- **No IDEs**: exclude Antigravity IDE, third-party IDE extensions (VS Code, JetBrains, Visual Studio, Android Studio, Zed, Xcode, Eclipse), `agy acp`, and Firebase Studio as UI hosts.
- **MCP + CLI preferred, minimal changes**: apps, hosts and approvals go over MCP (`bashy mcp serve` locally; `https://ai.dhnt.io/mcp` remotely); repo/host state (`kb`, `inbox`, `todo`, `sprint`, code intelligence) uses `bashy` CLI + the `bashy` skill (and `mcp serve` when sandboxed). Leave Antigravity's Terminal Sandbox untouched.

## Findings that filed this sprint (verified 2026-12-04)

### 1. Google native non-IDE surface stocktake (macOS / Linux / Windows / Mobile / Browser)

| Tool & surface | macOS | Linux / Unix | Windows | Mobile / Browser | Door(s) | MCP Apps (`ui://` cards) | Current gap |
|---|---|---|---|---|---|---|---|
| **Antigravity CLI (`agy` `v1.5+`)** — `terminal` | arm64, x64 | x64, arm64 | Win 10/11 native (x64, arm64) | SSH + Remote Control | `both` (`stdio` + `serverUrl`/`url`) | `no` (plain-text `content`) | `L0` only; no R1 `surfaces`; Windows shell shim broken; `--project` skill path wrong; no `--hooks` |
| **Antigravity App (`v2.38+`, *Knowledge Work* layout)** — `desktop-chat` | macOS 13+ (arm64, Intel) | glibc 2.28+ (x64, arm64) | Win 10/11 (x64, arm64) | Googlebook; Remote Control PWA | `both` (shares `~/.gemini/config/mcp_config.json`) | `yes` (`v2.34+` `io.modelcontextprotocol/ui`) | Absent from `connect_recipes.yaml` (`desktop` & `surfaces` missing); solves the Linux & Intel Mac desktop gap |
| **Antigravity App (*Software Engineering* layout, non-IDE)** — `desktop-agent` | arm64, Intel | x64, arm64 | x64, arm64 | Googlebook; Remote Control PWA | `both` | `yes` (inline, side-panel `aux_pane`, `global`) | Absent from `connect_recipes.yaml` |
| **Antigravity Web (`antigravity.google.com`)** — `web` | Any browser | Any browser | Any browser | Desktop & mobile PWA (push notifications) | `remote` (*Remote Agents*, Pro/Ultra) or `local` tunnel (*Remote Control*) | `unverified` on Remote Agents; `yes` via Remote Control | Absent from catalog; Remote Agents ignores local `mcp_config.json` and uses separate OAuth callback |
| **Gemini Web (`gemini.google.com`)** — `web` | Any browser | Any browser | Any browser | Mobile browser | `remote` (`+ Custom` MCP URL) | `yes` (docs; live check owed) | `L1` docs-only; live OAuth blocked on per-user redirect allowlist; stale legacy `gemini mcp add` `cli:` block; personal Google Account only |
| **Gemini Mobile** — `mobile` | — | — | — | **Android** & **iOS / iPadOS** | `remote` (auto-synced from Web) | `unverified` | Missing `surfaces` row; blocked on same OAuth redirect allowlist |
| **Gemini Desktop (`gemini.google/desktop/`)** — `desktop-chat` | **Apple Silicon only** (macOS 15+) | **None** | Win 10+ (x64, arm64) | — | `unknown` (neither local `stdio` nor custom apps documented) | `unverified` | Missing `surfaces` row; live check owed in G2 (Antigravity App *Knowledge Work* already covers all 3 desktop OSes with MCP) |
| **Gemini Spark (`spark`)** — always-on tasks & schedules | Via Web/Desktop | Via Web | Via Web/Desktop | Via Android/iOS | `remote` (`reuse: gemini`) | `unverified` | Blocked on Gemini OAuth redirect allowlist; plan tier unresolved |

Excluded (`not_targeted` rows in `connect_recipes.yaml`): `@google/gemini-cli` (`superseded`), Antigravity IDE (`superseded` by Antigravity App under the no-IDE rule), Antigravity IDE extensions & `agy acp` (`third-party host`), Firebase Studio, Google Jules, Gemini in Chrome, and Gemini in Google Workspace (`closed`), Project Mariner (`preview`), and legacy MCP SSE / `httpUrl` (`deprecated`).

### 2. Missing support in `bashy` and the hosted gateway

1. **Hosted OAuth redirect allowlists (G2)**:
   - Gemini Custom Connected Apps dynamically registers `https://oauth-redirect.googleusercontent.com/r/user_bound_custom-mcp-<user>-<host>` (live-rejected 2026-12-01; `docs/client-setup-gemini.md` still lists only `vertexaisearch.cloud.google.com/oauth-redirect`).
   - `antigravity.google/docs/mcp` documents two OAuth identities: local App/CLI (`Google Antigravity`, redirect `https://antigravity.google/oauth-callback`, CIMD `https://antigravity.google/oauth/client-metadata.json`) and Remote Agents (`Google Antigravity Remote`, redirect `https://antigravity.google.com/oauth/callback`, DCR or pre-registered client only, no CIMD).
   - Google Workspace accounts cannot add consumer `+ Custom` connectors on `gemini.google.com/apps`; Workspace users must route to Antigravity App/CLI (Business/GCP SSO + `mcp_config.json`) or admin-managed Gemini Enterprise Data Stores.
2. **Antigravity Terminal Sandbox vs `bashy mcp serve` (G3)**:
   - Antigravity App (`Default` and `Auto` presets) and `agy` CLI (`v1.5.7+` default `auto` mode) run shell commands inside OS sandboxes (`sandbox-exec` on macOS, namespaces on Linux, AppContainer on Windows 11 24H2+) where `~/.config` and `~/.bashy` are invisible by default.
   - Local `stdio` MCP servers (`bashy mcp serve`) run **outside** the terminal sandbox with normal user access. Making `bashy mcp serve` the primary bridge requires zero sandbox changes; users who also run stateful `bashy` CLI verbs directly inside sandboxed shell commands get a one-line permission note.
3. **Cross-OS `install-agent agy --all` gaps (G3)**:
   - `shimInstaller("agy")` writes POSIX `#!/bin/sh` shims (`bash`, `sh`, `zsh`) with no Windows `.cmd` wrapper, failing `--all --check` on native Windows where `agy` invokes `cmd /c` or PowerShell.
   - `agentAllSpecs["agy"].SkillRoot` ignores `project bool` and writes to `~/.gemini/config/skills` instead of `<workspace>/.agents/skills`.
   - Sprint 783 O1's `--app-approval-user` opt-in currently targets `codex` only; `agy` needs an entry in the shared writer-table generalization (coordinated with Sprint 786 M3).
4. **Turn-boundary `inbox-hook` format for Antigravity (G5, optional P3)**:
   - Antigravity loads `~/.gemini/config/hooks.json` and `<workspace>/.agents/hooks.json` for `SessionStart` and `PreInvocation`, expecting `{"injectSteps":[{"systemMessage":{"systemMessage":"..."}}]}` on stdout rather than `hookSpecificOutput.additionalContext`.

## Preferred integration, per layer

- **Apps, hosts, approvals: MCP.** Local `stdio` (`bashy mcp serve` in `mcp_config.json`, running outside Antigravity's Terminal Sandbox) on workstation surfaces (`agy` CLI and Antigravity App); remote Streamable HTTP (`https://ai.dhnt.io/mcp`, OAuth 2.1 PKCE + DCR/CIMD) on Gemini Web/Mobile/Spark and Antigravity Web.
- **kb / inbox / todo / sprint / code-intel: `bashy` CLI + `bashy` skill** (and `bashy mcp serve` tools when the caller's shell is sandboxed).
- **Packaged Antigravity plugin:** deferred unless G2 proves Antigravity Remote Agents (`antigravity.google.com`) requires `.antigravity-plugin/plugin.json` over `mcp_config.json`.

## Scope

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| G1 `05c001dd93da` | Catalog & doc alignment: R1 `surfaces` and `not_targeted` rows for `agy` (CLI, App *Knowledge Work*, App *SWE*, Web), `gemini` (Web, Mobile, Desktop) and `spark`; drop stale `gemini-cli` `cli:` block; fix `agy` `url`/`serverUrl` note and `docs/client-setup-gemini.md` redirects | bashy, umbrella | none | Schema test passes; `bashy connect --list [--json]` prints Google profiles and exclusions; no Go names a vendor |
| G2 `9a47658f9127` | Time-boxed door & OAuth spike: loopback fake-gateway test for Gemini per-user redirect and both Antigravity callbacks (local + Remote Agents); check Gemini Desktop Connected Apps sync and Antigravity Remote Agents MCP door (adding `.antigravity-plugin/plugin.json` only if required); document Workspace routing | bashy, owner account | G1 | Fake-gateway OAuth test green (`GOWORK=off`); each door verified or recorded with concrete dated blocker; hosted allowlist diff queued for next train if needed |
| G3 `85bfbf8fd13d` | Minimal `install-agent agy --all` cross-OS parity: fix `SkillRoot(project)` to `.agents/skills`; add Windows `.cmd` shim wrappers; wire `agy` into shared writer-table `--app-approval-user` slot; leave Terminal Sandbox untouched with 1-line note | bashy | G1, 783 O1 (merged) | `InstallAgent` unit tests pass; fresh-home `--all --yes` → `--check` green and `--uninstall` clean on macOS, Linux gate host and Windows host |
| G4 `2b6a64e24816` | Shared Genie profile + `bashy`-only verification for Google capability profiles across Windows, macOS and Linux (180s timeout & host-only privileged-effect checks) | bashy, gate & Windows hosts | G1–G3, 783 O2 (merged), 785 R4 | Shared Genie suite passes with fakes on all 3 OSes with `agy` as `AGENT`; zero vendor-specific test forks |
| G5 `02fa5155f046` | *(Optional P3)* Turn-boundary `inbox-hook` (`injectSteps` envelope + `hooks.json` writer) for `agy` and KB note on Antigravity Remote Control mobile PWA | bashy | G3 | Fake-session hook tests pass on Unix and Windows shapes; silent when empty; items stay pending; kb lint passes |
| G6 `cee89c4b407c` | Live Google pilot across `agy` CLI, Antigravity App (*Knowledge Work* + *SWE*, `ui://` card render, Remote Control PWA), Antigravity Web, Gemini Web, Gemini Mobile (Android/iOS), Gemini Desktop and Spark: one third-party app through bashy alone + `vendor-recheck` baseline | bashy, owner account | G2, G4 (remote legs after train) | Dated `live YYYY-MM-DD` per-surface results in `connect_recipes.yaml`; schema test green; zero hand-edited workarounds |

## Coordination with Sprints 783, 785 and 786

| Work | Owner | State |
|---|---|---|
| Local `apps_review` elicitation + `--app-approval-user` | 783 O1 (merged `9fdd9df1`), shared writer-table slot with 786 M3 & 787 G3 | Reused; whichever of 786 M3 / 787 G3 lands first generalizes the writer table once |
| Shared Genie capability-profile suite (`form`, `URL-only`, `none`) | 783 O2 (merged `9fdd9df1`) | G4 consumes unchanged via catalog `surfaces` data |
| `bashy`-only assertion + three-system run | 785 R4 (in progress) | G4 runs it with `agy` as `AGENT` |
| Optional session attention + phone driving local session | 785 R5 (contract), 786 M5 (Muse), 787 G5 (Antigravity) | Same contract, per-harness hook format |
| Hosted unpaired/offline answer text | 785 R2h | Exercised by G6 |
| Live vendor pilots | 783 O3 (OpenAI), 785 R6 (Anthropic), 786 M6 (Meta Muse), 787 G6 (Google) | Same R7 checklist, one account per vendor |

## Non-goals

Legacy `@google/gemini-cli`. Any IDE or editor host (Antigravity IDE, VS Code/JetBrains/Visual Studio/Android Studio/Zed/Xcode/Eclipse extensions, `agy acp`, Firebase Studio). Google Jules, Gemini in Chrome, Project Mariner, Gemini Workspace add-ins. Rewriting Antigravity's Terminal Sandbox settings. Submitting to Google's Connected Console or Antigravity Marketplace without explicit owner L5 approval. Any per-sprint hosted deploy.

## Order

G1 first. G2 and G3 in parallel after G1. G4 after G3 and 785 R4. G5 (optional P3) alongside G4. G6 last (local Antigravity legs immediately after G4; remote OAuth legs after the hosted train carrying G2's allowlist).

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean.
- Standards only (MCP, OAuth 2.1, MCP Apps). Differences are catalog/parts-table data; no Go branches on a vendor name. New code is Go only where a script cannot do it; skills are Bash# skill-scripts; data is YAML.
- Targeted unit tests for touched packages (`GOWORK=off go test`); E2E once on the gate host and Windows host with fakes; live checks need the owner only for consent clicks.
- Public repository: hosts by role, no hosted internals, no home paths or 4-part dotted version strings.
- Delivery in the `bashy` submodule on `s787/<story-letter>` with `Sprint` / `Story` / `Story-ID` / `Agent` trailers, left for conductor pickup.

## Owners, hosts, budget

Conductor: not assigned. Workers: fleet by capability. Tests: the Linux gate host and the Windows host (by role) for cross-OS `--all` and Genie profile runs. No paid vendor runs without owner approval.

## Risks and rollback

- Hosted OAuth allowlist waits on the next release train: local `agy` CLI + Antigravity App (`stdio` MCP + Remote Control PWA) can complete before the train; remote `gemini` Web/Mobile/Spark and Antigravity Remote Agents wait for the train.
- Gemini Desktop may confirm no MCP support in G2: recorded honestly in the catalog while Antigravity App (*Knowledge Work* layout) serves desktop users across macOS, Linux and Windows.
- Rollback: every change is an added catalog row, doc update, or reversible table entry in `install-agent` (`--all --uninstall` restores prior state).

## Review, triage and handoff, 2026-12-04

Where this section differs from the text above, this section holds. Shared
rules for Sprints 786, 787 and 788 are in
`sprints-786-787-788-coordination.md`.

**Review.** The sprint fits the strategy and is the largest of the three in
reach: the Gemini web and mobile apps are the surfaces most people will use.
What stands between them and bashy is a hosted allowlist change, which the
plan treated as a maybe. Changes:

| Story | Change | Why |
|---|---|---|
| G0 `cfe46ce6` (new, p0) | Shared installer groundwork: approval-user slot, native Windows shell part, real-executable install case | M3 and G3 both planned these in the same file; done once, first |
| G2 | Closes on the fake-gateway test of the three redirect shapes; owner-account checks are optional | closure on automated evidence |
| G2h `bd8d4071` (new, p1) | Hosted allowlist for the Gemini and Antigravity redirects, its own story | the live rejection of 2026-12-01 shows it is needed |
| G3 | Depends on G0; keeps the project skill path fix and agy's rows; no `.cmd` wrapper written here | how agy starts a command on Windows is established in G0 first |
| G4 | Unblocked (783 O2 and 785 R4 are merged); catalog data only; does not decide the risky-effects rule | Sprint 788 T7 owns that rule |
| G5 | Adds agy's entry to the existing hooks part; waits for nothing | Sprint 785 R5 was moved out |
| G6 | Closes on automated evidence; the eight live surfaces are optional later checks, after the release train | owner rule, as Sprint 785 R6 |

**State at handoff.** Nothing started. agy is installed on the dev box. On
Windows the installer reports the shell part missing for agy and antigravity
after a successful install; reproduction and a practice note are on todo
`7cc0a76e0df5`, which G0 closes together with `ae456f9950d2`.

**First moves for the manager.**
1. G0 and G1 now, side by side. G0 is the one story another sprint waits on:
   keep it small and announce the merge on the board and on the Sprint 786
   card.
2. G2 after G1. File G2h in the hosted store as soon as G2 names the exact
   redirect shapes; it rides the next release train with Sprint 788's hosted
   stories.
3. G3 after G0, then G4, then G6.

**What you owe other sprints.** G0 to Sprint 786. You hold the suite's test
code: if M4 or G4 needs a code change, make one change for both. Edit only
Google's entries in the catalog.

**What you need from them.** From Sprint 788: nothing; test with its gate
switch off.

**For the owner, go or no-go only.** Sign-ins on the owner's Google account
for live checks (credentials), optional for closure. Submitting to a vendor
directory stays out of scope without explicit approval.

## Door check and rescope, 2026-12-06

Holds over every section above. The owner asked what is required to set
Google's tools up as a person's primary interface to bashy, as for Muse in
Sprint 786. Evidence is on story `9a47658f9127`.

- agy 1.5.25 takes both local doors with the entries bashy already writes:
  the stdio entry from `bashy install-agent agy --mcp`, and the catalog's
  `serverUrl` shape against loopback HTTP. A real turn called a bashy tool
  through each. No defect found in the installer or the catalog's agy entry.
- The Gemini web and mobile apps reach bashy only through the hosted
  gateway, and its sign-in is still refused for Google's redirects. That is
  the one thing between those apps and bashy.

Required, in order:

| Story | Now |
|---|---|
| G2 `9a47658f9127` | the fake-gateway sign-in test for the three redirect shapes; local doors done. |
| G2h `bd8d4071f62d` | the hosted allowlist change; rides the next release train. Unchanged. |
| G1 `05c001dd93da` | record the measured doors, remove the superseded Gemini command block, correct the redirect doc, list exclusions. Rows for unmeasured surfaces moved out. |
| G3 `85bfbf8fd13d` | project skill path fix and the real-executable install sequence. Waits on nothing. |
| G0 `cfe46ce67b71` | the native Windows shell part only. |

Kept, not required for setup: G4 (`2b6a64e24816`), which now carries the
approval-user slot. Closed wontfix with no work done: G5 (`02fa5155f046`)
and G6 (`cee89c4b407c`).

Order: G2 and G1 first, side by side; G2h as soon as G2 names the shapes;
G3 and G0 alongside; G4 last.

## Closed, 2026-12-06

Merged into Sprint 801 at the owner's word (`sprint-801-master-execution-plan.md`). The open stories moved there unchanged; this plan stays as their evidence record.
