---
id: 62ab257337aa
kind: task
title: 'V17: bashy share docs, ad-hoc share and approve with a known person or circle across vendors (the rod-not-fish composability demo). Example (owner 2026-12-01): in Muse, ''get the PDF files from X and show me with bashy share''. A Bash# skill-script example (examples/share-docs/, registered as a default command; the existing core verb ''bashy share'' gains a pointer, no collision) that ONLY composes existing verbs. (1) Collect from any supported source by composition, not adapters written here: Gmail attachments and Drive via bashy google (gws), a GitHub repo or release via bashy gh, a local folder, a URL; new sources = registered commands (bashy commands add). (2) Show: a small local app (published with outpost apps, gated, reachable through the person''s own satellite/console) listing each file with view (preview), verify (size, sha256, source, sender) and a Share button whose dropdown lists the person''s members and circles from relationship data. (3) Share = the owner''s explicit approval per file and recipient (ad hoc, no standing grant), delivered by the cheapest route available, per the thin-hub rule: a store-native read-only time-boxed link when the source supports it (Drive), else the host serves it time-boxed over the same LAN if the recipient is on it (mDNS), else peer-to-peer (sphere), else through the satellite (outpost apps share with that member), and the dhnt relay only last, size-capped, never stored. The recipient is notified in their own assistant or room (room post / bell) whatever vendor they use (dots, Duet, Spark, Muse). (4) Agents: the guide fence teaches the flow; the gateway reaches it through run/task today and typed tools later. Acceptance: fakes for sources, members and routes; one e2e with two members on two fake vendor clients: collect from a fake mail source, share one file to a circle, the other member''s client receives a time-boxed reference and reads it; route choice recorded. Docs: kb page in kb/defaults. Related: docs/design-agent-ui-portal.md (thin hub), Sprint 767 V6/V7 (rooms, apps).'
seq: 3419
status: done
priority: p1
labels:
    - share
    - example
    - composability
created: 2026-12-01T18:42:11.864354Z
assignee: claude-fable5.2
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T01:47:17.605808Z
closed_by: claude-opus5.5
---

## Design refinement (owner 2026-12-01): the share page is bashy Form

No new UI. The person says in one sentence what to get, from where, and whom to share with ("the PDFs from
X's mail, share with my family circle and Bob"). share-docs composes:

1. collect (bashy google / bashy gh / folder / URL) into a staging list with size, sha256, source, sender;
2. `bashy form add` an ad hoc share form: one checkbox row per document (title + view link + verify line),
   a recipients field listing the person's members and circles, `bashy form set --answer` pre-filling the
   circle and people named in the request, then `--open` it for the person;
3. `bashy form wait` for the answers: submitting the form IS the approval (Share button), exactly the files
   checked and the recipients chosen;
4. deliver each approved file to each recipient by the route ladder (store link, LAN, sphere, satellite,
   relay last), notify recipients in their room/assistant, and record what went where.

The form never shows the file bytes; view links are the same time-boxed references. Tests use fake sources
and `bashy form answer` to submit.

## Delivery (weave run #85, claude-fable5.2, 2026-12-01)

Producer: bashy `4993ce3f` on branch `s767-v17-share-docs` (pushed; based on bashy main `84271b3e`). The
umbrella pins bashy at that commit, and yoke `4f89e450` and ycode `3761b97e`, the heads bashy's `go.mod`
names (the umbrella gitlinks trailed them).

What it is: `examples/share-docs/share-docs.bsh`, one Bash# skill-script, a default command
(`bashy-defaults`), verbs `run`, `collect`, `form`, `deliver`, `status`, `expire`.

- collect: `gmail:` and `drive:` through `bashy google`, `gh:` through `bashy gh release download`,
  `folder:`, `url:`, and `cmd:NAME` for any registered command; staging list with size, sha256, source,
  sender, view link.
- form: `bashy form add` with one yes/no row per document (title, verify line, view link) and one per
  circle and eligible member (`bashy member ls`); `--to` prefills with `bashy form set --answer`; a name
  that matches nothing or several members is refused; no document is prefilled; `--open` opens the page.
- deliver: `bashy form wait`; the submitted form is the approval, used once. The member list is read again
  (stale list: nothing shared; a circle means its members now; only active mutual members), a file changed
  since staging is refused, and each file goes to each recipient by the first route that works. Every
  delivery, skipped rung with its reason, and failure is recorded; `expire` removes access after the time box.
- `bashy share` help (skill form) points to share-docs (`skills/bashy/commands/share.md`).
- kb page: `kb/defaults/pages/share-documents-with-a-person-or-circle-share-docs.md`.

Limits of this MVP (stated in the guide and the kb page):

- Routes: only `store` (a Drive read permission that expires) is a built-in composition. `lan`, `sphere`,
  `satellite` and `relay` are registered-command slots (`share-route-NAME`, contract in the guide): bashy
  has no verb yet that serves one file to one member, so writing those here would have meant new adapters.
  Until a route command is registered, only Drive-sourced files deliver. Follow-up: route rods, starting
  with the satellite one (`outpost apps add` + `outpost apps share`).
- Notification uses `bashy notify --to EMAIL`, which reaches only recipients the host can address; otherwise
  the delivery is recorded with `notified: false`. A room post (V6) plugs in through `SHARE_DOCS_NOTIFY`.
- The gateway reaches the command through run/task; no typed tool was added.

Acceptance evidence, Linux gate host lane 1, exact candidate `4993ce3f`, standalone pins (`GOWORK=off`),
fresh run, exit 0:

- `go -C examples/share-docs test -count=1 -v ./...`: PASS, 7 tests:
  `TestE2EMailToCircleAcrossVendorClients` (fake mail source, share one file with the family circle, the
  other member's client gets the reference in its room and reads the bytes; expired and other-member reads
  are refused; route `lan` recorded with `store` skipped), `TestRunOneCommand`, `TestRouteLadder` (4 cases),
  `TestApprovalIsBoundToFilesAndCurrentMembers` (6 cases), `TestToNamesOneCircleOrMemberOrIsRefused`,
  `TestSources`, `TestExpireRemovesAccess`.
- `go -C examples/defaults test -count=1 ./...`: ok (share-docs registered from the source pin).
- `go test -count=1 ./skills/...`: ok. `go test -count=1 ./internal/agentos` (whole package): ok, 529 s.

Also checked by hand on the dev box with the installed bashy: `collect`, `form --to`, `bashy form answer`,
`deliver` against the real `bashy form` (definition accepted, prefill shown, answers read back). The tests
use a fake form store, so this is the only check of the real form. Not run: any real Gmail, Drive, GitHub
or member account; the installed-binary smoke of the dev-host delivery gate (the candidate is not merged).
