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

For the app stores' demo video, use one small event plan with dates, costs and owners. One planner asks Claude for a timeline and another asks ChatGPT for a budget. One changes the venue cost, and the other sees the revised total. The video shows which facts the team shares and which choices belong to each person's view.

## Listing copy rules

- Say "public beta". Make no POSIX certification claim.
- State the cross-assistant team claim as fact only after one run on real accounts after go-live.
- Carry the subtitle in every listing. The name alone reads as a shell.

## Publication order

| Wave | Audience and channel | Work and evidence |
|---|---|---|
| 1 | Claude, Codex, agy, Muse, OpenCode and ZCode users, in the agent tool on their own machine | Start with what an agent reads: prepare the official MCP Registry metadata, and check that a bare link ("see dhnt.io") is enough for each of the six to install and connect Bashy, to say correctly what it is, and to answer how to sign up, install and build the rest of the stack (outpost, satellite, the hosted hub). Then inventory existing listings and versions, and test the existing no-service installer, skill export and local MCP server in each. Record the first successful tool call and a working install link for each. |
| 2 | ChatGPT and Claude users | Reuse Sprint 772’s Tessaro workflow, hosted connector packages and reviewer demos. Explain how Tessaro relates to Bashy in each listing. Complete the real-business-owner beta and production release verification, then obtain owner approval for external submission. Store pages are the bridge for people who browse; wave 1 is the front door. |
| 3 | Gemini and Meta AI users | Apply for Gemini Connected Apps preview access and test the hosted workflow. Track Meta’s connector preview and public discovery availability. Record preview access, submission and searchable publication as separate milestones. |

The plan follows six agent tools and their siblings on desktop, mobile and browser: Claude, Codex, agy, Muse, OpenCode and ZCode. Each one's connector, plugin, add-on or MCP store is tracked, and Bashy is applied for or uploaded there; the tracker is in the [master execution plan](sprint-819-master-execution-plan.md). Editors (VS Code, JetBrains, Cursor) get no listing and no integration of their own: Bashy connects to the agent, wherever the person runs it. Other tools Bashy already connects (the rest of `bashy tools list`) keep working through the connection guide and get no listing work in this sprint.

Start with the [Bashy connection guide](https://github.com/qiangli/bashy#connect) and the [Sprint 772 listing plan](plan-tessaro-marketplace-listings.md). Check current submission routes before each wave. [MCP Registry](https://registry.modelcontextprotocol.io/) · [Google Connected Apps](https://developers.google.com/connected-apps) · [Meta AI Connectors](https://dev.meta.ai/products/connectors)

## Thirty-day review

For every channel, record the listing or install URL, release version, publication status and time to the first successful call. Thirty days after launch, compare referral visits, installs where reported, and repeat use among consenting beta users. Use the results to decide which channels to maintain and which setup steps to simplify.
