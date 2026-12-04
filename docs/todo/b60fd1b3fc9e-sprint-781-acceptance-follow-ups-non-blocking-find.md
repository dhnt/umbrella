---
id: b60fd1b3fc9e
kind: task
title: 'Sprint 781 acceptance follow-ups: non-blocking findings from the app-bridge acceptance runs'
seq: 3542
status: todo
priority: p2
created: 2026-12-04T07:07:55.813659Z
---

Non-blocking findings from the Sprint 781 acceptance runs (gateway-mvp with the app-bridge walk; hosted dev c409ca6; bashy c2212387; evidence kept by the conductor under the sprint's evidence folder: run2.log, run3.log, run4.log, apps-check-linux.json, apps-check-macos.json, apps-check-windows.json). Owner rule 2026-12-03: fix only serious blockers in the sprint; file the rest. The core journey passed (run 4: 1533 checks; the only failing lines were items 1 and 2 below).

1. 'apps shape NAME WISH' at the machine makes no candidate: 'bashy shape wish APP WISH' exits 1 with 'no shaping agent is configured on this console'. Shaping the same app through the gateway works. In progress as story B24 (shape wish uses the machine's preferred worker).
2. mcp add at the real toolbox door fails in the fleet: the toolbox launcher is missing from the embedded copy. In progress as story B24.
3. Channel attach fails after approval with a bare 'door exited with status 1', while the same door call by hand exits 0. Not classified. B24 makes door failures carry the door's own output; diagnose after that.
4. Removing a site app on a cold home timed out and left the site attached (seen on macOS in a local run only, no saved evidence). B24 gives cleanup doors a first-call limit.
5. The api build's reference fetch has no door, so the acceptance harness writes the tool definition in place of the fetch and the contained agent. Route the fetch through a door the test switch can point at a fixture, so the build is exercised end to end.
6. The gateway's live typed-call limit is 25 seconds and a first use compiles the skill; the fixture warms it first. See todo 8d30c1f8 (cache the built Go fence) and B18's estimate-based limit (hosted side not done).
7. Windows: 'bashy apps check' answered ok with no apps and 'absent' with a next step; a REGISTERED app was not proven there (the fixture command was not on PATH in Windows form). Rerun with a Windows-form fixture command.
8. The monthly vendor recheck (bashy examples/vendor-recheck) does not yet check the discovery sources file for dead sources.
9. Adversarial pack at fleet level: instruction text in a search result, an undeclared host and a tool changed after approval are covered through the gateway; instruction text in an API reference, a lookalike name, a private-address redirect, an oversize response and a never-answering server are covered by unit tests only (names in the acceptance report). The hub's 4 MiB cap on a machine answer has no dedicated test.
10. The final 'recorded, not gating' form of the scenario (hosted dev c409ca6) passed a local simulation only; it has not itself run on the gate host. Run it once with the next hosted gate.
11. bashy main: TestResolveGoAdapterFetchesPinnedSourceBeforeEmbeddedFallback (internal/agentos) fails on origin/main 1ca798d0 in a clean environment, before and after the Sprint 782 T5 landing: it resolves to the embedded adapter cache instead of the fetched source. Root cause not investigated (check the venue first: a populated embedded-adapters cache in the home).
12. The real-door tests in bashy examples/apps use the bashy found on PATH, not a binary built from the tree (B24 asks for a tree build).
13. From the proof runs: see todo e426d6a4 (need text in queries, estimate from a dry run, default search provider) and the search provider registrations in the owner's home that point at a deleted temporary directory.
