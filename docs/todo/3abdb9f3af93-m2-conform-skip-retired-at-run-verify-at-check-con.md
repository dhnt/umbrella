---
id: 3abdb9f3af93
kind: feature
title: 'M2: conform: skip retired at run, verify at check, CONFLICT classification'
seq: 3385
status: done
priority: p0
labels:
    - shapeware
created: 2026-11-30T21:40:55.260497Z
assignee: codex-gpt6.2-sol
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
closed: 2026-11-30T22:34:31.094887Z
closed_by: codex-gpt6-astra
---

conform:
- **Run:** does not execute blockquoted retired assertions. It reports CONFLICT <new> vs <old> instead of FAIL when a failing assertion is named by an unresolved 'Supersedes:' on a passing assertion.
- **Check:** verifies every resolution record:
  - the hash matches the unquoted text;
  - the fields are present;
  - the superseding assertion exists and passes;
  - for a partial supersession, each restated part exists.
  It fails on an unresolved Supersedes, a tampered retired text, or a missing restatement.
- **Tests** for each case. Parent design: umbrella todo f8690202. Repo: conform (dhnt/conform submodule). Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.

## Manager execution contract
M1 spec is docs/shapeware-spec-v0.md section 6b. Command choice: conform resolve for M3; M2 adds explicit conform spec check --run with run flags while keeping plain spec check static. Own conform contract parsing/retired-record validation/result classification and spec/check integration. M3 independently owns resolve writer and CLI registration; avoid editing its new resolve files. Preserve failing and inconclusive results; CONFLICT is nonzero. Validate all declared replacement/restatement IDs, hashes, required fields and inherited earlier ruling. No inferred field coverage or history. Use actual nanopipe hand records as fixtures with source SHA.
Work in this isolated umbrella clone, edit+commit INSIDE conform first. Fetch current conform main and record baseline. Run GOWORK=off unit tests (story permits local unit venue); full heavy gates coordinate with manager. Push only a conform candidate branch s766-m2, never main, then commit the conform gitlink in your umbrella branch. Report both SHAs. This is necessary so grade can hydrate the candidate. No release/deploy. Root provenance remains this story. Never edit an existing assertion.

## Acceptance evidence and scope
Accepted source 8223c6e, integrated conform main 52ab73c0f8a8c55b184cab01384748c411e1074e, umbrella f86b494ef. Independent claude:sonnet5 approved the exact diff and section 6b. Clean grade GOWORK=off go vet ./... and go test ./contract ./spec ./cli passed; integrated remote full vet, go test -count=1 ./..., and build passed (20.47 seconds). Nanopipe static and execution-aware checks passed unchanged. Reviewer noted non-blocking permissiveness in parsing quotes in ruling notes; no requested changes or failing gate.
