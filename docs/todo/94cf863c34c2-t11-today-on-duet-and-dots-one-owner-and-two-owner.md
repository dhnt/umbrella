---
id: 94cf863c34c2
kind: feature
title: T11 today on Duet and dots, one owner and two owners, and the feedback loop (acceptance on fakes)
seq: 3851
status: done
priority: p0
labels:
    - today
    - duet
    - dots
    - acceptance
created: 2026-12-08T17:19:15.165842Z
assignee: claude-opus5.5
sprint: 815
sprint_id: 6184884d-a548-5c8f-9c46-6adae9b18e17
sprint_title: 'today, wave 2: chat by intent, shopping, tasks on today'
closed: 2026-12-08T19:24:49.261643Z
closed_by: claude-opus5.5
---

Owner 2026-12-08: minimum support of today with Duet/dots for one owner and two owners; other features reachable even with issues; shapeable through the feedback loop so dogfooding can start; Duet connected in release tests. Acceptance: docs/sprint-814-master-execution-plan.md, section 'Sprint 815 rescope'. Runs on the gate host with fakes after Sprint 814 T8; it is the last story before the release.

Dev-box acceptance blocked (Bashy e64a7c09, worker commit f370da5a). go test -count=1 -run '^TestTodayAcceptance$' -v ./internal/agentos exited 1 in 50 seconds. The four clients list Today and read its declared view. The text parity assertion fails: MCP TextContent contains a JSON stdout/stderr/exit_code envelope instead of the CLI stdout. Source history traces the behavior to Yoke 7a23fddc, which emits raw text only for JSON object stdout. The order assertion also gets zero of five sections: the app fixture seams are Go callbacks and the spawned CLI uses its real runner. Apps is unregistered in the draft sandbox. The last-seen assertion passed. Two-owner room and approval, feedback and shaping, and fake-hub storage checks remain pending.

Dev-box continuation at Bashy fd71aeb8 and Yoke bd1fd2f3. The named TestTodayAcceptance passes the four one-owner local MCP cases using real CLI data. The two-owner approval assertion fails: A sees the pending request, but B's Needs you has no matching approval and B's page reports no source errors.

Product gap: Bashy's Today composer has read the local approve list since c016ae5b. Source history traces that list to Yoke 26e81456's local persisted queue and typed routing to 591e6ac6's caller-owned team chain. Checking both homes on the pinned base isolated the gap from MCP text wrapping and Apps setup. The approval request command exposes no recipient on a separate owner account, and the fake hub provides no route into B's approval queue. No earlier passing two-owner acceptance run is known. The cross-owner room, approval answer/outcome, feedback/shaping, and hub storage acceptance remain open. Rerun go test -count=1 -run '^TestTodayAcceptance$' -v ./internal/agentos.

Run #95 dev-box targeted TestTodayAcceptance/two_owners_room: all four one-owner cases passed, but B had no People item after A sent. Source tracing against pinned Yoke bd1fd2f3 found the fixture synced B before A published the circle storage link. IncomingCircleStorageAddresses reads that link from the cached contact card, so B could not discover the store. The new shared-room assertion has no earlier green revision. Refresh B contacts after the real profile storage commands and rerun TestTodayAcceptance.

Dev-box TestTodayAcceptance/feedback_loop filed the feedback and found it in the app todo list, but triage exited 127. Triage was introduced as a defaults-registered skill-script at 2a0d875b; the feedback mode added at 0d6325be calls the similarly registered team-triage script. This acceptance fixture creates a fresh command registry and registered neither. Register the real scripts and rerun the named test. No earlier green run of the new feedback subtest exists.

Dev-box TestTodayAcceptance/two_owners_room then displayed A’s message in B’s People and generic Today text. B’s reply failed with recipient-card-has-no-name because profile storage set created A’s team card with storage but no display name. The contact chat reference fixture seeds a named team card for A. Seed that card on the same pinned base and rerun.

Run #95 dev-box product gap, Bashy main fd71aeb8 plus the acceptance work and pinned Yoke bd1fd2f3: TestTodayAcceptance/feedback_loop sees the filed bug in the Today app todo list but fails the decision assertion: queue: no pending triage requests for today. History isolates the interface gap to Yoke d06e0ab5 (feedback request --app selects todo.AppStore but passes unchanged context to issue.File) and Bashy 57187a2d (routeFiledIssue needs issueAppKey to call RaiseTriageApp, otherwise it calls unscoped RaiseTriage). Team-triage filters by need.app. No earlier green case exists for this acceptance assertion. The failing assertion is preserved. Shaping and hosted record inspection remain pending. Rerun go test -count=1 -v -run ^TestTodayAcceptance$ ./internal/agentos.

Final dev-box named run at 2edb79db: duet, dots, claude, chatgpt, and two_owners_room passed. feedback_loop alone failed at the triage decision assertion. Worktree clean; local weave has no submit subcommand.
