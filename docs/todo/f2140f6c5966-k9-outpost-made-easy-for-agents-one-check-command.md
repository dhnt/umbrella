---
id: f2140f6c5966
kind: task
title: 'K9: outpost made easy for agents: one check command, one kb page, one upgrade path, version-aware (owner 2026-12-01)'
seq: 3445
status: done
priority: p0
created: 2026-12-02T07:56:42.095929Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
closed: 2026-12-02T10:47:22.911056Z
closed_by: claude-opus5.5
assignee: codex-gpt6.2-sol
---

## Problem (owner 2026-12-01)

ChatGPT/Codex struggled to install, diagnose and upgrade an outpost that was an old version; it got there,
but outpost is critical and must be easy for agents. Found (conductor, 2026-12-01):
- `outpost version` prints only `a32ccba (go1.27.4) built 2026-11-22...`: no release number, no "current or
  behind", no upgrade command.
- About ten overlapping commands for check/fix/upgrade (doctor, verify, status, reach, repair, upgrade,
  rollback, restart, service, plus the installer one-liner); nothing says which to run first.
- An old outpost cannot diagnose itself against newer expectations: its `doctor` knows only its own era.
- kb `set-up-outpost-...` has no upgrade or troubleshooting section; `bashy inventory` checks only
  installed + paired; gateway `next_steps` ignores the outpost version.

## Scope (KISS; the diagnosis lives where it is always current: bashy and the gateway)

1. `bashy outpost check [--json]` (a Bash# skill-script in bashy examples/, registered by defaults; schema
   `bashy-outpost-check-v1`, the same row/next-step shape as `bashy inventory`): installed? which release
   (map the build commit to the release tag) and is it behind the latest release? daemon up and boot
   service registered (reuse `outpost doctor --json` / `status --json` when the installed outpost has them;
   tolerate old builds that lack flags)? paired, to which account? reachable through its satellite or the
   master? Exactly ONE `next_step` with the exact command, in this order: install, upgrade, start/boot
   service, pair, reach. Works against old outposts because the logic is in bashy, not outpost.
2. One upgrade path, the documented one-liner (it upgrades bashy and outpost as a pair), stated in one place
   per OS; `outpost --version`/`version` prints the release tag first (`outpost vX.Y.Z (commit, date)`) and
   one line "latest: vX, upgrade: <command>" when it knows it is behind. Do not add more commands.
3. One kb page for agents and people: "outpost: install, check, fix, upgrade" (bashy kb/defaults; the
   existing set-up page links to it): run `bashy outpost check`, follow its `next_step`; a short table of
   symptoms to the one command (offline on the master is normal for a satellite-paired host, see K7); when
   to use repair and rollback; never loop on restart.
4. Gateway (hosted): hosts report their outpost version; `next_steps` and the `hosts` tool flag a host
   behind the current release with the upgrade step and the kb slug.
5. Test like a user: a clean container, install an older release (N-2) with the one-liner, run
   `bashy outpost check` (says behind, next step upgrade), upgrade, check is all green; plus unit tests.

Repos: bashy (check script, kb page; bashy main is open), outpost (version line), hosted (gateway). Split
into commits per repo; bashy and outpost ship in bashy rc.43, the gateway part with the next cloudbox
release. If the owner can share what ChatGPT/Codex actually tried (errors, commands), add it to the
symptom table.

## Two more cases (owner 2026-12-01: the ChatGPT desktop session was on a laptop where outpost was then
## uninstalled and reinstalled under another OS user)

6. Reinstall under another OS user: `bashy outpost check` says plainly when this computer has an outpost
   installed or running under a different user (and which one), and what to do (use it, or remove it).
7. Stale host after an uninstall: the old host record stays on the account and looks like a dead machine
   (seen: the record's last check-in was weeks earlier while the reinstall paired as a new host). The check,
   the `hosts` tool and the Outposts page (K7) mark a host not seen for a long time as "not seen since DATE,
   probably uninstalled", with the one action to remove it (`outpost unpair` on the machine, or remove it
   from the account), so an agent does not try to revive it.

## Field evidence (conductor, 2026-12-02; a Windows 11 member host, read-only look)

- Two outposts RUNNING at once under two OS users: one at v1.0.0-rc.15-dev (binary from late October; the
  paired one, serving the member's apps through its satellite) and one at v1.0.0-rc.41-dev (the intended
  reinstall). The "uninstall" left the old one running; the reinstall did not replace it.
- The old build rejects `outpost doctor --json` ("unknown flag: --json"): modern instructions fail on it,
  which is how an agent ends up looping. bashy on that user's PATH was 0.24.9.
- A third, stale host record for the same machine remained on the account (last check-in weeks earlier).
Implications for this story: `bashy outpost check` must (a) list every outpost process on the machine with
user, version and pairing, (b) never rely on flags an old outpost lacks (fall back to `status`/`version`
text), (c) say which one is paired and serving, and (d) give one next step that resolves the duplicate
(upgrade the paired one; stop and remove the other) instead of acting on whichever is first on PATH.

## The agent's actual session (Codex desktop on that Windows host, from the landing prompt; owner 2026-12-02)

| # | What the agent hit | Cause | Fix (where) |
|---|---|---|---|
| 1 | "The web reader couldn't open" kb/start-here.md; fell back to reading the browser tab | Not the server: /kb/start-here.md returns 200 text/markdown to every agent UA tried (ChatGPT-User, OAI-SearchBot, curl), robots allows all. Likely the client's sandboxed fetch. | kb: keep the page also reachable as the landing's HTML twin; nothing to fix server-side |
| 2 | `outpost status`: port 17777 already in use, no visible process to stop; moved to 17778 | Another OS user's old outpost holds the port, invisible from this session | check: list outposts across users and name the port holder (cases 6) |
| 3 | Outpost exited mid-setup, restarted twice by hand | Started in the session, no boot service | check: next step is the service step after pairing |
| 4 | Pairing code exchange returned a bare `404 Not Found`; the agent could not tell if the version was the cause | Installed outpost v0.8.2; the server no longer serves that old exchange endpoint | hosted: requests from outposts too old for the current flow get an explicit error ("outpost vX is too old for pairing; upgrade: <one-liner>") instead of 404 |
| 5 | The official Windows installer "failed while checking for a running Outpost process" | Installer cannot handle an existing/running old install | outpost installer: detect, stop (with consent) and replace an old install of the same user; name another user's install instead of failing |
| 6 | After the update, `bashy` still ran an old copy in `C:\Windows\System32`; removal needed admin, done by hand | Ancient install location shadowing PATH | check: detect any other bashy/outpost earlier on PATH and give the exact admin command |
| 7 | Paired under a new host name; the old record left on the account; "identity-only, no outbound tunnel"; reboot startup unverified | Reinstall pairs as a new host; no service | cases 7 and the service step |
| 8 | MCP added to Codex, OAuth fine; test call "requires interactive approval" | The client's own approval prompt | kb: say this is expected |

Acceptance adds: a Windows QA case starting from an old install (v0.8.x-era layout incl. a System32 bashy) and
another user's running outpost; the check names each problem and the one next step; the installer either
upgrades in place or stops with a clear, named reason.

## Review of run 100 (conductor, 2026-12-02): partial; rework

Delivered: bashy 4f853dea (examples/outpost-check, kb outpost-install-check-fix-upgrade, set-up page links,
tests) and outpost b62f4a6 (version shows the release and the paired upgrade). No delivery record. Missing,
which are the reasons for this story (see the symptom table and field evidence above):
1. Outposts under other OS users: list every outpost process on the machine with user, version, pairing
   and the port it holds; one next step that resolves a duplicate (seen live: a port held by another
   user's old outpost, invisible from the agent's session).
2. Shadowing copies: any other bashy/outpost earlier on PATH (seen: C:\Windows\System32\bashy.exe), with
   the exact admin command.
3. Stale host records: "not seen since DATE, probably uninstalled" with the removal step.
4. Old builds: never rely on flags an old outpost lacks (doctor --json is unknown to rc.15); fall back to
   status/version text, and say "too old, upgrade" first.
5. Gateway (hosted): outposts too old for pairing get an explicit "too old, upgrade: <one-liner>" error
   instead of a bare 404; `hosts`/`next_steps` flag a host behind the current release.
6. The installer: upgrade an existing same-user install in place; name another user's install instead of
   failing.
Also: `outpost service install` from a session of a different OS user fails with access denied
(0x80070005) when it registers the task for that user; running it as the target user works. Say so in the
error and in the kb page.
