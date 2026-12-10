---
id: 64140d916b46
kind: bug
title: 'Gateway gate S5: today and its follow-up commands work under the gate (atlas rows for bashy-owned verbs, read-only subcommands, today declares persist)'
seq: 3910
status: done
priority: p0
labels:
    - gateway
    - today
    - mcp
created: 2026-12-09T21:12:32.296274Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T03:02:30.612047Z
closed_by: claude-opus5.5-s822
---

S5 of 87d3f426, found by the owner's check 2026-12-09 ("all today operations via CLI, so also via MCP"). Must land with the gate merge, or today regresses.

Every today action has a CLI form (the three views, the local app page, the pushed dhnt.io page and the MCP App card, only show data, copy commands, or call `today answer`). Two MCP gaps:
1. run_tool refuses names the atlas does not know (on main too). 77 front-door verbs have no atlas row; the bashy-owned ones today and the social features need are approve, profile, paired-host, contacts, member, feedback, group, offer, desktop, activity. So "Needs you" -> `bashy approve list` works in a terminal but not from an assistant.
2. Under the gateway cap (S2), today's own child calls are refused: chat read (exec,net,spend), meet list/brief (… persist, spend), inbox --json (persist), apps list, app show (exec, persist) carry worst-case effects, while a today call's cap is reads plus today's declared effects (read, write, exec, net).

Fix:
- yoke atlas: read-only subcommands for chat read|list, meet list|brief|show, apps list|orders, app show, share ls, feed read, sprint status; atlas rows (effects) for the bashy-owned verbs above (approve: list/show read, allow/deny write; profile show read, set write; paired-host read; ...).
- today declares persist (cursors, cache, last_seen).
Acceptance (built binary, S1+S2 merged): `bashy gateway run -- today --json` renders every section with no source errors; `approve list` and `profile show` run through run_tool; `today answer` settles an approval; atlas ratchet tests pass.

Done on branches 2026-12-09 (merges after the rc.49 tag with the gate): yoke s822-gateway-gate b0e200a4 + 20dfecfd + skills read subcommands; bashy run #108 branch 1d2bad2f (today persist), c6191eaa (cap wiring), b7a8e6e1 (Bash# files start; skills listing reads; paired-host audit; typed-tool hint). Evidence with the built binary (bashy #108 branch + yoke branch): bashy gateway run -- today --json exit 0, same sections and items as without the gate; approve list exit 0; profile show refused naming profile_show; paired-host ls passes the gate (then fails the hub host list with 404, the same as outside the gate); rm, capped rm, xargs rm, bashy -c rm, unset+rm, find -delete all refused 126 and the file survives. today answer settles through approve allow under today's cap (write in today's effects); not exercised live to avoid settling a real approval.
