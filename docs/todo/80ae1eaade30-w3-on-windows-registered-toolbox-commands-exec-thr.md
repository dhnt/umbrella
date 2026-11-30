---
id: 80ae1eaade30
kind: bug
title: 'W3: on Windows, registered toolbox commands exec through bashy (T-12)'
seq: 3363
status: done
priority: p1
labels:
    - windows
created: 2026-11-30T10:40:57.01005Z
assignee: codex-gpt6.2-sol
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T17:59:45.170297Z
closed_by: claude-opus5.5
---

BUILD BRIEF (conductor, 2026-11-29). You are the builder (shapeware stage 3, kb runbook shapeware-source-from-spec): build from the spec folder bashy examples/toolbox (spec v0.3, CONTRACT.md + features.yaml + SKILL.md + dag.md) and the judge only. Step 0: bashy conform spec check examples/toolbox — the five example-unreferenced findings are a known judge gap (conform story C0), read them as no defect. Deliver toolbox.bsh (Bash# skill-script, Go fence and go.mod where Go is needed), bin/toolbox (the launcher the contract finds on PATH), and register.sh (dag install). The judge: cd examples/toolbox && bashy conform run CONTRACT.md --dir . --fresh-home --path ./bin. The fixture MCP server is bashy mcp serve --tools echo; bashy's Go MCP SDK (github.com/modelcontextprotocol/go-sdk) is the client library to reuse.
W3 SCOPE (A1 Windows 2026-11-30, candidate bashy 2f182ede, source 2f182ede: 17/19; T-17 fixed in spec v0.6 214f5c4e). T-12 fails: the registered command's exec.0 is the launcher bin/toolbox, an extensionless sh script, which Windows cannot exec directly (bashy: probe: exec: "c:\\...\\bin\\toolbox": executable file not found in %PATH%). Fix in the toolbox only: on Windows register exec as [<absolute path of the bashy executable found on PATH or $BASHY>, <launcher>, call, NAME]; keep [<launcher>, call, NAME] elsewhere; make the attachment-record check (the len(record.Exec)==3 / Exec[1]=="call" test near the attachment loader) accept both shapes; the same for any service-unit exec that starts the launcher. Unit tests with injected goos for both shapes and for reading back a record of each shape. Verify: GOWORK=off go test ./... ; the conductor reruns T-12 on Windows.
Commit rules: commit in the bashy repo only, under examples/toolbox/; every commit carries the trailers Sprint: #756, Story: #<this story seq>, Story-ID: <this story id>, Agent: <your binding> (the commit-msg hook is fail-closed); the example has its own go.mod (module github.com/qiangli/bashy/examples/toolbox), build and test it with GOWORK=off; no change outside examples/toolbox and no change to core Go (stop and ask the conductor on the conductor.756 bus); never edit CONTRACT.md, features.yaml, dag.md or examples/repos/ (the spec, owner-reviewed); run targeted tests only, no full bashy suites on this machine.
