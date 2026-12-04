# niwota profile page — Part 1 page specification

Part 1 of Sprint 782 Story T3 (`60e1fbfb9acf`, merging S8, S9 and S10).
This document specifies only the pages and their contract. Shaping
(Part 2) reuses the existing shaping workflow unchanged; no code, no new
operation and no new REST surface is introduced here. The contact-card
fields, visibility and selection rules are those of
[design-contact-card.md](design-contact-card.md); the agent-ready
behaviour is that of [agent-ready-sites.md](agent-ready-sites.md).
Hosts are named by role only.

## 1. The three pages

All three pages are served from the `niwota.info` origin by the hosted
front door (routing only, no new service). The profile identifier is
the opaque, randomly generated id of the contact-card contract.

| Page | Route | Answers | Content |
| --- | --- | --- | --- |
| Root landing | `GET /` | `200` for every viewer | What niwota is, how a profile page is addressed (`/<id>`), and how an owner shapes a page. No profile card, no directory, no search. |
| Default profile page | `GET /<id>` | `200` with the selected card, otherwise the not-found page | The one card the viewer is entitled to (see §5), rendered from the card fields of §3, or the shaped variant for that viewer's circle when one is live (see §4). |
| Not-found page | any unknown, hidden or ineligible `/<id>`, and any other unknown path | `404` | One fixed page, identical in every case (see §5). No login redirect. |

`HEAD` on a profile route returns the same status and headers as the
corresponding `GET`, with no body. No web-only operation is added: every
operation on a profile remains available through the CLI (and, from
their schemas, MCP) exactly as before.

## 2. Shared chrome, tokens, type and fonts

The three pages share one chrome in the `dhnt.io` and `tessaro.sh`
family: the same template, the same design tokens, the same type scale
and the same self-hosted fonts, with niwota's own accent in the shared
band. A shaped variant keeps this chrome (§4).

### 2.1 Chrome

- **Header band.** A single full-width band at the top of every page.
  Inside it, left-aligned: the existing dhnt mark from the shared brand
  files, then the word **niwota** beside the mark. No new mark is made
  for niwota. The band carries no navigation beyond a link on the mark
  and word to `/`.
- **Icons.** The favicon and the touch icon are the existing files from
  the shared brand set: the SVG mark (with its dark colorway for dark
  browser chrome), the 32 px PNG fallback, and the 180 px touch icon.
- **Body.** One centred column, maximum width `44rem`, side padding
  `1rem`. Content is server-rendered semantic HTML with declared
  section ids; the no-JavaScript rendering is the full page.
- **Footer.** One line: the word niwota, the page revision, and the
  agent-ready pointer (`#agents`, §6).
- **Agent note.** The one-line agent-ready note is first in the DOM and
  the full `## For agents {#agents}` block follows the content, as in
  the agent-ready sites design; error pages carry the same note.

### 2.2 Tokens

One token set, expressed as CSS custom properties on `:root`. A shaped
variant may use only these tokens (§4).

| Token | Value | Use |
| --- | --- | --- |
| `--accent` | niwota accent in the shared band (one hue, with a dark-surface variant meeting §4 contrast) | Band rule, link underline, focus ring |
| `--ink` | near-black text on light surfaces | Body text |
| `--paper` | light surface | Page background |
| `--muted` | secondary text, AA on `--paper` | Captions, footer |
| `--line` | hairline | Band and section rules |
| `--card` | card surface | The profile card block |
| `--radius` | the family corner radius | Card and embed block |
| `--space-1` … `--space-4` | the family spacing steps | Layout rhythm |

The light and dark surface variants of every colour token ship in the
same document (`prefers-color-scheme`); colour alone never carries
meaning, and the mark stays recognisable in one colour.

### 2.3 Type scale and fonts

- **Scale** (the family scale): base `16px/1.6`; page title one step
  up; section headings one step up from body; captions one step down.
  Headings and body share the family ramp — no page invents a size.
- **Fonts.** The family text face and display face, **self-hosted**
  from the page origin (WOFF2, subset, `font-display: swap`), with the
  system-ui stack as fallback. A page document loads its fonts from
  its own origin only; it never requests a font (or anything else)
  from a third-party host (see §4). Review 2026-12-03: the family has
  no self-hosted font files yet, so until it does the pages name the
  family faces, fall back to system-ui and make no font request.

## 3. Card fields a variant may show, and the source of each

A profile page shows **one whole card and nothing else**: the card
selected for the viewer by §5. It never fills a field from another
card, and never shows a field the selected card does not carry. Empty
scalars and empty lists are omitted; an omitted `embed` renders zero
embed blocks and a populated one renders exactly one.

| Page field | Card field (source: the selected card in the hosted profile store) | Rendering |
| --- | --- | --- |
| Display name | `display_name` | The card's heading, verbatim |
| Emails | `emails[]` | One `mailto:` link per entry, in stored order |
| Phones | `phones[]` | One `tel:` link per entry, in stored order |
| Links | `links[]` | One link per entry, in stored order; absolute HTTP/HTTPS only |
| Agent routes | `agents[]`, each `name`, `sphere_chat`, `a2a_card_url`, `mcp_endpoint` | The “For agents” block: the role address (`name`), whether sphere chat is open, and the A2A card / MCP links when present. No other agent detail is shown |
| Embed | `embed` (at most one URL) | At most one embed block naming the selected card's URL. The page document does not fetch it; following it is the viewer's act |

Caps, types and validation are exactly those of the contact-card
contract (cards per profile, per-field sizes, URL rules). There is no
upload and no field beyond this table: a page — default or shaped —
has no source for any other personal data, so none can appear.

## 4. The page document and the shaping contract

### 4.1 One self-contained document

Each page — landing, default profile page, not-found page, and every
shaped variant — is **one self-contained static HTML document with its
CSS in the document and no scripts**:

- no `<script>` of any kind, no event handlers, no JavaScript URLs;
- works in full with JavaScript disabled, absent or blocked;
- the document itself makes **no external requests**: no third-party
  fonts, styles, images, frames or fetches. Links (card links, agent
  routes, the embed reference) are navigation targets only and are
  never loaded by the page;
- the dhnt mark and icons are the shared brand files served from the
  same origin (inline SVG for the in-band mark is permitted and
  preferred, so the band needs no request at all);
- size cap: the document is at most **64 KiB** of UTF-8, not counting
  the card's own field values. Review 2026-12-03: a card at the
  contact-card contract's maximums is larger than 64 KiB by itself, and
  a page never truncates or refuses a valid card.

### 4.2 What a shaped candidate may and may not change

Part 2 shapes a page through the existing shaping workflow, unchanged,
with **the circle as a parameter**: one workflow, keyed by circle,
where `public` and `private` are circle names like any other, so one
code path serves every circle. The sequence is the existing one —
wish, candidate, preview as that audience, owner approves, live, undo
to the previous approved version — from a paired machine with
`bashy shape` or from a vendor assistant on the shaping profile. The
approval is the shaping workflow's own owner approval. Writing the
reference uses the write access of T1; no second mechanism is added.

A candidate for a circle's variant is judged against this contract:

**A candidate MAY change**

- layout, order and grouping of the blocks built from §3 fields;
- spacing, and the use of the §2 tokens (including the accent);
- which of the selected card's populated fields are emphasised,
  provided every populated field remains present and reachable;
- framing copy that carries no personal data (headings, labels).

**A candidate MAY NOT change**

- any card field value, any link target, any agent route, or the
  embed URL — the page is built from that audience's card fields only;
- the chrome identity: the dhnt mark, the word niwota beside it, the
  favicon and touch icon, or the footer revision line;
- the selection, visibility or serving behaviour of §5;
- the document form: it must stay one self-contained static HTML+CSS
  document, no scripts, no external requests, within the 64 KiB cap;
- accessibility: it must meet **WCAG 2.2 AA** (contrast on both
  surface variants included), be axe-clean, keep the semantic order
  and section ids, and work without JavaScript.

A candidate that breaks any “may not” fails verification and is never
previewed as approvable. With no approved variant, the default page
is served (§5).

## 5. Serving rule per viewer, and safety assertions

Selection first applies the contact-card visibility gate, then picks
the exact circle card, then the public fallback — never a field-level
mix. Shaping sits on top of selection only: a viewer who is entitled
to a card sees that circle's approved shaped variant when one is live,
and the default rendering of the same card otherwise.

| Viewer (relationship to the owner) | What is served |
| --- | --- |
| Owner, on a viewer route | The public card if present (default rendering or its approved variant), else the not-found page |
| Active member, in the owner's circle for them | That circle's card — its approved variant when live, else the default page; if that card is absent, the public card likewise; if neither, the not-found page |
| Signed-in nonmember, or anonymous | The public card when the profile is `public` and a public card exists (default or its approved variant); otherwise the not-found page |
| Anyone, when the owner's machine is offline | The default page (or the not-found page, per the rows above). A shaped variant is never required to answer |

Unknown ids, hidden profiles and profiles with no eligible card all
stay the **identical not-found page**: same status, body, content
type, cache policy and externally visible headers, on both the id and
email lookup forms and on the page, including `HEAD`.

Each assertion below is a testable statement; Part 2's delivery is
not accepted until each has a passing test.

- **S1 — Own circle only.** Given profiles with distinct cards (and
  distinct approved variants) for two circles, a viewer in the first
  circle receives only the first circle's card/variant; the response
  contains no field and no byte unique to the second circle's variant.
- **S2 — Never another circle, never private.** No viewer ever
  receives another circle's variant; in particular an anonymous or
  nonmember viewer never receives any circle variant, and no viewer
  except as §5's table allows ever receives the `private` circle's
  variant.
- **S3 — Fallback order.** An entitled member whose circle has no
  card receives the public card (or its variant) when present, and
  the identical not-found page when absent; an existing card with
  empty fields still wins over the public card.
- **S4 — Not-found parity.** For unknown, hidden and
  no-eligible-card ids, the page and both lookup forms return
  byte-identical `404` responses (status, body, content type, cache
  headers), with no profile-specific metadata.
- **S5 — No shared caching between audiences.** Every viewer and
  management response carries `Cache-Control: private, no-store`;
  a response cached for one viewer identity is never served to
  another, and a visibility, membership or variant change takes
  effect on the next request.
- **S6 — Hub holds no content.** The hub stores no page and no card
  content (§6); serving a variant follows its digest-pinned
  reference, and a reference whose digest does not match is refused,
  falling back to the default page.
- **S7 — Offline owner.** With the owner's machine offline, every
  entitled request is answered with the default page (or the
  identical not-found page) and no request waits on or fails over to
  the shaped variant.
- **S8 — Form of every served variant.** Every live variant, checked
  at approval and at serve time, is one self-contained HTML+CSS
  document of at most 64 KiB, contains no script, issues no external
  request, and passes AA / axe-clean checks with JavaScript disabled.

## 6. What the hub stores (public contract)

In public-contract wording only: for each profile, the hub stores the
profile's visibility and cards (the contact-card contract), and, per
variant, **one digest-pinned reference and no content** — the circle
key, the digest of the approved page document, and the pointer to the
previous approved version for undo. The hub never stores the rendered
page. Content lives with its owner; the hub's reference is how a
serving host by role knows which approved variant, if any, is live
for a circle, and the digest is how it knows the bytes it serves are
the bytes the owner approved.

The pages also keep the agent-ready contract of the family: the
in-page agent block and the revision identifier (the Markdown and JSON
twins are a follow-up, not part of Part 1), so a person and an agent read the same card at the same
revision. No token ever appears in a page, a response, a log or a
record.

## 7. Not in Part 1

Shaped variants themselves, the business demo (a sector, a region and
a consumer-group variant, with wish texts and before/after evidence),
and any hosted change beyond filing the hosted work in the hosted
store against this public contract. Part 1 claims only the three
pages above, in the family chrome, meeting §4.1 and §5.

## Part 2 mechanism

### Existing contracts and scope

- The shipped shaping loop is an isolated wish and candidate, trusted verification,
  preview, explicit activation and reversible versions. Lift gives an existing
  surface a shapeware contract. Register it as the existing **shaped app**
  (`bashy app add APP --type shaped --source SOURCE`). Use the app's frozen
  verifier to run its `conform` assertions against §4. The static Hello World
  app supplies the lifecycle example, and the shaped site supplies the revision
  and representation contract. [Hello World](../bashy/examples/shaping/hello-world/README.md),
  [lift runbook](../bashy/kb/defaults/pages/shapeware-lift-app.md),
  [shaped site](../bashy/examples/shaping/site/README.md),
  [agent-ready sites](agent-ready-sites.md)
- The website example's visitor wishes (`website.bsh wishes ls|add|rm`) manage
  curated, visitor-local presentation choices. An out-of-scope member's
  `shape_wish` instead files a request for the owner. Check the owner queue
  with `bashy shape status APP` or `shape_list` and inspect it with
  `bashy shape show APP ID` or `shape_show`. The owner can make the requested
  change by issuing a wish for the same target. An addressed hand-off, where
  available, uses `room_brief` and `shape_handoff` (`request`, `claim`,
  `candidate`, `approve` or `deny`, `show`). The fleet side uses
  `bashy meet shape list|claim|candidate`. A hand-off's candidate is a
  reference and the requester's decision settles the hand-off only.
  [Website example](../bashy/examples/shaping/website/README.md),
  [website KB](../bashy/kb/defaults/pages/shaping-enable-an-existing-website.md),
  [typed shape tools](vendor-chat-gateway-mvp.md#typed-shape-tools-sprint-767-v2),
  [shape hand-off wire](vendor-chat-gateway-mvp.md#shape-hand-off-wire-contract-sprint-767-v14)
- Sprints 772 and 773 use one owner-shaped workflow through the same plugin
  for both vendors. The shaping profile (`/mcp/shape`) allows the eight
  typed shape tools, `apps_list`, `app_open` and digest-bound `approve`.
  The direct owner wish needs no room hand-off. Those room tools, generic
  `run` and general profile writes are outside this profile.
  [Sprint 772 qualification](tessaro-qualify-772.md),
  [Sprint 773 package story](todo/4be541985dc4-prepare-tessaro-plugin-submissions-for-openai-and.md),
  [plugin skill](../bashy/examples/vendor-gateway/plugin/skills/bashy-shapeware/SKILL.md)
- Use the owner's existing circle assignment for each member, with the shipped
  default circle behavior. The built-in names are suggestions and the owner
  can choose valid custom slugs. Part 2 uses only that default membership
  assignment, without group, role or secondary audience rules.
  `public` and `private` go through the same variant key path as other keys.
  The contact-card contract still reserves `public` for fallback and
  `owner` from member assignment, and applies visibility before selection.
  A `private` visibility setting grants no audience access. The `private`
  variant is reachable on a viewer route only when the existing selector
  actually picks that card for an eligible member.
  [Contact-card selection](design-contact-card.md#visibility-and-card-selection),
  [Sprint 782 triage](sprint-782-master-execution-plan.md#owner-triage-reuse-what-exists)
- The hub coordinates, routes and holds references. The owner's host issues
  read-only, time-boxed access to one object through its own endpoint, directly
  or via its satellite. The contact-card configuration already on the profile
  wire remains the source of the default rendering. The thin-hub rule applies
  to the new shaped documents and shaping state.
  [Thin-hub rule](design-agent-ui-portal.md#dhnt-is-a-thin-hub-requests-in-references-out-owner-2026-12-01),
  [T1 write grant](design-contact-card.md#paired-machine-write-approval-sprint-782-proposal)

### The unit and lifecycle

Lift the profile page surface once. Instantiate the same shaped-app template
on the owner's machine, with one registered target per circle. Its fixed
binding is the owner's profile and one existing card key. The circle parameter
is resolved to that target's ordinary `APP` argument on both surfaces. The
registration supplies the binding, so the wish text, caller principal and
page path cannot select a different circle. The app's owner-only shaping input
is the one card snapshot for that key. Build one static UTF-8 HTML document
with inline CSS from §3, including all populated fields and meeting §4. The
candidate, immutable approved bytes, and version history all live on the
owner's machine. Read the card through the paired owner's management read
and select its one key before passing any card data to the shaping agent.
Pin the approved document's SHA-256 over its exact bytes.

`APP` below is the registered target for the chosen circle, `ID` is the
returned candidate ID, and `HOST` is the discovered routing value for the
owner's machine. The paired agent uses the owner host's Bashy runtime.
For the existing authenticated console route from another paired machine,
use `bashy shape --remote CONSOLE --cookie-file SESSION_FILE …` with the same
subcommands. The session supplies caller identity. On the shaping profile,
take routing values from `apps_list` and `shape_list`, and use `app_open`
to inspect the target. Each typed call takes `host: HOST, app: APP` plus
the operand shown.

The typed-tool table describes `shape_undo` with an ID. The shipped
shaping-profile workflow and typed command use only the app for undo, since
the predecessor comes from that app's history.
[Typed command atlas](../yoke/pkg/atlas/typed.go),
[plugin rollback case](../bashy/examples/vendor-gateway/plugin/REVIEWERS.md)

| Step | Paired machine | Vendor assistant on the shaping profile |
| --- | --- | --- |
| Wish | `bashy shape wish APP 'WISH'` uses the owner's configured shaping agent. | `shape_wish` with `request: WISH`. |
| Candidate | `bashy shape show APP ID`, `bashy shape diff APP ID`, then `bashy shape verify APP ID`. Keep the live page unchanged. | `shape_show`, `shape_diff`, `shape_verify`, each with `id: ID`. A failed check blocks approval. |
| Preview as the circle | `bashy shape preview APP ID`. Open the authenticated isolated preview, which renders that target's card. The remote CLI currently lacks a preview mapping. Reuse the existing authenticated console preview URL in its result, with the same candidate lookup and owner check. | `shape_preview` with `id: ID`. Open the authorized preview as the owner inspecting the circle's document. It neither takes a viewer identity nor changes membership. |
| Owner approval | The owner runs `bashy shape approve APP ID` after reviewing that preview. The trusted verifier runs again. | `shape_approve` with `id: ID` is gated and settles on the existing pull route. After the owner's explicit decision, use `approve` with the returned approval ID, digest and routing reference. |
| Live | `bashy shape status APP` and `bashy shape history APP` show the active revision and history. Check publication has settled, then load `/<id>` as an actual eligible viewer. | Inspect `shape_list` and `shape_show`, and use `app_open` for the approved app view. Check publication has settled and verify the profile page with the eligible viewer session. |
| Undo | The owner runs `bashy shape undo APP`. The trusted gate restores the previous approved document for that circle, or the default if this was the first publication. | `shape_undo` with the app routing fields, then settle its fresh digest-bound request through `approve`. Confirm the resulting revision and the viewer page. |

Owner approval is required for every activation and undo. Keep the existing
shaping approvals, ownership checks, budget and idempotency. On the pull
route the approval digest binds the command and target. The publication
step additionally checks that the verified document digest is the one from
the reviewed immutable candidate, or the exact approved undo target. Approve
a fresh candidate if the bytes, base or selected card changed after preview.
The CLI and tools call the same host implementation. The existing
`app` operand already carries the circle binding, so a new `--circle` flag,
MCP tool or pull-route directive is unnecessary.
[CLI and remote mapping](../bashy/internal/agentos/shape_remote.go),
[typed operands](../yoke/pkg/atlas/typed.go),
[plugin reviewer cases](../bashy/examples/vendor-gateway/plugin/REVIEWERS.md)

### Publish one reference through T1

The public profile contract needs one optional, owner-only variant map on
the existing `GET /api/v1/profile` and conditional `PUT /api/v1/profile`.
Today these operations carry visibility and cards only. Key the map by
circle. Each entry holds the current digest-pinned owner-host artifact
reference and one pointer to the previous approved version for undo. The
current reference is an opaque locator for the designated paired app and
immutable revision plus the document digest. The previous pointer names a
version of that same target, with its digest, or is absent for the first
approval. A locator confers no read authority. Keep HTML, CSS, card snapshot
copies, candidate state, approval history and expiring read credentials
out of the variant map and out of viewer lookups.

Add a publication step to the existing `shape approve` and `shape undo`
operations for this app template. The host first makes the verified immutable
version available locally. It then reads the current management configuration
and uses the existing `PUT` with `If-Match` to move just that circle's
reference, preserving the other configuration. The reference change is
the point at which the new document becomes live. Undo moves the reference
to the checked predecessor, or clears the entry. When a card changes or is
removed, clear its affected reference atomically with that write. An older
client omitting the new map preserves entries for unaffected cards. On a
conflict, read again. Retry only if the approved card and expected current
reference still match, or recognize the exact already-applied change. A
stale approval must not overwrite a newer reference. Pending grant or
failed write leaves the viewer's prior selection in force. Retain the
same approved transition for retry and report publication as pending until
the reference write settles.

Use T1 as written. If the paired host lacks `profile:write`, request or
reuse a grant on `POST /api/v1/tokens`. An independently authenticated owner
answers through `bashy approve allow APPROVAL_ID` with T1's issuer,
owner vault reference and digest options, or the existing owner-session
`approve` for that grant. The shaping profile's `approve` settles shaping
decisions only. The same active pairing redeems the grant on retry, saves it
straight to the vault, and uses it on the conditional profile write. The
grant authorizes the write, and the shape decision authorizes the exact
version transition. A denial leaves the reference unchanged. Tokens stay
out of arguments, output, logs, records and model context.
[Profile wire and T1](design-contact-card.md#public-wire-contract)

### Serve through the existing app route

1. At the Part 1 selection seam, authenticate the request and choose the card
   first under §5. A missing or ineligible card gets the fixed 404 before any
   variant lookup. Resolve only the approved reference for the selected key.
2. The profile serving host fetches the approved bytes from the owner's
   machine over the existing outpost app route
   `/matrix/h/<host>/app/<app>/<index_path>`, using the direct or satellite
   path to the registered app. The route can already open a shared app. Its
   public contract does not carry an expiring read for a single approved
   object. Add that narrow read on the same app mount. The owner app resolves
   the opaque locator to the approved revision and issues a short-lived,
   read-only reference bound to the authenticated serving request, selected
   card key and digest. Use a one-use read where the host can enforce it.
   Keep it off viewer URLs and out of logs. The owner
   app admits this read only from the authorized serving host acting for
   that selection. The ordinary app URL and a guessed digest confer no
   access to candidate or variant bytes. [App route](vendor-chat-gateway-mvp.md#decisions),
   [thin-hub rule](design-agent-ui-portal.md#dhnt-is-a-thin-hub-requests-in-references-out-owner-2026-12-01)
3. Buffer at most 64 KiB in the serving request, require valid UTF-8 and the
   static-document checks, and compare the computed SHA-256 to the pinned
   digest before sending any variant bytes or variant-specific headers.
   The host issues reads only for bytes that passed the trusted §4 verifier,
   including the accessibility checks. Matching that digest carries the
   approval-time accessibility result to serve time. Serve those exact bytes.
   Keep the agent-ready revision and card twins aligned with the selected
   card and response revision. The preview and management routes stay
   authenticated and send `Cache-Control: private, no-store` as do viewer
   responses. The owner's disk holds its immutable versions. The serving
   host retains only the request buffer, including for `HEAD` validation.
   The hub and intermediaries keep no variant body cache or shared audience
   decision. Resolve visibility, membership and the reference on each request.
4. If the owner host is known offline, go straight to the default rendering
   of the already selected card. If the host drops during an online read, use
   a bounded read deadline and fall back before sending the response.
   A missing, refused, expired, oversized or mismatched object takes the same
   default path. An ineligible request still gets the same 404. Neither case
   borrows another variant, including the public variant.

### Wire, fixed at integration (2026-12-03)

The two sides were written in parallel; these are the names both use.

**Variant map** on the owner's profile read and conditional write, omitted
when empty:

```json
"variants": {
  "<circle>": {
    "current":  {"host": "...", "app": "...", "revision": "...", "digest": "sha256:<64 hex>"},
    "previous": {"revision": "...", "digest": "sha256:<64 hex>"}
  }
}
```

- A write that omits the map keeps the stored entries. A write that carries
  it replaces it, so `{}` clears it. Undo writes the previous version as
  current, or leaves the circle out.
- A key must name a stored card (422 otherwise). An unknown member inside an
  entry is 400. A write that changes or removes a card clears that circle's
  entry in the same write. Authority and `If-Match` are those of any profile
  write.
- `host` and `app` are one path segment each; `revision` matches
  `[A-Za-z0-9._:-]{1,128}`. A locator naming a host that is not the profile
  owner's is never read.

**Single-object read** on the app mount of the owner's machine. Only the
serving hub's own read carries the stamp header; it is stripped from every
proxied caller request.

1. `POST /app/<app>/variant/read`, header `X-Periscope-Serving:
   profile-variant`, body `{"revision", "circle", "digest", "request"}`
   where `request` is a random id for this serving request. Answer 200 with
   `{"reference": "<opaque, at most 1024 bytes>", "expires_in": <seconds>}`
   only when the revision is an approved immutable version of this app, the
   app is bound to that circle and the digest is that version's. Anything
   else is not 200.
2. `GET /app/<app>/variant/object`, headers `X-Periscope-Serving:
   profile-variant`, `X-Variant-Read: <reference>`, `X-Variant-Request:
   <the same id>`. Answer 200 with the exact approved bytes as the whole
   body, redeemable once and before expiry. Anything else is not 200.

The owner side refuses both paths without the stamp, admits them even for an
app that requires sign-in (the hub sends no user or role), keeps the
reference out of logs, and never answers with candidate or unapproved bytes.

Serving decisions: both steps share one deadline of 3 seconds; a host counts
as offline with no registry entry, a departing mark, no tunnel, or no
successful poll for three poll intervals; the buffer is 64 KiB plus the
selected card's field values; a variant is sent with exactly the default
page's headers. An owner machine attached through a satellite (the usual case: a master
hub has no tunnel of its own) is read over the route the gateway already
uses for such a machine. Conductor decision 2026-12-03, open to the
owner's review: for one read the serving hub mints a token for the
profile's owner that can do nothing but this read (`profile:serve`), lives
one minute and is deleted when the read returns; the satellite accepts it
on one route, checks that the machine belongs to that owner and is online
there, performs the two-step read on the machine's tunnel itself and is
the only party that adds the stamp. A viewer's own credential never
reaches the satellite or the machine.

### Acceptance tests

These are Part 2 tests to add. File the hosted cases in the hosted store
against the public contract. Use distinct synthetic whole cards and distinct
variant markers, so an accidental mix is observable.

| §5 assertion | Test and location |
| --- | --- |
| S1 | **Hosted.** Publish two marked circle variants for one profile. Alternate active members on the same URL. Compare each result to its own approved bytes and assert the other circle's sentinel field and markup are absent, including from the twins. |
| S2 | **Yoke** `pkg/social` and **hosted** viewer/app-route tests. Exercise anonymous, nonmember, pending, revoked, reverse-direction membership, an owner on the viewer route and a member in the wrong circle. Attempt to supply the private or other circle's key, locator and digest directly. Assert that only the selected public page or fixed 404 is returned where eligible, and direct unauthorized artifact reads are refused. Also prove that a member explicitly assigned to `private` receives it only when selection permits. |
| S3 | **Yoke** `pkg/social` selection fixtures and **hosted** seam test. Remove a member's circle card and observe the approved public page. Remove its variant and observe the default public page. Remove the public card and observe the fixed 404. Restore an empty exact card and prove it wins without borrowing any field. |
| S4 | **Yoke** profile contract fixtures and **hosted** route test. Compare unknown, hidden and no-eligible-card responses on the profile page and on both lookup forms. Match status, body, content type and externally visible headers per surface, with an empty `HEAD` body and matching `GET` status and headers. |
| S5 | **Hosted.** Alternate viewer and owner sessions through one proxy on the same URLs. Assert `private, no-store` on viewer, preview and management responses, including errors. Change membership, visibility and the live reference without changing the URL. The next request reflects each change with no reused body, conditional response or audience decision. |
| S6 | **Yoke** `pkg/social` and **hosted** profile wire and serving tests. Exercise grant denial, redemption, stale `If-Match`, exact retry and one-circle undo. Inspect persisted variant state after two approvals for a single current entry and predecessor pointer, with no page, card snapshot or credential. Submit mismatched or expired artifact reads and assert default headers and body, zero bad variant bytes, and no credentials in output, logs, records or model/tool payloads. |
| S7 | **Hosted.** With a valid reference, disconnect the owner's machine before the request and assert no artifact read is attempted. Check the selected card's default and the ineligible 404, then drop a connection mid-read and assert bounded fallback with zero partial bytes. |
| S8 | **Bashy** shaped-app frozen `conform` checks and **hosted** serve test. Feed valid fixtures plus over-cap, malformed UTF-8, script/event/JS URL, remote-load, invalid card data and accessibility failures. Verify approval rejects each failure. For valid fixtures compare the served bytes to the digest of the approved document and run AA checks (including both palettes), axe and a no-JavaScript render with network capture. Corrupt the object after approval and assert fallback before response bytes are committed. |

### Rejected mechanisms

- A separate workflow or tool for each audience would duplicate approval,
  verification and rollback. The single shaped-app template and its
  existing target operand already isolate versions.
- Treating a circle as a principal, a viewer-supplied parameter or an
  instruction in the wish would let the caller influence authorization.
  Only the owner registration controls which card the app can shape.
- Using visitor personalization, the room hand-off decision or a second
  publish command for activation would move publication out of the one
  owner-approved version transition.
- Uploading HTML to the hub, a CDN, or a common cache would retain content
  past audience changes and would bypass the offline default. Redirecting a
  viewer to the artifact would expose the reference and bypass the
  profile's byte check. A generic fetch endpoint or a broader token adds
  authority without helping this single-object read.

### Business demo

Use one repair-products business fixture with three owner-defined circles.
Prepare their whole cards with the existing
`bashy profile card set --circle C FIELD=VALUE` and assign synthetic members
with the existing membership commands. Resolve each circle to its registered
app before issuing the command. In a vendor assistant use the same wish
verbatim as `shape_wish.request`, with the discovered owner host and app for
that circle, and follow the verification, preview, approval and undo steps
above.

| Audience | Wish text and paired command |
| --- | --- |
| Sector · `repair-retail` | `bashy shape wish "$sector_app" 'For repair retailers, place the existing business contact and links first under “Retail inquiries”. Keep all populated fields and the shared niwota chrome.'` |
| Region · `nordic-region` | `bashy shape wish "$region_app" 'For the Nordic-region audience, group the existing contact methods under “Regional contacts” and place their links immediately below. Keep every value and destination as supplied.'` |
| Consumer group · `home-repair` | `bashy shape wish "$consumer_app" 'For home-repair customers, lead with their existing help links under “Get repair help” and place the existing contact methods next. Keep all populated fields, with no added claims or destinations.'` |

For each circle, take before and after screenshots as its actual viewer on
the same profile URL, with the after capture taken after the reference
settles. Record the wish, exact command or assistant prompt, verdict,
approved digest and undo result. Use the public/default viewer as a control.
Include that evidence in the Part 2 delivery note only for the steps observed.
