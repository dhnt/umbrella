---
id: 62e9074447cd
kind: bug
title: 'B17: the rod reaches routes above guide: a published interface is its own terms basis, starters carry verified route facts, need and reach weigh in (second B6 run)'
seq: 3529
status: done
priority: p1
created: 2026-12-03T23:51:28.301873Z
assignee: codex-gpt6.2-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T00:49:42.590303Z
closed_by: claude-fable5.2
---

Found by the second B6 proof run (2026-12-03, bashy main 6c5453df, no seeded records): 0 of 239 ranked candidates across three profiles rose above guide, so nothing was proposed for add or build. B15 made the facts flow (route, publisher and terms facts are collected, the guide floor works, keyless doors run); what still blocks is below. Fix in bashy examples/apps and examples/defaults (Bash# skill-script with its Go fence, data in YAML), a test per item; no app is named in code.

1. Terms basis for a published interface (conductor ruling 2026-12-03, recorded in docs/design-portal-discovery.md 'Rules'; the owner may overrule). Terms are judged by a short allow-phrase list and no real terms page matched one. New rule: an interface the publisher itself documents for outside use is its own terms basis for that interface. So a cli, api or mcp route is allowed when the publisher check passes AND the route fact comes from the publisher's own domain or the publisher's own repository (an official API reference, an official command line, an official MCP server), unless a terms fact for that route says it is prohibited; the basis recorded is the documentation address and date. The browser route keeps the old rule: allowed only on explicit permitting terms. A channel route is allowed when the feed adapter for that app exists (the adapter's own terms note is the basis). Unknown or prohibited still means guide. Tests: an official API reference on the publisher's domain with a silent terms page gives route api with next action build; the same reference on a third-party domain gives guide; an explicit prohibition gives guide; browser with silent terms gives guide.
2. Starters are the fish and must work on day one. Today their pages cannot even be read (size limit on two home pages, cross-origin redirects on two terms pages) and they carry no route facts. Each starter record in starters.yaml carries its own verified route facts with source and date where an official interface exists (official API reference, official command line, official MCP server, an existing feed adapter) and its terms link; a starter with none says so and stays guide with real steps. Discovery must not need to fetch a starter's home page to rank or route it. Check each fact you write against the publisher's own page; do not invent an interface; unknown stays unknown. Test: from an empty scratch home with no network, suggest shows at least one starter each on api, cli or mcp, and channel, with next actions that answer preview or gated in a dry run.
3. Guide steps are the same two generic sentences for every app, and a starter's terms basis is empty. A guide answer carries the app's own sign-in or setup link and its terms link when known.
4. D9 remainder: a candidate with a route fact but no allowed route still earns openness and effort points and ranks first for two profiles. Credit only an allowed route.
5. NEED does not change the top five for any profile. The need must weigh on fit; test with two needs on one profile.
6. D1 remainder: reach is unknown for six starters and the assistants. Fill from the tables in docs/research-agent-portal-app-bridge.md where two sources exist; otherwise leave unknown, and confirm an unknown reach does not rank above a known low one by accident.
7. D5: 'bashy toolbox' is still 'command not found' on a fresh home after defaults; add, check and remove need it. Register it in defaults or resolve it the way discover does; test from a fresh home.
8. Speed and limits: inventory times out inside discover (8 s); discover takes 47 to 92 s per profile; four search requests are counted when no provider exists. Run the doors concurrently with the existing per-source limits, raise or cache the inventory call, and count only requests sent.
9. Search providers from a scratch or fresh home: the vendor-agent providers report unavailable because the home lacks the tool. Document in the guide block how a person chooses a provider, and make the 'no provider' answer name the exact command.

Verification: the examples/apps tests with fixtures for each item; a dry run from a fresh scratch home that shows a route above guide for a starter with no network and for a fixture candidate from each keyless door. Report what was not verified.

Depends on B16 (same files): start from the bashy origin/main that contains B16. Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md (Safety and robustness is acceptance; publisher, lookalike and two-source rules still decide). Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Branch s781/b17-rod-routes in the bashy submodule of your run workspace; regenerate the embedded mirror; push the branch yourself; no pin bumps; no side clones; targeted tests only; no live sign-ins, no paid runs; containers only on the bashy base image.
