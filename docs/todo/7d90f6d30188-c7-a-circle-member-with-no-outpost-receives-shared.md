---
id: 7d90f6d30188
kind: feature
title: 'C7: a circle member with no outpost receives shared shapes and preferences through the dhnt cloud'
seq: 4003
status: todo
priority: p2
labels:
    - shapeware
    - circle
    - cloud
    - yoke
created: 2026-12-10T17:48:54.150465Z
sprint: 830
sprint_id: c49628ac-e12a-5be4-8f0f-4153bb79def4
sprint_title: 'Shapeware: the personal layer (preferences, visit memory, form values)'
---

Problem: B7 (Sprint 829) and C6 share between people who each run an outpost. A circle member who has only a dhnt account and a vendor assistant gets nothing, so the circle differentiator stops at people who installed bashy.

Behaviour: an offer of a site shape or a preference set reaches an account-only member through the dhnt cloud. The member's vendor assistant lists the offer (today and the offers verb), shows what it changes, and accepts or declines it. Acceptance is recorded for that member, so the shape applies with no further step on any browser of theirs that later has a carrier. Until then the assistant can show the offered companion view (summary, table, translation) as a card.

Constraints (existing owner rules):
- The offer's content stays in storage owned by the parties (the circle's own store); the cloud carries relationship data and the notice, never the shape, the preference values or any form value.
- Only declarative content crosses, as in B7. No profile or form values and no visit memory are shared on this path; circle-sourced form values (C6) stay outpost to outpost.
- A taken-over hub must not be able to make anything execute on a machine: an accepted shape is still validated as dhnt.site-shape/v1 by the receiving side before it is applied.
- Tailor, never gate: the member without an outpost sees the same offer text as one with an outpost.
- Public repo: this story refers to the public wire protocol only. Any hosted-plane change is tracked outside this repository and ships with the release train, not with the sprint.

Open decision for the sprint review (owner): an account-only member has no local hub, and the extension talks only to the local hub, so a shape cannot be applied in their browser without installing bashy. This story stops at receive, view and accept. Whether the extension may fetch accepted shapes for a member with no local bashy is a separate decision: it changes the extension's published privacy policy and its store review.

Verification: sandbox test with two owners and one account-only member, fake accounts, agents answering for each person: A offers a shape to the circle; the account-only member's assistant lists it, shows the companion view and accepts; a non-member's assistant does not list it; the cloud-side record holds no shape content; after the member gains a carrier the accepted shape applies without a second acceptance. Depends on Sprint 829 B7 and C6.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (R7, differentiator 2: the dhnt circle)

Decided (owner delegated policy, privacy and governance choices for these sprints to the planning agent, 2026-12-10): this story stops at receive, view and accept. The extension keeps talking only to the local hub; fetching accepted shapes without a local bashy is out of scope and would be a separate, later proposal with its own privacy-policy change.
