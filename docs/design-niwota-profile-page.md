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
