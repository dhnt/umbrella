---
id: 244b6904860c
kind: bug
title: 'W1: toolbox on native Windows reads bashy''s /x/... drive paths (T-12, T-16)'
seq: 909
status: done
priority: p1
labels:
    - windows
created: 2026-11-30T09:46:35.061893Z
assignee: codex-gpt6.2-sol
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T17:59:40.396376Z
closed_by: claude-opus5.5
---

BUILD BRIEF (conductor, 2026-11-29). You are the builder (shapeware stage 3, kb runbook shapeware-source-from-spec): build from the spec folder bashy examples/toolbox (spec v0.3, CONTRACT.md + features.yaml + SKILL.md + dag.md) and the judge only. Step 0: bashy conform spec check examples/toolbox — the five example-unreferenced findings are a known judge gap (conform story C0), read them as no defect. Deliver toolbox.bsh (Bash# skill-script, Go fence and go.mod where Go is needed), bin/toolbox (the launcher the contract finds on PATH), and register.sh (dag install). The judge: cd examples/toolbox && bashy conform run CONTRACT.md --dir . --fresh-home --path ./bin. The fixture MCP server is bashy mcp serve --tools echo; bashy's Go MCP SDK (github.com/modelcontextprotocol/go-sdk) is the client library to reuse.
W1 SCOPE (A1 Windows run 2026-11-30, candidate bashy 9a2415b7, conform f6d4b9a, source 9f9202d9: 16/19). On Windows bashy reports paths as /c/Windows/... ($PWD, pwd -P; pwd -W gives C:/Windows/...). The toolbox Go code treats /c/Windows/... as a path on the current drive and gets C:\c\Windows\...: T-12 fails because the registered command execs C:\c\Windows\...\bin\toolbox (the launcher path from BASHY_TOOLBOX_LAUNCHER), and T-16 fails because file:///c/Windows/... resolves to C:\c\Windows\.... Fix in the toolbox only: on Windows, read a leading /X/ (one drive letter) as X:/ for local paths, the launcher path and file: URIs; also accept file:///C:/... . Unit tests with injected goos covering /c/x, file:///c/x, file:///C:/x and a Unix path unchanged. T-17 is a separate bashy core defect (W2), not in W1. Verify: GOWORK=off go test ./... ; the conductor reruns the contract on Windows.
Commit rules: commit in the bashy repo only, under examples/toolbox/; every commit carries the trailers Sprint: #756, Story: #<this story seq>, Story-ID: <this story id>, Agent: <your binding> (the commit-msg hook is fail-closed); the example has its own go.mod (module github.com/qiangli/bashy/examples/toolbox), build and test it with GOWORK=off; no change outside examples/toolbox and no change to core Go (stop and ask the conductor on the conductor.756 bus); never edit CONTRACT.md, features.yaml, dag.md or examples/repos/ (the spec, owner-reviewed); run targeted tests only, no full bashy suites on this machine.
