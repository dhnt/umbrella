# Sprint 786 master execution plan — Meta Muse pilot: bashy gateway behind Muse

Filed 2026-12-04 from an owner-requested plan review of Sprints 783/785.
Plan only; backlog. Not started; review again before a manager is assigned.
Sister to Sprints 783 and 785 in epic `app-bridge`. Sprint uuid
`ee0d607f-8a2b-5a7c-bbcf-4c86021eb0da` (786 is this host's local label).

## Goal

A person who has paired an outpost with cloudbox adds bashy once to
Muse (Meta's terminal coding agent) and reaches their apps from every
Muse surface, through bashy alone.

Same two claims under test as Sprint 785 (owner, 2026-12-04):

1. A vendor's agentic tool is the user interface, on any platform.
2. bashy is the only tool required for third-party integration.

Sprint 785 named Google (agy/Gemini) and Meta (Muse) as the next
verifications of the rod, "each as one pilot that follows R7's page with
no new code". For Meta that assumption does not hold yet (findings
below); this sprint is the smallest set of stories that makes it true
for Muse, while recording the consumer Meta AI assistant honestly
as blocked on Meta.

## Findings that filed this sprint (verified 2026-12-04)

### "Muse" is two products, and the catalog has one entry

`connect_recipes.yaml` carries a single `muse:` entry (level L0, kind
assistant). It conflates:

- **Muse, Meta AI's consumer assistant** — no custom connector by URL
  on any plan; third parties go through the Meta AI Connectors
  early-access program (applied 2026-12-01, status unknown; kb page
  `connect-vendor-agent-uis`). Its desktop row is the Meta AI app:
  macOS only, Windows none, Linux none, `local_mcp: unknown`,
  `remote: "no"` (kb page
  `install-a-vendor-assistant-s-desktop-app-dots-duet-spark-muse-an`).
- **Muse, Meta's terminal coding agent** — the daily-driver UI of
  the owner's strategy, peer to Claude Code and Codex. The entry's `cli:`
  block (`mcpServers`, streamable_http) describes this product, filed
  under the assistant's verdict.

### Muse UI stocktake (Muse 1.4.3, inspected on the dev box)

- Surfaces muse owns: terminal TUI (primary), `muse exec` headless,
  `muse serve` (MSP session host over stdio; `muse schema` exports
  JSON Schema/TypeScript, so muse is embeddable behind another UI),
  resume/export/trace, voice transcription, peer-session messaging.
- No muse-owned desktop, mobile or browser app exists. Desktop/mobile/
  browser for "Meta" today means the Meta AI consumer app, which cannot
  take a custom connector (above).
- MCP client: streamable-HTTP entries under `mcpServers` in
  settings.json; OAuth via `muse mcp login/logout`. The help names
  only streamable-HTTP entries — stdio MCP client support is unverified.
- Extensions: skills lifecycle (`muse skills install`,
  `import --from claude|codex`, validate), plugins with marketplaces
  and hooks, rules/memory import, approval modes + sandbox profiles,
  subagents/workflows, worktrees.
- Platforms: verified running on macOS arm64. Windows and Linux
  availability/behaviour unverified from the dev box; M1 verifies on
  the Windows host and a Linux host (by role) before any OS row is
  recorded as fact.
- Bashy integration today is CLI + skill, not MCP: the `bashy` skill
  is installed and active in muse, `bashy install-agent --json`
  reports muse `wired: true` (PATH-shim shell wiring), but the muse
  settings carry no `mcpServers` entry, so neither bashy door
  (remote gateway, local `bashy mcp serve`) is connected in muse.

### What Sprints 783/785 already cover (nothing here is done twice)

- 783 O1 (`1cf12aca`, assigned): host-owned digest-bound approval
  inside OpenAI; owns writing the approval user into `install-agent
  --all`, rebasing onto 785 R3. Browser Work acceptance waits on the
  release-managed connector-identity verification (Train 3).
- 783 O2 (`32bd94f8`, assigned): Genie E2E on Windows/macOS/Linux;
  owns install→pair→connect verification and the shared form /
  URL-only / no-elicitation cases read from catalog surfaces rows.
- 783 O3 (`645d7d18`): five-surface OpenAI pilot.
- 785 closed: R1 surfaces-as-catalog-data (Anthropic + OpenAI rows
  only), R2 pair-first contract + fake-gateway test, R3
  `install-agent AGENT --all` (bashy main `7b6a7eec`; approval user
  and packaged plugin explicitly deferred), R7 the rod kb page.
- 785 open: R4 (`e084479e`, bashy-only assertion + three-system run,
  blocked on O2), R6 (`789760b9`, Anthropic pilot), R5 (`d3139a89`,
  optional push into a session), R2h (`e866a173`, hosted pairing
  answer text), R3b (`ec029d80`, account-synced connector detection).

### Gaps for Meta/muse, each mapped to a story below

1. One catalog entry for two products; no R1 surfaces rows for muse. → M1
2. Unproven transport: muse's documented MCP door is remote
   streamable-HTTP; the local stdio door may not fit its client. → M2
3. `bashy install-agent muse --mcp` → "no MCP config writer for
   muse"; `--all` wires shell only. → M3
4. Muse's native approval (modes, judge, structured input) is not
   expressed in the form/URL/none profiles; the risky-effects rule
   (destroy/spend/credential stay on the host channel) is still an
   open decision from 783's review and 785 R3. → M4
5. `--hooks` (inbox turn hint) exists only for claude/codex; R5 names
   no muse mechanism (plugin hooks / peer sessions / monitors). → M5
6. No live pilot has ever run muse as the UI over bashy. → M6
7. Consumer Meta AI door is externally blocked with no re-check
   owner; `muse serve` (MSP) vs CLI-spawn is an undecided fork for
   how bashy hosts muse. → M7

## Preferred integration, per layer

- **Apps, hosts, approvals: MCP.** Remote door first
  (`https://ai.dhnt.io/mcp`, Streamable HTTP, OAuth 2.1 PKCE + DCR) —
  it matches muse's documented client today. Local door only as M2
  proves it (stdio if muse supports it; a localhost HTTP mode of
  `bashy mcp serve` would be its own core-Go story, stop-and-report).
- **kb / inbox / todo / sprint / code-intel: bashy CLI via the bashy
  skill.** Already working in muse; no new transport. Every bashy
  command renders its own skill+MCP document via `--help`, so the
  skill is the index, the CLI is the surface.
- **Packaged muse plugin:** only if `--all` proves insufficient —
  the trigger 785 R3 already recorded.

## Scope

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| M1 `54571d421c1b` | Split the catalog: Meta AI assistant (L0, blocked, dated re-check) vs Muse (kind cli) with R1-style surfaces rows (terminal, headless exec, MSP-embedded); verify muse on the Windows and Linux hosts before recording OS rows | bashy | none | Schema test passes; `connect --gateway --list` shows both entries; no vendor name in Go; unknowns stay "unverified" |
| M2 `676c08bd0974` | Time-boxed spike: prove each door from inside muse (remote via `muse mcp login` + hosts tool; local stdio if supported) or name the blocker; record dated results in the catalog | bashy, owner account | M1 | Each door verified with hosts-tool output as evidence, or blocked with the concrete reason; a needed localhost-HTTP mode becomes its own flagged story, not built here |
| M3 `77268b53b1d9` | `install-agent muse --all`: MCP writer (writers table), skill part via `muse skills install`, O1 approval-user part; R3b-aware two-doors check | bashy | M1, M2, 783 O1 | Fresh home: `--all --yes` alone → `--check` green; uninstall restores prior state; InstallAgent tests pass |
| M4 `e8e55062a8b3` | Muse's approval profile as data in the shared O2 suite; risky-effects rule decided and recorded; expired/double-decision cases if still open | bashy, gate host | M1–M3, 783 O2 merged | Suite passes with fakes for muse's profile on every OS M1 verified; R4 bashy-only assertion holds with muse as AGENT |
| M5 `49f84ce1380f` | Read-only inbox/pending-approval hint into a muse session (smallest muse-native mechanism; the muse instance of 785 R5), as an `--hooks` parts entry | bashy | M3 | Fake-session test: one hint per waiting item, items stay pending, silence when empty; off by default |
| M6 `0a8bb9d7f27f` | Live pilot: pair-first from unpaired, one third-party app through bashy alone, real approval executed once on the paired host; terminal primary, headless second | bashy, owner account | M4 | Dated per-surface results in the catalog (R7 L0–L5 ladder); failures recorded with blockers, never hand-worked-around |
| M7 `7fa59ad9d42c` | Consumer door tracking (early-access status + next vendor-recheck date) and the MSP-vs-CLI-spawn decision as a kb page | bashy | M1 | Dated status + re-check in the catalog; kb lint passes; no code |

## Coordination with Sprints 783 and 785

| Work | Owner | State |
|---|---|---|
| Approval inside the client, approval user in the installer | 783 O1 | in progress there; M3 consumes it for muse |
| Shared profile cases (form / URL-only / none) | 783 O2 | in progress there; M4 adds muse's profile as data, no fork |
| Bashy-only assertion + three-system run | 785 R4 | waits for O2; M4 reuses it with muse as AGENT |
| Push approvals/mail into a session (contract) | 785 R5 | optional there; M5 is the muse transport of the same contract |
| Hosted unpaired/offline answer text | 785 R2h | unchanged; M6 exercises it through muse |
| Account-synced connector detection | 785 R3b | M3's `--check` must not regress it |
| Live pilots | 783 O3 (OpenAI), 785 R6 (Anthropic), 786 M6 (Meta Muse) | same checklist, different account |

## Non-goals

Promising desktop/mobile/browser for the consumer Meta AI assistant
before Meta accepts the early-access application. A muse plugin bundle
unless `--all` proves insufficient. bashy as an MSP client (M7 only
decides). Third-party hosts of a vendor's agent. Any release or deploy
(hosted changes ride the next train).

## Order

M1 and M7's re-check first. M2 immediately after M1 (it sizes
everything else). Then M3 (after O1), M4 (after O2), M5 alongside, M6
last.

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift`
  clean. The bashy binary on the dev box lags bashy main (source
  checkout refresh warning) — refresh before trusting `--all`
  behaviour.
- Standards only (MCP, OAuth). Differences are catalog/parts-table
  data; no Go branches on a vendor name. New code is Go only where a
  script cannot do it; skills are Bash# skill-scripts; data is YAML.
  A change to core Go beyond the story: stop and report.
- Targeted unit tests for touched packages (`GOWORK=off go test`);
  E2E once on the gate host with fakes; live checks need the owner
  only for consent.
- Public repository: hosts by role, no hosted internals, no home paths.
- Delivery in the bashy submodule on `s786/<story-letter>` with
  Sprint/Story/Story-ID/Agent trailers, left for conductor pickup.

## Owners, hosts, budget

Conductor: not assigned. Workers: the fleet by capability. Tests: the
gate host; the Windows host and a Linux host (by role) for M1's OS
verification. No paid vendor runs without owner approval.

## Risks and rollback

- Highest risk is M2: if muse takes neither door, muse remains
  CLI + skill only and M3–M6 shrink to that truth, recorded in the
  catalog. Run the spike before staffing anything else.
- Meta AI Connectors acceptance is outside our control; the consumer
  track stays a dated blocker (M7), never a workaround.
- Muse may not exist on Windows/Linux in a form the pilot needs;
  M1 reduces the matrix to what is verified.
- A client can answer an approval prompt by program (muse's judge
  included); M4 records the limit and the risky-effects rule.
- Rollback: every piece is an added catalog row, parts-table entry,
  writer, example or doc.

## Review, triage and handoff, 2026-12-04

Where this section differs from the text above, this section holds. Shared
rules for Sprints 786, 787 and 788 are in
`sprints-786-787-788-coordination.md`.

**Review.** The sprint fits the strategy: Muse's terminal is the one Meta
surface that can take bashy today, and the consumer Meta AI app is recorded
as blocked, not worked around. Changes:

| Story | Change | Why |
|---|---|---|
| M2 | Proves each door against the loopback fake gateway with the real Muse executable; live sign-in is optional | closure on automated evidence |
| M3 | Depends on G0 (Sprint 787, `cfe46ce6`), not on Sprint 783; adds the real-executable install sequence | one owner for the shared installer changes; a fake hid a defect in Sprint 785 |
| M4 | Catalog data only; does not decide the risky-effects rule | Sprint 788 T7 owns that rule |
| M5 | Adds Muse's entry to the existing hooks part; waits for nothing | Sprint 785 R5 was moved out |
| M6 | Closes on automated evidence; a live session is an optional later check | owner rule, as Sprint 785 R6 |
| M7 | Tracking only, p3, done with M1; the session-protocol question moved out (todo `2e09ba5b`) | bashy hosting Muse is the opposite direction from this sprint |

**State at handoff.** Nothing started. Sprints 783 and 785 are closed, so the
card's start condition is met. Muse is installed on the dev box. On Windows
the installer reports Muse's shell part missing after a successful install
(todo `7cc0a76e0df5`); G0 fixes that.

**First moves for the manager.**
1. M1 and M2 now; they need nothing from another sprint. M2 sizes the rest:
   if Muse takes neither door, M3 to M6 shrink to CLI and skill, and the
   catalog says so.
2. M3 only after G0 merges. Watch the Sprint 787 card for it.
3. Verify Muse on the Windows host and a Linux host before recording any
   system as supported (M1). Take the host with `bashy claim`.

**What you owe other sprints.** Tell the Sprint 787 manager before changing
the catalog schema or the suite's test code. Edit only Meta's entries in the
catalog.

**What you need from them.** G0 from Sprint 787. From Sprint 788: nothing;
test with its gate switch off.

**For the owner, go or no-go only.** One sign-in of Muse to the live gateway
(credentials), optional for closure.

## M2 result and rescope, 2026-12-06

Holds over every section above. The owner asked what is required to set
Muse up as a person's primary interface to bashy; the M2 check was run to
answer it. Evidence is on story `676c08bd0974`.

- Muse 1.4.3 takes both local doors: the stdio entry the installer already
  writes, and loopback HTTP (`bashy mcp serve --transport http`, which
  already exists). A real turn called a bashy tool through each.
- The catalog's Muse entry is wrong in two ways, so `bashy connect --gateway
  muse` produces an entry Muse never uses: the type spelling
  (`streamable_http`; Muse ignores it without a warning, `streamable-http`
  works) and the settings file path.
- The remote door's sign-in through `muse mcp login` is still unproven.

Required to set Muse up with bashy, in order:

| Story | Now |
|---|---|
| M1 `54571d421c1b` | first: fix the catalog entry (type, path), split the two products, record the measured doors. Windows and Linux verification and the session-protocol row moved out. |
| M2 `676c08bd0974` | only the remote door's sign-in against the fake gateway remains, after M1. |
| M3 `77268b53b1d9` | the writer and skill part already exist; reduced to the real-executable install sequence as a test. Waits on nothing. |

Not required for setup, unchanged: M4 (before approval-gated app actions are
claimed through Muse), M5, M6, M7.

## Stories closed, 2026-12-06

Holds over the table above. M5 (`49f84ce1380f`), M6 (`0a8bb9d7f27f`) and M7
(`7fa59ad9d42c`) are closed wontfix with no work done: none is required to
set Muse up with bashy. M7's dated re-check of the Meta AI consumer door
stays, as part of M1. Open: M1, M2, M3, and M4 (`e8e55062a8b3`), kept
because approval-gated app actions through Muse are unproven without it.

## Closed, 2026-12-06

Merged into Sprint 801 at the owner's word (`sprint-801-master-execution-plan.md`). The open stories moved there unchanged; this plan stays as their evidence record.
