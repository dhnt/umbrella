---
id: 8088b0568cc0
kind: bug
title: 'Gate-host Go suites, 2026-12-04: failures left after the bashy and ycode cycle removal, classified'
seq: 3596
status: todo
priority: p2
created: 2026-12-04T20:20:15.809044Z
---

Run by the Sprint 785 conductor on the Linux gate lane (the WSL distro, as
root, Go 1.27.4, not the sealed image), candidate built from the same
archive. ycode facff5b: `go test -short ./...`, 82 packages passed, 3
failed. bashy 084c4902: `go test -timeout 40m ./...`, 27 packages passed, 3
failed, 17 failing tests. Every failing test was then rerun alone on the
same lane at the commit before the cycle removal (bashy 6059746c, ycode
30b3998).

**Caused by the change, fixed and re-verified on the lane.**
- ycode `TestFrozenCapabilityMapOwnsLiveSurface`: fixed in ycode 151a110.
- bashy `TestSiblingPinsAgree`: fixed in bashy d0dddee0. It was already
  failing at 6059746c: the pin sync earlier that day left the genie example
  module one revision behind ycode.

**Not caused by the change (same result on the earlier commit, same lane).**
Cause given where the message shows it; none of these was investigated
further.

| Tests | What the message shows |
|---|---|
| bashy `TestConfirmHighImpactAsksTheHuman`, `TestConfirmUnattendedYields`, `TestConfirmWhatIf`, `TestConfirmOnlyTheFirstArgumentIsAFlag`, `TestMCPScriptTool`, `TestMCPRegisteredTypedTool` | Output shows `$HOME/...` where the test expects the full path. I had put the Go temporary directory under the home directory, so the product's path shortening applied. Venue, mine; rerun with the temporary directory elsewhere to confirm. |
| bashy `TestGuardedFixtureNormalRun`, `TestFixtureNormalExitKillsRemainingProcessGroup` (tools/bash53suite) | "controlling terminal belongs to process group ...": the run had no terminal of its own. Venue. |
| bashy `TestGatewayShapeLedgerNamesClient`, `TestSiteMCPUnscopedWishUsesOwnerQueue`, `TestShapeBashyTargetRecordsDefectReport` | "no shaping agent configured". Reads host configuration that this lane's account does not have. Venue or a test that is not self-contained; not established. |
| bashy `TestSkillHelpGoldens`, `TestResolveGoAdapterFetchesPinnedSourceBeforeEmbeddedFallback` | Already on todo 4aac74136361; the same on macOS. |
| bashy `TestAtlasCoversEveryCommand`, `TestCommandsDefaultJSONUnchanged`, `TestAllListedCommandsAreSupported` | Failed in the full run ("registered = [apps], want an empty list under an isolated ring") and pass alone on both commits. Some other test in the full run leaves a registered command behind. Test isolation defect; which test was not found. |
| ycode `TestHarnessStreamWaitsForAppendNotifications` | "provider did not start"; fails 3 of 3 alone on both commits on this lane. Not established whether venue or defect. |
| ycode `TestTUIClearOverPTY` | Failed in the full run, passes alone on both commits. Load or ordering sensitivity. |

Not done: the same suites on Windows, and the sealed-image gates
(`bashy dag test`, `test-bash-gate`). This run does not stand in for them.
