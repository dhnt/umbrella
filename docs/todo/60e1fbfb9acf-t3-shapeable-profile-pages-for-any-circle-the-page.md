---
id: 60e1fbfb9acf
kind: feature
title: 'T3: shapeable profile pages for any circle: the page spec, then shaping through the existing workflow with the circle as a parameter'
seq: 3512
status: todo
priority: p1
labels:
    - hosted
created: 2026-12-03T20:48:14.455745Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
---

Merges S8 (niwota.info landing page), S9 (owner-shapeable page) and S10 (per audience). The showcase story; most of the time goes into the page spec. Part 1, the spec and default pages: the niwota.info root answers 200 with a landing page; the default profile page and the not-found page share one chrome in the dhnt.io and tessaro.sh family (same template, tokens, type scale, self-hosted fonts, its own accent in the shared band), with the existing dhnt mark, favicon and touch icon from the shared brand files and the name niwota beside the mark; AA, axe-clean, works without JavaScript; unknown and hidden ids stay the identical not-found page; no web-only operation is added. Part 2, shaping: the owner's own agent shapes the page through the existing shaping workflow, unchanged, with the circle as a parameter; public and private are circle names like any other, so one code path serves every circle; one self-contained static page (HTML and CSS, no scripts) built from that audience's card fields; wish, candidate, preview as that audience, owner approves, live, undo to the previous approved version; from a paired machine with bashy shape or from a vendor assistant on the shaping profile. Safety, each asserted by a test: a viewer gets only their own circle's variant, otherwise the public page or the identical not-found page; never another circle's variant and never the private one; no shared caching between audiences; the hub holds one digest-pinned reference per variant and no content; when the owner's machine is offline the default page is served. Demo in the delivery note, claiming only what ships: a business framing with a sector, a region and a consumer-group variant; the wish texts, before and after screenshots, the commands or assistant prompts. Hosted work is filed in the hosted store; depends on T1 for the owner approval.

Plan: docs/sprint-782-master-execution-plan.md. Owner triage 2026-12-03: reuse what exists (shaping workflow, circles, cobra schemas); the CLI is the default surface and MCP comes from the same schemas; no new REST surface, new operations are CLI verbs over the existing wire. Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind verb and tool; a token never appears in output, logs, records or a model's context, asserted by a test; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract.
