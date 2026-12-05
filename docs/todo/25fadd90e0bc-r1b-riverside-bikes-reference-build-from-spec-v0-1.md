---
id: 25fadd90e0bc
kind: task
title: 'R1b: Riverside Bikes reference build from spec v0.1'
seq: 3633
status: done
priority: p1
created: 2026-12-05T02:57:28.61004Z
assignee: muse-ember
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T03:06:24.367972Z
closed_by: claude-opus5.5
---

Build the first Riverside Bikes implementation from the public spec, as a builder that has not seen any app source (there is none). Repository: clone https://github.com/dhnt/riverside-bikes into the workspace (main at 2f69306 or later); read spec/SKILL.md, spec/CONTRACT.md, spec/features.yaml, spec/dag.md and scenario/README.md; follow the bashy kb runbook shapeware-source-from-spec (bashy kb show shapeware-source-from-spec).

Stack (spec/SKILL.md Venue): a Go server (standard library) and a TypeScript frontend built into one binary bin/riverside that serves the pages; a Bash# launcher riverside.bsh with verb build; go, node, npm as bashy provisions them, never a bare name from PATH. Every form must be in the server-sent HTML. Keep it small: no framework beyond what the TS build needs; data in plain JSON files in the user's home. Do NOT build the tbd feature price-import.

Done when: from the repo root, bashy dag -f spec/dag.md build then bashy dag -f spec/dag.md test passes every assertion (37 PASS), and conform mutate spec/CONTRACT.md --path bin --fresh-home reports its killed fraction (record the number). Any assertion you believe is wrong in the spec: do not change the spec; write it in NOTES-spec.md at the repo root with the assertion name and why. Commit in the riverside-bikes clone on a branch runs/reference; do not push.

Why split from R1: R1's mutate acceptance and R2's stand-in both need a built app; R1's spec review should not wait on a build.
