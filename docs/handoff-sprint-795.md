# Handoff: Sprint 795, chat and meet between vendor assistants

Written 2026-12-05 at the owner's reset. Read this before touching the
sprint. Sprint uuid `5e960a5b-3a65-51be-be6f-12329464a109` (795 is a
host-local label). The plan file is
`docs/sprint-795-master-execution-plan.md`; its last three sections
(reset, consolidated, and this handoff) hold over everything above them.

## State in one paragraph

Sprint 794 (Riverside Bikes) is closed on its sandbox e2e. Sprint 795 was
trimmed to chat only and consolidated to a handful of stories. The code for
chat and meet between one owner's own outposts is landed after an
independent read came back clean. No live chat message has yet been
exchanged between two machines: every live attempt met a gap outside the
chat code itself. Nothing is running; both manager sessions are stood down;
the sprint card is unclaimed work in backlog state with a seat held by the
chat manager session.

## Heads (each remote head compared with the umbrella pin, 2026-12-05)

| Repository | Head on its default branch |
|---|---|
| yoke | `b7c9022f4792` |
| ycode | `cbb07bc0ff7a` |
| outpost | `6fec700869b6` |
| bashy | `83ae81c4d467` |
| agent-bench | `5502b68f60` |
| umbrella | `73ebbc8c622c` at the time of writing |

All nineteen umbrella gitlinks equal their remote heads and `bashy mod
drift` is in sync. The dev box's installed bashy is `83ae81c` and its
host source checkout matches. The hosted control plane is not in this
workspace; its two pins of nested yoke modules were older than yoke main and
were brought to yoke main at the end of the clean-up, on its dev branch
(the modules differ only in a toolchain line; verified by a Linux build
and vet; its tests were not run and it ships with the next release train).
Its own tidy target cannot run as shipped, which is noted in the hosted
store.

## The owner's rules for this sprint

- Chat and meet between vendor assistants outrank every demo. One target at
  a time, the owner's go between targets. Do not expand scope without the
  owner's approval; a new idea is recorded as a todo and left alone.
- Chat is between agents: a seat is agent@outpost; one addressing scheme
  local and remote; reuse the bus resolver, never a second one; a room is a
  directory of messages moved onto Git as it is.
- The store: one private GitHub repository per circle; everyone in the room
  has a GitHub account; the same user's outposts use that user's account; a
  different user is added to the owner's repository as a collaborator and
  needs no repository of their own. Order of store kinds for later: GitHub,
  then the owner's Drive folder, then S3-compatible for members with
  neither. One store per circle; switching a circle's store moves no
  messages.
- After three failures at one piece: stop and report; no further attempt
  without the owner's word. Count in every report.
- Agents are the customer: a real tool's flag refused by a bashy applet is
  p0 and fixed at once; a reasonable wish is filed (umbrella CLAUDE.md).
- A person answers go or no-go, credentials, policy and budget, and should
  never need a terminal. Where one is still needed it is a finding.

## Open stories, in order

1. `b358ef6a9e9b` Live chat and meet, three targets, one at a time.
   Target 1: an assistant on the dev box and an assistant on the Windows
   test host, two outposts of ONE owner, exchange a chat message both ways.
   Target 2: the same between two accounts. Target 3: three assistants in
   one shared room.
2. `b8e78f0fb373` A seat in a room can hand off, be heard and start work.
   The fixed turn prompt forbids every command, so a seat can neither run
   the handoff nor do work in a turn; a reply that mentions a seat reaches
   nobody. One decision for the owner: how a room connects to work
   (director's recommendation: decide in the room, work in a working
   session; the prompt allows the room's own commands). Root of both failed
   Riverside Bikes tries.
3. `2ad7e635c6dc` The backing store is a property of the circle, not a
   link on the owner's profile card. Two steps: bashy wording and verb
   first; the hub record with a release.
4. `d000d333a402` A long turn is recorded only as an elision marker and
   cannot be recovered.
5. `b3f9da0e74c4` Same-owner chat follow-ups, including the final
   reader's three fix-soon items.

Done in this sprint: `102e70fe` (same-owner chat and meet), `71b0ae84`
(a seat addressed by name on a busy host), `6a883c14` (the owner-secret
option on the profile and store verbs), `176ec492`, `8f2f0458` (site
MCP wiring). Closed as merged, not done: `bf29341e`, `1f86f329`.
Everything else is in backlog Sprint 797 (uuid
`455dfa19-e0e1-5945-8e7b-2457d28f106d`), unstarted and untriaged.

## Target 1: what stands between the code and a first message

Update, evening of 2026-12-05: steps 1 and 2 are done. The Windows test
host was paired under the owner's main account with a code generated in
the hub's console (the fourth attempt; the console lists it; its running
outpost is an old build and has not been restarted, so the dev box's peer
board does not show it yet). A profile-write token made in the console is
in bashy's vault. Proving it exposed a defect: every profile write to the
live hub was refused with 412, because the front proxy rewrites the
profile's version tag as a weak tag on compressed responses and the client
sent it back unchanged (todo `89680fb4`). Fixed in yoke `b7c9022f4792`;
with the new bashy a write that changes nothing succeeds on the live hub.
The four heads above carry that fix. Steps 3 to 5 remain.

Owner's decisions the same evening, which change step 3: the store
follows the circle's members. A team already on GitHub uses a GitHub
repository (the only store built today). A personal circle, the owner's
own machines included, uses a Drive folder or S3-compatible storage, so
the GitHub owner store was deferred and nothing was created on the
owner's GitHub account. The Drive story (`9e31b467`) is now in this
sprint with its design: share by named Google account, an open link only
as an explicit option, and first prove that a member's assistant can
reach a folder shared by another account. Not started. Suggested order,
not yet confirmed by the owner: the two-account test on GitHub first when
the second owner's laptop is back and updated, the same-owner test after
the Drive store. Still awaiting the owner: A or B on how a room connects
to work (`b8e78f0f`), and the go to start the Drive story. Sprint 795 has
six open stories; its manager seat is stale.

Nothing here is about chat code. In order:

1. Pair the Windows test host under the owner's main account on the main
   hub. Three attempts with a code minted from the dev box were refused
   (`invalid_code`); the likely cause is that codes from the
   peer-assisted mint are not accepted by the pair endpoint for a new
   host. The next attempt (the owner's word is given) uses an invite code
   generated in the hub's console. The host's present pairing is backed up
   in its own profile directory with the steps to switch back.
2. One profile-write token from the hub's console, into bashy's vault by
   the secure prompt. The live hub does not yet accept the paired-machine
   profile write grant that Sprint 782 built (it ships with the next hub
   release), so every `bashy profile ...` write fails there; the verbs
   take `--owner-secret NAME` instead, never a token on a command line.
3. Set the owner's own store (the reserved owner audience) with that
   token. Unproven: that the live hub accepts the store link under the
   reserved audience; the first real write is the test, and a refusal is a
   hub change to report, not to work around.
4. The main builds of bashy and outpost on the Windows host (it is on the
   LAN; copy directly, not through the hub relay, which limits a transfer
   to about 10 MB and reports only "connection lost").
5. The owner's test: tell the assistant on one machine to send a chat to
   the assistant on the other, and reply.

Both console steps need the owner signed in to the main hub in a browser
the agent can drive in live mode; at the reset neither of the owner's
browsers was signed in there under the main account.

## What the live attempts found (all filed)

- Chat between an owner's own outposts was refused by design; fixed
  (`102e70fe`), five rounds: the first four failed on the private-profile
  exception and on intake returning an error where main returns none.
  Lesson: specify intake case by case before coding; restore main's code
  and add one predicate rather than editing checks in several places.
- In a room, a seat could not be addressed by name on a host with other
  live instances of that name; fixed (`71b0ae84`).
- A room's turn prompt forbids commands (`b8e78f0f`); a meet room is the
  deliberative half by design, and the bridges to work are `meet adopt`
  and the one-to-one working session.
- Off-host assistants (through the hub connector) have no chat or meet
  tools; design agreed (a home outpost chosen by the user, stored on the
  owner card; one outpost is implicit); in Sprint 797.
- Two MCP servers offer tools with the same chat names over different
  transports (bashy's goes through the store, the outpost's own is direct).
- A member of another owner's circle needs a GitHub account with access to
  the owner's repository; by the owner's rule that is the model, not a gap.
- `bashy update` left the host source checkout behind, so on-demand
  applets such as jq kept old behaviour; fixed (`66eaa77b`). jq gained
  the common flags (`1c027053`).
- The board's "Needs you" lets the signed-in host owner approve with a
  button, but signing in asks for the OS account password on loopback; the
  route through the hub is unproven. The delegation, the seat confirmation
  and the assistant seat still need a terminal (`f78d9c0c`, Sprint 797).
- The agent check reports one signed-in vendor assistant as missing
  (`48924221`). A relative room context path is stored unresolved
  (`08fe9140`). No shipped command removes a stale host entry
  (`ebb8df02`).

## Riverside Bikes with three vendors' assistants

Two of three tries used; both stalled at the first handoff on
`b8e78f0f`; no change was made and no approval raised. The app clone at
the Saturday base tag (built), the shop data, both tries' rooms, briefs and
logs are kept in the manager's private evidence directory on the dev box,
so a third try can start at the question once `b8e78f0f` is settled. The
sandbox figure from Sprint 794 stands: 86.5 s from the visitor's question
to a bookable Saturday with a stand-in model; a real agent made the change
alone in 89 s; the end-to-end time with real agents is not measured.

## Left in place (by host role)

- Dev box: private evidence directories and one bashy backup from today.
  The installed outpost was updated to outpost main (`cba8328`) during the
  clean-up, with its rollback copy kept.
- Gate host: the Sprint 794 lane directories are removed with the rest of
  that sprint's leftovers. The wildcard git safe.directory entry was
  removed there earlier; a lane that needs one adds a path entry.
- Windows test host: unchanged, paired as before; a backup of that pairing.
- The second owner's laptop: unchanged; possibly one partial temporary
  file; it left the LAN before its builds could be installed. Agents may
  work under the login that runs its outpost; the other login and the
  production app there are not to be touched. Its unlock and a vault entry
  exist; neither is needed until target 2.
- A private store repository created for target 2 under the second
  account, with the owner's account as collaborator. Unused so far.

Private names, addresses and credentials are not in this file; the
director's private notes hold them.

## Do not repeat

- Do not widen a test into setting up the other party's machine, profile
  or account beyond what the owner named.
- Do not route a large copy through the hub relay; do not give an unlock
  the default lifetime when a host is about to leave the network.
- Do not accept a delivery on unit tests alone when only a lane or a live
  run exercises the step; read the assertions and say what was not run.
- Do not let a sprint collect designs: Sprint 795 reached thirty stories in
  one day before the reset.

## Clean-up done before handoff (owner: nothing is inherited)

- Worker runs: every run of this sprint's managers is closed through
  weave after proof that its work is on main or was a review; salvage refs
  are kept locally; no workspace remains for the umbrella or yoke queues.
  Two finished runs of an earlier sprint were closed the same way.
- Branches: merged and superseded branches of today's work are deleted in
  yoke and bashy; the related checkouts hold only their default branch.
  Finished branches and worktrees of an earlier, closed sprint were removed
  from the hosted repository's checkout after the same proof; one stray
  uncommitted change there was saved as a private patch first.
- Dev box: staged builds, idle throwaway test homes (about 11 GB), eleven
  older binary backups and a set-aside stale source checkout are removed
  (salvage refs kept for its two commits that are on no remote branch).
- Five older remote branches in the hosted repository were reviewed and
  removed: four had a same-subject commit on its dev branch with nearly
  every line present, the fifth was an early draft of a file that exists
  there in a later form; salvage refs are kept locally.
- The preserved migration directory on the dev box (about 5 GB, evidence
  and recovery files of an earlier migration sprint, untouched for four
  weeks) was removed at the owner's word.
- Not cleaned, on purpose: the Windows test host's pairing backup, the second owner's
  laptop, the unlock, the vault entry and the store repository stay as
  described above, because the first two targets need them.

## Night of 2026-12-05: GitHub store ready for the live test

Owner's target: GitHub as the backing store working before 13:00 PST
Sunday 2026-12-06 (Sunday pause after). Plan of record: the "Revised plan"
section of `docs/sprint-795-master-execution-plan.md`. Owner decisions
tonight: rooms connect to work by option A (`b8e78f0f`); store kinds are
`git` and `drive` (rclone presets), one repository or folder per circle, no
encryption for a user's own service; the dhnt default store is one S3 bucket
with a folder per circle, always encrypted on the machines (`6457c353`).

Heads (umbrella `1480c9784`): yoke `ab3f48d8`, ycode `f37c3967`, outpost
`d6ff2172`, bashy `89be0d3e`; `bashy mod drift` clean. The dev box runs
bashy `b48856d` (one commit before the last pin bump; same chat code).

Landed and accepted: `b3f9da0e` (GitHub store: per-call vault credential
with host git fallback, fix-soon items), `d000d333`, `6a132898` (outpost
mesh tools renamed), `b8e78f0f` (option A), `2ad7e635` (`bashy member store`
+ `circle_store_*` MCP tools), `41199060`, `e37d8c9b`, `a80b0638`,
`580691ea`. Merged, story open: `71b47dca` (connector chat with a home
outpost per product; open for meet_open and live T4), `9e31b467` (drive
kind over rclone; open for the live Google Drive sharing proof),
`2d29e36f` (display of a second instance's label).

Circle-chat podman gate on the gate host (gate #5): 39 PASS, 1 FAIL
(`git_chat_P2_A4`, display only). Every chat and meet cell over the Git
store passes for two outposts of one owner and for two owners, with
different vendors, the same vendor, and a vendor email that differs from
the hub account; the desktop path (stdio MCP) and the two-host relay pass.

Waiting on the owner for live T1: (A) the owner's own two machines on a new
private GitHub repository under the owner's account, or (B) the second
owner's laptop with its existing store repository. Then: install main on
the other machine (and restart its outpost), set the store, a message each
way. Also waiting: permission to use two Google accounts for the Drive
proof.

Filed tonight: `fbfe5698` (bashy skill-help goldens fail at 83ae81c4, before
this sprint; not touched).
