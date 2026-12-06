---
id: 2a6015109b84
kind: feature
title: Reach an authorized satellite from browser Bashy
seq: 3694
status: wontfix
priority: p3
labels:
    - browser
    - satellite
created: 2026-12-05T14:02:15.918347Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
closed: 2026-12-06T08:13:34.179313Z
---

Using the Cloudbox connection, discover satellites visible to the signed-in account, select a remote satellite, and call an existing service or app operation through its supported route. Reuse existing identity, membership and satellite routing. Run the command locally and return its remote service result to xterm.js.

Acceptance: a test Cloudbox and satellite prove discovery, selection, and one authorized operation from the shell. An unauthorized satellite is inaccessible and an offline satellite returns a clear error. The browser does not register itself as an Outpost host.

Rescope 2026-12-05: starts only after the four local-shell stories are accepted and the spike is kept. If the spike misses its size budget and is dropped, this story is closed with it or refiled against a plain signed-in page.

Closed wontfix 2026-12-06 (owner decision): a shell running in the browser adds little to the primary goal, software shaping. An account with no outpost is already served by the hosted route and the trove (Sprint 691). Source findings from the review stay in this file for any later revisit.
