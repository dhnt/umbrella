# Sprint 798: trove mounts as generic folders (KISS/MVP)

Sprint 798 master execution plan, 2026-12-05. **Status: backlog, planning only.** The
owner approved creating the card and stories; no coding yet and no worker
assigned. The card and its stories are authoritative.
Context: `docs/research-creator-production-hub.md` (mount table section), todo
`68e2668a`.

## Goal

A trove mount is a generic folder: the same verbs read and write it the same
way whether it is a local folder, a folder on a paired host, a Google Drive
folder or any rclone remote. Acceptance statement: *an agent can `put`, `ls`,
`stat` and `cat` the same file under each of those four mounts, and a second
`put` replaces it.*

## What exists (read at source, bashy `examples/trove/trove.bsh`)

- Mount table `bashy-trove-v1`, longest-prefix resolution (`resolve_mount`).
- Local `dir:`: read and write; `put` creates parents and overwrites, like `cp`.
- `dir:PATH@host`: read via `outpost peers status`, `outpost ssh list` and
  `outpost ssh sftp get`; **write refused** in `resolve_writable_dest`.
  `outpost ssh sftp put <name> <local> [remote]` already exists.
- `drive:`: read; `put` creates a new file through `bashy google drive-upload`
  and **refuses an existing name** (`put_drive`). The google wrapper has no
  update verb.
- No rclone kind. bashy provisions rclone (`bashy rclone`), and yoke
  `pkg/feed/rclonestore` defines the address `rclone:REMOTE:FOLDER` (plus
  `rclone::local:/abs` for tests), being built by Sprint 795 story `9e31b467`.
- Hermetic tests fake outpost and gh through `TROVE_OUTPOST_BIN` and
  `TROVE_GH_BIN`.

## Stories (three, one per gap, each one worker)

Story ids: M1 `66894012`, M2 `4e2a74f7`, M3 `5284e32e`.

**M1 — write to a paired host's folder.** `trove put` and `trove add` accept a
`dir:PATH@host` destination and upload with `outpost ssh sftp put`, with the
local rule (create parents, overwrite). Offline or unknown host: exit 3 with
the existing message plus the fix command. Accept: hermetic test with the fake
outpost records the sftp put and the written row; offline case exits 3.

**M2 — replace a file on Drive.** A `put` onto an existing Drive file replaces
its content in place (Drive keeps the old content as a revision), so all
writable kinds share the `cp` rule. Adds one `drive-update` verb to the google
wrapper (files.update with media, dry-run like `drive-upload`). A folder or a
Google Docs/Sheets/Slides file at the destination is still refused. Accept:
hermetic test with the fake gws: new name uploads, existing name updates the
same file id, Google Doc refused.

**M3 — `rclone:` mount kind.** `trove mount add PATH rclone:REMOTE:FOLDER`,
same address grammar as rclonestore. `ls`/`find`/`stat` via
`bashy rclone lsjson`, `cat` via `bashy rclone cat`, `put` via
`bashy rclone copyto` (overwrite). Credentials stay in rclone's own config;
an unknown remote fails with `bashy rclone listremotes` / `bashy rclone config`
as the fix. Accept: hermetic tests on `rclone::local:/tmp/...` covering every
verb; no cloud account.

Order: M1, M2, M3 are independent and can run in parallel. M3 coordinates with
the `9e31b467` worker only to keep one address grammar; no shared code (trove
is Bash#).

## Non-goals

`rm`, `mv`, `mkdir`, sync; write to `gh:` or `git:`; vault projection of rclone
credentials (hosted trove, Sprint 691); per-mount read-only flags; phone
upload; the explorer page (Sprint 639); Drive Docs export changes; any
creator-hub feature.

## Shaping and composition

The layout JSON is the owner's and the mount kind is just a locator, so a
future kind is one more case in the same verbs. trove stays a thin Bash#
composition over existing tools (outpost sftp, the google wrapper, bashy
rclone); the only new verb is `drive-update`. The `trove` skill text gains one
line per kind.

## Verification and venue

`GOWORK=off go -C examples/trove test ./...` and the google wrapper's own
tests: hermetic, minutes, fine on the dev box. No real accounts, hosts or
Drive. `examples/` is compiled into bashy, so this is a product change that
ships with the next release train; no deploy.

## Budget and risks

Three small stories, one worker each, about a day of agent time in total.
Risk: M2 changes a refusal into a replace. Mitigation: Drive revisions keep
the old content, and the change makes Drive match local `put`. Rollback:
revert the story commit.
