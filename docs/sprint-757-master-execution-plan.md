# Sprint 757 master execution plan

Sprint 757 (`3b19c509-5667-5d5b-9128-8d5b5683cc72`) consolidates the open
stories of Sprints 748, 751, 753 and 755, which are closed as superseded.
Filed 2026-11-29 in backlog. Review and rescope with the operator before start.

## Goal

The bashy defects and tooling gaps met by Sprints 743, 749, 750 and 754 are
fixed in the product with regression tests, and a one-file or multi-repo app
is shaped with shipped verbs and lint.

Non-goals: no release, no hosted deploy, no new mechanisms beyond what a story
names, no per-app fixes (the app is the test case), no change to the stories
already closed as manager causes in Sprint 753.

## Triage result

30 stories reviewed: 5 were already wontfix (Sprint 753 reconciliation), 25
were open. Of the 25: 22 moved here unchanged in identity, 2 merged into a
kept story and closed as duplicates, 1 parked off-sprint.

| Decision | Story | Reason |
|---|---|---|
| Merged into d5131dc3 | 1aeb5766 worker attribution drift (751) | same defect class as the 753 identity story; its three observations and one acceptance check were added to d5131dc3 |
| Merged into cd787181 | c16c0931 dirname of a backslash path (751) | both ask for one Windows path rule at the native boundary; one owner decision, one story |
| Parked (no sprint) | 076d2fdd G7 composition and archive spike (755, p3) | a spike with no user waiting; refile when a real composed app meets it |

Stories keep their ids and stay in the store where they were filed (bashy,
umbrella, and the private notes store for the nanopipe dogfood issues).

## Stories (22), in four tracks

Track A: shell engine and Windows (repo `sh`, some `coreutils`/`bashy`).

| # | Id | P | Story | Gate before code |
|---|---|---|---|---|
| A1 | 44c5f51f | p1 | Bash# py fences drop the environment | bug part (Windows `Path` key) now; pass-through policy needs the owner answer (Q1) |
| A2 | 697e465e | p2 | nameref array expansion flattens elements | none; reproduced on the dev box 2026-11-29 |
| A3 | 7a205199 | p2 | `env` lists unexported variables | none; reproduced on the dev box 2026-11-29 |
| A4 | a9efaa6d | p2 | bashy.exe panics on a non-zero child exit over ssh | root cause first, on the Windows host |
| A5 | cd787181 | p2 | Windows: one path rule at the native boundary | owner answer (Q2) |
| A6 | c93e242a | p3 | Windows: `bashy` not on PATH in its own login shell | root cause first; check whether it shares the `Path` key cause of A1 |

Track B: agent identity and sprint/weave tooling (repo `yoke`).

| # | Id | P | Story |
|---|---|---|---|
| B1 | 4197ef5b | p1 | weave work-preserve commit sweeps untracked out-of-scope files |
| B2 | d5131dc3 | p2 | worker runs carry their own identity; holder equals the assigned binding; mismatched trailers refused (absorbs 1aeb5766) |
| B3 | db118064 | p2 | `sprint comment` records the caller, not the conductor |
| B4 | 8245a01e | p2 | `todo add` assigns the filer, blocking the story claim |
| B5 | ccc86b14 | p2 | `weave add --from-todo` drops `--body` and `--verify` |
| B6 | a874292d | p3 | weave isolation: foreign-provenance submodule commits are foreign, not a violation |

Track C: conform and agent-session friction (repos `bashy`, `conform`, `yoke`).

| # | Id | P | Story |
|---|---|---|---|
| C1 | cebd5008 | p1 | bashy's built-in conform supports `mutate --shards` |
| C2 | 84cd0fb2 | p2 | agent hints on stderr make conform contracts flaky |
| C3 | 47152899 | p2 | todo/sprint in a fresh HOME clones source and downloads Go |
| C4 | 0a15d75d | p3 | redaction corrupts JSON keys containing `token` |

Track D: one shaping workflow (repos `sh`, `conform`, `bashy`; spec in umbrella).

| # | Id | P | Story | Gate before code |
|---|---|---|---|---|
| D1 | 1493782b | p1 | G1: gomod fence verbs: download, print module directory | none |
| D2 | f7879d51 | p2 | G2: features and contract as built-in text fences | none |
| D3 | af10034a | p2 | G3: lint that a release uses pinned sources only | none |
| D4 | c51f8860 | p2 | G4: ship the one-file expander and acceptance checker | owner answer (Q3) |
| D5 | 8731154c | p2 | G5: one build route for a module version with replace lines | none |
| D6 | b6b48398 | p2 | G6: candidates across repositories (spec 4.3c) | four owner answers (Q4); no code before them |

## Code inspected (2026-11-29, umbrella at fe9abcd1b)

- A1: `sh/polyglot/environment.go` `launchEnvironment` keeps only
  `PYTHONNOUSERSITE`, `PYTHONPATH`, and `PATH`, `VIRTUAL_ENV`, `CONDA_PREFIX`
  by exact key, so a Windows `Path` key is missed. Confirms the recorded cause.
- A2, A3: both repros still fail on the installed build (345f01d).
- C1: bashy `go.mod` pins conform `e85d16bd733d`; conform `cli/mutate.go`
  has `--shards`; the installed build's `conform mutate --help` does not list
  it. First step is to check a current build; the story may reduce to a
  staleness guard, with no code change to conform.
- C3: related open todo cbce9995 (bashy chat on a fresh cache) is the same
  class (an embedded adapter needs Go source). Check for one shared cause
  before fixing; do not pull that todo into the sprint without it.
- B2, B3, B6: code locations recorded on the stories (yoke `pkg/weave`).
- Others: story text only; the assigned worker records "Code inspected" on
  the story before its first commit.

## Owner decisions needed

These block four stories, not the sprint. Everything else starts without them.

- Q1 (A1): should a foreign fence inherit the exported environment like any
  child process, or stay isolated with a documented way to pass variables?
- Q2 (A5): on Windows, which path spelling crosses to native programs, and
  is backslash a separator in `dirname`, `basename` and `$0`?
- Q3 (D4): is the one-file expander a verb, a registered command, or does it
  stay an example?
- Q4 (D6): the four open questions in spec 4.3c.

The engine is at a frozen baseline with bug fixes only. A2, A3, A4 and the
`Path` part of A1 are Bash-compatibility or crash fixes and go in as separate
small commits. The policy part of A1, A5 and D1/D2 (new fence verbs and fence
types) change engine behaviour: confirm at the review that they are in scope.

## Order

Step 0, before any story: fetch, `bashy mod drift`, bump touched pins to
heads, build and unit tests on the gate host; `bashy weave list`,
`bashy claim list`, `bashy inbox`; announce on `bashy mb`.

1. Wave 1 (parallel, no decision needed, one lane per repo to avoid
   collisions): yoke B1 then B4, B5; sh A2 then A3; bashy/conform C1 then C2;
   sh D1.
2. Wave 2: yoke B2 then B3 (same identity code, in sequence), B6; sh A1
   `Path` fix, D2; conform D3; bashy D5; Windows host A4 root cause.
3. Wave 3: decision-gated work as answers arrive: A1 policy, A5, D4, D6;
   then A6, C3, C4.
4. Close: one pin bump per merge batch (producer pushed first:
   sh and conform, then yoke, then bashy, then umbrella gitlinks), then one
   final run of the long suites on integrated main.

Stories are sized for one worker session under 30 minutes of agent time where
possible; A5 and D6 are split by the conductor only after the owner answer.

## Verification

- Per story: its own unit test plus the named regression in its repo, on the
  branch. No long suites per story.
- Engine stories (track A, D1, D2): the fix is compared with Bash 5.3 output
  for the repro; Windows stories are verified on the Windows test host with
  native bashy.exe.
- Once, on integrated main, on the gate host in the official image:
  `bashy dag test` and `bashy dag test-bash-gate` (both modes, compared by
  fixture name), `go test -short ./...` in sh and yoke, `go test ./...` in
  conform, and the one-file self-test in bashy `examples/shapeware/one-file`.
- A previously green test that turns red is investigated by name, venue and
  bisect before any fix, and the cause is recorded on the story.

## Hosts, owners, budget

- Conductor: unclaimed. Workers: assigned per vendor strength at start.
- Gate host for builds and suites; Windows test host for A1, A4, A5, A6.
  Both are claimed with `bashy claim` and released after. Nothing heavy on
  the dev box.
- No paid services, no hosted change, no release.

## Risks and rollback

- Engine changes can move the 86/86 gate: each is its own commit, so a
  regression is reverted alone.
- Identity changes (B2, B3) touch every worker run: the logged override
  stays, and behaviour outside a run workspace is unchanged.
- The sprint has two themes. If the review wants a smaller box, track D
  splits off cleanly as its own sprint; no story crosses the tracks.
