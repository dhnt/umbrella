# Sprint 782 master execution plan — social parity

Filed 2026-12-03 in backlog. Not started: it starts after the Sprint 779
release freeze ends. Epic: social-layer (follows Sprint 777).

## Goal

A person's agent can do every niwota.info operation through the bashy CLI or
a typed bashy MCP tool, with one owner approval for write access and no manual
web step. The niwota.info root answers with a landing page.

## The gap

Owner rule (2026-12-03): bashy is for agents. Every niwota.info and social
feature has one-way parity: bashy supports every operation through the CLI or
MCP so the person's agent does it. No operation may exist only on the web.

The failed live test behind the rule: acting as the owner's agent on a paired
machine, the agent could read the owner's profile, but
`bashy profile visibility public` was refused with `insufficient_scope`
(`profile:write` required). The agent could not obtain that scope, because a
token can only mint a subset of what it holds, and the only way to get
`profile:write` was to create a token by hand on the web console.

Inventory of 2026-12-03 (code read at bashy and yoke main and the hosted dev
branch; public contract in `design-contact-card.md` and `design-sphere-chat.md`):

| Operation | CLI verb | Typed MCP tool | Gap |
|---|---|---|---|
| Show own profile, all cards | `profile show` | `profile_show` returns the public card only | Full read for the owner by MCP |
| Look up someone's card | `profile show ID` | `profile_show` | none |
| Set visibility | `profile visibility LEVEL` | none | MCP tool; write access |
| Set or edit a card | `profile set`, `profile card set` | none | MCP tool; write access; no verb removes a card |
| Set the embed address | `profile embed URL` | none | MCP tool; write access |
| Agent reach routes | `profile card agent add`, `rm` | none | MCP tool; write access |
| List contacts | `contacts list`, `export` | `contacts_list` | none |
| Follow | `contacts add` | none | MCP tool |
| Unfollow | none | none | Both |
| Sync contacts | `contacts sync` | none | MCP tool; one read route does not accept a paired machine's token |
| Reach a contact | `contacts reach` | `contacts_reach` (gated) | none: one implementation already |
| Chat send, read, list | `sphere chat ...` | none on bashy | MCP tool |
| Obtain write access | `token create` (subset only) | none | The core gap: web-only today |

Two more findings:

- `bashy profile` and `bashy contacts` resolve their connection differently.
  The profile verb does not use the paired machine's token at all, so on a
  normal paired machine it fails before any permission check.
- The sandbox fake of the hosted service differs from the real one on profile
  reads and has no chat ticket route, so a sandbox run cannot yet stand in for
  the journey.

## Smallest change

Reuse what exists. The typed tool table in `yoke/pkg/atlas` already binds one
MCP tool to exactly one CLI argv and is guarded by tests; the social tools
join that table, so there is one implementation behind both doors. Approval
reuses `bashy approve` with a digest-bound request, as the apps and toolbox
skill-scripts do. The scoped token is kept with `bashy secret`. No new
registry, no second client.

Rejected: putting `profile:write` on every pairing token (owner ruling: not
by default); a web consent page as the only path (breaks the rule); a typed
MCP tool written beside each verb by hand (two implementations).

## Stories

| # | Story | Where | Depends on | Acceptance |
|---|---|---|---|---|
| S1 | Scope request and one owner approval: wire contract, then both ends. The agent asks for a named scope; the owner approves once through `bashy approve` (risk: access); the machine receives a token limited to that scope and keeps it in the vault; nothing is granted by default | docs, yoke, hosted | none | Contract section in `design-contact-card.md`; unit tests with the sandbox fake: pending until approved, denied stays denied, a changed request asks again, the token never appears in output or logs |
| S2 | One connection for the social verbs: `profile` uses the same ladder as `contacts` (paired machine first), picks the scoped token for a write, and on `insufficient_scope` raises the S1 request and retries once after approval | yoke | S1 | Tests: a paired machine reads without flags; a write without the scope ends in a pending approval, not an error; after approval the retry succeeds |
| S3 | Typed social tools from the one table: full own-profile read, visibility, card set, embed, agent add and remove, follow, unfollow, sync, chat send, read and list; writes gated like `contacts_reach` | yoke, bashy | S2 | The table test lists every tool against its argv; each tool returns what its verb returns; a write is gated before approval |
| S4 | Missing verbs: unfollow, and removing a card | yoke | none | Tests for both; `--dry-run` on each |
| S5 | Reads that a paired machine needs: contact sync and the chat ticket work with the machine's own token or through an S1 request; the sandbox fake matches the real service on profile reads and gains the chat ticket route | hosted, yoke | S1 | Contract tests for the fake; `contacts sync` and `sphere chat send` pass in the sandbox on a paired-machine token |
| S6 | Parity guard: one data file lists every social operation with its verb and its tool; a test fails when an operation lacks either; the hosted side adds its own guard over its route list in its own store | yoke, bashy, hosted | S3, S4 | The guard passes; removing a row's tool makes it fail |
| S7 | Sandbox journey, twice: by CLI and by MCP: request write access, approve, set visibility, set a card, set the embed address, add an agent route, follow, sync, reach, chat (story `c37e3e8b040f`) | bashy tests, gate host | S1 to S6 | Both routes pass with fixture names recorded |
| S8 | niwota.info landing page at the root (story `40fd62339405`): existing dhnt mark, the dhnt.io page family, no web-only operation | hosted | none | As written in the story |
| S9 | Owner-shapeable profile pages (story `60e1fbfb9acf`, p1; owner 2026-12-03: "relatively simple and yet could demo shapeware"). MVP: the owner's own agent shapes their niwota.info page with one wish, one candidate, a preview, approve, live; undo returns to the previous approved version. The page is one self-contained static page (HTML and CSS, no scripts) built from the public card fields. The hub stores only a reference (address and digest) to the approved page on the owner's machine or storage; the page is sandboxed inside the niwota header and footer; private and unknown ids stay the identical not-found page; when the owner's machine is offline the default page is served. From a paired machine with `bashy shape`, or from a vendor assistant on the shaping profile | hosted, bashy | S1, S8 | As written in the story, with CLI and MCP parity under the S6 guard, and a short scripted demo in the delivery note: the wish text, before and after screenshots, the commands or assistant prompts. Claim only what ships |
| S10 | Shape per audience (story `08e85cbf6614`, p1, owner 2026-12-03: member and private pages too; a business needs the same to address different sectors, regions and consumer groups). Extends S9: one shaped variant per circle, plus a private draft page only the owner sees. The agent previews "as that audience" before the owner approves. The demo uses a business framing: a sector, a region and a consumer-group variant | hosted, bashy | S9 | As written in the story. Safety, each asserted by a test: a viewer gets only their own circle's variant, otherwise the public page or the identical not-found page; never another circle's variant and never the private draft; no shared caching between audiences; the hub holds one digest-pinned reference per variant and no content |

S9 needs only the owner-approval path from S1 and the page chrome from S8. It
does not wait for the journey legs in S2 to S7. S10 follows S9's MVP in the
same sprint; if the box runs out, S10 is the story that moves to a follow-on.

After the sprint, on the next hosted release train and not sprint acceptance:
the owner's agent publishes the owner's card on niwota.info.

## Non-goals

Follow edges stored on the hosted side (dropped by design in Sprint 777).
New social features beyond S9 and S10. A consent page on the web. Listing the social tools on
the vendor gateway's shaping profile. Changing what a pairing token holds by
default. Any release or deploy.

## Order

S4 and S8 can start at once. S1, then S2, then S3. S5 after S1. S6 after S3
and S4. S9 as soon as S1 and S8 are in, then S10. S7 last.

## Rules for every story

- Start on current heads; rebase before submitting.
- New code is Go; skills are Bash#; third-party packages only inside a Bash#
  fenced block.
- One implementation behind the verb and the tool. A tool that re-implements
  its verb is sent back.
- A token never appears in output, logs, records or a model's context; a test
  asserts it wherever a token is handled.
- Work inside the run workspace; targeted unit tests only on the dev box; no
  test host before the Sprint 779 freeze-end announcement.
- Hosted work is filed in the hosted store against the public contract; no
  hosted internals in public text; hosts by role.
- If a story is a core change, its text says so.

## Owners, hosts, budget

The Sprint 781 conductor conducts. Workers from the fleet within the limits
the release conductor sets until the freeze ends, then at the conductor's
judgment. The gate host for S7 and for the hosted tests. No paid runs.

## Risks and rollback

- S1 is the one design decision: where the owner's approval is checked so
  that it cannot be forged by the agent that asked. The contract is written
  and reviewed before either end is built.
- A scoped write token on a machine is a new credential: it is limited to the
  one scope, revocable, and removed by `bashy secret rm`.
- Rollback: the typed tools and the retry path are additive; removing the
  table rows and the S2 retry restores today's behavior.
