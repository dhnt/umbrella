---
id: 7f16a82a9171
kind: feature
title: Lend a signed-in agent CLI as the LLM service for a seat on another machine (like-for-like debugging)
seq: 3683
status: todo
priority: p2
labels:
    - llm
    - gateway
    - showcase
created: 2026-12-05T12:26:53.711913Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Owner idea, 2026-12-05. A contractor or owner whose vendor agent CLI is signed in on one machine serves it through the existing local gateway (bashy llm serve: OpenAI-compatible endpoints over the agent CLI fleet, yoke pkg/cligw) to a seat on another outpost, so the other machine needs no vendor sign-in and an issue can be compared like for like on the same model service. Use: occasional debugging; test outposts. To establish before building anything: (1) what exists: bashy llm serve, llm env, run sessions with scoped model access, admission cap per principal; (2) whether each vendor harness (the OpenAI, Anthropic and Meta CLIs) can run against that endpoint with tool calls intact, or only as a plain model; (3) reach between outposts: peer-direct through the sphere, never an open LAN port, scoped token, time-boxed, revocable, metered to the lender; (4) what it changes in a real-agent run: the harness on the seat is real, the model service is borrowed, so the published label must say so; (5) vendor terms for serving a subscription CLI to another machine or person: owner policy decision before any use beyond the owner own machines. Not part of Sprint 794; its real run uses per-seat sign-ins. No sprint assigned.
