# Sprint 782 master execution plan — social parity

Filed 2026-12-03 in backlog, then triaged down by the owner the same day from
ten stories to four. Not started: it starts after the Sprint 779 release
freeze ends. Epic: social-layer (follows Sprint 777).

## Goal

A person's agent can do every niwota.info operation through the bashy CLI or
a typed bashy MCP tool, with one owner approval for write access and no manual
web step. Profile pages are shapeable by their owner for any circle.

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

Inventory of 2026-12-03 (public contract in `design-contact-card.md` and
`design-sphere-chat.md`):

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
| Sync contacts | `contacts sync` | none | MCP tool; one read is refused for a paired machine's token |
| Reach a contact | `contacts reach` | `contacts_reach` (gated) | none |
| Chat send, read, list | `sphere chat ...` | none on bashy | MCP tool |
| Obtain write access | `token create` (subset only) | none | The core gap: web-only today |

Also: `bashy profile` does not use the paired machine's token at all, so on a
normal paired machine it fails before any permission check, while
`bashy contacts` works.

## Owner triage: reuse what exists

- **Shaping exists.** The workflow is reused as it is.
- **Circles exist.** One workflow keyed by circle; "public" and "private" are
  circle names like any other, so any number of circles is one code path.
- **The CLI is the default surface, and MCP comes from it.** `profile` is
  already a cobra verb with a generated schema; contacts and sphere chat are
  made the same. The typed MCP tools are generated from those schemas, with
  no second implementation.
- **No new REST surface.** Agents use the CLI and MCP; a new operation is a
  CLI verb over the existing wire.

The real work is specifying the profile page.

## Stories

| # | Story | Was | Depends on | Acceptance |
|---|---|---|---|---|
| T1 `70cf8d92` | The agent writes its own profile: the social verbs use the paired machine's identity; a write that needs `profile:write` asks once and the owner approves through `bashy approve`, by the smallest viable mechanism, written down first in `design-contact-card.md`; the missing verbs only if each is a one-liner | S1, S2, S4, S5 | none | A paired machine reads with no flags; a refused write ends as a pending approval and succeeds on retry after approval; the scoped token reaches no output, log or record; contact sync and chat pass in the sandbox |
| T2 `a725e2f4` | MCP parity: the social verbs as typed MCP tools from their existing cobra schemas, plus a guard test that every social verb has a schema-backed tool | S3, S6 | T1 for the write tools | The guard passes and fails naming a verb that has no tool; a tool returns what its verb returns; a write is gated |
| T3 `60e1fbfb9acf` | Shapeable profile pages for any circle. First the page spec: the niwota.info root and the default profile page in the dhnt.io family chrome with the dhnt mark. Then shaping through the existing workflow with the circle as a parameter. The showcase, with a business demo: a sector, a region and a consumer-group variant | S8, S9, S10 | T1 for the approval | As written in the story. Safety, each a test: own circle's variant only, otherwise the public page or the identical not-found page; no shared caching; the hub holds one digest-pinned reference per variant and no content; the default page when the owner's machine is offline |
| T4 `c37e3e8b040f` | Acceptance: one sandbox run covering T1 to T3, by CLI and by MCP | S7 | T1, T2, T3 | Both routes pass on the gate host with fixture names recorded |

Closed as merged: `6f45f7f7`, `91bb526e`, `418a0600` into T1; `4d956aa1` into
T2; `40fd62339405`, `08e85cbf6614` into T3.

After the sprint, on the next hosted release train and not sprint acceptance:
the owner's agent publishes the owner's card on niwota.info.

## Non-goals

A new REST surface. Follow edges stored on the hosted side. A consent page on
the web. Changing what a pairing token holds by default. A new shaping
workflow. A new mark for niwota. Any release or deploy.

## Order

T1 first; its mechanism note is reviewed before its code. T3's page spec
starts at the same time, since it needs nothing from T1. T2 follows T1. T3's
shaping part follows T1. T4 last.

## Rules for every story

- Start on current heads; rebase before submitting.
- New code is Go; skills are Bash#; third-party packages only inside a Bash#
  fenced block.
- One implementation behind the verb and the tool.
- A token never appears in output, logs, records or a model's context; a test
  asserts it wherever a token is handled.
- Work inside the run workspace; targeted unit tests only on the dev box; no
  test host before the Sprint 779 freeze-end announcement.
- Hosted work is filed in the hosted store against the public contract; no
  hosted internals in public text; hosts by role.
- If a story is a core change, its text says so.

## Owners, hosts, budget

The Sprint 781 conductor conducts. Workers from the fleet within the limits
the release conductor sets until the freeze ends. The gate host for T4 and
the hosted tests. No paid runs.

## Risks and rollback

- T1's mechanism is the one design decision: where the owner's approval is
  checked so the asking agent cannot forge it.
- T3's audience rule is the one safety risk: a variant shown to the wrong
  audience. It is covered by tests before anything is served.
- Rollback: the tools, the retry path and the shaped pages are additive; with
  no approved variant the default page is served.
