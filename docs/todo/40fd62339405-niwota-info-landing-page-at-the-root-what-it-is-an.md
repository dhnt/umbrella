---
id: 40fd62339405
kind: feature
title: 'niwota.info landing page at the root: what it is and how to make your card (root answers 200; unknown and hidden ids stay identical 404s)'
seq: 3510
status: wontfix
priority: p2
labels:
    - hosted
created: 2026-12-03T20:31:28.270713Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T20:59:29.690394Z
---

Merged into T3 (60e1fbfb9acf) by the owner's triage of Sprint 782 on 2026-12-03; closed here, tracked there.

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

- **Logo: the existing dhnt mark, not a new one** (owner 2026-12-03: "we could use same logo", conductor's call). niwota.info is dhnt's profile origin, not a separate product, so it carries the same colored dhnt mark as ai.dhnt.io (cloudbox `hub/web/brand/dhnt-mark{,-dark}.svg`, favicon and touch icon), served from the same brand files rather than copied. The origin is told apart by its name and accent, not by a new mark. If it ever becomes its own product, a family mark can follow then (docs/brand/README.md rules).
- **Page: one family with the dhnt.io and tessaro.sh landing pages.** Use the same public-site template, design tokens, type scale, spacing, header and footer structure, light/dark rule, focus ring and responsive breakpoints. Give niwota its own accent within the shared OKLCH lightness band (consistent yet diverse: same laws, its own species). Fonts are the ones those pages already self-host (OFL/Apache/MIT only; no font CDN).
- **Header:** the dhnt mark and the name "niwota" at top-left link to the niwota root; Sign in at top-right. **Footer:** the same as the dhnt.io family, with a link to dhnt.io.
- **Profile pages (niwota.info/<id>) and the 404 get the same chrome**, so the whole origin is one site. Keep the 404 body identical for unknown and hidden ids.
- **Favicon and touch icon** on niwota.info are the dhnt mark's (today the origin serves none).
- WCAG 2.2 AA, native HTML first, no third-party scripts, and the page works without JavaScript. Public text names no other products.
- Satellites serve no niwota pages; consistency there means the shared chrome and tokens, which this reuses rather than forks.

Accept (in addition to the above): the dhnt mark, favicon and touch icon are served on niwota.info from the shared brand files; an axe-core audit is clean on the root, a profile and the 404; a screenshot of each in light and dark is in the delivery note.
