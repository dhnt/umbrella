---
id: ae3e718b905b
kind: feature
title: 'D3: first entries: well-known public sites across categories, with the common shapes'
seq: 4006
status: todo
priority: p2
labels:
    - shapeware
    - catalog
    - bashy
created: 2026-12-10T17:50:54.931344Z
sprint: 831
sprint_id: a8460ab9-1c73-5161-9b22-e4d5bf7cf4c7
sprint_title: 'Shapeware: a catalog of example shapes for well-known sites'
---

Behaviour: a first set of about ten entries, one or two per category (article or news page, search results, reference or documentation, video page, shopping product page, maps, web mail list, code hosting, public form, social feed), each with the common shapes: reader layout, larger text, a summary or table companion view, translation companion view, a mobile-width layout. The site list is proposed at the sprint review. Boundaries: public pages only; nothing on sign-in, consent or payment pages; no removal of ads, paywalls or consent notices (open owner decision, see card); no copying of a site's content, logo or brand into the catalog, an entry holds only the site's address pattern and selectors; a site that opts out (Sprint 829 B2 marker) is not listed. Verification: each entry applied on the live site on the gate host, Chrome and Edge, with a screenshot before and after as evidence; never on the dev box. Depends on D1.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (Sprint D)

First entry (owner suggestion 2026-12-10): Wikipedia, as the reference-category entry and the first one built. Why it fits: public pages with no sign-in, no ads and no paywall, so the open ads decision does not touch it; stable, well-structured markup; long articles suit the summary view, infoboxes and tables suit the table view, many language editions suit the translation view; it has separate desktop and mobile layouts, which exercises the surface axis; its text is openly licensed and it has a public API, so an agent can enrich a companion view without scraping. Its fixture for D7 is still a page we write to the same structure.
