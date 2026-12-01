# Sprint 770 plan: easy onboarding P0, a free first agent and one kb everywhere

Status: filed 2026-12-01 by claude-opus5.5 for the owner. Priority P0: the owner ranks any easy
onboarding work highest.

## Goal (owner, 2026-12-01)

"Point humans or agents to https://ai.dhnt.io/ is all we need." From that one address a person or an
agent has enough to set up everything else: sign-up, a first agent, bashy, outpost, satellites and
connectors. The map is the kb page `start-here` (bashy kb/defaults, 7b582186).

## The path a newcomer takes

1. Visit ai.dhnt.io.
2. Get an agent. Either a vendor assistant (Duet, dots, Spark, Muse) or a free one with no account:
   install bashy, then `bashy opencode --model big-pickle`.
3. Sign up with Google, GitHub or LinkedIn when they want their machines, satellites or team in it.
   A first agent never waits on sign-up.
4. Read the kb. It is one source, the bashy repository's `kb/defaults`, seen four ways with the same
   slug:
   - `https://ai.dhnt.io/kb/<slug>` (HTML, a `.md` twin, and `/kb/index.json`);
   - `bashy kb show <slug>`, reading the local cached source;
   - GitHub `kb/defaults/pages/<slug>.md` at the release tag;
   - the gateway tools `kb_search` and `kb_show`, so a connected vendor assistant reads the kb as a tool.

   Agents without bashy are pointed to the website kb (agents.txt, llms.txt, the landing agent block).
   Agents with bashy use `bashy kb`.

## Gap

- The free first agent landed on bashy and yoke `main` on 2026-12-01 but is not released:
  - yoke `opencode-free` (ef663386);
  - bashy passthrough first-use install (513bed36);
  - kb page `get-a-free-ai-agent-with-bashy-no-account-no-key` (8d12f5c5).

  Installed bashy v1.0.0-rc.41 does not map `--model big-pickle` and does not download in passthrough
  mode.
- There is no web kb. The kb exists only in the repository and on hosts with bashy.

## Stories

| ID | Repo | Scope |
|---|---|---|
| R (602bac70) | bashy, yoke | Bump bashy's yoke pin to the current head, gate, and release. The release carries the free agent, the passthrough fix, the new kb/defaults pages, `bashy connect --gateway`, `satellite upgrade`, `skill push`/`sync` with skill-scripts, and the revoked-peer 401 fix. A fresh-host check runs the two-command free path |
| K1 (d652acf2) | hosted | `/kb`, `/kb/<slug>`, `/kb/<slug>.md` and `/kb/index.json`, generated from bashy `kb/defaults` at the pinned release (generator plus drift check, as for `/connect`). Pages show their verified date and the bashy version. `dhnt.io/kb` redirects to `ai.dhnt.io/kb` |
| K2 (c6e9e10f) | hosted | Discovery: agents.txt, llms.txt, the landing agent block and the server card link `/kb`. The gateway adds read-only `kb_search` and `kb_show` |
| K3 (a4a234c0) | hosted | Landing Get started in the newcomer's order: get an agent (vendor assistant, or free OpenCode desktop or TUI), then sign up, then the kb |
| K5 (d6b05e2d) | hosted | Gateway `next_steps`: once any assistant connects, the gateway returns the next setup step from the account's real state (no host paired, then install bashy and pair; host but no satellite, then what a satellite adds; then shared apps and shaping), with the same step names and kb slugs as `bashy inventory`. `initialize` instructions and empty results hint at it |
| K6 (53142834) | yoke, outpost, hosted | Detect and recommend the bashy live extension: (1) extension v0.13.0 answers a `ping` from ai.dhnt.io pages with `{name, version, connected_to_bashy}` (owner re-publishes to the Chrome Web Store); (2) a signed-in page records it on the person's own account; (3) outpost reports the local hub's extension state per host (no store release needed). `next_steps` and `bashy inventory` recommend it after pairing and the connector |
| K4 (95a00875) | bashy | `bashy kb show` prints the page's web URL. Validate this session's candidate pages after the R fresh-host run |

Order: R first, because K1 renders the released kb. Then K1 and K2, then K3. K4 runs alongside.

## Non-goals

Directory listings; new sign-in providers; a kb editor on the web.

## Verification

- R: the release gates (kb `release-bashy`) plus the fresh-host run of the free path on macOS, Linux and
  Windows.
- K1 to K3: unit and page tests on the gate host, then the release train live checks.
