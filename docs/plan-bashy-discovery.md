# Help people discover Bashy in the assistant they already use

Sprint 819 · Publication plan · 8 December 2026

## Why this plan

People now use AI agentic tools as their primary interface, and the web is becoming a set of services those agents use as data over MCP and CLI. People still need views; the agent makes them for each person, and software shaping is how a person changes theirs. So Bashy is introduced to agents first and to people browsing stores second. The guideline is in the umbrella `CLAUDE.md`, "The agent is the screen".

Every vendor assistant that installs Bashy becomes one more point in an invisible matrix: the Bashy ecosystem. Through dhnt and outpost, the agents in it and the people who own them can find each other and work together, whichever vendor each one uses. Adoption is therefore worth more than the count of installs, and each listing should lead from installing Bashy to connecting through outpost.

## First-time user pitch

**Bashy: your tools, apps and team, the same in every AI assistant.**

Install once and Claude, ChatGPT, Codex, Gemini and the rest all work with the same tools and the same shared work, on computers you own. Switch assistants or use two, and nothing is lost. If something doesn't fit, ask for a change: only your version changes, and undo is one step.

Every vendor's built-in tools stay with that vendor. Bashy is the part that stays the same across them, which is the reason to install it from a listing. Software shaping is the reason to keep it.

## Demonstrate the promise

Every listing makes the same promise and gives a first task for its audience. Put the install link, prompt and expected result together. Aim for a first useful result within five minutes from a clean client profile.

| Store | First prompt in the listing | What the user sees |
|---|---|---|
| Claude, Codex, agy, Muse, OpenCode and ZCode on the person's machine | "Set up bashy, then show me what my other agents on this machine are doing." | One shell that behaves the same on Windows, macOS and Linux, and agents of different vendors that see and message each other |
| ChatGPT and Claude app stores | "Show me my today." Then: "Put deadlines first." | One page of what needs them, then their own version of it |

### Cross-assistant event demo

Use one shared event plan with dates, costs and owners. One planner opens
the timeline in Claude and asks to group tasks by owner. Another opens
the budget in ChatGPT and asks to put totals first. Each planner can undo
their own view change. Show both screens so viewers can see that each
layout follows its own planner's choices.

The Claude planner then changes the venue cost from $200 to $250. The
ChatGPT budget total rises by $50. Both planners see the same event data
and keep their own layouts. Use this script with the existing reviewer
demo. Check it with fake accounts before release and repeat it with real
accounts after go-live.

## Listing copy rules

- Say "public beta". Make no POSIX certification claim.
- State the cross-assistant team claim as fact only after one run on real accounts after go-live.
- Carry the subtitle in every listing. The name alone reads as a shell.

## Publication order

| Wave | Audience and channel | Work and evidence |
|---|---|---|
| 1 | Agent discovery through dhnt.io, the MCP Registry and local agent stores | Give each clean profile on a test host only “see dhnt.io”. Check Bashy install, connect and first call. Check outpost pairing, satellite setup, source builds for the open-source parts and hosted hub sign-up. Prepare the registry entry and local store packages in parallel with these checks. Test the existing installer, skill export and local MCP server. |
| 2 | ChatGPT and Claude hosted stores | Reuse the Sprint 772 Tessaro packages and reviewer workflow. Explain how Tessaro relates to Bashy. Verify the hosted workflow with a business owner during beta and check the production release. |
| 3 | Gemini and Meta AI previews | Request Gemini preview access and test the hosted workflow. Track Meta preview access as it becomes available. Record access, submission and searchable publication as separate milestones. |

Prepare the listings while the front door checks run. Start advertising,
applications, uploads and listings after Sprint 820 is accepted and the
build following Sprints 813, 814 and 815 is released. Get the owner's go
for each store before submitting. Use the first-call transcript and the
store's validation result as evidence. If onboarding fails, file a P0
defect and fix the existing path. Every error must name its cause and give
the next command or tool call that fixes it.

The plan follows six agent tools and their siblings on desktop, mobile and browser: Claude, Codex, agy, Muse, OpenCode and ZCode. Each one's connector, plugin, add-on or MCP store is tracked, and Bashy is applied for or uploaded there; the tracker is in the [master execution plan](sprint-819-master-execution-plan.md). Editors (VS Code, JetBrains, Cursor) get no listing and no integration of their own: Bashy connects to the agent, wherever the person runs it. Other tools Bashy already connects (the rest of `bashy tools list`) keep working through the connection guide and get no listing work in this sprint.

Start with the [Bashy connection guide](https://github.com/qiangli/bashy#connect) and the [Sprint 772 listing plan](plan-tessaro-marketplace-listings.md). Check current submission routes before each wave. [MCP Registry](https://registry.modelcontextprotocol.io/) · [Google Connected Apps](https://developers.google.com/connected-apps) · [Meta AI Connectors](https://dev.meta.ai/products/connectors)

## Thirty-day review

At launch, record each channel's listing or install URL, release version
and publication status. Record the time from a clean profile to the first
successful call. The target is five minutes.

Date the review for thirty days after launch. Compare referral visits and
reported installs by channel. Among consenting beta users, count installs
that lead to an outpost connection, a successful first call and a return
visit that uses Bashy again. Count shared work across assistants and saved
personal view changes in the same group. Use the results to guide listing
maintenance and setup fixes. Keep every existing connection path working.
