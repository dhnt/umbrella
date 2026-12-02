---
id: a4a234c065af
kind: task
title: 'K3: landing Get started in the newcomer''s order: get an agent (vendor assistant, or free OpenCode desktop/TUI with no account), then sign up (Google/GitHub/LinkedIn), then the kb. Plan docs/sprint-770-plan.md.'
seq: 3415
status: done
priority: p0
labels:
    - onboarding
created: 2026-12-01T17:22:57.019699Z
weave: 88
assignee: codex-gpt5.6-sol
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
closed: 2026-12-02T01:47:58.589402Z
closed_by: claude-opus5.5
---

## Owner goal (2026-12-01): one address

The home page alone must let a person get everything set up. Its Get started follows the `start-here`
map in order: 1 get an agent (vendor assistant or free OpenCode), 2 sign up, 3 install bashy, 4 pair
this computer (outpost), 5 connect the assistant, 6 satellites (join or run your own), 7 shape apps,
each step linking `/kb/<slug>`. Keep the O1 to O4 sections; reorder and link, do not duplicate the kb text.

## Wording (2026-12-01): the universal pitch leads the home page

Headline "Any assistant. Your computer. Your people." with the core line under it ("dhnt lets any AI
assistant safely work on your own computer, and with the people you work with, whatever assistant they use.
You approve what matters."), then Get started in the three versions of kb page `what-is-dhnt-and-bashy`
(knows nothing: someone sets it up; can install with help; handles it all), each linking its kb pages.
Source of truth for the words: that kb page.

## Get started: three options, by what the person does (owner + conductor, 2026-12-01)

Under the headline and core line, three cards (detected OS opens its commands; all OSes in the HTML):

1. **Let your assistant set it up** (default, marked recommended)
   - "Already use ChatGPT, Claude, Gemini or Meta AI? Let it set everything up for you. You just approve."
   - Copy button with the prompt: "Read https://ai.dhnt.io/kb/start-here.md and set up dhnt for me. Ask me
     before each step." Note: desktop and CLI assistants can run the installs; chat-only assistants guide
     you through them.
   - You need: an assistant app, about 5 minutes. No assistant yet? "Get a free one in two commands"
     (links to card 3's first step).
2. **Have someone set it up for you**
   - "A family member, friend, tutor or IT person sets it up once. You scan a QR code, then just ask and
     tap OK."
   - "If they run a satellite for their circle (family, team or clients), they invite you; you join with
     your own account, and your computer is optional."
   - For the helper: links to kb `start-here`, the satellite pages, and "show them a QR code with
     `bashy share qr URL`". You need: someone you trust.
3. **Set it up yourself**
   - "Two commands. A free agent included. Your machines, your rules."
   - The install one-liner for the detected OS, then `bashy opencode --model big-pickle`, then
     `bashy inventory`. Links: /connect, /kb, GitHub. You need: a terminal, about 2 minutes.

Under all three: "Mix and match anytime: start with your assistant, join a friend's satellite later, add
your own computers when you want." Words stay in sync with kb `what-is-dhnt-and-bashy` (three versions).
Honest labels: never "installs everything" for chat-only assistants; "coming soon" for unshipped flows.

## Delivery note (conductor, 2026-12-01)

Hosted repo: fresh private cloudbox worktree off origin/dev (bc43362 or later; K1 /kb and K5 next_steps are
merged), branch s770-k3-get-started, push it and report. Server-render the landing sections in
hub/internal/publicsite (the O1/O2/O4 sections exist; reorganize into the headline + core line + three
option cards above them, keep O1 sign-up, O2 extension and O4 desktop as details under the right cards),
SPA parity in ui/src/features/launcher, markdown twin, page tests; route goldens and hub tests on the gate
host (Linux only); rebuild nothing in ui.zip (the train does that). Copy exactly as above.

## Accepted and landed (conductor, 2026-12-01)

Run 88 (codex-gpt5.6-sol) commit 4c01c13: pitch on top, the three setup paths by who does the work, details
nested, page and Markdown/HTML twins. Rebased onto current dev, plus the owner's four-pillars section
("Built for agents, to serve people", Shapeware theme line, the four pillars) between the pitch and Get
started (7d993b4), same words in all three outputs with tests. Gate host fresh run on 7d993b4: go vet clean,
internal/publicsite and internal/server ok; UI launcher + desktop-settings 57 tests, tsc and build ok. Owner
reviewed a local preview and approved. Landed on hosted dev 7d993b4; ships in v0.18.86.
