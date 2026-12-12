# CLAUDE.md — umbrella (public)

## Migration preservation and closure policy

The migration keeps the shell interpreter, POSIX Coreutils and Bash# implementation at the reviewed frozen baseline. Only necessary relocation references belong in A/B. Preserve existing patches separately; do not replay feature or bug fixes into these stages.

The closure gate is no regression from that baseline: previously green tests must remain green. Preserve exact source, dependency, build, fixture and test evidence; distinguish fresh runs from unchanged-input evidence reuse. A pre-existing failure is tracked separately, not silently repaired or reported as passing. New failures, newly skipped formerly green coverage and unresolved migration regressions block closure.

Small, baseline-proven repairs belong in separate C commits. Broader repairs are follow-up work; discuss costly or risky changes before implementation. Never rewrite published history or discard preserved work merely to simplify the migration. The cutover uses single-parent restoration/reference commits and keeps prior work recoverable.

No official v1.0.0 release before official POSIX certification and explicit operator release approval. This migration does not authorize a release.

No hosted-plane deploy per sprint: a hosted change is done when it is merged to dev and verified on the gate host; it ships with the next coordinated release train (umbrella todo `76eac0ea`: tests once on the frozen dev commit, operator go, one deploy, live checklist). Live-site verification is a train item, never sprint acceptance.

Prefer the established self-hosted machine fleet for validation. Hosted CI billing must not be a default dependency. Use existing working execution routes while the self-hosted scheduler is being completed; preserve source identities, isolation and raw test evidence.

## Start every story on current heads

Never code a feature or fix on outdated code; drift turns every red test into
a moving target. Whoever starts a story, before writing any code:

1. **Fetch** every module the story touches and its siblings.
2. **Check drift**: `bashy mod drift` (each consumer's `go.mod` pins) and the
   umbrella gitlinks against each submodule's origin default branch.
3. **Bump to heads**: move the touched modules' sibling pins and the umbrella
   pins to the current origin heads (`bashy mod sync`, producer pushed first;
   the bashy↔ycode cycle by hand), then build and run the unit tests.
4. **Resolve first**: if the bump breaks the build or tests, fix that (root
   cause first, its own commit) before starting the story's own change.

Rebase onto current origin again before submitting. A story is not accepted
while `bashy mod drift` reports stale or cyclic pins for what it touched.

**A stale workspace: redo beats repair.** If the base moved while you worked,
rebase only when it is trivial (clean or a few obvious conflicts). Otherwise
abandon the workspace and redo the story from fresh heads, using the old diff
as a reference, not a base: agent rework is cheap, chasing conflicts against a
moving target is not. Push the old branch or save its patch first, so no work
that exists nowhere else is lost. Keep stories small so this stays rare.

**Coordinate, don't collide.** Other agents work the same modules at the same
time. Before step 3, check who else is active there (`bashy weave list`,
`bashy claim list`, `bashy inbox`); take a claim on the pin bump you are about
to push so two agents do not bump the same consumer at once; and say what you
are changing (`bashy mb`). After you merge, announce it so others rebase onto
it, and when your change breaks someone else's in-flight work, tell them
rather than leaving them to discover it.

## Root cause before any fix

When a test that was green fails, investigate before changing anything —
no fix, workaround, skip, quarantine or re-baseline until the root cause is
identified and recorded. In order:

1. **Identify the failure by name**: the failing tests or fixtures, compared
   with the last green evidence. A matching count is not a match.
2. **Check the venue**: same commit, same lane, same environment as the
   green run (uid, image, locale, tools, terminal, network)? Reproduce in
   the authoritative lane at the same commit before blaming the code.
3. **Bisect the change**: which commit, pin or environment difference turned
   it red.
4. **Classify and record the cause** on the todo/story: product defect,
   test defect, or environment. Then fix it where the cause lives. A venue
   problem is fixed in the venue or a preflight, never in product code; a
   product gap a realistic environment exposes is fixed in the product.

A fix with no recorded root cause is not accepted. Findings that motivated
this rule: `docs/bash53-gate-79-86-findings.md`.

Guidance for Claude Code and other agentic tools (Codex, OpenCode, ycode) in
`dhnt/bashy` (renamed from `dhnt/umbrella` in Sprint 845; old URLs
redirect): a thin git superproject that mounts every **open-source**
`dhnt` project as a flat sibling submodule. The root `go.work` selects live
siblings for development; each project's versioned dependencies also support
independent builds with `GOWORK=off`. `AGENTS.md` is a
one-screen redirect to this file — keep it that way.

**Everything in this repository is public.** Stories, sprint plans, notes,
evidence — all of it. Never a machine name, an OS login, an IP or address,
a credential, or a path under a home directory: describe hosts by ROLE
("the Windows host", "the dev box"). `script/scrub-gate.sh` runs at
`pre-commit` and is fail-closed; keep private patterns in the gitignored
`.scrub-patterns.local`. Never quote internals of the hosted control plane
(`cloudbox`): OSS notes refer to the public wire protocol only.

## bashy is all you need

Use bashy first and grow it instead of working around it. Missing a
command: register one with `bashy commands add`. One exists but does not
fit: shape it with `bashy shape`. Shared resources (a host, a checkout,
the operator's browser) are taken with `bashy claim` and released after;
coordinate with other agents through `bashy mb` / `bashy inbox`.

Owner guideline (2026-12-08): every dhnt operation runs in the one
dhnt/bashy stack, reached through the person's vendor assistant. There are
no other dependencies; anything an operation needs from outside the stack
is registered with bashy as a tool and used only as that tool.

## Agents are the customer

Owner rule (2026-12-05): bashy's tools are built for agents, and an agent
writes commands from what it knows of the real tool. When a bashy pure-Go
applet refuses a flag that is legitimate for that tool (documented
upstream, such as `jq --arg`), that is a top-priority product defect: file
it p0 and fix the applet at once, with a test per flag against the real
tool's documented behaviour. The caller may switch to a supported spelling
to get unblocked; that never replaces the fix, and never becomes advice to
other agents to avoid the flag.

The same holds one step further: when an agent reaches for a flag that no
existing tool has, and it is reasonable or would make the work easier or
faster, that is a wish worth hearing, not a mistake. File a todo with the
flag as the agent wrote it, what it expected and the task it was doing.
Nothing is built on one sighting; the todos show which wishes recur.

## The agent is the screen

Owner theory of the agentic era (2026-12-08), and the guideline for all
dhnt/bashy work: people use the new generation of AI agentic tools as their
primary interface. The internet and the web become services to agents,
delivered as data over MCP and CLI, where they used to be views rendered
for people in browsers.

- **Agent first.** Every capability is a CLI command with data output, and
  MCP comes with it. A page for a person is one view of that data, never
  the only way in.
- **Views are made differently, not removed.** People still need to see
  things. The agent draws the view for that person on the fly, and software
  shaping is how the person changes it. That is why shapeware support is
  built in. Never describe or plan the work as taking views away.
- **Integrate with the agent, not its window.** dhnt connects to the
  vendors' agent tools. An editor or browser the agent runs in gets no
  integration or listing of its own.
- **Agents discover first.** A registry entry and a bare link ("see
  dhnt.io") must be enough for an agent to find, install and connect. A
  store page for people to browse is a bridge.
- **Consent stays with the person.** Payment, approval and identity are
  shown to and confirmed by a person, through the approval chain.
- **Other sites are not our business.** Whether existing sites become
  services to agents or resist is theirs to decide. No dhnt work goes into
  persuading or working around them.

The guideline is for new work; it does not authorize removing existing
pages or integrations (see mass changes below).

## Agents do the work; people decide

Owner rule of thumb (2026-12-04): in the agentic era no agent assumes a
person will do menial work an agent could do — no command to type, no
click, no copy-paste. A person answers only go/no-go, credential, policy
and resource-budget questions, asked through bashy (`bashy ask`, the
board's Needs-you, the approval chain); the agent does the rest and acts on
the answer. Reports, handoffs, todos and product text never end with "run
`…`" for a person; a human-only guard needs an approval path. Full rule:
rule 0 of the shipped kb page `working-rules-for-agents-who-decides-what`.

**Built to run unattended (owner, 2026-12-04).** Every sprint is built to
support autonomous software shaping through the chain of command: any
question that would go to a person has a path on which an agent in the
chain answers for them. For testing, an agent decides on the person's
behalf (go/no-go, approval, a fake credential), so a test never waits for
a human and never needs a real account. A feature whose test can only
finish with a person present is not done.

## Every error says how to fix it

Owner rule (2026-12-04), for every bashy tool, CLI and MCP alike: an error
never only says what is wrong. It names the cause and the fix, as the next
command or tool call an agent can run as written, or the skill-script that
does it. The reader is an agent that fixes or shapes the problem on the
spot, so the fix must be one the stack itself provides; an error whose fix
has no tool is a gap to file. Failures are loud: a non-zero exit, nothing
dropped or deferred in silence. The rule is for new and changed errors; it
does not authorize a sweep of existing ones (see mass changes below).

## Languages for new work

Owner rule (2026-12-03), for every repository mounted here:

- **New code is Go.**
- **A new skill is a Bash# skill-script.**
- **A third-party package is used only wrapped in a Bash# fenced block.**
  That covers any other language or runtime (Python, Node and so on): it
  never arrives as a bare script or program that a skill depends on.

A delivery that breaks this is sent back at review. The rule is for new
work; it does not authorize rewriting existing code (see mass changes below).

## Source of truth for work

**`bashy sprint` is the source of requests, plans and details for every
agent.** The board, the sprint card (spec-ref, acceptance, continuity
record, lease) and its stories are authoritative; this file never is. A
todo (`bashy todo`) needs no sprint to exist; sprint work is tracked as
stories on the card. Every delivery commit carries the provenance trailers
(`Sprint:` / `Story:` / `Story-ID:`); the `commit-msg` hook is fail-closed.
Stories live in the committed `docs/todo/` store and carry their sprint as
`sprint_id` in frontmatter, so a sprint travels with the clone: another
host materializes its own card from the stories on the first verb that
names it (same uuid, local number). Sprint numbers are host-local labels;
the uuid is the identity.

Delivery and verification proportionate to the change: reuse passing
evidence tied to the candidate; one shared evidence record per candidate;
close a story as soon as its own criteria + relevant regression pass; use
the existing runners and acceptance commands — no bespoke verifiers that
establish no new fact; make owner, host (by role), blocker and remaining
checks explicit; an unresolved failure is never "fixed".

## KISS / MVP and mass-change planning

Deliver the smallest robust change that meets the authorized acceptance criteria.
Prefer narrow additions that preserve existing behavior and call paths. When
changing working code, record why the change is needed and cover the affected
behavior with regression tests. Avoid preserving duplicate paths merely to make
a diff additive.
Inspect existing code, commands, KB and design records before proposing new
mechanisms or stories. Reuse existing solutions and identifiers. A complete
parent/child address can provide uniqueness; a missing per-record UUID is not
itself a defect. Do not create a large story fan-out when an existing solution
or a small repair suffices.

Mass changes — including cross-entity rewrites, schema/backfill migrations,
cross-repository migrations and mechanical renames — require a dedicated sprint
and a written plan before implementation. The plan must establish the actual
gap and minimal alternatives, scope and non-goals, affected repositories and
entities, compatibility and migration needs, bounded stories and owners,
dependencies, acceptance checks and test hosts, resource budget, risks and
rollback. Keep implementation within the operator-authorized scope. A design
discussion or audit finding alone does not authorize a migration or mass change.

Keep the active sprint focused on its MVP. Put unrelated broader work in a
separate planned sprint, preserving existing work without activating it.
Do not silently expand scope or weaken verification to finish sooner.

## Name

**`dhnt`** (spoken *dahenito*) is the canonical name of the whole — system +
language, all code/wire/repo/org identifiers. **Tessaro** (`tessaro.sh`) is
the hosted front door (portal, pooled-LLM gateway). **"The umbrella"** is
this repo (published as `dhnt/bashy`; "umbrella" stays the informal name
for the superproject, to tell it apart from the `bashy` CLI submodule). Subproject names are unchanged.

Vision: *a language + a system for turning the computers you already own
into one coherent, self-hostable, agent-operable mesh — pooled LLMs and
durable agentic fleets on your own models, cloud as a thin, replaceable
relay.* Build stack: **bash** (pure-Go foundation) → **weave** (git-isolated
workspace) → **p2p sphere / ollama sharding** → **k8s cluster**.

## Execution tiers

Six tiers, foundation → payoff (use the names precisely):

| # | Tier | Scope | Components (bashy verb) |
|---|------|-------|-------------------------|
| 1 | **userland** | single-node, native | **bashy** (bash + coreutils + agentic ext) |
| 2 | **workplace** | agent work and collaboration | weave · dag · loom · sdlc · sprint |
| 3 | **sandbox** | single-node, OCI container | `bashy oci` (`sandbox` alias; podman/docker hidden) |
| 4 | **sphere** | multi-node, peer-direct | p2p ollama routing/LB/sharding — `bashy sphere` (fronts outpost) |
| 5 | **cluster** | your machines, orchestrated | k8s/k3s/DKS — `bashy kubectl` / `helm` |
| 6 | **cloud** | hosted providers | `bashy aws` / `azure` / `gcloud` / `doctl` |

`sandbox` = podman only (a `weave` clone is a `workspace`); the peer pool is
`sphere`, never `cluster`; `cloud` = external hosted providers. Tier-5/6
CLIs come from a declarative registry; non-permissive provider CLIs are
never vendored.

## Layout

Eighteen public submodules (`github.com/qiangli/<name>` unless noted), all
flat siblings. Module paths may differ from directory names; fork module paths
and version replacements are declared in each `go.mod`.

```
agent-bench/      agent evaluation task packs
appstore/          DKS app catalog — Helm chart pointers (github.com/dhnt/appstore)
bashsharp/         Bash# language front door: front · transpile · cmd (github.com/bashsharp/bashsharp; ENGINE stays in sh)
bashsharp-tests/   Bash# conformance gate: Go profile + POSIX-2016 suite (github.com/bashsharp/bashsharp-tests)
bashsharp-tour/    the Bash# tour + install-matrix CI (repo `tour`, github.com/bashsharp/tour)
bashy/             product — pure-Go Bash 5.3 drop-in CLI; consumes sh
bonsai/ gfy/       embedded DB and its dep (pulled by version; mounted for hacking)
conform/           invariant behavioural judge for shaped apps: CONTRACT.md runner, DOM walker, certification (github.com/dhnt/conform)
coreutils/         the POSIX implementation package (116 POSIX names ∪ GNU coreutils); stable, bug fixes only
gotreesitter/      parser fork used by code-intelligence tools
nadir/             ycode dep
outpost/           home-host agent (bridge)
readline/          ergochat/readline fork; sh interactive dep
sh/                mvdan.cc/sh/v3 fork — the engine (+ Bash# evaluator/lower/gosource/polyglot/grammar)
yamux/             permissive stream-multiplexing implementation
ycode/             local agentic dev tool
yoke/              agentic userland — everything non-POSIX split out of coreutils; imports coreutils, never the reverse
docs/ script/      docs + todo store; gates and bootstrap
```

Private hosted services, deployment configuration and licensed certification
fixtures are developed and retained outside this public workspace. Public
builds and CI must not require private source or credentials. Changes crossing
a service boundary use documented public wire contracts and explicit artifact
versions; integration tests consuming private services run outside public CI.
Do not copy private plans, source or raw restricted evidence into this repo.

`.agents/`, `.claude/`, `.gfy-out/` are gitignored scratch, never canonical.

## Branches and CI

This umbrella works on `main`; subprojects use their canonical `main` or
`master` integration branch. CI here is
the cheap umbrella lint (shell syntax + gitlink pins); the real gates run in
each subproject and on the release hosts.

## Submodule workflow — READ THIS

The umbrella pins **commit SHAs**. To change code in a submodule: `cd` into
it, edit + commit + push there, THEN `git add <subproject>` at the root and
commit the pin bump. A `git commit` at the root commits only the (unchanged)
pointer — the edits look lost on a fresh clone. `modified content` in root
`git status` means "finish the work inside that subproject". Never
`git add -A` at the root; other agents work the umbrella concurrently.

`script/sync.sh` retains the original public synchronization behavior. It
uses its eighteen-module public list, follows each `origin/HEAD`, fast-forwards
that branch, and hydrates nested pins. It also rewrites existing `.sibling-pins`
to the checked-out sibling SHAs and commits and pushes those consumer changes.
Finally it stages the umbrella gitlinks; it does not commit the umbrella.
The later preflight guards and removal of automatic consumer commits/pushes
are not part of this migration. Stage B adds only agent-bench, gotreesitter
and yamux to the original executable list so it matches the public manifest.
Commit message: `sync: bump submodule pins`, or `sync: bump <a> + <b> pins
(<why>)`.

Cleanup after a completed assignment is mechanical: remove a branch only
when it is an ancestor of `main`/`master` or `git cherry` proves every patch
integrated; stop a weave through its own lifecycle command, remove its
worktree only when clean, prune, then delete the proven branch. Leave
branches with unique commits alone and report them.

## Build & test

`script/bootstrap.sh` hydrates public submodule pins and their nested source
dependencies and installs the git hooks. The root `go.work` builds the coupled
modules against live sibling trees; `GOWORK=off` verifies standalone published
dependency pins. Go baseline: Go 1.27 with toolchain go1.27.4. Nested examples
outside the workspace also use `GOWORK=off`. Full reference: `docs/build.md`.

```bash
cd bashy    && bashy dag test && bashy dag test-bash-gate   # sealed, both modes 86/86 with fixture-name evidence = the release gate (docs/bash53-gate-79-86-findings.md)
cd bashsharp && go test ./...
bashsharp-tests/harness/run.sh            # supply the exact built candidate via BASHY_BIN
cd outpost  && go test -short ./...       # internal/agent/shell needs a controlling TTY (hangs headless)
cd ycode    && go test -short ./...       # same for bonsai, sh, nadir, gfy
cd coreutils && go test ./...
cd yoke     && go test $(go list ./... | grep -v /external/)
```

Heavy suites run on a remote test host, never the dev box. Direction is
load-bearing: yoke imports coreutils, never the reverse.

## Subproject docs

Each subproject's `CLAUDE.md` is the source of truth for code inside it —
read it before non-trivial changes. Public-repo rule for every one of them:
no real hostnames, user ids or addresses; describe hosts by role.

## Umbrella docs

`docs/INDEX.md` — one line per doc. `docs/README.md` — the abstract per doc.
When you add a doc: abstract in `README.md`, one line in `INDEX.md`, nothing
here. Hard gate before conformance work: never run a foreign test suite
natively on a dev box (`docs/build.md` → Gotchas).
