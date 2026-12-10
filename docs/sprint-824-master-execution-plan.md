# Sprint 824 master execution plan: starter apps aligned with the dhnt UX model

Audit and matrix: [starter-apps-ux-alignment.md](starter-apps-ux-alignment.md). Owner decisions (2026-12-10): audit plus a fix sprint; on-the-fly views reuse the desk viewer; this session conducts and works the stories itself, club first as the reference.

## Deliverables

### D0: Alignment matrix (doc)
- Write `docs/starter-apps-ux-alignment.md`: a table of each app against each principle, marked pass or gap with the file evidence, plus the gap list above.
- Add the abstract to `docs/README.md` and one line to `docs/INDEX.md`.
- Open the sprint with `bashy sprint` and one story per item below. Commits carry the `Sprint:` / `Story:` / `Story-ID:` trailers.

### S1: A contract for each starter (gap 1)
- Add `spec/CONTRACT.md` to artisan, professional, storefront, household and club, in the conform format (`### F-NN` console blocks with `--json` output).
- Cover each verb in `<app>.bsh`, the facet refusals, `/<app>.json` and `/today.json`.
- Add `base_contract: spec/CONTRACT.md` to each `starter.yaml`, following `bashy/tests/starter-gate-e2e` (riverside-bikes).
- Write club first as the reference, then copy its pattern to the other four.
- Each contract must pass `conform spec check` and `conform run --fresh-home`.

### S2: A verb for every operation (gap 2)
- Each REST CRUD kind that has no verb gets an `update` / `remove` verb in `<app>.bsh` that calls the existing `/api/{kind}` routes. Use the same `--json` and `--id` idempotency as artisan `update` and club `add/update/remove`.
- Specifically: storefront update for catalog and bookings; professional brief/profile edit; and update verbs in the remaining apps where they are missing.
- Add a `cli_test.go` case and a contract `F-NN` for each new verb.

### S3: Household parity (gap 3)
- Add `agent.go` serving `/household.json` (`dhnt.household/v1`), modelled on club's `agent.go`.
- Add `visitor_options` and the `options` verb.
- Fix the fallback of the dormant `sitter` facet to `member`. Before applying it, confirm against `facets_test.go` and `docs/plan-one-app-every-facet.md` (D3) that the current behaviour is not intended.
- Add tests in `facets_test.go` and `main_test.go`.

### S4: Declare the producer/consumer perspective (gap 4)
This is the smallest data-first change.
- Add a top-level `"perspective"` map to `facets.json`, for example `{"producer":["owner",…], "consumer":["member","visitor"]}`.
- Have `/<app>.json` echo the caller's facet and perspective, so an agent sees which side it is acting on.
- Reuse the facet resolution in each app's `facets.go`; add no new mechanism.
- Use the terms defined in `docs/design-agent-identity-chain-taas.md` and `bashy/docs/commands-utils-tools.md`.

### S5: On-the-fly view through the desk viewer (gap 5)
- `bashy/examples/show-app/show-app.bsh` keeps its current order:
  1. `today` goes to `bashy today`;
  2. an app with a page goes to `app show`.
- New fallback for an app with no page, or when the caller asks with `--view TEMPLATE`: run the app's `--json` verb or `/<app>.json` through the desk viewer (`bashy/examples/desk/viewer/viewer.bsh`). The viewer checks the data, applies a `text/template`, renders the page and needs no hand-written HTML.
- Ship one default list/detail template per starter as data, so the person can shape the template.
- This is not the generic "views.json presenters" engine closed in `c0753c515485`: it reuses the viewer that already exists.

### S7: Circle collaboration through the chain of command (gap 7)
Reuse what exists; build no new messaging or approval system.
1. **Check at source first.**
   - Trace a request from club `join`, artisan `request` and professional `book` to where it ends up.
   - Read `docs/design-team-chain-of-command.md`, kb `team-chain-and-templates.md` and `today/runner/engine.bsh`'s handling of `answer` and `--ref`.
   - Record which links already work in the D0 matrix.
2. **Inbound to the producer.**
   - A request that needs an owner decision (confirm or decline, admit a member) becomes an item for `today answer` that carries `--ref owner:ID`.
   - It goes through the existing approval path (`bashy approve request` toward the app owner's chain), so the owner's agent sees it.
   - It is not just a row to read.
3. **Delegate.**
   - In `facets.json`, a role facet (organizer, sitter, staff) may name a `delegate` chain link: `bashy team chain --from ROLE`.
   - The owner's agent hands the decision to that link.
   - Anything that link cannot decide (over budget, against policy) is escalated up the chain to the owner. Owners answer only go/no-go, credential, policy and budget questions.
4. **Consumer to producer across circles.**
   - A consumer's agent reaches the producer's agent through the documented chat route (outpost gateway) with `--ref owner:ID`.
   - The receipt (`dhnt.order/v1`) records the thread, so both sides' `today` show it.
5. **Tests.**
   - Sandbox e2e with fake owners and an agent answering for the owner (no live person): visitor request → owner agent → delegated to member role → escalated → answered → the receipt updates on the consumer side.
   - Add a contract `F-NN` for each step in club, the reference app, and in one other starter.
6. **Scope guard.** If check 1 shows the chain or approval route cannot address an app owner today, stop. Report the gap as a todo and get approval before building anything (mass-change rule).

### S6: New apps inherit all of this (gaps 6–7)
- Also add a starter-bar item: owner decisions go through the chain of command, and roles can be delegated to.
- Update `bashy/kb/defaults/pages/create-a-shapeable-app-from-a-brief.md`:
  - add three starter-bar items: a contract, a verb for every operation, and the perspective map;
  - say that a view comes free through `show-app --view`;
  - give the route-B steps for copying `spec/CONTRACT.md` and renaming it.
- Check the result end to end: build one new app from a short brief (for example a "tutor" from professional) on the gate host. It must pass its contract, appear in `today`, and render with `show-app --view`.
- Delete the throwaway app afterwards.

## Critical files
- `bashy/examples/{artisan,professional,storefront,household,club}/`: `<app>.bsh`, `starter.yaml`, `cmd/server/{facets.json,facets.go,agent.go,main.go,*_test.go}`, new `spec/CONTRACT.md`
- `bashy/internal/agentos/adapterembed/layout/layout.go` (`starterFiles`: embed the new `spec/CONTRACT.md` and templates)
- `bashy/examples/show-app/show-app.bsh`, `bashy/examples/desk/viewer/viewer.bsh`
- `bashy/kb/defaults/pages/create-a-shapeable-app-from-a-brief.md`
- `bashy/examples/defaults/bashy_defaults_test.go` (install still works)
- Docs: `docs/starter-apps-ux-alignment.md`, `docs/README.md`, `docs/INDEX.md`

## Out of scope
- Onboarding through "see dhnt.io": already specified by Sprint 819; MCP Registry submission waits for Sprint 820.
- Restructuring `today`: it combines the other apps' rows and is documented as the exception.
- New starters.
- Hosted deploys: changes go out with the next release train.

## Process (per CLAUDE.md)
- Start on current heads: fetch, `bashy mod drift`, `bashy mod sync`; check `bashy claim list` and `bashy weave list`; announce with `bashy mb`.
- Bump pins after each bashy push, committing with a pathspec.

## Verification
- Run on the gate host (never the dev box), for each starter:
  - `cd bashy/examples/<app> && bashy dag -f spec/dag.md test` (Go and CLI tests);
  - `conform spec check bashy/examples/<app>/spec`;
  - `conform run bashy/examples/<app>/spec/CONTRACT.md --fresh-home`.
- `go test ./examples/defaults/...` in bashy: install embedding is intact.
- `bashy show-app club --view list` renders through the viewer; `bashy show-app today` is unchanged.
- The S6 new-app-from-brief run passes its own contract.
- The S7 sandbox e2e passes: request → delegate → escalate → answer → receipt, with the answering agent standing in for the person.
- Report the result of each story, with the evidence, on its sprint card.

### S8: Rod not fish, dhnt sentences, third parties per tier (gap 8)
Owner note (2026-12-10): bashy is not a closed system. People are spoken to
in dhnt-lang, and third parties are reached through Bash# skill-scripts on
each tier. Keep it small, with samples rather than features:
- **Extend.** Each starter README gains a short "Add a verb" section: register
  a skill-script with `bashy commands add`, shape it with `bashy shape`, and
  keep it as data in the app. Use the existing registry; add no new mechanism.
- **dhnt sentences.**
  - A person-facing question from a starter (S7's owner decision) uses the P
    question forms (`bashy approve request`).
  - Owner verbs that people say often are proposed as sentence candidates
    through the official list's process.
  - No local word list is invented.
- **Third party, one sample per tier, as Bash# fenced blocks.**
  - Ship one runnable sample: club `announcement add --notify` sends through
    an outside mail or chat tool. That tool is registered with bashy and
    called from a Bash# fence, and the sandbox e2e uses a fake.
  - A kb section maps the same pattern to the other tiers by naming the
    existing bashy verbs: userland `commands add`, workplace `weave` and
    `sprint`, sandbox `oci`, sphere `sphere`, cluster `kubectl` and `helm`,
    cloud `aws`, `gcloud` and `azure`.
- **Accept.**
  - `conform` covers the sample with a fake tool.
  - The kb recipe (S6) links to the section.
  - No third-party package is called outside a Bash# fence.
- **Go for services; `go.mod` pins everything** (owner note 2026-12-10). The
  sample's server stays Go. Any non-Go package the fence uses is pinned by
  the app's `go.mod`/`go.sum`, the version management Bash# requires. Accept
  only when `GOWORK=off go mod verify` passes in the app folder and the fence
  resolves through that `go.mod`.

### S9: `bashy shape lint DIR`, a quick static conformance check (owner question 2026-12-10)
No lint exists today. `bashy conform spec check` covers only the spec folder,
and `bashy shape verify` judges a candidate after a wish. Add a Bash#
skill-script, registered as the `shape lint` verb (new skill = Bash#; rod not
fish). It starts no server and finishes in seconds.
- **Spec.** Runs `bashy conform spec check DIR/spec`.
- **Starter-bar files are present and valid:** `facets.json` (owner, member
  and visitor facets; the perspective map once S4 lands), `shaped.json`
  (`data: app`), `starter.yaml` (`base_contract`), and `go.mod` with
  `go.sum` when it has requirements.
- **Every REST kind has its verbs:** each kind in `facets.json` has a `list`
  verb and the update and remove verbs that its owner rights allow, read from
  the skill-script's usage line.
- **Routes:** the Go source serves `/<app>.json` and `/today.json`.
- **Third parties:** no third-party runtime is called outside a Bash# fence.
- **Every finding says how to fix it,** as the next command, per the
  errors-say-how-to-fix rule.
- **Output:** text, or `--json` for agents.
- **Accept:**
  - the five starters lint clean;
  - a seeded defect is caught for each rule (missing verb, missing route,
    closed objects not declared);
  - the S6 kb recipe runs lint before `conform run`.

### S11: Hosted starters across vendors, end to end (owner request 2026-12-10)
Design (2026-12-10). New code is Go: `bashy/tests/hosted-starters-e2e`, a Go
test driver that follows the mechanics of `tests/group-shaping-e2e` and
`tests/taas-e2e` (Python, kept as references). It runs in one disposable
container via `bashy oci`, with networking off, on the gate host only.
- **Owner host.** The real outpost and bashy console host the club and
  professional starters (`bashy APP install`, data:app). A fake satellite
  serves the host grant copy for owner O and members M1 and M2
  (`@example.invalid`). The console decisions bridge is on.
- **Viewer: a browser-based vendor assistant** (the Duet or Dots shape), as
  a stub MCP client through the front with O's synthetic identity:
  - `today` shows the app rows;
  - `show-app club --view` renders the agent document;
  - a visitor booking on professional raises an owner decision, which the
    stub answers through `approve` as O's delegate; the record is confirmed.
- **Member on a second door** (its own BASHY_HOME, acting as M1's outpost),
  with another vendor's stub agent (a `codex` stub, while the viewer is a
  `claude` stub):
  - M1 sends `shape_wish` for club (add a field);
  - the owner's chain approves under the owner rule;
  - the club contract still passes on the promoted revision;
  - M2, outside the group, is refused.
- **Feedback.** M1 runs `bashy club report`; it lands in the owner's app
  issue list; a recurrence after the owner closes it reopens it (L1).
- **Accept.** Every check passes in minutes, with fakes for accounts and
  model calls; no live human, no real account.
