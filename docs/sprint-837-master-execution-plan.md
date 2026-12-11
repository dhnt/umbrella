# Sprint 837 master execution plan — every shipped starter works as designed

Owner request, 2026-12-10. A bashy user who starts a shipped starter, makes an
app from it, shapes it and shares it with a team must not find it broken.

## The gap

The six starters (today, artisan, professional, storefront, household, club)
work as apps. The whole designed path is proven for none of them on the
current candidate:

- `hosted-starters-e2e` covers club and professional only, on the Sprint 824
  candidate, with one member agent stub.
- The Riverside Bikes starter gate is red past the visitor row. Two p0 bugs
  sit in the shared verify and activation code (`d98c51b2`, `a6a64fe1`).
- The typical team (three people, one vendor each, a laptop and a phone,
  one team space) is proven from the laptops for one stub only, and not at
  all from the phones.

## Scope

Ten stories under four goals.

| Goal | Stories | Repo |
|---|---|---|
| G1 shaping blockers fixed | `d98c51b2` verify runs a build that is a bashy script; `a6a64fe1` first activation of a source-registered app; `1193462a` `shape wish --agent` in the delegate | yoke, bashy |
| G2 starters confirmed shipped | `72b4df94` storefront in the binary; `db0e4553` artisan | bashy |
| G3 six starters pass the designed path | `8cad8f7e` | bashy tests |
| G4 the typical team | `790c0f68` the scenario; `ee5e0fc3` parallel wishes; `b4ca2011` shaping from a phone assistant; `0ba84dee` minis catalog entry | yoke, bashy |

Non-goals: no new starter, no new verifier, no change to the membership
model, no hosted bashy, no app data on the hub. Real accounts and live vendor
apps are post go-live. The shapeware epic (Sprints 828 to 831) starts after
this sprint.

## The typical team

| Person | Role | Laptop agent | Phone assistant |
|---|---|---|---|
| A | owner: hosts the app, owns the member list, approves | Claude Code | Claude Duet |
| B | member of A's group | Codex | dots |
| C | member of A's group | agy | Gemini minis |

## Order

1. G1 first: G3 and G4 cannot pass until verify and first activation work.
   `d98c51b2` and `a6a64fe1` touch the same retained-release rule, so one
   worker takes both, in order. The rule they must keep: an untrusted
   candidate image never receives shaping authority.
2. In parallel, where no file overlaps: `0ba84dee` (catalog data), `1193462a`
   (delegate), G2 confirmation.
3. `ee5e0fc3` after G1 lands (same shape service).
4. `b4ca2011` starts with an inspection. If the smallest link needs a hosted
   change or a new wire message, the finding goes on the story and to the
   owner before any build.
5. G3 and G4 evidence runs last, once, on one frozen candidate.

## Venue and worker rules

- The dev box edits and conducts. Workers run in clean weave clones and may
  run `go vet` and `go build -o /dev/null` only. No tests, containers or VMs
  on the dev box.
- Tests and every e2e run on the gate host, on a claimed lane, with fakes.
- At most two worker runs at a time; each workspace is released once merged.
- A change under bashy `examples/` regenerates the embedded mirror in the
  same commit. A yoke change reaches bashy through the pin cascade,
  including the nested adapter modules and the source pin record.
- Every red row gets a root cause (product, test or venue) on its story
  before any fix. No skip, quarantine or re-baseline.

## Acceptance

One evidence record on the gate host for one frozen candidate as shipped: a
PASS row by name per starter for start, create, shape, share and today; the
starter gate green on its main rows with the `sh` wrapper removed; a row per
step of the team scenario, each passing or refused with the cause and the
fix. A step that stays red is named as a known limit in the release notes
and in the `form-a-team-space` page.

## Budget and risks

- Budget: two workers at a time on the dev box, one gate-host lane shared
  with the Sprint 832 release work. The release manager's runs go first.
- `b4ca2011` may need a hosted-side change. That part would be a separate
  private item on the release train, outside this sprint.
- `ee5e0fc3` changes approval, a working path. It is covered by tests for
  the clean and the conflict case, and undo is checked after a rebase.
- Rollback: each fix is its own commit and pin bump, reverted on its own.
