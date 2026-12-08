---
id: 56222179823d
kind: task
title: 'Profile cards require a name (owner decision): a nameless card cannot be reached by chat send'
seq: 3787
status: done
priority: p1
created: 2026-12-07T01:00:46.795655Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T06:30:45.747196Z
closed_by: claude-opus5.5
---

Owner 12-06: make name required. Found in Sprint 795 T1: the client's partner card had no name, so the contractor's contacts list showed only the profile id and chat send refuses a UUID as a recipient. Scope: the hub refuses to create or save a circle or public card without a name, with an error naming the fix (bashy profile card set --circle C name=NAME); profile card set and the contact chat path report a nameless card the same way; existing nameless cards get a name before the rule is enforced (count them first; a few are expected). Workaround used in T1: name set on the card by hand.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Reprioritised to p1; it had no priority. Serves requirements 2 (identity) and 3 (reach): a member who cannot be named cannot be reached, which is what stopped a send in Sprint 795 T1. No scope change. The error text for a nameless card should keep naming the fix as written here.

## Client side built on 2026-12-07

yoke `01e868e1` (a codex worker; read and merged by the manager), pinned in bashy main. `bashy profile card set` refuses to save a circle or public card whose resulting name is empty, before any request is sent, and names the fix. A contact whose card has no name is reported as unaddressable in the contacts listing and on `chat send`, with the command its owner must run; no name is invented and the profile id is not used as one. The contacts listing prints a count of nameless cards. Tests: `TestCardSetRequiresResultingName`, `TestChatSendAndListNamelessContact`.

Still open: the hub refusing a nameless card, and naming the existing nameless cards before that rule is enforced. Both are on the hosted side, outside this workspace.

## Hub half: plan for the release train, 2026-12-07 (Sprint 804 manager)

Read at source in the hosted service (validation of a profile card on save). It is not built in this sprint, for two reasons:

1. **The hub checks the whole profile on every save.** Requiring a name there would also refuse an owner who still has an old nameless card from editing any other card. The refusal must apply only to the cards that save changes, with the same cause-and-fix text the client already gives (`bashy profile card set --circle C name=NAME` / `--public`).
2. **Existing nameless cards on the live hub must be named first**, or their contacts stay unreachable once the rule holds. That is real users' data, and how they get named needs the owner's decision. The options are: their owners are asked through the product, using the client's existing "unaddressable contact" report; or the hub fills a placeholder; or the rule is announced and waits a release.

Ships with the release train after that decision, together with 803 T2's hosted route (`/teamspace/<owner-profile-id>/<group>` and group-keyed card entries, which the same save path must admit as `group:<name>`).

## Hub half built, 2026-12-07 (owner decision: random name, rename supported)

Owner 2026-12-07: "random name but rename support". The hosted change is merged to the hosted repository's dev branch. It names a nameless circle, group or public card with a placeholder of the form `member-` followed by six hex digits. The placeholder is derived from the profile id and the card key, so it is the same on every read and write and needs no backfill. The owner-only card is left alone. Renaming uses the existing `bashy profile card set --circle C name=NAME` (or `--public`). Saving a nameless card is not refused; it is named instead, so no existing owner is blocked. Hosted tests: a new placeholder test, plus two updated expectations where a nameless card used to be served without a name. The rest of the hosted server, handlers and api packages fail only on the same tests that fail at the base commit in the same container (route goldens and source-reading checks), by name. It ships with the next release train; verification on the live site is a train item.

## Verified on the gate host, 2026-12-07 (manager)

The hosted dev change `0bc639e` was tested on the gate host's Linux lane against its base `eef8eb3`: the api, server and handlers packages at both commits, natively, same venue.
- `api` and `server` are **ok at both**, including the new placeholder-name test and the updated parity expectations.
- `handlers` fails the same three tests at both, by name: TestFeedComposeSignJS_CrossCheck, TestFeedGroupCrypt_CrossCheck and TestFeedViewerJS_CrossCheck.
  - Cause: the lane's Node has no WebCrypto global (`crypto is not defined`). A venue issue, present before this change, unrelated.

Accepted with Sprint 804. It goes live with the next hosted release train; the live check on real accounts is in todo 3442ae69 (after go-live).
