---
id: 63813b297ac0
kind: task
title: 'Sprint 782 acceptance follow-ups: non-blocking findings from the social-parity acceptance runs'
seq: 3543
status: todo
priority: p2
created: 2026-12-04T08:32:41.25021Z
---

Non-blocking findings from the Sprint 782 acceptance runs (scenario social-parity on the gate host; hosted dev 13c486e; bashy 9c61f960, yoke 3e42543d, outpost 7727ba0; the confirming run passed 230 of 230 checks; evidence kept by the conductor: run.log, evidence.json and twelve served pages per run). Owner rule 2026-12-03: fix only serious blockers in the sprint; file the rest.

1. The owner's assistant does not see the typed social tools when it lists the machine's tools through the gateway (list_tools shows commands only). The tools exist on the machine's own MCP server in every profile. Minimal fix: include the typed social tools in that listing, or expose profile and contacts tools on the gateway.
2. Undo to a PREVIOUS approved version of a shaped page was not exercised (the fixture's fake shaping agent has one layout per circle). Undo to the default page was. Add a second layout per circle to the fixture.
3. 'outpost unpair -y' exits 1 with 'systemctl ... executable file not found' on a fixture machine whose PATH drops the harness's systemctl stand-in; the pairing is still invalidated. Fixture cause; also consider making unpair's service step non-fatal when there is no service manager.
4. The scenario still calls the wire directly for two operations, marked as gaps: revoking a write grant and the owner-credential visibility write. The verbs now exist (bashy profile grant revoke, --owner-secret; story T5); replace the calls once the fixture places an owner credential in the vault.
5. Shaped page variants are served only through the satellite read added in this sprint; for one read the serving hub mints an owner token limited to that read (one minute, deleted after). Conductor decision recorded in docs/design-niwota-profile-page.md as open to the owner's review.
6. Not built in this sprint, from the page spec: the Markdown and JSON twins of a profile page; self-hosted family fonts (the pages make no font request); accessibility checks with a browser (none was run); before and after screenshots for the business demo (the served HTML of each variant is the evidence instead).
7. Hosted follow-ups filed in the hosted store: the production-mode default that serves no pair-once credential (release-train item), the transport's stdin size limit in the fleet harness, satellite-build coverage of the write-grant tests, the chat-ticket route in master mode, rate limits on the grant operations.
8. The second test host's Linux VM stopped answering during a hosted test run on 2026-12-03 and was not restarted by this session; its owner needs to check it and the services on it.
