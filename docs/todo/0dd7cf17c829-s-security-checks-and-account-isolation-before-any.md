---
id: 0dd7cf17c829
kind: test
title: 'S: security checks and account isolation before any public listing'
seq: 3860
status: done
priority: p0
labels:
    - security
created: 2026-12-08T21:27:35.275882Z
assignee: claude-opus5.5
sprint: 820
sprint_id: 03ccfbb1-dbaf-548e-9067-4334f78982a9
sprint_title: 'Secure release: the hub is never a way into an outpost'
closed: 2026-12-09T11:16:30.098378Z
closed_by: claude-opus5.5
---

Sprint 819 item S; plan docs/sprint-819-master-execution-plan.md. Owner, 2026-12-08: before advertising or listing, guarantee that one account's outposts, satellites, hosts, pages, secrets and emails never appear to another account unless the owner shared them. Outposts of one account have shown up under another owner's email in the past; this must be impossible, and code must make it so.
1. Root cause first: find every past crossover report, name the cause of each and record it here. What is known (owner, 2026-12-08): the crossover was seen only from the owner's own sign-ins, and every address involved was one of the owner's own emails. No case between two different people is known. One candidate cause is an incorrect account migration that attached outposts to the wrong one of the owner's accounts; this is a hypothesis to test, not a finding. Two questions to answer from the records: did a migration or an account link move the outposts, or did a read return another account's outposts; and could the same path cross two different people. Each of a person's emails is a separate account unless that person linked them, so a crossover between one person's own accounts is still a defect.
2. Structural guarantee: every read and every notification about an outpost or host goes through one owner-scoped path, so a lookup without the caller's account cannot be written. A test fails the build when a path returns such a record without that scope.
3. Proof on fakes: several fake accounts, each with its own outposts and one satellite; every surface an agent or person can reach (lists, directories, emails and notifications, pairing, the public wire protocol, CLI and MCP) is checked for zero crossover, including after re-pair, rename, sign-in with a second provider, and an account that reuses another's email alias.
4. Pre-listing security review of the public front door: sign-up and sign-in, pairing, token scope and expiry, what an unauthenticated caller can read, installer checksums.
Closes on the recorded causes, the guarantee merged with its test, and the fakes run green. Hosted changes ride the release train; internals of the hosted hub are not quoted in this public repository. Item C may not request the owner's go while this story is open.

## Method and open-source tools (researched 2026-12-08)

The main proof is our own test; scanners support it. Published guidance agrees that scanners do not reliably find logic-level isolation faults.

Method:
- An authorization matrix: every route and every notification, against owner A, owner B, a member, a public visitor and no sign-in, in both directions, for reads, writes and exports.
- Canary data: each fake account's outposts, hosts and emails carry a unique marker. Every response and every message sent to another account is searched for it. Any hit fails the run. This catches nested and aggregated leaks that a status-code check misses.
- Ownership enforced where data is read, never in a page or a client. A record that is not the caller's answers as not found.
- The matrix runs on every commit of the hosted hub; the scanners run before each release.

Open-source tools to evaluate, each wrapped as a registered bashy tool and run only against the fleet mirror with fake accounts, never against the live service or on the dev box:

| Tool | Use |
|---|---|
| Schemathesis | generated requests from the API description, run as two users to find cross-user reads |
| OWASP ZAP | API scan and baseline scan of the public front door |
| Nuclei | known misconfigurations and exposures |
| TenantFence | two-direction tenant isolation checks; a young project, to vet first |
| Snyk mcp-scan, Cisco mcp-scanner | the MCP surface: tool poisoning and unsafe tool descriptions |
| govulncheck, gosec, gitleaks | known vulnerable dependencies, unsafe Go patterns, committed secrets |

Not chosen: Burp Suite with Autorize. It is the usual tool for this comparison, but Burp is not open source.

A tool that needs an API description gets one generated from the public wire protocol. Results are recorded here by tool and date, without internals of the hosted hub.

## Owner direction on ownership rules (2026-12-08)

Stated as behaviour; the hosted hub's internals stay out of this repository.

- **Shared view on a satellite.** A satellite's owner sees a host that another account attached to that satellite only when the two accounts are mutual members. Without mutual membership the host is not listed, counted or named to the satellite's owner.
- **Ownership never changes by rewrite.** No step moves hosts from one account to another in bulk, and no migration of owners is supported. To change a host's owner, the current owner unpairs it and the new owner pairs it.
- **Tokens are revoked, never re-owned.** When a host leaves an account, its token stops working. Pairing again issues a new one. A token never starts acting as a different account.
- **Handing a satellite to another account** moves the satellite only. Hosts attached to it keep their owners. Open detail: the satellite's own outpost is paired again by the new owner as one explicit step of the handover; to confirm when the handover path is read.

The proof on fakes adds these cases: a satellite owner with and without mutual membership; a handover; an unpair followed by a pair under another account, with the old token refused.

- **One unique key: the host name.** A host name belongs to one account at a time, across all accounts. Pairing under a name another account holds is refused, with an error that says to unpair it there or choose another name. The machine identifier read from the operating system is advisory only: it lets an account's own machine be recognised when it pairs again, and it is never a uniqueness rule across accounts, because cloned virtual machines and copied disk images report the same identifier (owner, 2026-12-08).

## Verified 2026-12-08: a name held by another account is always refused

Read in the hosted hub's source on its four pairing paths. None of them hands a name, or the host behind it, to a second account. What differs is how the refusal is worded.

| Path | Refused? | Answer the caller gets |
|---|---|---|
| Pairing with an invite code | yes, before the code is spent | conflict, with a sentence saying the name is already registered and the code was not used; it does not say what to do next |
| Pair once | yes | conflict with the stable code `host_exists` and no sentence |
| Attaching to a satellite | yes; attach never transfers ownership | the same `host_exists` code |
| An outpost re-attaching with its own token after its record is gone | yes, by the database's unique rule only | a server error carrying the raw database message, which the outpost retries |

Follow-ups inside this story, under the rule that every error says how to fix it: the last row answers with a conflict like the others, and all four name the fix (unpair the host in the account that holds the name, or choose another name). A removed host keeps its name reserved for seven days; the conflict should say so when that is the reason.

## Owner requirement (2026-12-08): the hub is never a way into an outpost

Even if the hosted hub is fully compromised, no outpost may be put at risk of compromise. The hub may relay, coordinate and authenticate people to each other; nothing it holds or sends may be enough, by itself, to run a command on a person's machine, change that machine's configuration, install or upgrade software on it, or read its files. Whatever does those things is checked on the machine against something only the machine or its owner holds.

This story adds a fifth part: list every channel through which the hub can cause an effect on an outpost, say for each whether the hub alone can satisfy its check, and close the ones where it can. Token and review findings are kept in the private docs repository; this public story records only the rule, the list of closed channels by name, and the test evidence.

**Upgrades (decided 2026-12-08).** The hub only notifies that a release exists. The outpost checks the release itself: it verifies a signature over the release's checksum list with a public key built into the outpost, accepts a download only when its checksum is on that signed list and its version is not older than the running one, then probes, swaps and can roll back. The signing key is held by the release process, never by the hub. Building from source stays available to an owner who prefers it.

## Rescope (owner, 2026-12-08): harden only

KISS and MVP. Sprint 820 is not a rewrite of the hub. Every feature the hub provides stays, with its lists of hosts, satellites, clusters, members, tools, skills and agents. No refactoring. The sprint makes only the smallest changes so that a hub that is taken over yields emails and coordination data and cannot get into an outpost or satellite without a further credential kept on the machine, and so that tokens, secrets and passwords held on the hub are not usable by themselves.

Rules written above that are outside this scope are deferred, not adopted: ending the owner rewrite at a satellite handover, never re-owning a token, release signatures or builds from source for upgrades, and taking any hub-reached feature away. The rules that stand: the host name is the one unique key and a name held by another account is refused; a satellite restart never moves another account's hosts; a satellite owner sees another account's attached host only with mutual membership; the machine identifier is advisory.

**The rule in one line (owner, 2026-12-08).** The hub is the frontend and the outpost is the backend. As in a web app, the frontend's authorization check decides what is shown and forwarded and grants nothing; the backend checks again before it acts. Every entry on an outpost decides for itself, whatever the hub already decided.

## Rescope (owner, 2026-12-08): everyday operation only

Sprint 820 hardens the hub, satellites and outposts for normal everyday operation and nothing more. Three things: a token does only what its scopes say and stops when its host is permanently removed; no account can see or act as another; every entry on an outpost checks the owner's rules itself before it acts, as apps already do. A takeover of the hub is not the normal mode. Defences against it, including the requirement written above that the hub never be a way into an outpost, are kept as todos for later and are not claimed by this sprint.

## Final scope (owner, 2026-12-08): the minimum

Sprint 820 is one fix and its proof: one account's outposts never appear under another account. A satellite restart no longer moves other accounts' hosts, a host name held by another account is refused with the cause and the fix, and a two-account test shows each account lists only its own hosts. Everything else written above is kept as todos for later and is not claimed by this sprint.

## Split (owner, 2026-12-08)

Sprint 820 is the normal guard: in everyday operation no account sees or acts as another, a token does only what its scopes say and stops when its host is permanently removed, and every entry on an outpost checks the owner's rules itself. The case where the hub is taken over is a follow-up sprint and is not claimed here. This replaces the "final scope" note above.

## Outcome (2026-12-09, conductor)

Recorded causes of the crossover reports. Every report came from the owner's own sign-ins, and two causes explain them:

1. A satellite restart replayed its host list and moved hosts to whichever account the satellite named, including hosts that belonged to other accounts. Fixed: with no known previous owner nothing is rewritten, and a real handover touches only the departing owner's records.
2. An outpost re-attaching under a name another account held got a raw server error, and the outpost retried. Fixed: all four pairing paths refuse a taken name with a conflict that names the fix (unpair it in the account that holds it, or choose another name).

What landed for everyday operation, by behaviour (hosted changes are on the hosted hub's integration branch and ship with the next release train; the outpost changes are public):

- **One account never sees another.** Host lists, satellite views, audit trails, member lists and notifications are owner-scoped. A satellite's owner sees another account's attached host only when the two accounts are mutual members.
- **Tokens do only what their scopes say.** A scoped token is refused as an account session, while the routes that legitimately take scoped tokens keep working. A permanently removed host loses its token at once. A token is bound to the host it was issued for, so a reused host name gets nothing from an old token. New host and access tokens last at most a year and are renewed by the outpost before they expire (outpost c52662e). Signing keys can be rotated with both keys accepted for a window.
- **A suspended account is refused.** The hub's session check refuses it, and a satellite refuses it as an invalid user.
- **Every entry on an outpost checks the owner's rules itself.** The gateway, run and delegate, and ssh check the caller against the owner's grants on the machine; members need the owner's approval, settled on the machine, before anything runs code (outpost 37acbf6, yoke a26fa8f4).
- **The tunnel.** The hub's own cluster and overlay routes are reserved; a machine may register only the port assigned to the host it logs in as; and an upgraded outpost proves its host at tunnel login with its own credential (outpost dc9e888). Older outposts are logged as unverified until the operator turns on the setting that requires the proof, which is planned once every paired machine runs this release.
- **Dependencies.** govulncheck reports no reachable vulnerability in bashy, yoke or outpost. Standalone coreutils builds carry one, in awk's locale collation; no shipped binary does (todo b24617e5). The hosted hub's nats-server and OpenTelemetry versions with reachable vulnerabilities were upgraded; further hosted dependency findings are tracked privately for before listing.

Test evidence. The hosted hub's account matrix runs on fake accounts (owner A, owner B, an admitted member, a signed-in visitor, no sign-in), each with a unique canary marker, and fails on any foreign marker in any response. It covers host reads and writes in both directions, share, gateway and ssh admission, scoped-token refusal, removed-host and reused-name tokens, suspension, satellite restart replays, audit and member lists, and every feature still working for its owner. It passes in the hub's master build; the satellite build runs every case that exists there. The hub's api, db, handlers, server, tunnel, conf, middleware, util, auth and publicsite packages pass in both builds on the gate host. The only exceptions are two satellite tests that already failed before this sprint (tracked separately, unchanged by name). The outposts' and bashy's checks are in the rc.49 release gate.

Not claimed here (owner split, 2026-12-08): defences for the case where the hub itself is taken over (Sprint 821 and later), and the external penetration test (820 P).
