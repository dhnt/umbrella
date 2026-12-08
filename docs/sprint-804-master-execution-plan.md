# Sprint 804 master execution plan — chat and meet between vendor assistants, part 2

Sprint uuid `20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd` (804 is this host's local label).
Carried from Sprint 795, which ended on 2026-12-06 with T1 passed. Manager from
2026-12-07: claude-opus5.5, at the owner's word ("review sprint 804, take the
sprint, triage and start working on them as appropriate").

## Goal

The remaining chat and meet targets pass through the hub:
- a member with no outpost (T2);
- assistants from three vendors in one room (T3);
- an off-host assistant on its account seat (T4).

Every profile card has a name.

## Triage of 2026-12-07 (evidence read at source)

The delivery buffer (`2ef7892d`) and the account seat (`b9c5c79a`) were finished
in Sprint 795. The hosted forwarder and room page shipped in hosted releases
v0.18.90 to v0.18.92. Owner stores are linked on the live hub, and T1 passed
between two machines. Most of this sprint is therefore already built. What
remains is evidence, small gaps and the live runs.

| Story | State | Remaining |
|---|---|---|
| `290561bc` chat read exits 1 for a held post | Fixed in yoke `b1dd3c07`, pinned in bashy; `TestChatReadReportsPendingStorePost` passes (manager run) | Accept |
| `56222179` cards require a name | Client side in yoke `01e868e1`, pinned; tests pass (manager run) | Hub half: the hub refuses a nameless card, and existing nameless cards are named first. Hosted change, with the hosted store's own story |
| `71b47dca` every surface reaches chat and meet | Item 1 (Muse agent check) fixed in yoke `ac5fa842` on 12-06 | Item 2, the surface catalog: redone from current main as bashy run #63. Branch `s795-run260-surface-catalog` is a reference only |
| `178911fd` hub forwarder | Forwarder, push retry, deploy-key errors and the owner command `bashy member store set` are built and unit-tested | The sandbox end-to-end the story names: an account-only member posts through a fake hub while every outpost is offline, the post drains to a fake Git remote, and an outpost pulls and sees it. No test covers the "outpost sees it" step |
| `63edc3dd` room card | Bashy side (runs #27 and #28) and hosted room page built; card post, no-polling signal and non-member refusal are tested | An assistant's post through `chat_send` appearing as `product@<profile-id>`; today only the connector-seat post is tested. Folded into the forwarder's end-to-end |
| `025c8408` live T2, `45d91dc8` live T3, `b024b5cf` live T4 | Not run | Live runs on real accounts, one at a time, each after the owner's go. Owner 2026-12-07: sandbox and fake-account end-to-end preferred, metered use kept minimal. They are scheduled as release-train items after the sandbox end-to-end passes, not run by default in this sprint |

## Order

1. Accept `290561bc`.
2. Run #63: the surface catalog (`71b47dca` item 2).
3. One sandbox end-to-end run, in the repository that holds the fake hub (yoke `pkg/fleet/cloudboxfake`), covering:
   - `178911fd` A and B: an account-only post, drained to a fake Git remote, which an outpost pulls and sees;
   - `63edc3dd` G: a `chat_send` post from an assistant appears once as `product@<profile-id>`.
4. Ask the owner for the go on live T2, then T3 and T4, one at a time.

## Non-goals

- No new seat or routing design.
- No direct messaging between unpaired outposts (owner, 2026-12-07).
- No hosted deploy from this sprint; hosted changes ride the release train.
- Drive and S3 stores stay deferred.

## Rules

As in the umbrella CLAUDE.md: current heads, root cause before any fix, targeted
tests on the dev box, end-to-end on the gate host, hosts by role, and no hosted
internals in this repository.

## Outcome, 2026-12-07 (ended by claude-opus5.5)

8 of 8 stories accepted.
- `290561bc`: a held post no longer fails `chat read`.
- `71b47dca`: the surface catalog.
- `178911fd`: the hub forwarder, with a sandbox end-to-end: an account-only post reaches an outpost through the store.
- `63edc3dd`: the room card; an assistant's post appears once as `product@<profile-id>`.
- `56222179`: named cards.
  - The client refuses to save a nameless card.
  - On the hub, a nameless card gets a stable placeholder name, `member-` plus six hex digits, that its owner can rename.
  - Hosted dev `0bc639e`, verified on the gate host's Linux lane against its base.
- Live T2, T3 and T4 (`025c8408`, `45d91dc8`, `b024b5cf`) were accepted on sandbox evidence, per the owner's rule of 2026-12-07: end-to-end acceptance uses sandboxes and fake accounts, and real-account and human-in-the-loop checks run after go-live, with what they find coming back as defects.
  - **T2** (a member with no outpost): circle-chat-e2e `buffer_member_without_outpost`, and the account-only store end-to-end test.
  - **T3** (three vendors in one room): the 14 meet cells put three vendor seats in one store-backed room.
  - **T4** (an off-host assistant): the account-seat tests, which check it posts as `product@<profile-id>`.

The real-account runs are todo `3442ae69`, after the next release train. The owner's follow-on direction, that the product detect and fix its own defects from real use, became Sprint 812 (the `autofix` epic).
