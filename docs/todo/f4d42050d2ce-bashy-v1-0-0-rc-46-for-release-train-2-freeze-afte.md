---
id: f4d42050d2ce
kind: task
title: 'bashy v1.0.0-rc.46 for release train 2: freeze after Sprint 740, gates once on the frozen commit, one GitHub build, QA tier verdict, hosted gate approval, promote'
seq: 3495
status: todo
priority: p0
labels:
    - release-train
created: 2026-12-03T16:29:00.034262Z
sprint: 779
sprint_id: 0d57f46c-8e6a-5398-85a0-2ca1fdb75012
sprint_title: 'Release train 2: hosted v0.18.88 (Sprints 767, 772, 777, 778, 740) + live checks'
---

Owner 2026-12-03: bashy v1.0.0-rc.46 ships in release train 2 with hosted v0.18.88 (f9b2b45e), carrying every change on bashy/yoke/outpost main since rc.45 (d638da3e, 2026-12-02), including ALL of Sprint 740 (L1 reporting, L2 bashy offer ledger + offer_ledger MCP tool, G4 gate). No v1.0.0 bare release (needs POSIX certification and explicit approval).

Contents by sprint since rc.45 (bashy commits; yoke/outpost alongside): 776 always-on steward; 780 tray Steward window; 777 contact card, contacts sync, sphere chat; 767 vendor UI mesh clients; 773 one shapeable workflow; 772 plugin package for /mcp/shape; 770, 774; 740 usage ledger clients. The release record lists them by story at freeze.

Steps (procedure: kb bashy-release / memory of the rc path; one GitHub build per release):
1. Freeze after Sprint 740 G4 passes: `bashy mod drift` clean for bashy, yoke, outpost, ycode (sibling pins agree; ycode's yoke pin, genie replace, src_mount pins), umbrella gitlinks equal each repo's origin head. Record the freeze SHAs here.
2. Gates on the gate host at the frozen commit, once: `bashy dag test` and `bashy dag test-bash-gate` (sealed, both modes, compare fixture names with rc.45), yoke `go test $(go list ./... | grep -v /external/)`, outpost `go test -short ./...`, Sprint 740 G4 (TAAS_T1=1 TAAS_LEDGER=1) and the 777 contact-card e2e. Carry known red tests by name; any new failure blocks (root cause first).
3. Push `v1.0.0-rc.46-dev` at the frozen commit (release.yml, one GitHub build).
4. Tier verdict on the release QA hosts (darwin, windows, linux), commit release/tier-verdicts/<c8>.json, QA refs.
5. Hosted release gate approves the candidate (the hosted scratch image embeds bashy) before the v0.18.88 image build.
6. Promote: bare tag v1.0.0-rc.46 + promote.yml; checksums identical to the -dev release; scratch image byte-promoted.
7. Live: `bashy update` on a QA host reports rc.46; `bashy offer ledger --help`, `bashy profile show` present.

Owner: release conductor; workers only for failures found by the gates (each with a recorded root cause). Closes when promoted and the live check passes.
