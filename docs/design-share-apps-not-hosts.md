# Share apps, not hosts

Design of record for the owner decision of 2026-12-02 (Sprint 771, story
3447, `f42da2e5da34`): **host sharing is not a concept.** Every share is one
app on one host with an audience rule (circles, groups, emails). The
built-ins `shell`, `desktop`, `clipboard`, `ssh` (sftp rides on ssh) and
`files` are apps like any other: the owner shares them by name, and a grant
on some other app of the host opens none of them.

## Why

The public wire and the owner verbs were already per app: `bashy share add
HOST/APP`, `outpost apps share APP`, `POST /api/v1/hosts/:host/shares
{"app": ...}` (yoke `docs/cloudbox-members-attach-wire.md` §2b). But three
hosted surfaces and the documentation still treated the host as the unit,
and a member who was handed one app could reach, or appeared to reach, the
whole machine:

| Surface | Before | After |
|---|---|---|
| Built-in elevation `POST /matrix/h/:host/elev/{shell,desktop,clipboard,ssh}` | the gate passed an empty app to the reach check, so **any** grant on the host (a `board` or `ollama` share) minted a built-in elevation cookie for a non-owner with no password; the data route behind it then refused, so the gate was both too wide and inconsistent | the gate checks the grant on that built-in; refusal names the app (`shell is not shared with you`) |
| `HostSharesAPI.CanReach(caller, host, "")` | empty app meant "any grant on the host counts" | refused with `ErrInvalidArgument`; there is no host-wide check |
| `GET /api/v1/ssh/hosts` | a host of another owner was listed as `shared` on any grant | listed only when its `ssh` app is shared with the caller |
| `GET /api/v1/hosts` (non-owner row) | `builtins` showed every built-in the outpost enables | flags are true only for the built-ins shared by name; apps were already filtered |
| bashy kb `set-up-outpost-...-keep-a-host-private` | "the owner shares a host or app", "do not share it" | "you share apps, never a host", built-ins by name, with the verbs |
| yoke wire doc §2b, outpost `connect` help, `outpost apps share` help, this repo's `access-tiers.md` | "a host shared with you" | "a host whose `ssh` app is shared with you" |

## What changed (per repository)

- **hosted** (private, branch `s771-share-apps` off dev `3aa9782`, commit
  `065a331`, not pushed; the conductor pulls): `hub/internal/handlers/host_elevate.go`,
  `hub/internal/api/host_shares.go`, `hub/internal/handlers/v1_ssh.go`,
  `hub/internal/handlers/v1_hosts.go` (`sharedBuiltins`), tests
  `host_elevate_share_test.go`, the two `CanReach` tests and the one
  `canReachHost` test that asserted the host-wide gate (now assert the
  refusal), `docs/v1-sharing.md`. The console bundle is untouched (no
  `ui.zip` rebuild needed).
- **Gate evidence** (2026-12-02, the Linux test host's WSL lane, go1.27.4,
  exact commit `065a331` staged by `git archive`): `go vet ./...` clean;
  `go test -count=1 -short` ok for `internal/api` (173 s), `internal/server`
  (152 s), `internal/middleware`, `internal/grant`; `internal/handlers`
  passes every test except the three feed JS cross-checks
  (`TestFeedComposeSignJS_CrossCheck`, `TestFeedGroupCrypt_CrossCheck`,
  `TestFeedViewerJS_CrossCheck`), which fail on that host on any commit with
  `ReferenceError: crypto is not defined` (Node 18) and are tracked as a venue
  problem in this repo's todo `a2b0b705`; they are not touched by this change.
  The new tests and the rewritten scope tests pass (`-run
  "NoHostWideScope|ElevateBuiltin|V1SSHHosts_ListsOnly|V1Hosts_NonOwner|CanReachHost"`,
  10/10). The handlers import the k3s fork and do not build natively on macOS;
  the dev box ran only the Linux cross vet (`GOOS=linux go vet` of handlers
  and api).
- **bashy**: the kb page above, both copies (`kb/defaults/pages`,
  `docs/kb/pages`).
- **yoke**: `docs/cloudbox-members-attach-wire.md` §2b, the rule and the
  listing consequences.
- **outpost**: `cmd/outpost/connect.go` help and comment,
  `cmd/outpost/apps_share.go` help, `CLAUDE.md` connect paragraph.
- **umbrella**: `docs/access-tiers.md` coverage row, this document.

## Already per app, left alone

- The console host share dialog lists the enabled built-ins beside the
  published apps (`MergeBuiltinAdminApps`), so `shell`, `desktop` and `ssh`
  are shared with the same checkbox as any app; the sharing panel and
  `/api/shared/hosts` are one row per `(owner, host, app)`.
- `bashy share add|ls|rm`, `outpost apps share|unshare|shares`, the
  cloudbox fake in yoke `pkg/fleet/cloudboxfake`: all per app already.
- Suites remain named sets of `(host, app)` pairs with their own grants.
- The proxy routes `/matrix/h/:host/{shell,desktop,clipboard,ssh}` already
  judged the `(host, builtin)` pair; the change makes the elevation step
  agree with them.

## Vocabulary

"A host shared with me" in listings (`shared: true`, the launcher's "Shared
with me", the satellite host index `shared_with`) means **a host with at
least one app shared with me**. It is a derived listing, never a grant.
Public notes should say "an app shared with me on HOST" when the app
matters.

## Follow-ups (not in this story)

- Satellite host index: `shared_with` is computed from any grant on the
  host (`grant.Admitted(owner, host, "")`); per-app rows would be a change
  to the private master-satellite wire. Open; the semantics above hold.
- Console copy: the launcher summary counts "shared" hosts; counting shared
  apps would match the model. Cosmetic.
- Story `b304074d` (owner cannot find what shares a host: suite grants are
  not expanded in the host sharing panel) stays its own story; its fix
  should list grants per app with their source.
