# Sprint 801 master execution plan — vendor assistants as the primary interface

Filed 2026-12-06 at the owner's word, by merging the open stories of
Sprints 786 (Meta Muse), 787 (Google) and 788 (inbound gate). Those three
are closed; their plans keep the evidence and are the reference for each
story here. Backlog; no manager assigned. Sprint uuid
`8ab842f0-f529-5477-8a09-399f1f8329d6` (801 is this host's local label).

## Goal

A person sets up Muse or Google's tools as their primary interface to bashy
in one step, and a member who is admitted to a host cannot run commands on
it.

## What is already proven (2026-12-06, real executables on the dev box)

- Muse 1.4.3 and agy 1.5.25 both take bashy's local server over stdio with
  the entry `bashy install-agent AGENT --mcp` writes, and over loopback HTTP.
  A real turn called a bashy tool through each. Evidence: stories
  `676c08bd0974` (Muse) and `9a47658f9127` (agy).
- Defects found: the catalog's Muse entry uses a type spelling Muse ignores
  and a settings path Muse does not read; `--project` writes agy's skill
  under the user's config.
- The remote sign-in through the hosted gateway is unproven for Muse and
  refused for Google's redirects.
- Inbound calls were surveyed at source for bashy, yoke and outpost
  (`sprint-788-master-execution-plan.md`, last section): each channel checks
  for itself, and on the outpost-fronted server the tools that run a command
  are not owner-only.

## Stories (13)

| # | Story | From | Pri | Waits on |
|---|---|---|---|---|
| 1 | M1 `54571d421c1b` fix the catalog's Muse entry, then separate Muse from Meta AI | 786 | p0 | nothing |
| 2 | G1 `05c001dd93da` record Google's doors as measured, remove the superseded Gemini command block, list exclusions | 787 | p0 | nothing |
| 3 | G2 `9a47658f9127` fake-gateway sign-in test for the Gemini and Antigravity redirects | 787 | p0 | nothing |
| 4 | G2h `bd8d4071f62d` hosted gateway accepts the Google redirects | 787 | p0 | G2; release train |
| 5 | M2 `676c08bd0974` Muse's sign-in to the remote gateway against the fake gateway | 786 | p0 | M1 |
| 6 | M3 `77268b53b1d9` install-agent muse --all with the real Muse executable | 786 | p0 | nothing |
| 7 | G3 `85bfbf8fd13d` install-agent agy --all with the real agy executable; project skill path | 787 | p1 | nothing |
| 8 | G0 `cfe46ce67b71` native Windows shell part for install-agent | 787 | p0 | nothing |
| 9 | T2 `32f8064df067` command-running tools are owner-only on every door that carries a caller's identity | 788 | p0 | nothing |
| 10 | T7 `5938223933fc` risky effects reach the person: rule text, then effect names mapped to the non-delegable tags | 788 | p1 | nothing |
| 11 | T0 `189b55f891ad` survey the hosted side of inbound calls | 788 | p0 | read in the hosted repository |
| 12 | M4 `e8e55062a8b3` Muse's approval profile in the shared suite | 786 | p1 | M1, M3, T7's rule text |
| 13 | G4 `2b6a64e24816` Google's approval profiles in the shared suite; the approval-user slot | 787 | p1 | G1, G3, T7's rule text |

Written once, shared: M3 and G3 run the same install sequence (check,
install, check, the agent lists the server, uninstall, check) as data per
agent. M2 and G2 use the same fake gateway. M4 and G4 use one suite and one
approval-user slot.

## Order

Three lanes that share no files, side by side:

1. Catalog and sign-in: M1 and G1, then M2 and G2, then G2h.
2. Installer: M3 and G3 together, G0 alongside.
3. Inbound calls: T2, T7 (rule text first), T0.

M4 and G4 last.

## Non-goals

Everything closed on 2026-12-06: inbox hints inside a Muse or agy session,
live pilots on vendor surfaces, tracking of the Meta AI consumer door beyond
its dated re-check in M1, and the rest of the inbound gate (modes per tool,
one gate for every channel, tool-to-tool re-checks, the subshell effect cap,
the hub stamp change, metering at the gate). Their design stays in
`design-agent-identity-chain-taas.md` and `gating-model.md`. No release or
deploy; hosted changes ride the next release train.

## Rules for every story

As in the three source plans: start on current heads; standards only, with
differences as catalog or table data and no Go branch on a vendor name;
targeted unit tests, end-to-end once on the gate host with fakes and the
real executables; no live account needed for closure; hosts by role and no
hosted internals in this repository.

## Open for the owner

One question from the survey, not assigned as work: a directed message in a
shared room enters the addressed agent's turn on `meet dispatch`, including
a message from another owner. Sprint 795 decided on 2026-12-05 that a turn
may run the room's own commands. Whether such a turn needs a tighter limit
when the sender is another owner is the owner's call.

## Hosted side of inbound calls (T0), 2026-12-07

Read at source in the hosted service's repository (dev branch) and the public outpost repository. The findings describe behaviour on the public wire only.

1. **What the hub stamps on a forwarded call.** The hub forwards a call to a host with its own short-lived host credential and the task and idempotency keys. It sends no relationship (owner, member or world) for the caller. The relationship is stamped on the host by outpost: before proxying to an app, outpost removes every identity and relationship header from the incoming request. It then re-stamps the caller's relationship, the owner as `owner`, and signs it with the app's secret (`X-Outpost-Relationship` and `X-Outpost-Relationship-Sig`). The T2 gate reads that signed stamp, so the owner's calls through the outpost-fronted door keep their command tools.
2. **A stamp sent by the caller.** The hub passes through headers it does not own. Outpost removes the whole identity set on the host before re-stamping, and the stamp is signed with a secret the caller does not hold. A forged stamp is therefore discarded, or fails verification.
3. **A second member row for the same owner and email.** Refused. Membership is unique per owner and email, and an invitation to an existing member reuses that member's row.
4. **The hosted door (`bashy mcp serve --hosted`).** No hosted route calls it yet; the route is an open item in the hosted service's store. Its v1 identity carries no relationship, so T2's refusal on that door affects no live traffic today. Requirement recorded for the route: when it is built, it must send a verified relationship for the caller, or the owner gets no command tools through it. The check T2 asked for before the release train is therefore answered at source: no hosted traffic reaches that door.

T1 to T8 from Sprint 788: nothing here changes the cuts recorded in that plan's survey section.
