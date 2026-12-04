---
id: 1ee70307163d
kind: bug
title: 'B19: a candidate becomes a registered app: cli and channel register, mcp selectable, interface evidence tightened, access field, need and fit, apps list shows apps only (third B6 run)'
seq: 3532
status: done
priority: p1
created: 2026-12-04T01:02:15.73509Z
assignee: codex-gpt6-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T02:27:10.951644Z
closed_by: claude-fable5.2
---

Found by the third B6 proof run (2026-12-03, bashy main 3e0508ff): routes above guide now appear from starters and from live evidence, and four api builds reached the approval gate. No candidate became an app. What stands between a candidate and a registered, shapeable app, and what makes the ranking misleading, is below. Fix in bashy examples/apps and examples/defaults, a test per item; no app is named in code. Owner rule (docs/design-portal-discovery.md, Rules): a discovery result is a candidate; it is an app only when added or built, registered with bashy and shapeable.

1. cli and channel never register. suggest gives 'guide' as their next action and add previews the same guide, so they stay at A0. A cli route registers the publisher's command with bashy commands add, behind bashy approve, when the command is on the machine (inventory) with its effect contract declared conservatively (no effects granted by default), and otherwise answers with the install steps and 'then repeat apps add'. A channel route attaches through the existing feed channel adapter configuration behind approval, taking its token only from bashy secret, and answers with the exact secret name to set when it is missing. Both end as registered and shapeable, or as an honest next step; never as a silent guide.
2. mcp is never proposed when a candidate also has a cli or api fact, and 'apps add NAME' then says 'candidate is not proposed for add'. Keep the ladder order for the default, list every allowed route in suggest, and accept 'apps add NAME --route KIND' for any allowed one.
3. Weak pages count as a documented interface: a pricing article was taken as an API reference and a blog page as a command line, earning full terms, openness and effort while the same record says 'No explicit permission for this route was identified.' A route fact needs checkable evidence of an interface on the publisher's own domain or repository: for api, a machine-readable description (OpenAPI or a discovery document) or a reference page that names an endpoint host and an authentication method; for cli, an install instruction or a release artifact for a named command; for mcp, a server card or repository manifest. Anything less is a lead, not a route. The guide text must not print 'Terms basis: permitted' above a line saying no permission was identified.
4. Every starter is proposed for build, including ones whose own evidence says access needs review, approval or payment. Each route fact carries an access field (open, account, review, paid). Only open and account are proposed for build or add; review and paid answer as guide with the reason and the publisher's application link.
5. Need and fit: suggest takes no need and prints the profile order after discover NEED; repository results carry no topic fact, so the relevant servers for 'budgeting apps' or 'password manager' sit at rank 30 to 79 with fit 0 while an unrelated starter leads. suggest accepts a need (and remembers the last one); repository description and topics become topic facts; a candidate with fit 0 for an explicit need cannot rank above one with a positive fit.
6. apps list prints the 57 default registered commands of the home. It lists only apps: what apps add or apps build registered (and is shapeable), each with route, level and date. The machine inventory stays in its own section or verb.
7. Counting and timeouts: four web searches are still counted with no provider and reported as 'source timed out' although bashy search fails at once with 'no web backend configured'; inventory still times out for one home; all toolbox queries timed out on a first run. Count only requests sent, report the real reason, and make the first toolbox call not pay a cold start inside the per-source limit (warm it, or give the first call its own limit).
8. The digest field is the full sha256 in a preview and an 8-character token in the gated answer. Keep digest as the full content digest everywhere and name the short value approval_token (the gateway approve path sends it as the digest the machine checks: keep that working, with its test in bashy internal/agentos).
9. apps list reports 'secret: door failed' on a fresh home with no secret store set up: say 'no secrets yet' instead.
10. Build without a model door: after approval the contained build agent needs the machine's model door. On a home with none, apps build must say so before raising the approval, with the command that sets one up.

Verification: the examples/apps tests with fixtures for each item; from a fresh scratch home with fixture doors, a cli candidate and a channel candidate each end registered after a stubbed approval and appear in apps list and apps check, and apps remove undoes each; mcp via --route previews a pinned add. Report what was not verified.

Depends on B18 (same files): start from the bashy origin/main that contains it. Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Branch s781/b19-candidate-to-app in the bashy submodule of your run workspace; regenerate the embedded mirror; push the branch yourself; no pin bumps; no side clones; targeted tests only; no live sign-ins, no paid runs; containers only on the bashy base image.
