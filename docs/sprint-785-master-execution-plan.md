# Sprint 785 master execution plan — the agent-tool bridge method

Owner review 2026-12-04: filed in backlog. Not started; review again before a
manager is assigned. Sister to Sprint 783 in epic `app-bridge`.

## Goal

A person who has paired an outpost with cloudbox adds bashy once to the
agentic tool they already use, and reaches their apps from every surface of
that tool: terminal, desktop, browser and mobile, on Windows, macOS and Linux.

Two claims are under test (owner, 2026-12-04):

1. A vendor's agentic tool is the user interface, on any platform.
2. bashy is the only tool required for third-party integration.

Rod, not fish: OpenAI (Sprint 783) and Anthropic (this sprint's pilot) are the
default fish. The delivery is the method, so that any other agentic tool costs
one catalog row and one pilot run, with no new code.

## What this sprint is, and is not

The foundations are in place and are not rebuilt: the gateway and connect
catalog (Sprints 646 and 767), the app bridge (781) and approval inside the
client (783) already integrate these tools over MCP. This sprint broadens
that support to every surface and makes the experience seamless for all
OpenAI and Anthropic users, with bashy as the backend bridge. Every story
extends an existing verb, data file or suite.

Next verification of the rod, after this sprint: Google (agy and Gemini) and
Meta (Muse), each as one pilot that follows R7's page with no new code.

## Assumption and honest limits

- The person has installed bashy on a machine they own or can reach and has
  paired its outpost with cloudbox. Pairing is the first tested step.
- A person with only a phone still needs that paired host. Vendors call a
  remote connector from their own cloud, so web and mobile surfaces always go
  through the hosted gateway.
- Some surfaces admit no third party today. They are recorded as such in the
  catalog, never worked around.

## The gap, and why this is the smallest change

Sprint 767 connected vendor assistants. Sprint 781 added the app bridge.
Sprint 783 proves approval and a five-surface pilot for one vendor. What is
missing is vendor-neutral: what each surface can do is not recorded as data;
the local install takes several commands and one hand-edited argument; the
end-to-end suite is written per vendor; and pairing is assumed, not tested.
Alternatives rejected: a second vendor-specific sprint that copies 783 (a fish
per vendor, no end); vendor-specific Go.

## Findings (2026-12-04, sources in the catalog entries R1 writes)

| Surface class | Local bashy (stdio) | Remote connector | Notes |
|---|---|---|---|
| Terminal and IDE agent | yes | yes, inherits account connectors | plugins, skills, hooks, push into a session (preview) |
| Desktop app, chat and agent tabs | yes | yes | one-file local extension; in-chat cards |
| Web chat | no | yes | form-mode elicitation; in-chat cards |
| Mobile chat | no | yes, synced from the account | cards and elicitation unverified |
| Phone driving a local session | yes, the session stays on the person's machine | yes | no hosted change needed |
| Always-on assistant | no | account connectors; scheduled runs unverified | waitlisted |
| Editor extensions, browser sidebar, chat-app and office add-ins | varies | unverified or admin-only | third-party hosts or closed: not targeted |

Limits to design for: a remote call times out at 240 seconds, so long jobs use
the gateway's task route; elicitation differs by surface, so approval goes by
declared capability with the digest-bound `approve` tool as the fallback.

## Which tools are supported (owner, 2026-12-04)

Not every tool of a vendor is targeted. Favor the latest tools that are
unlikely to be retired soon, and only the vendor's native tools: its own
terminal agent, its own desktop app, its own mobile apps, and its web chat in
a browser (a browser is a general tool, so it counts as native). The vendor's
agent hosted inside a third party's product is not supported.

For Anthropic that gives two doors, the remote connector and the terminal
agent's plugin, and four surfaces: terminal, desktop app (chat with the
co-working mode, and the agent tab), web chat and mobile.

Not targeted, each recorded in the catalog with reason and date: editor
extensions and chat-app and office add-ins (third-party hosts); the one-file
desktop extension and the hand-edited desktop config (superseded by plugins);
the SSE transport and sampling (deprecated or unsupported); the vendor's own
browser extension (admits no third-party server); phone-to-laptop control,
push into a session and the always-on assistant (previews: a kb page or an
optional story at most, never acceptance).

The shape is: vendor assistant (the UI) → bashy (the gateway) → the rest of
the world. "Not supported" above means not supported as a UI host. What such
a product does well (an editor's debugger or language tooling, for example)
can sit on the far side of the gateway as a service, found and added through
the app bridge like any other app, with no story of its own here.

## Scope

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| R1 | Surface capability profiles as catalog data: per surface, transport, elicitation mode, cards, push, install route, each with source and date; tools not targeted are rows too, with reason and date. Anthropic and OpenAI rows first; fix the two stale statements in `client-setup-claude.md` and the catalog | bashy | none | Schema test passes; no Go names a vendor; `bashy connect --list` shows the profiles |
| R2 | Pair first: the journey install, pair the outpost with cloudbox, connect, as a tested path; an unpaired account gets one clear next step from the assistant | bashy | none | Fake-gateway test for paired, unpaired and offline host; kb page passes the kb lint |
| R3 | One install step per agent: `bashy install-agent AGENT` `--all` wires shell, local server, skill and hook with one consent by composing the existing modes; parts per agent are data; with both doors present `--check` says so and names how to prefer the local one, without touching the person's account settings. Deferred: the approval user (after Sprint 783 O1 merges) and a packaged plugin (only if the composed install proves not enough) | bashy | R1 | Fresh host, one command, `--check` green on three systems; uninstall restores the prior state |
| R4 | End-to-end by profile: the Sprint 783 Genie suite takes capability profiles as data (form, URL only, none) and adds the bashy-only assertion: no other install, no hand-edited config | bashy, gate host | R1, R2, R3; Sprint 783 O2 | Passes on Windows, macOS and Linux with fakes, in minutes |
| R5 | Attention, optional: push pending approvals and inbox into a running session where the client declares it; kb page for a phone driving the local session | bashy | R3 | Fake-session test; off by default |
| R6 | Default-fish pilot, Anthropic: native tools only: terminal, desktop app (chat with the co-working mode, and the agent tab), web chat in a browser, mobile; one third-party app added and used through bashy alone | bashy, owner account | R4 | Result per surface recorded in the catalog with date |
| R7 | The rod, written down: kb page "add an agentic tool to bashy": catalog row, profile, `vendor-recheck`, pilot checklist | bashy | R1, R6 | kb lint; the page is complete enough that the Google and Meta pilots that follow need no new code |

Shaping hook: the profiles and install parts are YAML and the glue is Bash#
skill-scripts under `examples/`, so an owner or agent adds a tool by data.

## Coordination with Sprint 783

Split agreed on the 783 card (its conductor's decision, 2026-12-04). Nothing
is done twice:

| Work | Owner | State |
|---|---|---|
| Pairing contract for the assistant: guide, kb page, public fake-gateway test | 785 R2 | merged |
| Pairing verified against the hosted handlers | 783 O2 | in progress there; R2h here is only the hosted answer text, and is dropped if O2 covers it |
| One install step, `install-agent AGENT --all` | 785 R3 | merged |
| The approval user written by the installer, with consent | 783 O1 | on its branch; rebases onto R3 and plugs into `--all` |
| Suite cases keyed by form, URL-only and no elicitation | 783 O2 | in progress there |
| The bashy-only assertion, one case added to that suite, and the three-system run | 785 R4 | waits for O2 on main |
| Live pilot | 783 O3 (OpenAI), 785 R6 (Anthropic) | same checklist, different account |

The O1 approval code is taken unchanged.

## Non-goals

Third-party hosts of a vendor's agent (editor extensions, chat-app and office add-ins). Legacy or preview install routes. Directory listings. Driving a vendor's
settings pages by automation where its terms forbid it. Running apps for a
person with no machine. Any release or deploy.

## Order

R1 and R2 in parallel. Then R3. Then R4. R5 alongside R4. R6, then R7.

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean.
- Standards only (MCP, OAuth, MCP Apps). Differences are data.
- New code is Go only where a script cannot do it; skills are Bash#
  skill-scripts; data is YAML. A change to core Go: stop and ask first.
- Windows native first; the same behavior on all three systems.
- Unit tests on the branch; the end-to-end run once on the gate host, with
  fakes. Live checks need the owner only for consent clicks.
- Public repository rules: hosts by role; no hosted internals.

## Owners, hosts, budget

Conductor: not assigned. Workers: the Meta and OpenAI coding agents by
default. Tests: the gate host; the Windows host for native parity. No paid
vendor runs without owner approval.

## Risks and rollback

- Push into a session and phone-to-laptop control are vendor previews: R5 is
  optional and off by default.
- A client can answer an approval prompt by program. The limit is stated; the
  riskiest effects may stay on the host's own approval channel (decision owed
  in R3).
- Mobile may lack elicitation: the fallback path carries it.
- Rollback: every piece is an added data file, example or install option.
