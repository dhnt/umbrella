---
id: 3864a5023032
kind: task
title: 'K8: ''How to add'' instructions on every console list page, for people and their agents (owner 2026-12-01)'
seq: 3444
status: todo
priority: p1
created: 2026-12-02T07:51:14.204325Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---

## Scope (owner 2026-12-01; conductor decisions in brackets)

For convenience of both people and agents, every console list page ends with a "How to add ..." section:
Satellites, Outposts (hosts), Agents, Skills, Tools, Models, Members, Suites, on the master and on satellites
where the page exists.

Each section has three parts: steps for a person, a copyable prompt for their agent ("Read <kb .md URL> and
add a <thing> for me. Ask me before each step."), and a link to the kb page. [KISS, one source: a single data
file (JSON) keyed by page (title, person steps, agent prompt, kb slug) rendered by one shared component;
generalize K7's pairing section on Outposts into it. The kb page (bashy kb/defaults, served at
ai.dhnt.io/kb/<slug>) is the source of truth for each path: link to the existing slug; where no kb page
covers adding that thing, write the shortest accurate steps from the code (inspect how each page's items get
added today) and list the missing kb pages in the delivery note rather than inventing a flow. Where a thing
cannot be added from the console or CLI today, say so plainly instead of instructions.] Same words for the
agent: the gateway `next_steps`/kb tools already serve the kb pages; no new gateway work.

Depends on K7 (0218b549): start after K7 merges. Tests: the component per page key, every kb link resolves to
an existing kb/defaults slug (test against kb_catalog.generated.json), `pnpm test`, `tsc -b`, `pnpm build` on
the gate host (node:22 container; podman needs /usr/sbin on PATH). No release in this story.
