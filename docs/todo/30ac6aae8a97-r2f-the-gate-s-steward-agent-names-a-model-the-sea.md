---
id: 30ac6aae8a97
kind: task
title: 'R2f: the gate''s steward agent names a model the seat''s own catalog holds'
seq: 3671
status: done
priority: p1
created: 2026-12-05T08:12:27.994455Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:18:20.373587Z
closed_by: claude-opus5.5
---

Found on the container run of the seated gate (manager, 2026-12-05, Linux gate host) at bashy s794-land 0b6271e9 / yoke s794-land b4a53f3e: build, starter, setup, base_contract, before_change, director_tools, admin_asks_contractor, vacant_steward_refused PASS; steward_live FAILS: 'bashy steward: steward start: fleet: agent "owner-genie" names model "gpt5.6-sol", which is not in the catalog'.
Root cause (manager): a fixture defect, invisible natively because steward_live only runs in the container. The gate sets BASHY_FLEET_SEEDS=roster (setup_test.go ~215), which switches the seeded roster off for a hermetic catalog (as yoke pkg/fleet/fleettest does), but steward_test.go:28 registers its agent with 'agent add owner-genie --tool codex --model gpt5.6-sol' and never registers that model, so the seat's catalog has no such model.
Fix in the gate only: register the model the steward agent names in the seat's local fleet with the shipped verb (bashy model add/set, read --help), so the catalog resolves as a real seat's would; keep the hermetic roster setting. The steward agent stays an inert stand-in (it must never be launched to call a real model). No product change; approval_test.go untouched.
Base: bashy origin/s794-land (0b6271e9) with yoke origin/s794-land (b4a53f3e), umbrella workspace. Done when the native subset still passes and a native test proves the agent's binding resolves (fleet Binding) in a seat home with BASHY_FLEET_SEEDS=roster. The container run is the manager's, before acceptance. Commit on top of 0b6271e9; do not push; do not touch umbrella pins or kb. Go only.
