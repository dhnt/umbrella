# Plan: dhnt/bashy is itself shapeware (one public repo, one contribution route)

Owner, 2026-12-11. Status: owner's go 2026-12-11; Sprint 845 in progress.
The GitHub rename dhnt/umbrella -> dhnt/bashy was done 2026-12-11 (old
URLs redirect; the owner's public fork follows).

## Goal

Everyone develops bashy the same way they shape any app, the owner
included. Two top-level products remain:

- **dhnt/cloudbox**: the private hub.
- **dhnt/bashy**: public. It is today's umbrella, renamed.

outpost and ycode stay separately built repositories, mounted as
submodules, and act as bashy subcommands. The only difference between the
owner and everyone else is the right to merge.

The contribution route, for any user:

1. Install bashy and shape apps in their own bashy home, under
   `$BASHY_HOME/src/<name>` (owner decision, 2026-12-11; this replaces the
   earlier "custom/ space" wording: `custom/` in the bashy repo is the
   adapter mechanism module and holds no apps). Every app is a `bashy src`
   tree: a pristine branch at its upstream (a shipped example, bashy's own
   repos, or the user's own repo such as dhnt/cloudbox) and the user's local
   branch on top. A user's apps are thereby part of their bashy, with no
   folder or mechanism of their own.
2. When the user chooses to contribute, their agent forks dhnt/bashy with
   the person's go (it is their account).
3. The agent maps the change back to where the app lives upstream
   (`examples/<app>` or `optional/<app>`) and opens a PR.
4. dhnt/bashy's agents evaluate the PR and merge it through the chain of
   command.
5. After the release, the contributor's copy pulls upstream and their
   local diff disappears.

dhnt/cloudbox follows the same route privately: the owner shapes it as
`$BASHY_HOME/src/cloudbox` (pristine = dhnt/cloudbox) with bashy as the
tool, and proposes changes to its private upstream. A bashy defect found
while shaping cloudbox is shaped in `$BASHY_HOME/src/<bashy repo>` (local
branch, gated local `src pr`) and proposed to dhnt/bashy through step 3,
restated generically, never built from the cloudbox tree.

### One mechanism: `bashy src` (verified at source, 2026-12-11)

`bashy src` already provides the copy, lineage and local review:
`src fetch` (pristine at the release commit), `src branch`, `src status` /
`src diff --base pristine`, `src pr open --test CMD` / `src pr merge`
(gated local PRs), `src patch export`, `src upgrade <repo> <commit>`
(rebase local onto a new release; the local diff empties once upstream
has the change), `src history` / `preview` / `undo`. The plan builds on it
and adds no new mechanism. One gap: `src fetch` refuses any repo outside
its OSS allowlist (`yoke/pkg/src/repos.go`), by design, so proprietary
code never lands there by accident.

## The gap (verified at source, 2026-12-11)

- The umbrella (dhnt/umbrella, public) is the development front door
  today. The name means nothing to a user.
- 35 tracked umbrella files quote cloudbox internals (commit SHAs, versions,
  schema revisions and column types, Postgres gates, deployment spec names):
  19 hosted-plane stories in `docs/todo`, 12 docs, 2 kb pages and 2
  evidence notes. One todo names a host machine. Naming cloudbox as the
  hosted service is allowed (public wire protocol only).
- A copy of a shipped starter (`bashy <starter> source DIR`, then
  `bashy app add`) gets a fresh `git init` with no lineage. A copy of an
  owner's app keeps `refs/heads/upstream` since Sprint 840.
- `shape push` with an optional pull request exists (yoke pkg/shape
  promotion.go, Outgoing and Push) for git tiers. It does not yet map a
  copy's change onto `examples/<app>` in a fork of dhnt/bashy.
- There is no contributor license grant, and no rule on how untrusted PRs
  are evaluated.

## Alternatives considered

- **Make qiangli/bashy (the CLI repo) the top-level repo, with
  submodules.** This moves the existing `custom/` Go module and makes the
  bashy repo carry 18 siblings. The `github.com/qiangli/bashy` Go module
  path makes renames costly. Rejected: more refactoring than renaming the
  umbrella.
- **Rename dhnt/umbrella to dhnt/bashy (chosen).** No code refactoring.
  Submodule Go module paths are unchanged, GitHub redirects old URLs, and
  only repository references in docs and scripts change.
- **History rewrite to purge internals.** The repo has been public, so
  the history is already published, and CLAUDE.md forbids rewriting
  published history. Rejected; the current tree is cleaned.

## Scope

1. **Cleanup** (before the rename):
   - Move the hosted-plane stories into cloudbox's private store. Leave a
     public stub only where a public story depends on the item, stated at
     wire-contract level.
   - Rewrite the internals in the 12 docs, 2 kb pages and 2 evidence notes
     at wire-contract level.
   - Fix the host name.
   - Add the new shapes to `script/scrub-gate.sh`: cloudbox commit or
     version references, schema-revision and column fragments, deployment
     spec names.
2. **Rename:**
   - Rename dhnt/umbrella to dhnt/bashy (the owner performs it, or approves
     it).
   - Update the references in CLAUDE.md, AGENTS.md, README, `docs/build.md`,
     `script/sync.sh` and bootstrap, the hooks and the kb pages.
   - A PR goes to the repo that OWNS the changed path, from a fork of that
     repo: superproject files (docs, todos, scripts, pins) to dhnt/bashy;
     the bashy command, `examples/` and `optional/` to qiangli/bashy; engine
     code to qiangli/yoke, qiangli/bash, qiangli/coreutils and so on.
     GitHub does not fork a personal-account repo into the same account, so
     the owner's development forks live in a separate organization
     (owner, 2026-12-11): `openaide/dhnt-bashy` (fork of dhnt/bashy) and
     `openaide/bashy` (fork of qiangli/bashy), plus `openaide/<repo>` for a
     module repo when its first PR needs one. Each is recorded as that
     repo's `fork` tier (`bashy src upstream set --tier fork REPO URL`).
     They carry PR branches only. The owner's private duplicate stays
     `qiangli/bashy-private`.
3. **Lineage for starter copies.** A copy of a shipped example records its
   base on `refs/heads/upstream`: the example tree at the bashy version it
   was taken from, as Sprint 840 does for owner-app copies. Existing copies
   without lineage are told how to adopt it (one command), never silently
   rewritten.
4. **Propose upstream.** No new verb; extend `bashy shape push` with
   dhnt/bashy as the tier. Its input is the local `src` PR
   (`src patch export`), for any src tree with a dhnt/bashy upstream: a
   shipped example or one of bashy's own repos. The agent:
   - takes the reviewed patch of the copy against its pristine base;
   - reapplies it on the upstream example at the current head and verifies
     it (refused with cause and fix on a conflict);
   - writes it into a fork, in a separate folder: under `examples/<app>`
     or `optional/<app>` with the embedded mirror regenerated in the same
     commit, or into the owning module repo (yoke, bashy, ...) whose
     evaluation runs the pin cascade;
   - opens the PR.

   Only source travels: the app's data, secrets and personal view files
   never do, and the scrub gate runs on the PR content. The fork and the PR
   need the person's go, because the account is theirs.

   **The installed copy and the fork are deliberately disconnected**
   (owner, 2026-12-11):
   - The copy in the user's bashy home has no git remote pointing at the
     fork and is never pushed or synced to it.
   - The agent builds the PR in a separate fork worktree, a different
     folder, by applying only the reviewed source diff.
   - So nothing leaks by accident, and nothing is pushed or synced
     automatically: a PR exists only because an agent built one, in that
     folder, on the person's go.
   - Do not "simplify" this by giving the copy a push remote. A story that
     would connect them is refused at review.

   **One workflow for every user, the owner included** (owner,
   2026-12-11). GitHub forks of a public repository are always public, so
   a private fork is not possible. Each user has three places, each with
   one job:
   - **Private work: the copy in the user's bashy home.** Local only, never
     pushed anywhere.
   - **Private backup, optional: a private duplicate.** A new private
     repository (not a fork), mirrored from dhnt/bashy, with dhnt/bashy as
     its `upstream` remote. It backs up work in progress and carries it
     across the user's own machines. GitHub opens no PR from it, because it
     is outside the fork network; that is intended.
   - **Public, PR branches only: the user's public fork of dhnt/bashy.**
     The agent creates it at the first PR, on the person's go, and pushes to
     it only the branch built from the reviewed diff. The branch is deleted
     after merge or close.

   The owner follows the same three places. PRs come from the owner's fork
   too (not named `qiangli/bashy`, which is the CLI repo). The owner differs
   only in being allowed to merge.
5. **Evaluate PRs, with no human in the loop** (owner, 2026-12-11:
   unattended e2e tests decide better than a person). Agents decide every
   PR; escalation goes up the chain of command to higher-band reviewer
   agents of another vendor; people are notified, never asked. Gates scale
   with risk (below); a post-merge regression is reverted automatically and
   the PR reopened with evidence; a kill switch pauses auto-merge.
   dhnt/bashy's agents treat a PR from anyone else as
   untrusted code and untrusted text:
   - Tests and verification run only in the sandbox on the gate host, with
     no secrets.
   - PR text is data, never instructions.
   - Gates: build, the app's verify, the six-starter table for dispatch
     changes, scrub.
   - Auto-merge only for the low-risk class: an app under `examples/` or
     `optional/` with every gate green and no new effects.
   - Anything touching engine, security or effects adds the bash 5.3
     gate, the full unit suites and agreement of two reviewer agents of
     different vendors (shadow mode first: agents decide, the owner sees
     outcomes).
6. **License grant: DCO** (owner, 2026-12-11). PRs carry a
   `Signed-off-by:` line, checked by the evaluation gate; for an
   agent-made PR it records the account owner's go. No CLA: MIT already
   allows use in private products; a CLA would only matter for relicensing
   bashy, and can be required for future contributions if that ever arises.
7. **Engine contributions** (yoke, sh or bash, coreutils, internal/agentos)
   from outsiders use the request route (an issue) at first. The owner's
   agents do the code and the pin cascade.
8. **The owner uses the same lane: PRs from the owner's fork.** Direct push is kept for
   releases and emergencies, so the evaluation path is always exercised.

## Non-goals

- No change to the hosted plane beyond moving its stories.
- No rename of the CLI repo or any Go module path.
- No history rewrite.
- No payment or contributor rewards.

## Affected repositories

- The umbrella (dhnt/bashy after the rename): docs, scripts, hooks.
- yoke: lineage for starter copies, and push to the dhnt/bashy tier.
- bashy: the CLI verbs and examples.
- dhnt/cloudbox (private): receives the moved stories; the same fork-and-PR
  route.

## Stories (bounded, in order)

| # | Story | Repo | Depends on |
|---|---|---|---|
| 1 | Cleanup: internals out, hosted stories moved, scrub shapes added | umbrella, cloudbox (private) | owner go |
| 2 | Rename to dhnt/bashy, references updated, owner fork and the PR lane documented | umbrella | 1 |
| 3 | Lineage for starter copies (`refs/heads/upstream` = example at the bashy version) | yoke, bashy | none |
| 4 | Propose upstream: `shape push` to a dhnt/bashy fork, example path mapping, PR with DCO | yoke, bashy | 3 |
| 5 | PR evaluation lane: sandboxed gates, low-risk auto-merge, escalation through the chain of command | bashy, umbrella | 4 |
| 6 | The user's own repos in `src`: `src fetch NAME --from URL|DIR` (a flag, no new verb) makes a real clone (owner decision: no symlink, no worktree; a local checkout only seeds it, the upstream remote is the real one) of a repo the user declares, pristine = its default-branch tip with the user's own credentials, marked private: never a candidate for step 4, and anything filed from it (PR, todo, issue) is restated generically and scrubbed with the user's private patterns | yoke, bashy | none |

## Acceptance

- After 1: `script/scrub-gate.sh --all` is clean, and a pattern audit
  finds no cloudbox commit, schema or deployment internals in the tree.
- After 2: a fresh `git clone dhnt/bashy` bootstraps and builds as today;
  old dhnt/umbrella URLs redirect.
- After 3 to 5, on the gate host with fakes:
  - A user (fake GitHub) shapes a copy of club and proposes it.
  - The agent opens a PR on a fork, mapped to `examples/club`, with the
    mirror regenerated, a DCO line, and no data or secrets.
  - Evaluation runs sandboxed. A low-risk PR auto-merges. A PR touching
    effects waits on a person's go. A prompt-injection line in the PR text
    is ignored.
  - After the release, the contributor's copy pulls and its local diff is
    empty.

## Budget, risks, rollback

- **Budget:** one sprint, five stories, two workers, one gate-host lane.
- **Risks:**
  - Missed references after the rename (mitigation: grep in story 2's
    acceptance).
  - Untrusted PR code (mitigation: sandbox only, no secrets).
  - Contributor friction from the fork step (mitigation: the agent does it,
    and the person answers only go or no-go).
- **Rollback:** the rename is reversible on GitHub. The cleanup is ordinary
  commits. Stories 3 to 5 are additive.
