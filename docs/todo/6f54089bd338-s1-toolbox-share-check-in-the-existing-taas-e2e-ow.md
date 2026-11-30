---
id: 6f54089bd338
kind: test
title: 'S1: toolbox share check in the existing TaaS e2e (owner shares a tool, member calls it, non-member refused)'
seq: 3364
status: done
priority: p1
labels:
    - e2e
created: 2026-11-30T10:41:34.939341Z
assignee: claude-fable5.2
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T17:59:47.401653Z
closed_by: claude-opus5.5
---

Owner 2026-11-30: reuse existing e2e tests. Extend bashy tests/taas-e2e (Sprint 739 K5; fake satellite with the host share store, members A/O and NON_MEMBER, real outpost, members reach C's apps through the front with outpost-signed identity; read tests/taas-e2e/README.md and sandbox.py first) with a toolbox check behind TAAS_TOOLBOX=1, reusing its helpers (member(), cli(), the Satellite share store, start_outpost). Mount bashy examples/toolbox into the container (run.py) and register it with its register.sh. On C: toolbox add probe -- bashy mcp serve --tools echo; toolbox grant probe, allowed by the person (bashy approve allow with no agent identity), then grant again; the tool's bashy service unit runs behind toolbox serve and is published as outpost app probe with require_login (start bashy supervisord in the sandbox if units need it); outpost apps share probe --email A. Checks, printed as 'ok - ...' lines like the existing ones: (1) A calls tool echo on app probe's /mcp through the front and gets stdout hello; (2) NON_MEMBER gets 401/403; (3) a second added and granted tool that is NOT shared is refused to A (403); (4) after the unit restarts (bashy service restart probe) A's call still works. No network, no LLM; stay inside the run's 5-minute target; TAAS_WAIT bounds waits, no fixed sleeps. Do not change the existing checks. The run needs a bashy candidate built from main with typed approvals; the conductor runs it on the gate lane, your verify is python3 -m py_compile on the changed files. Commit in bashy only under tests/taas-e2e (and README there), trailers Sprint: #756, Story: #<seq>, Story-ID: <id>, Agent: <binding>.
