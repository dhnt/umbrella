# Sprint 819 master execution plan: introduce Bashy to the world, agents first

Sprint 819 · draft for owner review · 8 December 2026 · companion to [plan-bashy-discovery.md](plan-bashy-discovery.md)

## Goal

An agent given only "see dhnt.io" can find, install and connect the dhnt stack and say correctly what it is. A person who looks in their agent tool's store finds Bashy there and installs it in one step.

## Owner direction (2026-12-08)

- Before any advertising or public listing: security checks, and a guarantee in code that one account's outposts can never appear under another account.
- No stories for new features. This sprint is checks, copy, tracking and submissions.
- Pitch: "Bashy: your tools, apps and team, the same in every AI assistant."
- Six agent tools and their siblings on desktop, mobile and browser: Claude, Codex, agy, Muse, OpenCode and ZCode (GLM). Other tools stay demoted. No editors.
- Keep track of the connector, plugin, add-on and MCP store of each, and apply or upload so that tool's users install Bashy easily.
- "See dhnt.io" covers the whole stack: sign-up, install and build for Bashy first, then outpost and satellite, and sign-up for the hosted hub.
- The hosted hub (cloudbox) stays private. It is the authentication and coordination point for every outpost and Bashy installation. A satellite always has an outpost attached, so it connects the same way.
- The agent is the screen (umbrella `CLAUDE.md`): agents discover first, store pages are the bridge.
- Each vendor assistant that installs Bashy adds a point to an invisible matrix, the Bashy ecosystem, in which agents and their owners collaborate through dhnt and outpost. Installing is the first step; connecting through outpost is what joins the matrix.

## Work items

| # | Item | What it does | Closes on |
|---|---|---|---|
| A | Front door check | From a clean profile, give each of the six agent tools only the bare link. It must install and connect Bashy, make a first call, say what Bashy is, and answer how to sign up, install outpost, join or provision a satellite, and build the open-source parts from source. Fix the copy that fails (site text, README, kb, connect recipes). | One transcript per agent tool |
| B | Store tracker and listing pack | Fill the store tracker below from each vendor's current documentation. Write one source for the listing copy (name, subtitle, description, first prompt, beta note). Prepare each store's package or metadata, the MCP Registry entry included. Bring the Sprint 772 hosted packages to the approved pitch. | Every tracker row has a store, a route and a status; each prepared package passes that store's own validation |
| S | Security checks and account isolation | Guarantee that one account's outposts, satellites, hosts, pages, secrets and emails never appear to another account unless the owner shared them. Record the root cause of every past crossover, put every such read and notification behind one owner-scoped path with a test that fails the build without it, prove zero crossover on several fake accounts across every surface, and review the public front door (sign-up, sign-in, pairing, tokens, unauthenticated reads, installer checksums). | Causes recorded, the guarantee merged with its test, the fakes run green |
| C | Publication checklist | A release-train item: owner go per store, apply or upload, one real-account run after go-live, the listing URL, version and status written back to the tracker, and a dated todo for the thirty-day review. | Checklist filed and the go asked through the approval chain |

Story `e6bea593` (record the plan note) closes with the committed note.

## Store tracker

One row per agent tool and surface. Item B replaces every "to inventory" with the store's name, its submission route and a status. Status is one of: none exists, not eligible yet, prepared, applied, in review, listed (with URL and version). Item C keeps it current after the sprint.

| Agent tool | Surface | Store or directory | Status |
|---|---|---|---|
| Claude | terminal | plugin marketplace | to inventory |
| Claude | desktop | extension directory | to inventory |
| Claude | browser and mobile | connector directory (Sprint 772 package) | prepared, not submitted |
| Codex | terminal and desktop | to inventory | to inventory |
| ChatGPT (Codex sibling) | browser, desktop and mobile | app directory (Sprint 772 package) | prepared, not submitted |
| agy | desktop and terminal | to inventory | to inventory |
| Gemini (agy sibling) | browser and mobile | Connected Apps preview | preview access not requested |
| Muse | terminal | to inventory | to inventory |
| Meta AI (Muse sibling) | browser and mobile | connector preview | preview not open |
| OpenCode | terminal and desktop | community listing | to inventory |
| ZCode | terminal and desktop | plugin marketplace | to inventory |
| All | any MCP client | official MCP Registry | to inventory |

## What "see dhnt.io" must answer

| Part | Sign up or join | Install | Build from source |
|---|---|---|---|
| Bashy (first and most important) | none needed | yes | yes |
| Outpost | pair once | yes | yes |
| Satellite | invite or provision | yes | yes |
| Hosted hub | sign up and sign in | nothing to install | not offered; it stays private |

Item A checks each cell with an agent and fixes the text where the agent cannot answer. It adds no page that people must read: the answers are data an agent reads from the site, the README and the kb.

## Order

A, B and S run in parallel now. S is a gate: no advertising, application or listing happens while it is open. C waits for S and for the release after Sprints 813, 814 and 815, because listings must point at that build.

## Rules for every item

- Existing paths only. `bashy install-agent` already connects all six agent tools; a failure is a defect to file (p0, onboarding), not new scope.
- Clean profiles on a test host, never the dev box's real configuration.
- Nothing is applied for, uploaded or published in A or B. Every submission is in C and needs the owner's go.
- Hosted page text changes ride the release train.
- All copy says "public beta" and makes no POSIX certification claim.
- Public text about the hosted hub describes what a person does with it and the public wire protocol, never its internals.

## Acceptance

1. Six transcripts: bare link to first successful call, each within five minutes.
2. Each agent tool's answer to "what is Bashy?" matches the pitch.
3. Each agent tool answers every cell of the stack table from the bare link.
4. The store tracker has no "to inventory" left.
5. Each prepared package passes its store's validation, and one copy source feeds them all.
6. Item S is closed: no account can see another account's outposts on any surface, by construction and by test.
7. The publication checklist is on the release train with the go requested.

## Non-goals

- Editor or IDE listings and integrations.
- New features, new demos or staged scenarios.
- Any submission before the release and the owner's go.
- Measuring adoption inside the sprint; it is the dated todo.

## Risks

- **Registry packaging.** The MCP Registry holds metadata and checks ownership through a published package. Bashy ships as one binary through an installer, so item B first finds the package form the registry accepts for it.
- **Stores change.** Several are previews. Item B reads each vendor's current documentation and records the date read.
- **A clean profile cannot always carry a sign-in.** Where it cannot, the run uses a scratch workspace on a signed-in test host.
- **The cross-assistant claim is proven on fakes only** until the real-account run in item C.

## Owner decisions (2026-12-08)

- The hosted hub stays private: sign-up only, no build, as in the stack table.
- ZCode (GLM) joins OpenCode on the list; the other tools stay demoted.
- The card's acceptance is replaced with the points above.
- Registry name: one MCP Registry entry, named under the dhnt.io domain and proved by one DNS record on it. The entry's repository field points at the GitHub repository, so the GitHub identity is carried without a second entry. A second entry under the GitHub account would list Bashy twice in every directory that reads the registry, so it is not made. The name is `io.dhnt/bashy`: the registry's documentation gives the reverse of the domain as the prefix.
- Domain roles: dhnt.io is the hub that agents reach and the bare link. tessaro.sh is the app people open to view and access. niwota.info is a person's or a team's page and workspace.

## Registry name setup (done 2026-12-08)

The MCP Registry proves a domain name with a key pair and one TXT record at the domain's apex. Read from the registry's documentation on 2026-12-08; the registry is a preview.

| Step | State |
|---|---|
| Ed25519 key pair generated | done |
| Private key stored in the vault as `mcp-registry-dhnt-io-ed25519-pem`; no local copy kept | done |
| TXT record at the dhnt.io apex, added beside the existing SPF record through the registrar's console (kb runbook `squarespace-dns-point-a-domain-at-the-front-door-live-browser`); SPF and MX unchanged; resolves on the authoritative server and two public resolvers | done |
| `mcp-publisher login dns --domain dhnt.io` with the key from the vault: the registry accepted the proof, so `io.dhnt/*` is ours. Logged out again; no publishing token is kept | done |
| Publish the entry | item C, with the owner's go |

The record:

```
dhnt.io. IN TXT "v=MCPv1; k=ed25519; p=gvvWA3dJQ0i/6LowYWM8DmdRK1hypy8IUi44voDg2z4="
```

The registry's HTTP alternative (a file at `/.well-known/mcp-registry-auth`) does not work for dhnt.io today, because the apex answers with a redirect and the registry does not follow redirects.

## Open owner decisions

1. Listing name. Recommended: "Bashy" as the product name in every store, published by dhnt, with the pitch as the subtitle. One name everywhere is what the pitch promises. The Sprint 772 packages were prepared under the Tessaro name and would be renamed in item B.
