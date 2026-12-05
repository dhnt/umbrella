---
id: d42aa8d52978
kind: chore
title: Redo the Riverside Bikes demo video to match the published scenario (the price change)
seq: 3684
status: todo
priority: p1
labels:
    - showcase
    - video
created: 2026-12-05T12:44:20.247085Z
---

Owner decision, 2026-12-05: the showcase change is the price change (the admin's new-season price sheet), not the Saturday support the current demo video shows, so the video must be redone. It should match what the public repository dhnt/riverside-bikes actually publishes: v1.0.0 as the base with software shaping enabled, the request in the requester's own words, the workflow taking over, the owner's approval, v1.1.0 live with the new prices; the seats as in Sprint 794 (owner with the Meta agent, admin with the OpenAI agent, contractor with Claude; the current video has owner with Claude and contractor with Meta); and the measured times from the published results (baseline, single owner, three persons). Do it after Sprint 794's real tests have passed, from their recorded runs where possible. Draft first for the owner to see before any paid final.

## Correction, 2026-12-05 (owner)

Do not redo the video to the price change. The owner prefers the video's story: a customer asks for Saturday opening and the owner approves, four persons. Sprint 795 adopts that story as its Riverside Bikes case. Redo the video only as far as needed after Sprint 795: keep the story, bring the seats and the measured times in line with the published runs. The price change stays as Sprint 794's three-person case.


## Owner, 2026-12-05 (second)

The case for adopting shapeware is stronger if the automated flow takes only minutes. The video states the measured time from the visitor asking "Can I book on Saturday?" to the visitor being able to book, with the owner's approval automatic under delegation. Use the figure from the Sprint 794 real run (rehearsal step timings as the estimate until then; measured change alone: 89 seconds). Never a figure that was not measured. Related: todo 36f57254 (owner policy for automatic approval).
