# The gating model: the Unix shell and file system are the reference

Owner, 2026-12-04. This is the reference statement for who may call what in
the bashy ecosystem. The design behind it is
`design-agent-identity-chain-taas.md`; the first build is Sprint 788.

## The statement

bashy is a Bash shell with agentic features. The hub, its satellites and
sandboxes, the outposts and every resource on them are treated as one
virtual file system. Access to anything in it is decided the way a Unix
system decides access to a file, by a check made at the shell.

**When a question about access comes up, the answer is what Unix does,
unless this page records a difference.** A proposal that needs a mechanism
Unix does not have (a token per request, a role, an access list, a policy
language) is wrong by default and needs the owner's ruling.

## The tree

Every entity already has a relative-path name. Those names are the tree:
the hub at the top, then a satellite or sandbox, then an outpost, then the
resources on it. A resource that holds others (a meeting tool and its rooms,
an app and its records) is a directory; what it holds are its entries.

## Names

Every entity has three references, and they are the file-system ones: the
uuid is the node id, the slug is the file path, and the relative-path name
is the path read from a container. Two consequences, as on a file system
(confirmed by the owner, 2026-12-04):

- The mode belongs to the node, not to the name. Renaming or moving an
  entity does not change who may reach it, except through the containers it
  now sits under.
- A reference by uuid is not a way around the containers. Unix does not
  open a file by its node id; here a call by uuid is resolved to the node's
  place in the tree and checked along that path like any other.

## The mapping

| Unix | Here |
|---|---|
| user | the account owner; on an outpost, the host user |
| a process runs as its user | an agent has the rights of the person it works for |
| group | a circle |
| others | any member |
| not a user of the system | a non-member: refused, and cannot list |
| inode number | the entity's uuid: its identity, unchanged by a rename or a move |
| file path | the entity's slug: the readable name it is reached by, which can change |
| relative path | the entity's relative-path name, read from its container |
| file | a registered tool or other leaf resource |
| directory | a container: a tool with rooms, an outpost, a satellite |
| mode, `rwx` for owner, group, others | the same, on every node |
| `r` on a file | find it and make read-only calls |
| `w` on a file | make calls that change its data |
| `x` on a file | make calls that act |
| `r`, `w`, `x` on a directory | list entries; add or remove entries; pass through |
| search permission on every parent | an entry is reached only through its containers |
| default mode from the umask; no inheritance | a new entry is owner-only unless the owner set otherwise |
| the system-call boundary | one gate at the bashy shell, in a subshell, for every inbound call on every channel |
| a command and its argument vector | a registered tool and its declared, typed arguments; never shell text |
| a program that runs another program | a tool that calls another tool goes back through the same gate, as the original caller |
| an action only the administrator may take | a non-delegable action goes up the chain of command to the person |
| login | sign-in and pairing with the hub, whose stamp names the caller |
| process accounting | one usage record per allowed call, the same for every tool |

## Rules that follow

1. Everything that can be called is a registered tool. Something reachable
   from outside without being registered is a defect.
2. One gate, one place. No channel and no kind of tool has its own check.
3. Gating and metering are identical for every tool.
4. Nothing is issued per request. Removing someone from a circle takes
   effect on their next call.
5. `bash` and the core utilities are what tools are written in and are not
   gated one by one. A tool's subshell runs under an effect cap taken from
   the gate's decision.
6. A tool that runs arbitrary commands is the host user in full: it is
   owner-only and its mode cannot be widened.
7. One circle per member (owner, 2026-12-04). For any owner, a member
   belongs to exactly one circle, so an owner's circles never overlap. The
   gate takes the group relation from that one circle, as stamped by the
   hub, and from nothing else. This does not limit apps: groups, meeting
   rooms, teams, classes and the like are features an app provides. A
   member may be in many of them, and an app may grant access to several.
   Each of those memberships is held by a person who has one circle with
   the owner, so every one resolves to that single circle at the gate. A
   person who belongs to two of the owner's sets (say family and coworker)
   gets a circle of their own, named by the owner, which inherits nothing.

## Recorded differences from Unix

- **Circles are not Unix groups in number.** There is no conflict with
  Unix here: many groups per person exist, at the app level (rule 7). What
  differs is the gate, which reads one circle per member where Unix would
  read the whole group list.
- **No superuser.** Nobody passes the check by rank. The actions Unix would
  reserve for the administrator go up the chain of command to the person,
  and can be delegated only as that chain allows.
- **No set-user-id.** A tool never runs with more rights than its caller,
  including when it calls another tool.
- **The hub vouches for identity.** The receiving outpost trusts the hub's
  stamp where a Unix kernel would know the user itself.

Anything not listed here follows Unix.

## Open points

- A Unix file has one group. Whether a node ever needs more than one circle
  is not decided; until it is, one circle per node.
- How long an outpost may reuse the hub's answer about a caller who arrived
  peer-direct.
- Limiting which paths inside a resource a tool may touch for a caller.
