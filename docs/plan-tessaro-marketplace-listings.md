# Tessaro marketplace readiness for OpenAI and Anthropic

Produce review-ready OpenAI and Claude plugin packages and enterprise partner application drafts for one software-shaping workflow. [Marketplace findings](tessaro-marketplace-findings.md)

## Dependencies

Reuse Sprint 767 for typed gateway tools and cross-vendor acceptance evidence, and Sprint 771 for vendor research. Use the coordinated release train for production verification. Record the exact checked source and artifact identities and whether the evidence came from the fleet mirror or production. Keep Google and Meta as follow-up channels.

## Stories

1. **P0 — Qualify the existing gateway and plugin.** Inventory the exposed shaping tools, OAuth flow, and existing Bashy package. Verify the reviewer-facing tool list using a clean connection and scoped reviewer account. The public surface is limited to named shaping operations. Keep generic execution and host administration outside the public package.
2. **P0 — Prove both provider configurations.** On a sample internal app, have the owner request a change, the implementer generate it, and the reviewer verify it. Show the diff and isolated preview, then have the owner approve and roll back. Use OpenAI models for every model-backed role in the OpenAI demo and Claude models for those roles in the Anthropic demo. Run one additional pass with an administrator-approved reviewer override and confirm that access, verification, approval, and rollback behave the same way. Record which provider each model-backed role used.
3. **P1 — Prepare both plugin submissions.** Reuse the Bashy skill and Cloudbox remote MCP gateway, with Satellite and Outpost supporting the sample deployment and execution where applicable. Verify the stable HTTPS endpoint, domain control, OAuth, tool annotations, privacy and support metadata, and reviewer account seeded with sample data. Run five positive cases covering request, verification, preview, approval, and rollback, and three negative cases covering cross-workspace access, non-owner approval, and stale approval. Record an OpenAI walkthrough and identify at least three working Claude examples. Keep reviewer credentials out of the package and public repository.
4. **P1 — Prepare both enterprise partner drafts.** Include the vendor-default demo, deployment and data-flow summary, role controls, and provider override behavior. Draft questions about whether customer-switchable defaults qualify and what seller fees or revenue share apply. Record unanswered terms as open.

## Acceptance and release

The sprint is ready for owner review when both default demos and the override pass, both plugin packages have reviewer evidence, and both enterprise drafts identify open eligibility and commercial terms. Production readiness requires evidence from the coordinated release train. External submission, publication, and live rollout require separate owner authorization.
