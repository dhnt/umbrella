---
id: af78a717f325
kind: feature
title: 'C2b: Hub storage by circle and group: address, private rooms, and the repair tools'
seq: 3619
status: todo
priority: p1
labels:
    - comms
created: 2026-12-04T23:14:40.971311Z
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
---

Split from C2 (56bb6df1). Repositories: yoke, bashy. Depends on C2a. Read docs/sprint-789-master-execution-plan.md from 'Hub storage is configured by circle' to the end first.

First check, before building: that a link placed on a circle's contact card by the owner reaches that circle's members unchanged after a contact refresh. If it does not, stop and record it on the story.

Build where a room's storage address comes from, and the tools that set it:
- Circle: one storage address on the circle's contact card, set by the circle owner.
- Group or team: its own storage address, listed in the circle's store as a directory entry holding only a group id and the address; the group's name and member list live in the group's own store.
- A room with no group uses the circle's store. A room of two is private by default: it gets its own storage shared with the two parties.
- Setting a group's storage is refused, with the fix, when a member of the group is not in the circle.
- Repair tools, each as a bashy verb and an MCP tool with the same name and arguments: set storage for a circle or group (create or adopt the Git repository, record the address, verify a push and a pull, say who can read as far as the provider reports); verify storage (reports which of address, credential or share list failed).
- Two Bash# skill-scripts with one kb page that order those tools: fix 'hub storage not configured', fix 'recipient not a member'.
- Loud failures with cause codes: no storage for the circle; storage unreachable or not writable; group member not in the circle.

Acceptance: unit tests for each resolution case (circle room, group room, room of two) and each failure with its fix; each repair works through the CLI and through the MCP tool; with direct access to the circle's store and no bashy, a circle member outside a group finds no message, name or member list of that group.

## Scope cut, 2026-12-04 (owner)

For this sprint a circle shares all its messages: one repository per circle, readable by every member of the circle. Remove from this story: the group directory, a group's own storage, private storage for a room of two, the refusal for a group member outside the circle, and the acceptance line about a circle member outside a group finding nothing. Keep: the circle's storage address on the circle's contact card (first check that it reaches members unchanged); the repair tools as a bashy verb and an MCP tool (set storage for a circle: create or adopt the Git repository, record the address, verify a push and a pull; verify storage: which of address, credential or share list failed); the two skill-scripts and the kb page; the loud failures (no storage for the circle; storage unreachable or not writable). Add: the set tool and the kb page say in one line that every member of the circle can read every message kept there. Group and room-of-two access by encryption, with signing, is todo effe9f2063c2.

Owner, 2026-12-04: this is equivalent to giving every member of the circle super admin access to its messages. State it that way. The set tool and the kb page say that every member can read every room, post into any room, and rewrite history, and that a private one-to-one conversation uses `bashy sphere chat` until todo effe9f2063c2 ships. The set tool turns on the provider's protection against forced pushes where the credential allows and reports whether it could.
