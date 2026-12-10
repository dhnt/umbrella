---
id: 8f1d643004c7
kind: feature
title: Freeze the base contract against the wish that fulfils it
seq: 3968
status: todo
priority: p2
labels:
    - shaping
    - security
created: 2026-12-10T15:12:07.99465Z
---

From the S10 evaluation, section 4: an agent that fulfils a wish and can edit CONTRACT.md will game it. A wish may add assertions; removing or changing one needs a separate owner decision (expand-then-contract). The S12 repair gate already holds a candidate that changes spec/; extend the same rule to every shaping candidate and record it in the verifier evidence.
