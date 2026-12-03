---
id: 624aa84b9ab5
kind: bug
title: 'B15: the rod must reach working apps: discovery route evidence, reach scoring, guide floor, suggest actions that work (B6 findings D1 to D10)'
seq: 3524
status: done
priority: p1
created: 2026-12-03T23:00:49.138796Z
assignee: codex-gpt6.2-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T23:38:26.292067Z
closed_by: claude-fable5.2
---

Found by the B6 proof run (2026-12-03, bashy main b793aba4, three fixture profiles in scratch homes): no profile reached a working app; every candidate, starter or discovered, ended at guide. The method must work before B6 can be re-run. Fix in bashy examples/apps (Bash# skill-script with its Go fence, data in YAML), with a test for each item; no app is named in code.

Blocking:
- D2. Live discovery cannot produce a route above guide: no door emits a terms fact, a publisher fact or an artifact pin except a site's own description, and nothing yields cli, api or channel route facts. Give each route kind an evidence path from public, checkable facts: an official command line named on the app's own domain or by its publisher's repository; a public API reference on the app's own domain with its terms page; an MCP server whose repository owner matches the app's publisher (pinned to commit and hash by the toolbox); a channel adapter that exists in the feed adapters for that app. The publisher, lookalike and two-source rules of the design still decide; unknown terms still mean guide.
- D1. Reach never scores: it needs two independent survey owners in the same scope and the starters carry one owner per scope, so age band and region do not change the ranking (a 65+ profile got a top starter used by 4% of that group). Make the starter evidence and the rule agree, so that reach scores from the age and region tables in docs/research-agent-portal-app-bridge.md with their two sources where they exist, and stays unknown (not zero-weighted silently) where they do not; a test that two age bands rank the starters differently.
- D4. suggest proposes next actions that always fail: 'apps add' for cli and channel candidates that add refuses ('CLI effect contract is unavailable', 'route needs a guide or a built connector'), and 'apps guide NAME' although no guide verb exists. Either make the action work or do not propose it. A test walks every route kind from suggest's next action to a non-error answer (preview, gated, done or guide).
- D6. The guide floor returns no guide: 'apps add NAME' on a guide-only candidate exits 1 with only 'candidate is guide-only'. It must answer status guide, exit 0, with the steps, the link, the terms basis and the sources. Add 'apps guide NAME' as the same answer.
- D5. add, check and remove call 'bashy toolbox add|call|rm' but toolbox is not a registered command after defaults are applied; discover already falls back to the example script. Use one resolution for all four, or register toolbox in defaults; test from a fresh home.
- D3. Without a web search provider the keyless doors (toolbox find, the public MCP registry) are skipped. They must run regardless; an empty but valid search result is not a failure.

Also:
- D7. A site that is not agent-ready is reported as a failed source (stderr is discarded and the exit status is matched). Treat 'not an agent-ready site' as a normal negative.
- D8. A site description found by discover is not kept unless the record was found in the same run; suggest and add then read a store without it. Persist probe facts with the record.
- D9. An unverified route still earns openness and effort points, so unverified registry entries outrank the starters. No openness or effort credit for a route that failed the publisher check.
- D10. Queries use only the first four topics alphabetically, and registry and toolbox queries only the first. Use the profile's interests and roles in the order given, each door getting all of them within its query cap.
- R3. check NAME and shape NAME on an unconnected app print a raw 'open PATH: no such file' error: answer 'absent' with the next action.
- R4. 'bashy apps --help' has an empty description and lists --json and --dry-run as missing.
- R6. Each repeat of a gated build appends another approval_requested audit line.
- Test isolation: the owner's real approval queue holds an open 'Allow apps add Alpine' request that no proof run made. Find which test in this repository (examples/apps, internal/agentos gateway or apps tests) raises an approval against the real home, and isolate it (scratch home or fake door); a test asserts the suite leaves the real approval store untouched.

Verification: the examples/apps tests, with fixtures for each item above; a run from a fresh scratch home with fixture doors that takes one candidate per route kind (site, cli, api, mcp, channel, guide) from discover through suggest's next action to preview or gated; rankings for two age bands differ. Report what was not verified.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md (Safety and robustness is acceptance). Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. In the bashy submodule of your run workspace, branch s781/b15-rod-fixes from the current origin/main; regenerate the embedded mirror (cd internal/agentos/adapterembed && GOWORK=off go run ./sync.go); push the branch yourself; no pin bumps; no side clones; targeted tests only (the examples/apps module, and go test ./internal/agentos/ -run '<yours>'; never the whole agentos package); no live sign-ins, no paid runs.
