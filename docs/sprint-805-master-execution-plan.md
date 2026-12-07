# Sprint 805: tray as an optional default app; daily release check and update reminder

Filed 2026-12-06 on the owner's instruction, from the packaging inspection in
`design-bashy-outpost-packaging.md`. All code is in `bashy`.

## Goal

After a stock install, an agent can (1) start the tray with one command it can
run as written, (2) learn from bashy itself that a newer release exists and
which command installs it, and (3) read one kb page, shipped to every user,
that says which layer any command is in.

## Scope and non-goals

- **bashy only.** The release check and the update command never touch
  outpost. Outpost versions are rolled out by the hosted plane for
  compatibility (owner, 2026-12-06).
- No automatic install. See "Why not auto-install by default".
- No change to the release archive, the installer scripts or the release
  pipeline.
- The tray stays outside the archive. It is registered, not built, at install.

## Source inspection (2026-12-06)

- `bashy self install --version TAG` upgrades the pair: `productMemberNames`
  always ends with `outpost`, and `installProduct` swaps a running outpost.
  It cannot be the command the reminder names.
- `bashy update` builds from the main branch for developers. It is not a
  release upgrade.
- `resolveBashyRelease(ctx, "latest")` already resolves the newest release of
  the repository the binary is published from, and `binmgr.EnsureMembers`
  already downloads, verifies and caches members of the archive.
- `cli.BashyVersion()` is the release version of the running binary, empty on
  a development build.
- Hints already have one shape (`bashy-hint-v1` on stderr, `BASHY_HINTS=off`).
- `tray` is in no command list; `onboard tray` looks only for `bashy-tray` on
  `PATH` (bashy todo `4c70d86ca998`).

## Update check: what other tools do

Looked up 2026-12-06:

- **Cached and never blocking.** npm `update-notifier`, the Go `clive/notify`
  package and others read a cache in the current run and refresh it in a
  background process for the next run. The check and the printed notice are
  each limited to once per 24 hours. CI is skipped. An environment variable
  turns it off.
- **Staged, then applied.** Deno's updater and install4j download and verify in
  the background and swap only at the next launch; Deno keeps the previous
  file and rolls back if the next launch fails. A staged update expires
  (the Railway CLI uses seven days).
- **Windows is the hard case.** A loaded executable cannot be replaced in
  place; Deno stages there but does not yet swap.
- **Channels and switches.** Claude Code has `latest` and `stable` channels,
  `DISABLE_AUTOUPDATER` for the background check and a separate switch that
  blocks manual updates. Its issue tracker shows the cost: reports that the
  notice ignores the channel setting and that precedence between several
  switches is undocumented.

From general knowledge, not looked up in this pass: the GitHub CLI prints its
notice after the command, on stderr, once a day; rustup has `enable`,
`disable` and `check-only` self-update modes; Tailscale's auto-update is
opt-in.

Sources:
[update-notifier](https://github.com/yeoman/update-notifier),
[clive notify](https://pkg.go.dev/github.com/gechr/clive/notify),
[oclif warn-if-update-available](https://unpkg.com/@oclif/plugin-warn-if-update-available@4.0.0/README.md),
[Deno auto update](https://docs.deno.com/runtime/desktop/auto_update/),
[install4j background update](https://ej-technologies.com/resources/install4j/help/doc/concepts/backgroundAutoUpdate.html),
[Railway CLI self_update](https://docs.rs/crate/railwayapp/5.9.0/source/src/util/self_update.rs),
[Claude Code setup](https://code.claude.com/docs/en/setup).

## Design

One setting with three values, one state file, one verb.

| Mode | Daily check | Reminder | Download ahead |
|---|---|---|---|
| `off` | no | no | no |
| `notify` (default) | yes | yes | no |
| `fetch` | yes | yes | yes, verified, into the release cache |

- **Setting.** `bashy self update --mode off|notify|fetch` stores it;
  `BASHY_UPDATE_CHECK` overrides it for one process.
- **When the check runs.** On a front-door `bashy VERB` whose state is older
  than 24 hours, bashy stamps the state and starts a detached child that asks
  for the latest release and writes the answer. The current command never
  waits. The check therefore happens on the first bashy use of a day, with no
  daemon and no dependence on outpost.
- **When the reminder shows.** On a later command, when the cached latest
  release is newer than the running one, at most once per 24 hours, on stderr
  only: one `bashy-hint-v1` line for an agent, one plain line for a person at
  a terminal, nothing for a script. It names `bashy self update`.
- **Never.** In the `sh` and `bash` entry points, the certification profile, a
  sealed install, CI, a development build, or with `BASHY_HINTS=off`.
- **Source.** The same GitHub repository the binary is published from, through
  the existing resolver.
- **The verb.** `bashy self update --check [--json]` reports current, latest
  and the command. `bashy self update [--version TAG]` installs `bashy`,
  `bash` and `sh` from the verified archive by staged copy and rename, keeps
  the downgrade guard, and leaves outpost alone.

### Why not auto-install by default

- The running shell is the thing being replaced; a silent swap mid-session is
  the failure this stack has already had once.
- On Windows a loaded executable cannot be replaced in place.
- A release this size (about 200 MB) should not download unasked on a metered
  link, so even `fetch` is opt-in.
- `fetch` gives most of the benefit: the reminder arrives with the archive
  already verified on disk, so the update is a local copy.

An `auto` mode (apply at the next start, keep the previous file, roll back) is
a follow-up todo, not this sprint.

## Stories

1. **Tray as an optional default app.** Add `tray` to the default command list
   so `bashy tray` builds and runs it; `onboard tray` falls back to
   `bashy tray install` and its skip message names that command; the tray kb
   page uses the same commands. Closes todo `4c70d86ca998`.
2. **Release check and bashy-only update.** `bashy self update` as designed
   above, the dispatch hook, unit tests for mode, gating, the 24-hour limits,
   version comparison and the member list (no outpost).
3. **kb for every user.** A default kb page on the five install layers and on
   updating, shipped in `kb/defaults`; the umbrella repo page points to it.

## Acceptance

- Unit tests for each story pass; `go build ./...`, `go vet` on the touched
  package and a Windows cross-build of `cmd/bashy` pass.
- `bashy self update --check --json` on a development build reports that the
  check does not apply; with a faked older version in a test it reports the
  newer tag and the command.
- A test proves the update member list excludes outpost.
- The default list contains `tray`; the embedded adapter copy is in sync.

Heavy suites are not run on the dev box. The sealed Bash 5.3 gate is not
required: no shell semantics change, and the hook runs only on front-door
verbs.

## Risks and rollback

- A reminder that annoys: one line a day, and `--mode off` is one command.
- A stuck background child: it has a time limit and is detached; the state is
  stamped before it starts, so it runs at most once a day.
- Rollback: revert the bashy commits; no stored data needs migration (the
  state file is ignored by older builds).

## Open questions for the owner

- A dormant, never-registered outpost is reached by neither path. It stays at
  its installed release until the installer is run again.
- Whether `fetch` should become the default once release size or cadence
  changes.
