---
id: 9570f46db405
kind: feature
title: 'B5: guide: next_steps, skill text and kb page ''add your apps from your assistant'''
seq: 3500
status: todo
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:36.134212Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Depends on B2. Problem: nothing tells a connected assistant to ask which apps the person uses or how to add them. Behavior: gateway next_steps and the bashy skill name the apps tools on first contact; one kb page in bashy kb/defaults for any vendor's agent, per system; the kb served as gateway tools is todo c6e9e10f1067 (adopted into this sprint). Verification: kb lint passes; the gateway test asserts next_steps names apps_list and apps_discover.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
