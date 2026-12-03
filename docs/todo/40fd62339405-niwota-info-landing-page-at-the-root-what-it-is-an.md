---
id: 40fd62339405
kind: feature
title: 'niwota.info landing page at the root: what it is and how to make your card (root answers 200; unknown and hidden ids stay identical 404s)'
seq: 3510
status: todo
priority: p2
labels:
    - hosted
created: 2026-12-03T20:31:28.270713Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Owner 2026-12-03: niwota.info needs a landing page at its root. Since hosted v0.18.88 (release train 2, Sprint 779) the profile origin is live: TLS is valid, and niwota.info/<id> shows only the card a profile owner set public. But the root `/` falls through to the same 404 "Profile not found" page as an unknown id. The Sprint 777 plan scoped niwota.info as the profile origin only (no landing page; posts/feed/follow/directory were dropped in the 12-02 rescope).

Scope (small):
- `GET https://niwota.info/` answers 200 with a static page: what niwota.info is (your contact card for the agentic era, one page per person, showing only what you make public), how to make your card (sign in, set visibility and a card; `bashy profile set` for agents), and the Sign in link.
- It's served by the existing hosted profile origin; no new store or data.
- It must not change the unknown-id and hidden-id 404 parity: those stay identical 404s.
- No brand names of other products in public text; follow the site's existing tone.
- A Markdown twin (Accept: text/markdown) like the other public pages, if the origin supports it.

Accept: handler-level tests (root 200 with the page; unknown and hidden ids are still identical 404s; HEAD works); one gate-host run of the profile origin tests; it ships with the next hosted release train (live check on the train, not in the sprint).

## Design: logo, style, fonts, layout (owner 2026-12-03; details delegated)

The owner asked for a new niwota.info logo and a page consistent with dhnt.io, tessaro.sh and the satellites' public pages. Direction from the conductor; the details are the implementer's:

- **Logo: a new mark in the product-mark family** (umbrella `docs/brand/README.md`). It follows the family rules: one 45° mirror axis, the main square 24 units on the 64-unit grid, shape before colour (recognisable at 16 px in one colour, with violet `#6D4AFF` / dark `#9C85FF` only as an extra cue), hand-written SVG, and PNGs derived from it. Suggested concept, the inverse of the cloudbox mark ("a square held in a circle"): **a circle held in a square**, i.e. a person framed by their card: the 24-unit square as an outlined frame holding a violet disc. It must stay distinct from cloudbox, satellite, outpost, bashy and bashy live at 16 px. Deliver the full file set in `docs/brand/niwota/` (`niwota.svg`, `-dark.svg`, `-mono.svg`, `-icon.svg`, the PNG sizes, `favicon.ico`, `SHA256SUMS`) and add a row to the README table. Show the owner the concept board (2-3 options as SVG in `docs/brand/concepts/`) before finalising, as was done for the S622 marks.
- **Page: one family with the dhnt.io and tessaro.sh landing pages.** Use the same public-site template, design tokens, type scale, spacing, header and footer structure, light/dark rule, focus ring and responsive breakpoints. Give niwota its own accent within the shared OKLCH lightness band (consistent yet diverse: same laws, its own species). Fonts are the ones those pages already self-host (OFL/Apache/MIT only; no font CDN).
- **Header:** the niwota mark at top-left links to the niwota root; Sign in at top-right. **Footer:** the same as the dhnt.io family, with a link to dhnt.io.
- **Profile pages (niwota.info/<id>) and the 404 get the same chrome**, so the whole origin is one site. Keep the 404 body identical for unknown and hidden ids.
- **Favicon and touch icon** on niwota.info come from the new mark (not the dhnt mark).
- WCAG 2.2 AA, native HTML first, no third-party scripts, and the page works without JavaScript. Public text names no other products.
- Satellites serve no niwota pages; consistency there means the shared chrome and tokens, which this reuses rather than forks.

Accept (in addition to the above): the mark passes the family rules (mono at 16 px, distinct from the other five, mirror axis); an axe-core audit is clean on the root, a profile and the 404; a screenshot of each in light and dark is in the delivery note; and the owner has approved the mark from the concept board.
