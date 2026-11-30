---
id: c6e58099bd00
kind: feature
title: 'G1: toolbox grant through bashy approve (spec v0.4 T-03, T-18, T-19) and the two detection repairs from the A1 smoke'
seq: 907
status: done
priority: p1
labels:
    - mcp
created: 2026-11-30T04:39:58.585653Z
assignee: codex-gpt6.2-sol
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T05:12:30.975942Z
closed_by: claude-opus5.5
---

BUILD BRIEF (conductor, 2026-11-29). You are the builder (shapeware stage 3, kb runbook shapeware-source-from-spec): build from the spec folder bashy examples/toolbox (spec v0.3, CONTRACT.md + features.yaml + SKILL.md + dag.md) and the judge only. Step 0: bashy conform spec check examples/toolbox — the five example-unreferenced findings are a known judge gap (conform story C0), read them as no defect. Deliver toolbox.bsh (Bash# skill-script, Go fence and go.mod where Go is needed), bin/toolbox (the launcher the contract finds on PATH), and register.sh (dag install). The judge: cd examples/toolbox && bashy conform run CONTRACT.md --dir . --fresh-home --path ./bin. The fixture MCP server is bashy mcp serve --tools echo; bashy's Go MCP SDK (github.com/modelcontextprotocol/go-sdk) is the client library to reuse.
G1 SCOPE (builds on F1+F2+F3, merged as bashy b00048d4, spec v0.4 at e760bb96): (1) toolbox grant through bashy approve as CONTRACT.md 'Grant rules' and T-03, T-18, T-19 say. (2) One approval mechanism: raise an explicit argv approval (bashy approve request --effects ... -- toolbox grant NAME, and likewise for find --add's add step) and read its decision, instead of relying on @confirm's effect-based auto-confirm; remove bin/toolbox-add-candidate if it is no longer needed; tag credentials when a secret is bound. (3) Detection repairs from the A1 smoke: a skills collection repository (skills/<name>/SKILL.md, and .claude-plugin/marketplace.json) is detected as kind skill with one entry per skill; a github.com .../blob/REF/PATH/SKILL.md URL is read as its raw file. Done when ALL 20 contract assertions PASS and offline Go tests cover (2) and (3) with local fixtures. Not in G1: delegate or chain configuration (bashy approve routes; owner ruling: no personal assistant assigned means the person decides).
Commit rules: commit in the bashy repo only, under examples/toolbox/; every commit carries the trailers Sprint: #756, Story: #<this story seq>, Story-ID: <this story id>, Agent: <your binding> (the commit-msg hook is fail-closed); the example has its own go.mod (module github.com/qiangli/bashy/examples/toolbox), build and test it with GOWORK=off; no change outside examples/toolbox and no change to core Go (stop and ask the conductor on the conductor.756 bus); never edit CONTRACT.md, features.yaml, dag.md or examples/repos/ (the spec, owner-reviewed); run targeted tests only, no full bashy suites on this machine.

Owner ruling 2026-11-29: grant goes through bashy approve. Build to spec v0.4 (bashy examples/toolbox): toolbox grant NAME raises an argv approval (bashy approve request -- toolbox grant NAME, with effects; credentials risk when a secret is bound) and exits 6 with the id as approval; after bashy approve allow, the next toolbox grant records the grant; after deny it exits 1. Also repair two detection gaps found by the conductor smoke (A1 findings): (a) a skills collection repository (skills/<name>/SKILL.md, the Claude plugin marketplace convention .claude-plugin/marketplace.json) is detected as kind skill with one entry per skill; (b) a github.com .../blob/REF/PATH/SKILL.md URL is read as its raw file. Done when all 20 contract assertions PASS and offline Go tests cover (a) and (b) with local fixtures. Same commit rules and build brief as F1 (story b77105107fc9). Runs after F3 (same file).
