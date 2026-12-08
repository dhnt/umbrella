# Sprint 812 master execution plan: auto defect fixing and shaping from real use

Sprint uuid `a19a788d-766f-5484-a02a-6c3d363a4f5a` (812 is this host's local
label). Manager: claude-opus5.5, at the owner's word on 2026-12-07 ("file new
sprint and close the gap for auto defect fixing/shaping").

## Owner direction (2026-12-07)

- End-to-end tests and workflow validations use sandboxes and fake accounts.
  Real-account and human-in-the-loop checks run after go-live, and what they
  find comes back as defects.
- Live users get automatic bug feedback and automatic shaping. This is built-in
  support for every shapeware-enabled site or app, and dhnt is one.
- Automatic defect fixing and shaping moves the work of staging hypothetical use
  cases to later, when real users do real work.

## Goal

A failure that a real user hits in the dhnt product reaches dhnt's maintainers
as a redacted, deduplicated defect. It then starts the existing shaping workflow
on its own, bounded and able to be switched off. The product here is the bashy
client and the hosted hub.

## What exists (read at source on 2026-12-07)

- **The field loop (Sprint 730, report `docs/sprint-730-report.md`).** A
  runtime error in a shapeware app's console heals through the incident path.
  An issue feed (`shape-feed`, a GitHub label or a JSON file) files a todo with
  a source-derived id, then a wish. Every unattended source passes one guard:
  - the host's bound wins over `shaped.json`;
  - a wall-time bound;
  - an off switch;
  - a single decision log (`bashy shape auto off|on|status|log`);
  - verified changes activate automatically, and the owner can undo.

  A user's own shapeware apps are therefore covered. Their visitors can also
  wish through the Genie button.
- **Left out of Sprint 730 on purpose:** capturing failures from terminal runs,
  outside the console.
- **The client today:**
  - a failed verb prints a `bashy-recommend-v1` correction envelope (yoke
    `pkg/recommend`);
  - an unknown flag is recorded only to the local `~/.bashy/wishes/flags.jsonl`
    (yoke `pkg/flagwish`).

  Nothing leaves the machine.
- **The hub today.** `/report` is a content-abuse form for the public feed, not
  defect feedback. The hub has no endpoint that receives client defects, and no
  record of its own server errors as defects.
- **bashy's own repository is shapeware-enabled** (`shapeware/index.bsh`,
  surface `shape`). It is a valid target for a shaping wish.

## Gap

The dhnt product does not report its own failures from real use, and nothing
turns those failures into shaping. There are three pieces:
1. capture in the client;
2. transport to, and aggregation in, the hub;
3. a maintainer feed into the existing field loop.

## Stories

| # | Story | Repo | Size | Reuses |
|---|---|---|---|---|
| D1 | **Client capture.** Three things write one defect record each to a local outbox: a failed bashy verb (non-zero exit with its correction envelope), a panic, and a flag wish. The record is redacted: verb path, flag names, error code and class, the cause text after redaction, OS and architecture, and bashy version, with no argument values, paths, hosts, emails or tokens. A signature (verb, code, version) deduplicates repeats and counts them. Verbs: `bashy feedback ls`, `show`, `off`, `on`. Capture never changes the command's exit status or output. | yoke (`pkg/feedback`), bashy (hook where the envelope is printed) | M | `pkg/recommend`, `pkg/flagwish` |
| D2 | **Transport and hub aggregation.** The outbox drains to the user's hub at an existing network moment (inbox, update or connect), never blocking, with a retry. Wire: `POST /api/v1/feedback` (the caller's token; records only) and `GET /api/v1/admin/feedback` (maintainers: signature, count, first and last seen, sample record). Built in the fake hub (`pkg/fleet/cloudboxfake`) first. The hosted endpoint is merged to dev, verified on the gate host, and rides the release train. | yoke, hosted | M | fake hub, hub token auth |
| D3 | **Maintainer feed.** `shape-feed` gains a source `hub-feedback`. It reads the aggregated reports with a maintainer token, files one todo per signature (id derived from the signature, so a re-read creates no duplicate, with the count updated), and calls `shape wish` on the product's shapeware under the existing guard. For the product's own source repository, the run ends at a verified candidate offered to the maintainers. Auto-merge into a product branch is not part of this sprint (see decisions). | bashy (`examples/shape-feed`), yoke | S-M | Sprint 730 F2/F3 |
| D4 | **The hub as a source.** The hub's own unhandled server errors (5xx and panics in its handlers) write records with the same schema, already redacted, into the same store D2 aggregates. Hosted only, release train. | hosted | S | D2 store |
| D5 | **Proof.** A sandbox e2e with fakes on the gate host, extending `tests/field-loop-e2e`. A fake user's bashy fails a verb, which yields one redacted record (asserted free of the fixture's email, path and host). It reaches the fake hub, and a second failure raises the count, not the record total. The `hub-feedback` feed files one todo and one wish that the fake agent verifies. `bashy feedback off` stops capture. A fake hub 5xx yields a record with the same schema. field-loop-e2e and circle-chat-e2e stay green by name. | bashy tests | M | field-loop-e2e harness |

Order: D1, then D2 and D3 in parallel (both against the fake hub), then D5. D4
runs alongside D2 on the hosted side. Merge yoke first, then the bashy cascade
(every nested module), then the umbrella gitlinks.

## Decisions (made by the manager under the owner's direction; the owner may override)

- **On by default, with an off switch.** The owner asked for automatic feedback.
  Records are redacted at capture, before they are written, and the off switch
  is one verb. The first record written prints one line saying so, with the
  off command.
- **The destination is the user's own hub**, which already holds their
  account. Records go nowhere else.
- **Product repositories end at a verified candidate.** For the dhnt product's
  own source, an automatic merge to main is out of scope. The Sprint 730
  auto-activation rule stays as it is for a user's shapeware apps.

## Non-goals

- No real-account or human-in-the-loop acceptance (owner, 2026-12-07).
- No staged hypothetical scenarios beyond the one sandbox e2e. Real use drives
  later fixes.
- No hosted deploy from this sprint. Hosted changes ride the release train.
- Nothing new for a user's own shapeware apps; Sprint 730 already covers them.

## Rules

As in the umbrella CLAUDE.md: current heads, root cause before any fix, targeted
tests on the dev box, the e2e on the gate host, hosts by role, and no hosted
internals in this repository.
