---
id: af3cc45421c9
kind: feature
title: 'R8: site-support relays a visitor''s request to the admin through the circle store'
seq: 3686
status: done
priority: p1
created: 2026-12-05T13:07:30.552793Z
assignee: codex-gpt5.6-sol
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T15:18:12.999225Z
closed_by: claude-opus5.5
---

Owner design 2026-12-05 (via the director): a visitor's request reaches the admin through a public-facing relay role in the chain of command. Build exactly this, nothing else.

1. Role: `site-support`, a custom role under the steward (`bashy team add site-support --reports-to steward`, host scope), held by the site's own serving agent. Plain code, no model call. It only relays: no authority to shape, approve or answer.
2. One new public site MCP tool, `site_request` (bashy `internal/agentos/mcp_site.go`), the only non-read tool admitted to anonymous callers; one box in the Shape panel (bashy `examples/shaping/website/template/public/shaping.js`) that calls it. The existing `shape_wish` rules are unchanged.
3. The relay writes ONE message into the circle's room in the private store (the shipped circle chat path, the same post the starter gate's admin makes), addressed to the circle's admin(s) (members admitted by the app's `edit` scope). Authored by the site-support holder, never as the visitor or the admin. The visitor is recorded as data: an opaque visitor reference (no personal detail beyond what they typed), the page it came from, a request reference, and the visitor's words quoted as data; nothing in the text is interpreted or executed.
4. Fail-closed, bounded: registered as an inbound channel at the Sprint 788 inbound gate; a size cap on the text; rate limits per visitor and overall with safe defaults and no configuration needed; a refusal tells the visitor what happened and, for a limit, when to try again.
5. No site-support seated, or no admin in the circle: the visitor gets a plain refusal ("this site is not taking requests right now"); the cause and the fix (seat site-support / add an admin) are logged for the owner. No routing up the chain.
6. Stop and report if this needs a change to the chain of command, the approval code or identity resolution.

Tests: unit tests for the relay (one message, correct author, visitor as data), the limits (size, per-visitor, overall, retry-after), the refusals (no seat, no admin, gate refusal), and that anonymous still cannot call any shape tool. The four-person starter-gate row (fake visitor) is the manager's follow-up. Before landing, a different vendor's agent reads the final code with one question: can a visitor cause anything other than one bounded, stored, data-only message to the admin? Dev box: no agentos e2e tests except with HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d).

## Director's simplification, 2026-12-05 (resume on this basis)

- No 788 gate (not implemented): `site_request` does its own bounded checks in
  one place (size cap, per-visitor and overall rate limits, safe defaults,
  text stored as quoted data, never interpreted). Note: move behind the 788
  gate when it exists.
- Authorship: use shipped contact chat as it is. The relayed message goes from
  the site owner's seat to the admin (the owner's contact), authored the way
  contact chat authors today; its body states it is relayed by site-support
  on behalf of a visitor, with the visitor's reference and words as data. Do
  not change who a chat message is authored by.
- `site-support` is still added under the steward as the named holder of the
  duty; for now it authors through the owner's seat. Authoring as its own
  identity is a follow-up tied to the private identity question.
- Everything else as approved: one public tool, one panel box, refusal when
  the role is not seated or there is no admin, tests, the independent read.

## Owner's simplification, 2026-12-05 (replaces the role design for this cut)

Post the visitor's question directly to the admin. No site-support role, no
designated agent, no relay code on the admin's outpost in this cut.

- One public site MCP call (`site_request`) with one box in the panel: takes a
  visitor's question and posts it as ONE message to the admin through the
  circle's existing contact chat and private store, sent from the seat that
  serves the site to the admin as its contact (contact chat authors as it does
  today), the body saying it is a visitor's question, with the visitor's
  opaque reference, the page, and the visitor's words as quoted data.
- Bounds (public entry): size cap; rate limits per visitor and overall; text
  stored as data, never interpreted; safe defaults with no configuration; a
  plain refusal when the circle has no admin (cause and fix logged for the
  owner); a limit refusal says when to try again. Not behind the Sprint 788
  gate (not implemented); move it there when that exists.
- Tests for the post, the limits and the refusals; the gate's four-person row
  uses it (manager); the independent read by a different vendor's agent with
  the one question stays.
- Follow-up (Sprint 795 plan, not built now): site-support as a role under the
  steward on the admin's outpost, the designated reader and later answerer of
  visitors' questions.

## Send-back 1, 2026-12-05: independent read found a blocker; deliver into a room no director reads

The independent read (different vendor) answered "no": the relay went through
the owner's contact chat, and on the admin's host a director with dispatch on
starts its harness from a contact peer's message (`director.go` 816, 872),
with full authority by default. A sentence in the body is not a boundary.

Director's ruling: the boundary holds by construction; a visitor's text never
enters a channel any director reads.

1. FIRST, verify from the code and a unit test, before changing delivery:
   does the product ship a multi-member circle room that is NOT a contact chat,
   travels between hosts through the circle's store (as Sprint 789 made rooms
   do), and shows in the admin's `bashy inbox` or `meet read`? If yes: post the
   visitor's question there (one dedicated room for visitor questions; members
   the serving seat and the admin; no agent participants; the post addresses
   only the admin). If no, or the admin would not see it: STOP and report.
   Manager's reading of the code: the director walks only contact chats; the
   steward supervisor reads its bus seat inbox, the board and sphere contacts;
   only relay DMs spawn automatically; room dispatch needs an explicit
   `meet dispatch` and wakes only addressed agent participants.
2. Pin the boundary from the director's side: a test in yoke `pkg/meet`
   named for why it exists (a visitor-room message starts nothing): a message
   in that room, from any speaker, with dispatch on, starts no harness. No
   behaviour change in the director.
3. Should-fix: `site_request` calls the read-tier check (`allowRead`) like the
   other site tools; a server-side visitor key (from the site caller, not the
   caller-chosen reference) drives the per-visitor limit and the attribution;
   the caller's chosen reference appears only as the visitor's own words;
   the size check (whole body) runs before the quota is taken.
4. Keep the "quoted data" wording in the body but never count it as a
   safeguard in notes or comments.
Then the independent read repeats on the fixed code with the same question.
   Where to look first (director, who conducted Sprint 789): the hub-storage
   transport is built on the shared meet room seam in yoke, `meet.RelayShared`
   and `meet.DeliverShared`, one file per message under
   `rooms/<room>/msg/<id>.json` through `pkg/feed/gitstore`. Contact chat is
   layered on that. Questions: can a room whose only members are the serving
   seat and the admin be opened and posted to from the site's call, and does
   the post show for the admin on the admin's host. The two room rules (no
   agent participants; the post addresses only the admin, a person) go into
   the pinning test.
