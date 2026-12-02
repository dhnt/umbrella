---
id: a2b0b705b0da
kind: task
title: 'Hosted handler tests (feed JS cross-checks) need Node >= 20 (global WebCrypto with Ed25519); the gate host''s Linux lane has Ubuntu Node 18.19, so TestFeedComposeSignJS/GroupCrypt/ViewerJS_CrossCheck fail there with ''crypto is not defined'' on any commit (seen on dev 7bfbd2e and 7c0a9ff, 2026-12-01; pass with Node 22.21.1 on the same commit and host). Cause: venue. Fix in the venue/preflight: the lane uses the repo''s Node (22) and the test fails fast naming the required Node version instead of a JS ReferenceError.'
seq: 3433
status: todo
priority: p2
created: 2026-12-01T20:53:23.548075Z
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
---
