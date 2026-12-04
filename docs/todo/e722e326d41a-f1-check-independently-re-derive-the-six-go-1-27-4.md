---
id: e722e326d41a
kind: test
title: 'F1 check: independently re-derive the six Go 1.27.4 bin/go digests'
seq: 3620
status: done
priority: p1
created: 2026-12-04T23:18:16.816108Z
assignee: muse-conductor
sprint: 790
sprint_id: 106604b3-d324-531c-b894-93c89303d44b
sprint_title: 'Green suites after the pin sync: reviewed Go toolchain, two bashy tests, gate-lane leftovers'
closed: 2026-12-04T23:31:50.938341Z
closed_by: claude-opus5.5
---

Second-vendor check required by Sprint 790 F1 (story 437a8d7ad5da) before its
bash commit 9b47c19 is merged. The table it changes is security-reviewed:
`bashPPGoReviews` in bash `interp/bashpp_import.go`.

Do this yourself, without reusing the author's downloads:

1. Fetch https://go.dev/dl/?mode=json and find the go1.27.4 entries for
   darwin-amd64, darwin-arm64, linux-amd64, linux-arm64 (tar.gz) and
   windows-amd64, windows-arm64 (zip).
2. Download each archive from https://go.dev/dl/<filename> into a temporary
   directory outside any repository. Check its SHA-256 against the JSON.
3. Extract and hash `go/bin/go` (`go/bin/go.exe` on Windows) with SHA-256.
4. Compare with the author's rows below. Delete the temporary directory.

Author's rows (archive name, archive SHA-256, bin/go SHA-256):

    go1.27.4.darwin-amd64.tar.gz  2b799377704ef12db39bd254995d5c348c9cc8d86562ca817724390e56c38f43  74db2ff72e1c459f5d7ca5a475f7ffce289cc8781b2397bea84e98ecb90228c7
    go1.27.4.darwin-arm64.tar.gz  91a44a2b8a716600ad94a4f143e156116620db8828086a6e3602291be9bd0bb4  d4f87582b3289f95d5913feeda16a0682e6ec9ac37b48a600b32b00fb58b1b81
    go1.27.4.linux-amd64.tar.gz   7226736c2339719cda28fbf3a54d71aa63bcefe376e98cef00034268dab24840  de0ae3e082ce7599eae4fb69fa2ef1e43b8f31ffd3fce62cdf81930aa9005050
    go1.27.4.linux-arm64.tar.gz   3392582988a273a87ab5043ee1b2c9c17a2c3c00580bf9326c47a2e0aaaeac92  59c65090beeda377c09007eb8fae1c6aadf0a7b551e65ee13d461092d29e8005
    go1.27.4.windows-amd64.zip    178ab98950ac69ab25069307dc6ade79f3816e414cce95b4da166a115cde1e7e  8328d44e29aafb5779e4424c639fa18cbd0a437cf71faa0b0f1ccc7b2c6fb98c
    go1.27.4.windows-arm64.zip    9e7a72565792b8ab370b37ac9ac109799237abacb39ff2f541c438b963c0cc64  304e57e24eaa3560004540ac1d597763690789473d73bf21e98c93ba7462cee4

Deliver: append a section "## Check result" to THIS story file with one line
per platform: archive name, your archive SHA-256, your bin/go SHA-256, and
MATCH or MISMATCH. If and only if all six bin/go digests and all six archive
digests match, add the exact line `DIGEST CHECK: 6/6 MATCH`. On any mismatch,
write `DIGEST CHECK: MISMATCH` and the details instead. Commit the story file
only (umbrella repo) with this story's trailers and push it. Change no code.
No builds or test suites; this is downloads and hashes only.

## Check result

Independent re-derivation completed 2026-12-04. Fetched
https://go.dev/dl/?mode=json, downloaded all six go1.27.4 archives to a
temporary directory outside any repository, verified each archive SHA-256
against the JSON, extracted `go/bin/go` (`go/bin/go.exe` on Windows) and
hashed it with SHA-256. Temporary directory deleted afterwards.

    go1.27.4.darwin-amd64.tar.gz  2b799377704ef12db39bd254995d5c348c9cc8d86562ca817724390e56c38f43  74db2ff72e1c459f5d7ca5a475f7ffce289cc8781b2397bea84e98ecb90228c7  MATCH
    go1.27.4.darwin-arm64.tar.gz  91a44a2b8a716600ad94a4f143e156116620db8828086a6e3602291be9bd0bb4  d4f87582b3289f95d5913feeda16a0682e6ec9ac37b48a600b32b00fb58b1b81  MATCH
    go1.27.4.linux-amd64.tar.gz   7226736c2339719cda28fbf3a54d71aa63bcefe376e98cef00034268dab24840  de0ae3e082ce7599eae4fb69fa2ef1e43b8f31ffd3fce62cdf81930aa9005050  MATCH
    go1.27.4.linux-arm64.tar.gz   3392582988a273a87ab5043ee1b2c9c17a2c3c00580bf9326c47a2e0aaaeac92  59c65090beeda377c09007eb8fae1c6aadf0a7b551e65ee13d461092d29e8005  MATCH
    go1.27.4.windows-amd64.zip    178ab98950ac69ab25069307dc6ade79f3816e414cce95b4da166a115cde1e7e  8328d44e29aafb5779e4424c639fa18cbd0a437cf71faa0b0f1ccc7b2c6fb98c  MATCH
    go1.27.4.windows-arm64.zip    9e7a72565792b8ab370b37ac9ac109799237abacb39ff2f541c438b963c0cc64  304e57e24eaa3560004540ac1d597763690789473d73bf21e98c93ba7462cee4  MATCH

`DIGEST CHECK: 6/6 MATCH`
