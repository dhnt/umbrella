# Sprint 778 — master execution plan

Critical carry-over from Sprints 770/771 (owner triage 2026-12-02): share apps for A/O/C,
outpost install/upgrade for the always-on steward and the contact card, module-proxy integrity.

- Manager: `claude-opus5.5-s778` (owner 2026-12-02).
- Primary goal: A/O/C owners share exactly one app at a time and can see and revoke every grant, and
  every outpost host installs, upgrades and reports its version cleanly.
- Non-goals: new sharing features (offers, audiences, public apps), deploying hosted changes (they ship
  with the next coordinated release train), kb/onboarding and vendor-ranking work (backlog).

## Orientation (verified at source 2026-12-02)

| Story | State found | Work left |
|---|---|---|
| f42da2e5 share apps part 1 | hosted `dev` d1a4992 (065a331), tag v0.18.87 | verify hub tests on the gate host; accept |
| 03719a8a share apps part 2a (split from 88bfcf61 item 1) | not started | read-only production list + owner decision per row, private release record; blocks the release carrying part 1 |
| 88bfcf61 share apps part 2b | not started | suites without `*` host + Invalid Date, sources (folds b304074d), app-first console, `shared_with` decision |
| b304074d owner cannot find what shares a host | duplicate of 88bfcf61 item 4 | closed wontfix |
| 5c8abd0e paired-host grant security fix | code on hosted `dev` as 3be2d4e (Sprint 767 story e57b504c) | threat write-up + test review recorded on the story; accept |
| 2c5d8c24 K9a `bashy outpost check` | bashy `main` b1824b79 + acdd8727, tests `examples/defaults/outpost_check_test.go`; in rc.43-45 | map the 5 cases to test names, run them; accept |
| 01a8e0cc K9b installer upgrade in place | outpost `main` 64ce99d (9e8b5cc, 650c1ba, 0726f71 Linux fake-ps fix, a72d7a1 item 3) | rerun `scripts/install_test.sh` in the Linux lane and the PowerShell installer test on the Windows host; accept |
| c9df4bce K9c too-old pairing error | hosted `dev` 3a7e161 (item 1), 7c2c0a4 + 8c212b9 (item 2); v0.18.87 | check item 2 wording vs code, run handler tests; accept |
| 0246a816 local module proxy h1 mismatch | open: yoke `pkg/gomod/proxy.go` `Publish` zips nested public modules without the root LICENSE | fix + test, pin bump |

## Phases

1. **Verify and accept (no new code).** f42da2e5, K9a, K9b, K9c, 5c8abd0e. Gate host and Windows host
   only (claimed with `bashy claim`); never the dev box. Each acceptance names the tests and the venue.
2. **0246a816 (yoke).** Build the published zip as cmd/go does: a module without its own LICENSE gets
   the repository-root LICENSE. Test: publish a nested module and compare its h1 with a zip built from
   the VCS (and the public sum for a known version). Producer first: yoke, then bashy and umbrella pins.
   Worker: codex or muse.
3. **03719a8a (part 2a).** Manager with the owner. Read-only query, run with operator approval; results
   only in the private release record. Must be done before any cloudbox release carrying part 1.
4. **88bfcf61 (part 2b), hosted repo, in order:** suites name a host (no `*`) + Invalid Date;
   share sources (direct / via suite / via circle, revoke link; CLI and gateway parity);
   app-first console; record the `shared_with` decision. Tests on the gate host, UI in the node:22
   container. Worker: codex.

## Acceptance

- Each story accepted with its own test evidence (names + venue); hosted changes merged to `dev` and
  verified on the gate host; release-train item lists 03719a8a done before part 1 ships.
- Unit tests green in touched packages; no previously green test turned red.
- `bashy mod drift` clean for touched modules.

## Risks

- Part 1 shipping before 2a silently removes built-in access: guarded by the release-train item.
- Hosted UI work overlaps Sprint 777 (contact-card branch in the hosted repo): coordinate via mb before
  touching shared handlers.
