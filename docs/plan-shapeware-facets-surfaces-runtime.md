# Shapeware: facets, surfaces and runtime shaping of any site

Architecture recommendations approved by the owner on 2026-12-10, and the
backlog sprints created from them: Sprint 828 (A), Sprint 829 (B),
Sprint 830 (C) and the companion Sprint 831 (D). Each is reviewed with the owner before start.

## Context

Owner framing (2026-12-10): this work is the reason a person signs up with
dhnt and installs bashy: a personalized app experience in the agentic era,
on every app and site they use, not only on apps built with shapeware.

The brief has three themes: (1) terms, (2) an app's shape per role (facet)
and per device or embedding (the brief said "perspective"), shown on the
shape button for people and as metadata for agents, (3) runtime shaping of
any website through the browser extension, with preferences, visit memory
and form enrichment.

Owner decisions taken in this session:

| Question | Decision |
|---|---|
| Extension reach inside a third-party page | Packaged content script + CSS, declarative shapes. Agent-written script (`chrome.userScripts`) is a later optional permission |
| Name of the desktop / mobile / embedded / sub-app axis | **surface**. `perspective` keeps its producer / consumer meaning (Sprint 824) |
| Known values on a form | Side sheet, the person clicks. Auto-fill is a per-site, per-data-kind grant |
| Visit memory | Off by default; on for sites the person turns on |

This plan reopens, on the owner's instruction, the deferral recorded on yoke
todo `180ca9a1c37c` ("consumer-controlled shaping of unrelated websites is
deferred", superseded by Sprint 669).

## What exists (reuse, do not rebuild)

- **Button**: the Genie button, Flow icon. `yoke/pkg/webconsole/artifact/genie.js`,
  `yoke/pkg/webconsole/genie.go` (`injectGenie`, `genieTagFor`,
  `genieConfigOf`). States today: live, protected, preview, draft, hidden.
- **Facets**: owner / member / account / visitor / anonymous in
  `yoke/pkg/webconsole/app_facet.go`, stamped as `X-Bashy-Facet`. Each
  starter's `cmd/server/facets.json`; plan `docs/plan-one-app-every-facet.md`.
- **Shaping scopes**: `shaped.json` `scopes` edit < shape < approve
  (`yoke/pkg/shape/appserver/manifest.go`), enforced at submit
  (`yoke/pkg/webconsole/shaped_candidate.go`, `yoke/pkg/shape/service.go`
  `AdmitsScope`).
- **Agent metadata in pieces**: `dhnt-app-meta-v1`
  (`yoke/pkg/webconsole/appmeta.go`), the agent document `GET /<name>.json`
  with `you.{facet, perspective, can}`, `/today.json`, `/decisions.json`.
- **Surfaces in pieces**: MCP Apps cards (`bashy/internal/mcpcard`, a
  command's `ui:` field as `ui://bashy/<name>`), today's three faces, vendor
  recipes (`bashy/internal/agentos/connect_recipes.yaml`), the view x surface
  register (`docs/sprint-814-master-execution-plan.md`).
- **Visitor personal shaping** on owner-enabled sites: browser-local personal
  wishes and `visitor_options` (`bashy/examples/shaping/website`).
- **Extension "bashy live" 0.15.1**: `yoke/pkg/browser/live/extension/`
  (`background.js`, `page.js`, `guard.js`, popup Shape block), hub
  `yoke/pkg/browser/live/` (`mux.go`, `server.go`, `shape.go`, `sheets.go`),
  CLI `yoke/cmds/browser/` (`browser beside`, `copysheet`, `siteskills.go`).
- **Scope controls for personal data**: `yoke/pkg/contacts/scope_cmd.go`
  (allow / deny on agent, action, target), profile visibility and cards
  (`yoke/pkg/social/profile_cmd.go`).

## Gaps

1. The button is the same for everyone; a visitor learns they cannot shape
   only when submit is refused.
2. No "not shapeable, with a reason" state and no "disabled, use the root
   page's button" state.
3. No single shape-state document read by both the button and agents; a page
   carries no marker of shapeability other than the injected script tag.
4. No surface axis.
5. The extension has no in-page presence, does not detect shapeable pages,
   and stores no shapes, preferences or visit memory. Profile data is not
   wired to the browser.
6. The hub's `/mux`, `/ws` and `/dispatch` are unauthenticated on loopback.

## Recommendations

### R1. Terms: no change, three additions

Keep `bashy/docs/commands-utils-tools.md` as recorded (command = anything
typed; tool = registered with bashy; app = a tool with a UI). Add:

- **facet**: the shape of an app for a role. Already shipped.
- **surface**: where a view is shown: `desktop`, `mobile`, `embedded` (a
  vendor assistant's card), `sub-app` (inside another app's page).
- **carrier**: how shapeware reaches a page: `source` (built in) or
  `extension` (added at run time in the person's browser).

### R2. One shape-state document, read by people's button and by agents

One schema, `dhnt.shape/v1`, is the single source for the button's look and
for an agent's answer to "can I shape this, and how". Sketch:

```json
{
  "schema": "dhnt.shape/v1",
  "app": "club", "carrier": "source",
  "state": "live | request | personal | disabled | unavailable",
  "reason": {"code": "sub-app", "fix": "bashy shape state --app today"},
  "you": {"facet": "member", "surface": "mobile", "can": ["shape"]},
  "root": "/today/",
  "operations": ["wish", "preview", "approve", "undo", "prefer"]
}
```

- `state` values: `live` (a wish builds), `request` (a wish is filed to the
  owner: today's "protected" and the member-without-scope case), `personal`
  (only this person's own view changes: visitors, and every
  extension-carried site), `disabled` (shapeable, but not here: a sub-app
  names its `root`), `unavailable` (not shapeable: a runtime error, not
  allowed, the site opted out; `reason.code` says which).
- `reason` follows the errors rule: a cause and the next command.
- CLI first, MCP comes with it: `bashy shape state [--app A | --url U] --json`.
  Served for source-carried apps beside the existing `/_shape/` assets, and
  announced in the page by one `<link rel>` added by `injectGenie`.
- The document is computed from what already decides access (`requestFacet`,
  `AdmitsScope`, the `genie` config). It adds no new permission; submit-time
  enforcement stays as it is.

### R3. The button shows the state

Same Flow mark, one variant per `state`, plus a small mark for the
`extension` carrier. Never by colour alone: shape, label and tooltip carry
it too. `disabled` points at the root page's button; `unavailable` shows the
reason. The visual set is one design story using
`bashy/docs/software-shaping-design/`.

### R4. Surface is declared and reported, not a second app

- The console stamps `X-Bashy-Surface` next to `X-Bashy-Facet`; the agent
  document reports `you.surface`.
- An app declares which view serves which surface (`surfaces` in
  `facets.json`), pointing at what it already has: page, responsive page,
  card.
- `sub-app`: the embedding page is the root; the embedded app's button is
  `disabled` with `root` set. Rendering one app's view inside today is out
  of scope here (today keeps pulling data rows).
- Rule kept from 12-08: tailor by surface, never gate.

### R5. Runtime shaping is the visitor's personal shaping, carried by the extension

A site that is not shapeware-enabled gets the same document with
`carrier: extension`, `you.facet: visitor`, `state: personal`. The person
shapes their own view; the site and other visitors are untouched. This
generalizes the personal wishes that already ship for owner-enabled sites.

- **Packaged content script** (fixed code, shadow-root button), `insertCSS`
  and a **side panel**. No remote code; the store declaration stands.
- **Declarative site shape** (`dhnt.site-shape/v1`): CSS, hide, reorder,
  text size, plus companion views (summary, translation, table) through the
  existing `browser beside` path. Stored on the person's machine by the
  hub, keyed by origin; reapplied on each visit.
- **Source wins**: on a page that announces shapeware, the extension draws
  nothing and reports the page's own document.
- **Boundaries**, in keeping with "other sites are not our business": no
  bypass of a site's CSP, sign-in, rate limits or bot checks; nothing on
  sign-in, consent or payment pages (existing guard); a site can opt out
  with a marker, shown as `unavailable`; a per-site off switch for the
  person.
- **Hub pairing first**: the extension and the hub authenticate before the
  hub serves any stored shape or personal data.

### R6. The personal layer

- **Preferences**: global and per-site (language, text size, summary or
  table form, voice), stored locally, applied by R5.
- **Visit memory**: per site the person turns on; kept on their machine,
  written to the existing kb / OTel stores, readable by
  `bashy browser ... --json`.
- **Form values**: a side sheet (the copysheet path) offers known profile
  values; the person clicks to fill. Auto-fill is a grant per site and data
  kind, expressed as a `contacts scope`-style rule. Passwords, one-time
  codes and payment details are never offered; submit stays the person's
  click.
- The extension's privacy policy (`yoke/docs/browser-extension-privacy.md`)
  and the store disclosures are updated before any of this ships.

### R7. Three differentiators

Owner notes (2026-12-10): a browser vendor's built-in assistant (an "ask the
assistant" button in the browser) sees the page and the vendor account. It
cannot replicate the following, so the extension stays a thin carrier and
the value comes from behind it.

1. **The outpost.** The person's own machine supplies what the page and the
   vendor account do not have:
   - profile, contacts and scope rules (form values, R6);
   - kb, memory and OTel history across every tool, not only browser visits;
   - registered tools and apps (a companion view can call any `bashy` tool);
   - the approval chain for anything that needs consent.
2. **The dhnt circle.** Integration reaches beyond the browser and beyond
   one machine: the person's other outposts and the dhnt cloud, and the
   people and agents in their circles. A shape, a preference or a known
   value can come from, or be shared with, a circle under its scope rules
   (a household address, a team's summary form, a member's shaped view
   offered to the others).
3. **Every vendor's agent tool.** The shape state, the shapes and the
   personal layer live in the dhnt/bashy stack, not in one vendor's
   account. The same experience follows the person across vendor assistants
   and browsers, and any of those assistants can read and change it through
   the same CLI and MCP.

Design rule for Sprints 829 and 830: a story is weak if a browser's own
assistant could deliver it alone. Each feature names which of the three it
draws on, and its test proves it: the data came from the outpost, a value or
shape crossed a circle under a scope rule, or a second vendor's assistant
read the same state.

### R8. Data and view are separate; only data travels

Owner requirement (2026-12-10): data and view are separate, or separable, so
that only data travels across vendors, team members and outposts, and each
member shapes their own view.

1. **Every operation yields data.** Each thing an app does is a CLI verb
   with `--json` (so MCP comes with it) or a JSON endpoint. Nothing is
   possible only through a page. This is already in the starter bar; it is
   now a rule of shapeware, not only of the starters.
2. **A view is a layer over the data, on the receiving side.** A page, a
   card in an assistant's chat and a `show-app` rendering are views. The
   view a person sees is drawn where they are, by their own agent tool or
   their own shaped page, from the data it received.
3. **What crosses a boundary is data.** Between two outposts, through the
   gateway, and between two vendors' assistants, the payload is the tool's
   structured result, a candidate, a request or a declarative shape. One
   person's rendered page is never sent for another person to display. A
   card through the gateway is the receiving side's view of relayed data.
4. **Each member shapes their own view.** A member's change to their own
   view does not change another member's view or the shared data, and
   needs no one's approval (shape state `personal`, R2). A change to the
   shared data or the shared behaviour goes to the owner's approval line.
5. **A shared shape is an offer.** A member's shaped view can be offered to
   others (R7.2); it reaches them as a declarative shape that each person
   adopts or declines, never as a view applied to them.
6. **Full shaping needs an outpost.** A member on an outpost shapes fully.
   A guest on a phone gets limited shaping: a wish or an approval from the
   phone can become a request on the owner's queue. That is the design,
   not a gap.

Checks every shapeware app and every story in this plan can be held to:

- the app's data is readable as JSON with no view involved, through at
  least two vendors' assistants;
- two members see the same data through different views;
- a personal view shape by one member leaves the other member's view and
  the shared data unchanged;
- the record of a cross-host or gateway call shows data crossing, with no
  rendered markup in the payload.

Where it is written down for builders: the starter bar in the kb page
`create-a-shapeable-app-from-a-brief`, each starter's `spec/CONTRACT.md`,
and `bashy shape lint`. Those three follow this requirement (umbrella todo
filed with it); this section is the source.

### R9. Every copy is a fork; the owner's copy is the upstream

Owner direction (2026-12-11). The model is the one developers already use
with a hosted git repository: fork it, run your fork, open a pull request
for what is worth sharing, pull what is new from upstream. Shapeware applies
that workflow to every running app, for every user, as the app runs. No new
workflow is invented here.

1. **Whose copy.** Each user has their own copy of the app on their own
   outpost. The owner's copy is the upstream. The same holds for bashy and
   for the hosted services, with a different upstream.
2. **What the upstream is to a member.** Two things: the initial app the
   member's copy starts from, and a backend service of data. The member's
   copy carries the app, source and view. The shared data stays with the
   owner and is read and written through the app's operations (R8.1).
3. **A copy has its own lifecycle.** Once a user changes anything, their
   copy has its own versions, verification, approval and undo, as any
   shaped app has today.
4. **Two feedback loops, kept apart.**
   - *Fork loop (the user has an outpost or satellite):* shape the local
     copy, which is that user's view; promote what is worth sharing to the
     upstream as a candidate on the owner's approval line; take what is new
     from the upstream into the local copy.
   - *Request loop (no outpost: a member or guest on a phone):* a request
     to the owner, nothing else. The owner's host does the work.
5. **Remote preview is part of the owner's copy.** A member who promotes or
   requests a change can open the owner's candidate preview through the
   owner's outpost, with access checked there. That is using the owner's
   app from elsewhere. It is not a rendered page relayed for display
   (R8.3 stands).
6. **The hub hosts none of it.** The hosted services stay coordination,
   directory and ledger: who owns which app, who is a member, where the
   upstream is. App source, artifacts and data live on outposts,
   satellites and services the user owns.

7. **Most users only clone and run.** As with a hosted git repository,
   most people take a copy and use it; a small fraction ever send a change
   back. An app built generally enough needs no contribution from its
   users. So the order of importance is: take a copy and run it, shape it
   for yourself, pull what is new. Promotion to the upstream is the rare
   case and is built last. No step of the common path may depend on it.

8. **Agents run it, automatically.** For the initial release, using the
   owner's app is frictionless. Behind the scenes the machinery is the pull
   request process, done by agents: taking a copy, pulling a new upstream
   version when there is one, reapplying and verifying local changes, and
   later opening and reviewing a promotion. None of it waits for a person
   to type, fetch or merge. A person answers go or no-go, only where the
   consent is theirs.
9. **Data control is the app's choice.** Each app declares where a copy's
   data comes from. There is no single rule. In a shop, a copy always reads
   and writes the original site's data (catalogue, stock, orders). In a
   personal finance app, each copy keeps its own data and pulls only the
   app. Some apps merge both: shared data from the owner plus the member's
   own records next to it. The app's author declares this in the app's
   manifest, and a member's shaping cannot change it. Modes:
   - `upstream`: every data operation goes to the owner's app over the
     member route. Nothing is copied. This is a club, a shop or a team board.
   - `own`: the copy keeps its own data on the member's outpost. Only source
     and view come from the owner. This is personal finance or a diary.
   - `merge`: reads combine the owner's shared data with the member's own
     data, and the app names which records are whose. Writes to shared
     records go to the owner; writes to the member's own records stay local.
   The owner's data is never copied to a member's outpost in any mode. A
   pull never changes the mode; a new upstream version that changes it says
   so, as a change to the operations a copy uses (item 7, story 1c8c417e
   step 5).

Reuse, in this order, before anything is built:

| Git workflow | Already in the stack |
|---|---|
| fork | create an app from a starter; the owner's app takes the starter's place as the source |
| run and change your fork | wish, verify, preview, approve, undo on the local copy |
| pull request | a wish that becomes a candidate on the owner's host; the request on the owner's queue |
| review and merge | the owner's approve; redo of a stale candidate on the live version |
| pull from upstream | not built: taking a later upstream version into a changed copy |
| the API the fork calls | the app's operations as data (R8.1); they need a version a copy can be checked against |

Owner decision (2026-12-11): for now the git workflow is used as is.
Software shaping uses git itself for managing version changes and for
upstream sync; it does not build a second mechanism beside it.

Checked at source the same day (yoke `pkg/shape`): an app's source is
already a git repository, a candidate is a commit, and the service already
has the fork-side operations: `Incoming` and `Pull` (what the upstream has
that this copy lacks, and taking it), `Outgoing` and `Push` (verified local
changes not yet upstream, sent with an optional pull request), and
`PullSource` and `PushPatch` for a caller on another host. The fork loop is
therefore mostly wiring and automation of what exists: point a member's
copy at the owner's copy as its upstream, and have the member's agent run
these steps.

What ships at Sprint 837 is the request loop, also for members on laptops.
The fork loop is the gap.

Smallest first step (one story, to be planned in Sprint A or after it):
one member, one starter-made app, on two outposts. The member creates a
copy from the owner's app and runs it unchanged, shapes it locally with
the shared data still read from the owner, and pulls one later upstream
change into the changed copy, or is refused with the cause and the fix.
Promoting a change to the owner comes after, as its own story. No new verb is added unless an existing one
cannot carry the step.

### R10. Published apps: a developer's app is the upstream for many owners

Owner direction (2026-12-11). This is the developer's side of shaping. A
developer, often someone with expert knowledge of a field or a place,
publishes a shapeable app that strangers can take. Examples are a college
application tracker for Bay Area high schoolers, or one for a single named
high school, a recruiter pipeline, or a grant tracker. The developer
maintains the app and the data it relies on, so users need no custom
shaping. The developer decides how to earn from it: by time-based access,
or free with paid in-person consultancy. dhnt stays out of payment.

This is R9 with a different upstream. The developer owns the upstream app
and acts from the producer perspective. Each user owns their own copy, and
each person shapes their own view. dhnt's own starters are the case where
dhnt is the publisher. Nothing here is a new workflow. The work is to make
the R9 loop hold between a developer and many members who were not
invited one by one.

1. **Membership at scale, joined by the member.** The owner prefers
   membership, so the developer keeps a list of all users. A published app
   lets a person join it themselves as a member. Invitation-based
   membership stays as it is.
2. **Identity: the hybrid (owner decision, 2026-12-11).**
   - **Invited members keep email.** The owner typed that email to send
     the invitation, so nothing new is exposed. Nothing migrates.
   - **Self-joined members of a published app appear to the owner as a
     display name and a per-owner alias.** The alias is derived from the
     pair (owner, member), like OIDC pairwise subject identifiers: stable
     for one owner, different for every owner. Two developers cannot match
     their user lists, harvest addresses or reason about a person's
     identity across apps. The hub keeps the real email, as it does today.
   - **Email by consent.** A member can choose to share their email with
     one owner, for example to book a consultation. The choice is per owner
     and can be revoked.
   - **Reaching members.** An owner reaches an alias through the hub,
     which relays the notice to the member's own inbox and Today, with rate
     limits. The developer can contact every user without holding the
     list.
   - **Grants.** Audience grants (circles AND (groups OR emails)) also
     match an alias.
   - **What revoking does.** Revoking consent stops future disclosure. It
     cannot take an email back from an owner who already has it. The
     consent prompt and the publishing guide both say so.

   This extends the site's existing `visitor:<pseudonym>` principal. It does
   not replace email.
3. **Data the developer maintains.** A published app usually declares the
   R9 `merge` mode. The developer maintains the shared data: deadlines,
   requirements, prompts and target packs (`research-social-creators-bridge.md`,
   one source with many submissions). Each user's own records stay on their
   outpost. New shared data arrives through pull, behind the scenes, so
   "pull from upstream" (not built; Sprint 840 G4) is a prerequisite.
   - **Hosting the shared data (owner, 2026-12-11).** One developer's
     laptop or outpost cannot serve thousands of copies. The developer
     hosts the shared data on a third-party service they choose and own:
     a git host, cloud storage or a CDN. Copies read it from there as
     signed data. Neither the developer's outpost nor the dhnt hub serves
     it, which is the same thin-hub rule as everywhere else. Only what is
     truly live, such as a consultation request, goes to the developer
     directly.
4. **Trust, the first priority.** A stranger's app runs on the user's own
   machine.
   - **Signed releases.** The publisher signs releases with their card key,
     and a copy refuses to pull a release whose signature fails.
   - **Effects.** The app declares its effects in its shaping contract
     (network, files, credentials). A pull that widens the effects waits
     for the user's go and is never applied silently.
   - **Sandbox.** A user may run an unknown publisher's app in the
     existing sandbox.
5. **Terms are display only.** The manifest carries a `terms` block:
   license, a price as text, the developer's own checkout URL and a
   consultancy URL, such as the developer's `professional` starter.
   - **Paid access.** The developer takes payment off-platform and then
     grants access by alias. Time-limited access needs an expiry on app
     access grants. Profile write grants already have one; app audience
     grants show none at source, so verify and add it.
   - **What the developer sells.** Code that runs on a user's machine
     cannot be metered. The developer's lever is the maintained upstream
     data and their expertise, and the publishing guide says so.
6. **Discovery.** Published apps appear in the cross-network directory
   index (Sprint 841, story 6) with these fields: domain, region or
   locality, institution, audience, license and terms. Any vendor's
   assistant can then find "a college tracker for X High School" with an
   ordinary search.
7. **Official listing, abuse and takedown (owner, 2026-12-11).** Anyone
   may publish, but an **official listing** in the directory is a
   screened service, as freelancer marketplaces do it.
   - **Entry.** A listing comes by invitation, or by screening as a paid
     service: identity and handle verification, a review of the app's
     declared effects and terms, and an agreement to the listing terms.
     The fee and the screening criteria are the owner's to set.
   - **Directory results.** They mark each app as officially listed or
     not. An unlisted app still works for people who take it directly by
     its link.
   - **Report and delist.** Anyone can report an app or a handle. A
     listed app found harmful is delisted, and copies that pull from it
     are told why. Delisting never deletes a user's copy or data.
   - **Key loss or rotation.** A publisher who loses their signing key,
     or rotates it, re-binds the new key to their card through the
     screening path. Copies accept releases under the new key only after
     the change appears in the directory.
   - **Abuse limits.** Self-join and the notice relay keep the rate
     limits from item 2.
8. **The request loop.** A user's wish reaches the developer as a request.
   The developer shapes it and releases it, and every copy pulls it. The
   requests a developer receives show what their users want.

The hub side of items 1, 2 and 5 is a hosted-plane story. Its public face
is a wire contract for the alias principal, self-join and the notice relay.

### R11. Variants are owner-named facets

Owner, 2026-12-11: an app can come in variants: a public version, a
members-only version, gold and silver, or whatever names the owner or
developer chooses. The app shapes itself to the caller's identity as the
owner's app knows it. The design is the conductor's, by the owner's leave.

What exists. The owner's console stamps every request with the caller's
relationship: owner, member, account, visitor or anonymous. For a member it
also stamps the circle and the groups the owner defined (`X-Bashy-Facet`,
`X-Bashy-Circle`, `X-Bashy-Groups`). It strips any such header a caller
sends. Each starter maps that to facets it names in `cmd/server/facets.json`.
In club, `owner` matches `owner`, `admin` matches `member:admin`, `member`
matches `member` and `visitor` matches `*`. Each facet carries per-record
rights (`can`), a `status` (active or dormant) and a `fallback`. The app
reports `you.facet` and `you.can` in its JSON. The gap: each starter does
the matching in its own code (club `facets.go`), and nothing checks that a
facet's group exists.

1. **One term.** A variant is a facet whose name the owner chose. No
   "tier" or "variant" concept is added beside it (R1). The names are the
   owner's; the platform never interprets them.
2. **Declared, not coded.** `facets.json` at the app root becomes a shared
   format, `dhnt.facets/v1`. It is an ordered list, and the first match wins.
   Each entry has `name`, `when`, `can`, `status` and an optional
   `fallback`. The `when` grammar is `owner`, `member`, `member:GROUP`,
   `circle:NAME`, `account` and `*`. The owner's console evaluates the list
   and stamps the resulting app facet next to the relationship (one more
   console-to-app header, never accepted inbound). Any app, and every
   vendor's agent, then gets variants without code. Club's matcher becomes
   the reference test, not a copy each app keeps.
3. **Enforced where the data lives.** Rights are decided on the owner's app
   and nowhere else. A member's copy (R9, data mode `upstream`) reaches the
   owner's data through the relay with the member's own identity. The
   copy's own facet file cannot widen anything, so a silver member's copy
   cannot make itself gold. A copy in data mode `own` keeps its own
   variants for its own data.
4. **A facet changes rights and the view, not the app.** One app and one
   source. The view reads `you.facet` and `you.can` to show or hide
   sections and operations; there is no separate app per variant. The
   owner shapes the view of every facet. A member shapes only the view of
   their own copy (R9). A preview (R9 item 5) can be asked for as a named
   facet by the owner, so the owner sees what gold and public see before
   approving.
5. **Public and members-only are the `*` row.** With a `*` facet (say
   `public`), outsiders get that variant. Without one, outsiders are
   refused with the cause and the fix, as the outpost does since Sprint 840
   (not admitted, then how to be invited). A limited `teaser` facet gives
   outsiders a sample.
6. **Dormant until the owner switches it on.** A declared facet with
   `status: dormant` falls back, so a developer can ship gold before any
   owner sells it. The owner activates it as a shaping change, approved
   like any other.
7. **Checked.** `shape-lint` refuses three things:
   - a `member:GROUP` naming a group the owner does not have;
   - an active facet with no `can`;
   - a facet that falls back to itself.

   The conformance judge (conform) runs its pass once per active facet,
   against the app's JSON, and reports per facet.
8. **How a caller gets into a facet is not this item.** Being in `gold` is
   membership in the owner's `gold` group: the owner adds the member, or
   (R10 item 5) grants access by alias after an off-platform payment.
   Facets only read the group. Expiry is the grant's, as R10 item 5 says.

Reuse: relationship stamping and groups (yoke pkg/webconsole app_facet.go),
host grants (outpost grants.go), club `facets.json` and `facets.go`, the
starters' `you.facet` JSON, shape-lint, conform. New: the shared
`dhnt.facets/v1` reader evaluated by the console, one stamped header, and
the lint and conform checks.

## Sprints

Three sprints, in order, each small enough to redo: A is Sprint 828, B is
Sprint 829, C is Sprint 830 (host-local numbers). None starts before rc.50 (Sprint 827) settles;
each is reviewed with the owner before start. No store upload is part of
any of them (it waits for real use and the owner's go).

### Sprint A: one shape state for people and agents (yoke, bashy)

| Story | Change | Main files |
|---|---|---|
| A1 | `dhnt.shape/v1` schema and computation from facet, scopes and genie config | new file beside `yoke/pkg/webconsole/genie.go`; `app_facet.go`, `yoke/pkg/shape/service.go` |
| A2 | `bashy shape state --json`; endpoint under `/_shape/`; `<link rel>` from `injectGenie` | `bashy/internal/agentos/shape.go`, `genie.go` |
| A3 | Button reads the document; variants for live / request / personal / disabled / unavailable with reason and fix | `yoke/pkg/webconsole/artifact/genie.js`, `bashy/docs/software-shaping-design/` |
| A4 | Surface: `X-Bashy-Surface`, `you.surface`, `surfaces` in `facets.json`, shape-lint check, sub-app `disabled` + `root` | `app_facet.go`, starters under `bashy/examples/`, `shape-lint.bsh` |
| A5 | Words (facet, surface, carrier) and kb: update `create-a-shapeable-app-from-a-brief`, `commands-utils-tools.md` | `bashy/kb/defaults/pages/`, `bashy/docs/` |

Acceptance: for owner, member, visitor and anonymous on one starter, the
button variant and `bashy shape state --json` agree, by test; a sub-app
reports `disabled` with its root; an `unavailable` state names a fix.

### Sprint B: the extension carries shapeware to any site (yoke)

| Story | Change | Main files |
|---|---|---|
| B1 | Extension to hub pairing; `/mux` and `/dispatch` require it | `yoke/pkg/browser/live/server.go`, `mux.go`, `gate.go`, `background.js` |
| B2 | Packaged content script: detect a source-carried page, else draw the extension-carried button; honour the opt-out marker and the guard | `yoke/pkg/browser/live/extension/` (manifest, new content script) |
| B3 | `dhnt.site-shape/v1`, local store by origin, apply through `insertCSS`; `bashy browser` verbs to list, set, remove; same state document with `carrier: extension` | `yoke/cmds/browser/`, `yoke/pkg/browser/live/` |
| B4 | Side panel for companion views, reusing `browser beside` | `extension/`, `copysheet.go` |
| B5 | Wish on a site: the popup / panel Shape note produces a site shape through the existing route | `yoke/cmds/browser/shape.go` |
| B6 | Privacy policy and store disclosure text; kb page | `yoke/docs/browser-extension-privacy.md`, `yoke/docs/chrome-web-store-listing.md` |
| B7 | Share a site shape with a circle; a member adopts a copy, through the existing `bashy shape offer` / `adopt` path. Only declarative shape content crosses | `yoke/pkg/shape/`, `yoke/cmds/browser/` |

Acceptance: on a fixture third-party site, a wish changes the page, the
change survives a reload, `bashy shape state --url` reports it, the off
switch removes it; a shapeware-enabled fixture shows only its own button; a
sign-in fixture shows nothing; a shape offered to a circle is adopted by a
member and unseen by a non-member. Chrome and Edge, on the gate host.

### Sprint C: the personal layer (yoke)

| Story | Change | Main files |
|---|---|---|
| C1 | Preferences, global and per-site, applied by Sprint B's carrier | `yoke/cmds/browser/`, `yoke/pkg/browser/live/` |
| C2 | Visit memory for turned-on sites; CLI to read and forget | `yoke/pkg/browser/live/`, existing kb / OTel stores |
| C3 | Form sheet: map fields (existing `guard_field` classification) to profile values; click to fill | `yoke/pkg/browser/guard`, `sheets.go`, `yoke/pkg/social/profile_cmd.go` |
| C4 | Auto-fill grant per site and data kind | `yoke/pkg/contacts/scope_cmd.go` |
| C5 | Policy, disclosure and kb updates for stored data | `yoke/docs/` , `bashy/kb/defaults/pages/` |
| C6 | Circle-sourced preferences (offer / adopt) and form values from per-circle profile cards, each value naming its source; the circle is the hard boundary; visit memory is never shared | `yoke/pkg/social/profile_cmd.go`, `yoke/pkg/contacts/scope_cmd.go` |
| C7 | A circle member with no outpost receives, views and accepts a shared shape or preference set through the dhnt cloud; content stays in the circle's own store; applying it in a browser still needs a carrier | public wire protocol; `yoke/pkg/shape/` |

Acceptance: a fixture form shows the sheet with only in-scope values; a
secret field is never offered; without a grant nothing is filled on load;
memory is empty for a site that was not turned on; forget removes it; a
circle's card value reaches a member's sheet with its source shown and
never a non-member's.

### Sprint D: a catalog of example shapes for well-known sites (bashy, yoke)

Companion sprint (owner request 2026-12-10), Sprint 831. The catalog is
both the set of examples a person or agent starts from and the e2e test
corpus for runtime shaping. Depends on Sprint B; can run beside Sprint C.

| Story | Change |
|---|---|
| D1 | Catalog format: one YAML entry per site (origin globs, category, example shapes in `dhnt.site-shape/v1`, surfaces, facet, last checked); lint refuses script |
| D2 | Verbs to list, find, show and apply an entry; the button offers a matching entry, applied on the person's click |
| D3 | First entries: about ten well-known public sites across categories with the common shapes (reader layout, larger text, summary or table view, translation view, mobile width) |
| D4 | Worked examples: one page as a visitor shape on each surface, and as shapeware at source with facets, scopes and surfaces, on a fixture we own |
| D5 | Freshness check: find entries a site's redesign has broken, mark them stale, file a todo |
| D6 | Propose a person's own shape to the catalog through the feedback loop; kb page |
| D7 | The catalog is the e2e corpus: a fixture page we own per category, one table-driven walk over every entry and surface; also drives the Sprint B and C checks |

Boundaries: public pages only; nothing on sign-in, consent or payment
pages; an entry holds an address pattern and selectors, never a site's
content, logo or brand; a site that opts out is not listed. Example shapes
do not remove ads, paywalls or consent notices. First entries: Wikipedia
(reference) and arXiv (research).

Two test lanes: the sandbox lane (fixtures only, no network, gating, minutes)
and the live lane (D5 against the real sites, never gating).

Acceptance: the catalog lints; the catalog walk passes on the gate host in
Chrome and Edge; an entry is listed, found, shown and applied with `--json`;
the button offers a matching entry; a broken fixture selector fails the walk
by entry name.

## Policy, privacy and governance

The owner delegated these choices for Sprints 828 to 831 to the planning
agent (2026-12-10). Decided so far, all on the conservative side:

- Example shapes do not remove ads, paywalls or consent notices.
- The catalog holds address patterns and selectors only, never a site's
  content, logo or brand; fixtures are written by us.
- A member with no outpost can receive, view and accept a shared shape; the
  extension keeps talking only to the local hub.
- Checks against real sites use a site's public API where it has one and
  keep to its rate limits and robots rules.

## Non-goals

- Agent-written script on pages (`chrome.userScripts`); Safari and Firefox.
- Rendering one app's view inside another (sub-app views in today).
- Per-surface wish scoping (a wish that changes only the mobile view).
- Renaming `perspective`; any change to submit-time authorization.
- Store upload, hosted-plane changes, anything on the hub side of cloudbox.

## Risks

- **Store review**: a content script on all sites plus stored data changes
  the review posture; B6 and C5 land before any upload is considered.
- **Page breakage** from CSS shapes: per-site off switch and reapply-on-load
  only after the page settles.
- **Personal data reaching a page**: pairing (B1) precedes all of it; the
  sheet default keeps the person's click between data and page.
- **Scope**: each sprint is additive; a starter's `facets.json` gains one
  optional key, so no migration.

## Verification

Every sprint in this plan also runs the four data-and-view checks of R8 on what it delivers. A story that touches a member's copy of an owner's app names which loop of R9 it serves, the fork loop or the request loop.

- Sprint A: Go unit tests in `yoke/pkg/webconsole` and `yoke/pkg/shape`;
  the starters' `contract.bsh` and `shape-lint`; `bashy shape state --json`
  per facet against a running starter.
- Sprints B and C: `chrome-ext-test` and `browser-regression` (yoke
  `dag.md`), the opt-in extension e2e (`TestExtensionE2E`) on the gate host
  across Chrome and Edge, never on the dev box; an agent answers every
  approval in the tests, so no run waits for a person.
- All: start on current heads (`bashy mod drift`), provenance trailers on
  every commit, pins bumped producer first.

