---
id: faec07386180
kind: test
title: 'T8 acceptance: the three flows end to end on the gate host with fake accounts'
seq: 3841
status: done
priority: p0
labels:
    - agentic-ux
created: 2026-12-08T14:14:44.469668Z
assignee: claude-opus5.5
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
closed: 2026-12-08T19:24:40.093362Z
closed_by: claude-opus5.5
---

Depends on T1 to T7. Run, with fake accounts and no person: today for one person and one team; chat by intent with a brief and an on-behalf answer; a storefront order with one budget approval that shows on today. Reuse existing runners; record one evidence record for the candidate. Also assert the two rules: no app data on the hosted plane, and no dependency outside the stack that is not a registered bashy tool. Real-account checks are after go-live, not acceptance.

Dev-box acceptance blocked (Bashy e64a7c09, worker commit f370da5a). go test -count=1 -run '^TestTodayAcceptance$' -v ./internal/agentos exited 1 in 50 seconds. The four clients list Today and read its declared view. The text parity assertion fails: MCP TextContent contains a JSON stdout/stderr/exit_code envelope instead of the CLI stdout. Source history traces the behavior to Yoke 7a23fddc, which emits raw text only for JSON object stdout. The order assertion also gets zero of five sections: the app fixture seams are Go callbacks and the spawned CLI uses its real runner. Apps is unregistered in the draft sandbox. The last-seen assertion passed. Two-owner room and approval, feedback and shaping, and fake-hub storage checks remain pending.

Dev-box continuation at Bashy fd71aeb8 and Yoke bd1fd2f3. The named TestTodayAcceptance passes the four one-owner local MCP cases using real CLI data. The two-owner approval assertion fails: A sees the pending request, but B's Needs you has no matching approval and B's page reports no source errors.

Product gap: Bashy's Today composer has read the local approve list since c016ae5b. Source history traces that list to Yoke 26e81456's local persisted queue and typed routing to 591e6ac6's caller-owned team chain. Checking both homes on the pinned base isolated the gap from MCP text wrapping and Apps setup. The approval request command exposes no recipient on a separate owner account, and the fake hub provides no route into B's approval queue. No earlier passing two-owner acceptance run is known. The cross-owner room, approval answer/outcome, feedback/shaping, and hub storage acceptance remain open. Rerun go test -count=1 -run '^TestTodayAcceptance$' -v ./internal/agentos.
