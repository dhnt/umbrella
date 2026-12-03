---
id: a1cdf838cd37
kind: feature
title: 'B2: bashy apps suggest/add/build/shape/list/check: act on a discovered app with the bashy toolchain'
seq: 3497
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:34.875525Z
assignee: codex-gpt6-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T19:28:48.955381Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Depends on B1. Problem: after discovery nothing turns a candidate into a working, shapeable tool. Behavior, in examples/apps/apps.bsh, registered by examples/defaults: suggest prints the top candidates with the reason and the next action; add NAME takes the proposed route and delegates to toolbox add, commands add, secret set or browser login, stops at every consent step, supports --dry-run and grants no effects by default; build NAME, when no connector exists, hands the candidate's public API reference to the person's agent through the existing workflow runner to write a tool YAML (http mode) or a Bash# skill-script with typed arguments, a guide block and a fake-door test, then registers it behind bashy approve; shape NAME opens the built skill-script in the normal shaping flow so the person changes it by wish; list shows what the machine has (installed commands, registered commands, saved secrets); check verifies each connected app. A built tool is an ordinary registered command: every agent on the machine sees it at once. Verification: go test ./examples/apps/ with a fake bashy and a fake agent; build produces a skill-script that passes its own generated test and the conform lint; nothing is registered without an approval; --json output identical on Windows, macOS and Linux.

Safety bar (owner 2026-12-03, acceptance, not guidance): the section 'Safety and robustness' in docs/design-portal-discovery.md. For this story: approval bound to the digest of what was shown, a changed tool needs a new approval; no effects by default, and spend, destroy and credential effects never granted by add or build; narrowest sign-in scopes; tokens only in bashy secret, never in records, logs, output or model context; a built tool declares the hosts it may reach and its declared effects are checked against the script; the build agent works in a contained workspace with no secrets and no network beyond the declared host, and receives references inside a marked untrusted block; add, build and remove are idempotent, audited and leave no half state; apps remove NAME is a full undo (unregister, delete tokens and records). Tests cover each with a fixture.

Owner note 2026-12-03: for a candidate on the site route, add is one bashy site attach and shape uses the site's own contract; build is never used when a site route exists.

Base and rules for this story (conductor, 2026-12-03): B1 is reviewed and sits on the bashy branch s781/b1-apps (not on main; the release freeze is on). In bashy, fetch origin and branch from origin/s781/b1-apps, not from the default branch; extend examples/apps/apps.bsh and its Go fence and tests; push your branch yourself as s781/b2-apps-act; do not bump umbrella pins. Languages (owner rule in the umbrella CLAUDE.md): new code is Go, the skill is Bash#, any third-party package only inside the Bash# fenced block; no Python. The verb is bashy apps with discover, and find and search as the same step; leave registration to B10 and run the script directly. Toolbox sign-in (B3) is on its own branch and not available: where add needs it, delegate to toolbox add as it is today and report the sign-in as the next step.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
