# Session record 2026-12-02: Sprint 767 delivery, releases, and the starter workflows

Conductor: claude-opus5.5. Workers: codex-gpt6.2-sol, muse-wonder, claude-fable5.2, claude-sonnet5.5. Hosts are named
by role. Hosted-plane details stay in the private repository; only wire-level verdicts are recorded here.

## Outcome

- **Sprint 767** (one world: vendor assistants as members' agents): every implementation story merged and closed.
  The sprint closes on automated evidence only (owner ruling below). Open: the consolidated verification (V8) and
  the automated V12 leg.
- **cloudbox v0.18.87** deployed; satellites followed on their own.
- **bashy rc.43**: all gates green including the licensed POSIX gate (493/493, identical to baseline); published as
  a pre-release; clean-machine QA found that a fresh install never applies the default commands, so a fix candidate
  (C3) is in progress.
- **The starter workflow app** shipped as an example (`bashy workflow`), and the plan for the chain-of-command
  workflow is drafted for review.

## Sprint 767: what landed

| Story | What | Landed |
|---|---|---|
| V11 | Klatch as the realtime room backend: quick replies and vendor posts append to the Meet room with no model call; linked groups deliver from the transcript | yoke `f1e2d025`, klatch `0226c30a`, bashy `145e9464` |
| D9 | Owner-set autonomy level per app (observe, approve, auto): at auto a passing, in-scope member wish with no non-delegable atom goes live and the owner is told how to undo; widening the level through a remote path needs the owner's digest-bound confirmation; an incident undoes | yoke `f11a0458`, bashy `145e9464` |
| V14 | Shape button agent picker: hand a request to the person's own assistant, outpost agent or the site owner's agent through the shape room | yoke `6ecc5494`, bashy `1c1d8388`, hosted |
| V15 | Open in my assistant beside the page (new tab or side panel, never a frame); prefill where verified, else clipboard | yoke `6ecc5494`, bashy `1c1d8388` |
| 96a726bc | One-click install links per client (VS Code, Cursor, Goose, LM Studio), Claude Code and Gemini CLI plugin files, OAuth checks (VS Code redirect, `offline_access`) | bashy `1cad03a7`, hosted |
| 2258b42a | Typed calls to a host whose bashy predates the tool fail at once with "host bashy too old for TOOL; upgrade bashy" on both routes | yoke `e2ae3efe`, hosted |
| V8 | Cross-vendor gateway scenario: 482/482 (three fake vendor clients, attributed mentions, wish, preview, owner approve, undo, outsider refusals); a gateway replay defect found and fixed; the no-human leg added | hosted scenario |
| fix | Shaping read the host owner from a legacy field; current pairing records were ignored, so wishes through the gateway failed on current hosts | bashy `1fa2d4a8` |
| fix | Notify test leaked the agent session's instance identity (test defect) | bashy `52e89e95` |

Coupled pins: yoke, ycode and bashy move together (bashy's root, custom/, optional/ and yoke/ modules and ycode pin
the same yoke): ycode `c3dc992` then `34ea3ac`, bashy `825ca13b` then `1c1d8388`.

## Owner rulings

1. Implementation first; one consolidated verification after all implementation lands.
2. Sprint closure never depends on the owner. V1 and V12 are accepted by automated legs with fake accounts; live
   vendor runs are optional after go-live and feed back through shaping. The showcase recording left the sprint.
3. The person's role shrinks to go/no-go. The chain of command is the generic mechanism; experts are agents
   registered with `bashy agent add/rm` and provisioned into chain links (rod, not fish). Default experts ship so a
   small business works out of the box. The workflow itself is a shapeable app. It lives in `examples/`, not the core.
4. The starter workflows are the Sprint 767 journeys. Sources are not hard-coded: a research agent finds material from
   the owner's requirement.
5. Group shaping: the member's and the owner's chains are one chain in the implementation; activation reaches the
   owner's agents; with no final agent defined, the person is asked.

## Lessons (process)

- **Stale workspaces.** Workers clone from the shared checkout, which can be far behind origin; their sandboxes also
  lack the SSH key. Rulings are posted as sprint directives, and workers refresh siblings over public HTTPS.
- **Producer before consumer.** A bashy commit that needs a newer yoke must land with the pin move (and ycode on the
  same yoke). One consumer merge without its pin broke the standalone build and was reverted, then re-landed with the
  pins. Every bashy landing is now checked with `GOWORK=off` targeted tests and `go vet ./cmd/bashy`.
- **Conflict markers and frontmatter.** Card notes are applied as diffs onto origin and checked for markers; store
  status is merged field by field, never by copying a stale file.
- **Release venue.** The rc.43 dist budget failed on a busy, then a full, gate host; a quiet window and cleanup of
  stale dist temp directories fixed the venue (dist then 206 s against 300 s). Clean-machine QA showed that an older
  bashy on PATH had masked the defaults defect in earlier releases.
- **Disk cleanup.** A folder offered as "container images" held the dev box's podman machine; inspect before proposing
  deletion and prefer the tool's own prune.

## Other work

- `bashy backup-pull` example: a backup machine pulls only the files it is missing from a peer outpost's folder, only
  on the same LAN, inside an owner-set time window (a cron that fires only inside the window); never deletes. Branch
  `adhoc-backup-pull`, held out of rc.43.
- Sprint 769 ended (4/4). A hosted grants fix (pair-once host tokens read their own grants) was reviewed and merged.
- Eleven locally filed todos were committed to the shared store.

## Open

- Sprint 767: consolidated verification on the integrated heads; the automated V12 leg through the gateway with the
  observed display path.
- bashy rc.43: candidate C3 (defaults use the installed binary), gates, QA on clean PATH and on PATH with an older
  bashy, promote.
- Plan for review: `docs/plan-chain-of-command-workflow.md`.
