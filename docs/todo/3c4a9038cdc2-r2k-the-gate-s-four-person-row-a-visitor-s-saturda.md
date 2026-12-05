---
id: 3c4a9038cdc2
kind: test
title: 'R2k: the gate''s four-person row: a visitor''s Saturday question through the site to the admin, the contractor''s director, the owner''s approval'
seq: 3699
status: done
priority: p1
created: 2026-12-05T15:19:37.701739Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T19:02:24.348069Z
closed_by: claude-opus5.5
---

The four-person row of the starter gate's recipe workflow (director's go, 2026-12-05): the visitor's Saturday question end to end in sandboxes with fake accounts. Build on bashy main 0de7b547 plus the gate branch `s794-r2i` (2195a713: recipe rows, adapter staging, stand-in subscription answer, failure logs). The price rows stay as they are.

- Spec: dhnt/riverside-bikes spec v0.4 (main 79f79de / tag v1.0.1 = 885a7c1): `spec/CONTRACT.saturday-hours.md` (11 checks), data file `spec/examples/shop-saturday-closed.json`, `scenario/visitor/question.txt` ("Can I book on Saturday?"), `scenario/admin/saturday-hours.txt`. Point the agent-bench pack (seats.yaml source) at v0.4 for this row only, keeping the price rows on v0.3, or add a second pack input; say which.
- Stand-in's prepared change for Saturday hours: a patch in bashy `tests/starter-gate-e2e/starters/riverside-bikes/` (the answer key stays in bashy tests, never in the pack) adding `riverside hours set DAY --open HH:MM --close HH:MM` that passes the Saturday contract. The published baseline v1.2.0 (e307733) shows a passing implementation; do not copy its text into the pack.
- Row `visitor-aoc` (four seats): a fourth fake account, the visitor, opens the shaped site and asks through the public site MCP tool `site_request` with `"visitor_questions": true` in the site's site.json (shipped in bashy 0de7b547); the question lands in the admin's visitor-questions room (yoke `meet.SendVisitorQuestion`, read by the admin with `bashy inbox`/`meet read`); the admin then asks the contractor by contact chat with the detail (Saturday 09:00-17:00); the contractor's director dispatches the stand-in; verify/preview; owner's approval through the owner seat's genie under the owner's delegation; the shop loaded with the Saturday-closed data; judge = CONTRACT.md + CONTRACT.saturday-hours.md; result, scrub, publish-scratch. Every stage PASS by name; evidence says which layers are fake.
- Negative: the same row with `visitor_questions` off must refuse at the visitor's call and send nothing.
- If the gate cannot serve a shaped site with the site MCP for the starter app, or a step has no shipped verb, STOP and report it by name; do not work round it.

Dev box rule (amended): when you isolate a test home, keep the real caches and remove the home in the same command: `GOMODCACHE=$(go env GOMODCACHE) GOCACHE=$(go env GOCACHE) HOME=$(mktemp -d) ...; rm -rf "$HOME"`. No agentos e2e on the dev box; the manager runs the container lane on the gate host.
