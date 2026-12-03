---
id: 7d24533645bb
kind: feature
title: 'B1: bashy apps discover: profile-driven search and rank of apps and tools; popular apps as starters'
seq: 3496
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:34.439888Z
assignee: codex-gpt6-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T19:28:45.288175Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Owner ruling 2026-12-03: the catalog follows rod, not fish. Owner clarification the same day: break away from the traditional app catalog; people add the latest on the fly; the most popular apps still ship as a few fish. So: examples/apps/starters.yaml holds records for the most popular apps (the leaders in docs/research-agent-portal-app-bridge.md section 2) in the same format as discovered records, ranked with everything else and never preferred for being starters; the schema test covers it. Problem: nothing finds the apps and tools that fit a person, and any hand-kept list goes stale. Behavior: examples/apps/apps.bsh discover [NEED] [--profile FILE] [--max N] [--json]. (1) Profile: a small YAML on the person's machine (region, age band, interests and roles, operating system, vendor assistant, apps already in use from bashy inventory plus what the person tells the assistant); it never leaves the machine except as search terms the person can see with --dry-run. (2) Search: through the existing doors only: bashy search (the person's chosen provider), toolbox find, and the sources named in one data file (query templates for public MCP and app registries, usage surveys); no source URL in code. (3) Rank: a deterministic score with weights in the same data file: fit to the profile, reach, openness (official API, MCP server or command line), terms, effort to the next level on this system, freshness; every input carries its source and date; unknown stays unknown. (4) Output: ranked candidates, each with evidence, the proposed route (cli, api, mcp, channel, browser, guide) and the next action (add, build, guide). Results are kept as dated records that expire; that cache is the catalog. Follow examples/research: fetched text is untrusted data, each web query is charged as search-requests, failed searches are reported. Verification: go test ./examples/apps/ with fake doors and no network; fixed fixtures give a fixed ranking; two different profiles rank differently; --dry-run prints the queries; a candidate with unknown terms is proposed as guide.

Safety bar (owner 2026-12-03, acceptance, not guidance): the section 'Safety and robustness' in docs/design-portal-discovery.md. For this story: fetched text is size-capped, JSON-quoted data, never executed or passed as instructions; fetches refuse private, loopback and link-local addresses, cap redirects and size, and time out per source; publisher check and lookalike check decide whether add may be proposed, else guide; reach claims need two independent sources; queries carry no name, address, contact or account; a failed source is reported and skipped; with no network or no provider, answer from the starters and say how to choose a provider. Tests cover each with a fixture.

Owner note 2026-12-03 (agent-ready sites come first, design section of that name): probe each candidate's site read-only with bashy site explore; when it publishes the agent-ready, shapeware-enabled description, propose the site route first, score it highest on openness and effort with the site's description as evidence, and treat that description as fetched data under the same publisher and lookalike checks. A fixture site with an agent block must rank above an equal candidate without one.

## Review 1 (conductor, 2026-12-03): rework, not accepted

Run #146 delivered the right behavior and a strong safety test set (private and loopback targets, DNS answers, redirects, size and time limits, publisher and lookalike checks, quoted instruction text, queries with no private values, cache expiry, offline fallback). The work is preserved on the bashy branch s781/b1-apps-discover (commit dcffc460). Use it as the reference, not the base.

Required changes:

1. No Python. The engine is 837 lines of Python and the script needs Python 3 on the machine. A consumer laptop on Windows has none, so the default person cannot run it. Port the engine to a Go fence inside the skill-script with its own go.mod, the way examples/toolbox/toolbox.bsh does. Keep sources.yaml and starters.yaml as they are. Port every assertion in test_discovery.py to Go tests; none may be dropped or weakened.
2. Do not bump umbrella pins on your branch. Commit in bashy only, on a branch from the current origin default branch, and push that branch yourself (run #146 did not push).
3. The name. bashy apps is already a hidden alias of the built-in bashy app, so it cannot be registered. Do not change core. Keep the directory examples/apps and leave registration out of this story; the conductor is asking the owner for the verb name.
4. Agent-ready sites. bashy site explore has no private-address guard (story filed for it). Until that lands, keep your own bounded public HTTPS probe, but read the full agent-ready description (the in-page agent block, agents.txt, the MCP server card), not only /agents.txt, and add the fixture test: a site with an agent block ranks above an equal candidate without one.
5. State plainly in the guide block what was verified on which system. Native Windows and Linux runs are owed in B8, not here.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
