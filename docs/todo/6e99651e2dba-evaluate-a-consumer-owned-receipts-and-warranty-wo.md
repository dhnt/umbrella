---
id: 6e99651e2dba
kind: spike
title: Evaluate a consumer-owned receipts and warranty workflow across personal assistants
seq: 3463
status: done
priority: p1
created: 2026-12-02T19:16:39.495844Z
weave: 11
assignee: codex-gpt6-sol
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T22:38:56.610877Z
resolution: fixed
closed_by: codex-gpt6-sol-k
---

## Goal

Evaluate whether an individual using one laptop and one personal assistant would keep a recurring receipts and warranty workflow in dhnt/Bashy. Start with a folder of sample files. The person can inspect and change the filing rules, preview their effect, and approve the proposed file actions. The rules and progress should be usable from another eligible assistant or the browser as a secondary proof of ownership. This is a consumer personal-use research and workflow-design story.

## Proposed walkthrough and acceptance

1. Document the baseline in an eligible consumer assistant using a synthetic batch with straightforward receipts, ambiguous items, and a repeat input. Record the exact assistant surface, plan, and region. Compare the baseline with a paper walkthrough of the same job through the Bashy workflow, and label any paper estimates. Use the same two batches and the same requested rule change so a later pilot can compare setup time, second-run hands-on time, manual corrections, repeated actions, and data disclosed.
2. Script the rule change in everyday language. For example, route appliance receipts to Warranties and put ambiguous items in Review. Show proposed destinations, which facts or original documents would reach the assistant, and the owner's exact approval. Map rule preview, verification, activation, and rule rollback to existing shaping capabilities. Document file-move reversal as a separate requirement for any subsequent pilot. The ability to restore a rule does not reverse file moves already made.
3. Document a handoff using the same workflow and run record in a browser or second eligible assistant. The new client should be able to see work completed, pending decisions, and remaining files. Specify how a later test would catch duplicate moves after a repeat input or client handoff. The first run and each recurring run must work for a person with one assistant.
4. Record per-vendor consumer access for read, preview, and write separately. Distinguish vendor documentation, prior project evidence, and any signed-in account checks. Preserve vendor confirmations and present a browser handoff when the consumer surface cannot perform an action. Evaluate one eligible consumer route first. Do not require all four assistants or paid-plan upgrades to complete the research.
5. Deliver a short recommendation on whether the recurring workflow has enough value to merit a later pilot. Assess repeat-run effort, clarity of the proposed file actions, data exposure, setup burden, and portability as separate factors. Explain how a personal demo could reuse the existing Sprint 772 shaping evidence without changing the sprint's marketplace acceptance. [Sprint 772 plan](../plan-tessaro-marketplace-listings.md)

Scope is research, source verification, and paper workflow design. Sample data only. Coding, implementation, deployment, marketplace submission, and automated account actions are outside this story.

## Research reference — December 2, 2026

### Vendor capabilities and consumer access

| Assistant | Documented capabilities | Implication for the pilot |
|---|---|---|
| OpenAI Dots | Proactive and recurring tasks, cloud browser, bill monitoring, price-match claims, checkout, and local files or apps on a paired computer while the ChatGPT app is online. OpenAI announced wider Plus access on December 2. | Local access and shopping are already covered. The official custom MCP help page documents Pro custom servers for read/fetch and reserves full custom MCP for Business and Enterprise/Edu. Test the specific consumer surface and tool access separately from Dots availability. [Dots rollout](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) · [Connected computers](https://learn.chatgpt.com/docs/dots/computers-and-apps) · [Custom MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) |
| Claude Duet | Proactive research preview with a cloud computer, background checks, and Claude account memory, skills, and connectors. Consequential actions require approval. Duet is waitlisted on eligible paid plans. | Claude already supports memory import and export. Verify reuse of the Bashy connector inside Duet itself. Durable state and approval rules shared with local tools are more differentiated than chat migration. [Duet](https://claude.com/product/claude-duet) · [Duet launch](https://claude.com/resources/articles/claude-duet) · [Memory import and export](https://support.claude.com/en/articles/12123587-import-and-export-your-memory-from-claude) |
| Meta Muse | Background tasks, reminders, WhatsApp, connectors, shopping protections, and a Mac app with access to local files, apps, and browser tabs. Meta has a free tier with limits and a reviewed connector program. | Meta requires confirmation on every sensitive connector write. The Bashy catalog's December 1 check recorded no generic custom URL field in the hosted UI it inspected. A reviewed connector is a possible route. Muse Code is a different surface. [Muse](https://ai.meta.com/muse/) · [Connector guidelines](https://platform.muse.ai/docs) · [Bashy connection catalog](../../bashy/internal/agentos/connect_recipes.yaml) |
| Gemini Spark | Google app context, proactive tasks, everyday errands, and personal custom MCP for eligible Spark accounts. Google separately shipped Mac computer use and announced a free Gemini Tasks rollout in six markets. | Spark offers the clearest documented personal custom MCP route. The official instructions list U.S. adults, English, a personal account, and Keep Activity, and describe manual confirmation for custom-app writes. The free Tasks announcement does not establish free custom MCP eligibility. [Spark custom apps](https://support.google.com/gemini/answer/17209137) · [Gemini Tasks](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features/) · [Gemini Mac computer use](https://blog.google/innovation-and-ai/products/gemini-app/computer-use-mac/) |

### Ranked consumer opportunities

The ranking reflects repeat-use value for one person, fit with the current stack, and how likely the capability is to remain differentiated. The vendor incentive judgments are hypotheses based on public product behavior.

| Rank | Opportunity | Why it could remain differentiated |
|---:|---|---|
| 1 | Inspect, change, preview, and restore a recurring personal workflow. Receipts, warranty records, file organization, and household checklists are practical examples. | Vendors benefit from improving their native automations. They have a weaker incentive to let the user keep running and changing the same verified workflow outside the vendor's product. |
| 2 | Process personal files locally and selectively disclose a result. Extract the merchant, date, and warranty terms while the owner controls access to the originals. | Local file access already exists in vendor products. The stronger claim is data minimization enforced by the owner's tool, with routine steps that can run locally and without model access to the source files. |
| 3 | Resume the same live workflow from a browser or another eligible assistant. Keep stable task state, artifact references, and approvals. | Claude and Gemini already support memory migration, A2A is an open interoperability standard, and OpenClaw supports model failover. The distinct proposition is maintaining a person's live workflow and its completed actions across clients. The value of switching is secondary to repeat use with one assistant. [Gemini migration](https://blog.google/innovation-and-ai/products/gemini-app/switch-to-gemini-app/) · [A2A](https://a2a-protocol.org/) · [OpenClaw failover](https://docs.openclaw.ai/model-failover) |
| 4 | Hand one artifact to a recipient with a narrowly scoped and expiring link. For example, give a repair technician the warranty and appliance manual. | A uniform policy across the person's own machine and multiple storage providers, plus ordinary browser access for the recipient, can add value. Bashy already has a file selection and approval workflow. [Sprint 767 share-docs story](62ab257337aa-v17-bashy-share-docs-ad-hoc-share-and-approve-with.md) |
| 5 | Compare purchases by explicit personal criteria such as delivered price, repairability, returns, and used availability. | Commerce and advertising partnerships can create competing incentives, but vendors also gain trust by saving consumers money. Dots already advertises price-match assistance and Muse offers purchase protections. This is a weaker first use case. [Google commerce strategy](https://blog.google/alphabet/investor-presentation-june-2026/) · [Dots rollout](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) · [Muse](https://ai.meta.com/muse/) |

### Stack evidence and open questions

- The public Bashy gateway has named shaping operations that reuse app permissions and verification. The workflow supports an isolated candidate, a diff and preview, owner-gated activation, and undo of the activated version. Use existing named operations and the existing browser handoff for the paper design. [Gateway implementation](../../bashy/internal/agentos/mcp_gateway_shape.go) · [Shaping skill](../../bashy/examples/vendor-gateway/plugin/skills/bashy-shapeware/SKILL.md)
- The outpost design can keep original files on the person's device or existing storage and return an expiring reference where the store supports it. A vendor sees any content the user chooses to send to it. Record expected data exposure per step. [Portal and outpost design](../design-agent-ui-portal.md)
- Sprint 767 calls for a single-person, single-assistant path. The tracked four-assistant live acceptance remained open at the time of research. Hosted assistants independently claiming tasks from the gateway are a separate follow-up. The research reviewed public docs and the public stack, without new signed-in consumer account tests. [Live acceptance](ed458cabd7f8-v12-final-owner-acceptance-dots-duet-muse-and-spar.md) · [Hosted task-claim follow-up](5c40de2dad8e-hosted-agents-claim-work-address-a-gateway-task-to.md)
- An external assistant's access, a returned link's expiry, and a change to the local file system are separate controls. The later pilot must show what each control protects and honor vendor confirmation and refusal behavior.

Conductor triage (2026-12-02): moved from Sprint 772 to Sprint 773 as a use-case validation of the starter workflows (one person, one assistant; a recurring rule-driven filing workflow). Paper walkthrough plus a reshaped owner workflow copy validated by bashy workflow; signed-in vendor checks are optional after go-live and never gate closure.

## Rescope (conductor, 2026-12-02; directive #2: use cases are reshaped copies of the ONE default workflow)

Deliver `docs/usecase-consumer-receipts-warranty.md` (umbrella; abstract in docs/README.md, a line in docs/INDEX.md).
Paper and public sources only. No signed-in account checks, no paid plans, no automated account actions.

1. A reshaped owner copy: a YAML diff against bashy's `default` starter (bashy main b9611476+), solo (one person, one
   assistant), for filing receipts/warranties from a sample folder: intake, propose destinations, owner approval of
   file actions, apply, record. Mark keys the current workflow format does not support as proposed.
2. Paper walkthrough of goal items 1-3 (baseline vs workflow on the same synthetic batches; the wish "route appliance
   receipts to Warranties, ambiguous items to Review" → diff, check, preview, owner approval, rule undo; file-move
   reversal as a separate requirement; handoff to a browser or second assistant with duplicate-move detection).
3. Goal item 4 from vendor documentation only (cite; label what needs a signed-in check later). Goal item 5: the
   recommendation with the separate factors.

Public repo: no hostnames, ids or home paths. Trailers: `Sprint: #773`, `Story: #3463`, `Story-ID: 6e99651e2dba`,
`Agent: <you>`.
