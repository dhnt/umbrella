---
id: 46433a7796d3
kind: feature
title: 'C3 comms/ntfy: phone push with Approve/Deny, Open link and Copy capsule actions; subscribe into meet dm'
seq: 151
status: done
priority: p1
labels:
    - communications
    - software-shaping
created: 2026-11-12T16:17:25.257347Z
weave: 64
assignee: claude-fable5.2
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T10:49:16.290977Z
closed_by: claude-opus5.5
---

Deferred from Sprint 620 on 2026-11-25. This is an unscheduled communications proposal. The previous design below is retained for review if the channel is selected. Current shaping scope is in docs/comms-strategy.md.

Implement two-way phone push in `bashy/examples/comms/ntfy/` using ntfy (Apache-2.0) server + official iOS/Android apps, reusing the existing ntfy sink (story `33f400bc9ac3`) and following `[[kb:extend-bashy-small-verbs-bash-skill-scripts-shaping-hooks-and-th]]`. Planned worker: codex-gpt6-sol.

### Rod, Not Fish (One `ntfy.bsh` = Command + Skill + Composable `--json` Verbs)
- **Single Bash# skill-script `ntfy.bsh` (`#!/usr/bin/env -S bashy --bashsharp`):**
  - Carries an embedded `~~~skill as guide` fence (`--skill` / `--help`, documenting setup + iOS push via the ntfy upstream relay) and `--contract` / `@effects(net,read,write)` metadata.
  - Registered via idempotent `register.sh` (`bashy commands add` + `bashy skill add`) and auto-discovered by the `comms` web UI Channels page (C1).
- **Small standalone `--json` verbs composed in pipelines:**
  - `doctor` / `setup [--json]`: checks server/topic reachability and credentials (`bashy secret`), prints any human phone-app subscription steps, and is resumable (`onboard.bsh` pattern).
  - `status [--json]`: reports configured server, topics, and listener health for the CLI and C1 Channels page.
  - `send [--topic T] [--ref REF] [--approve-id ID] [--json]`: publishes a notification with action buttons (`Approve` / `Deny` resolving `/approve <id>` or `/deny <id>`, `Open` opening the C2 handoff URL `/comms/c/<ref>`, `Copy` copying the redacted C2 capsule).
  - `poll [--once] [--since ...] --json`: subscribes/fetches from the ntfy JSON/SSE stream and emits normalized `bashy-feed-envelope-v1` JSONL on stdout.
  - `listen`: thin composition piping `ntfy.bsh poll --json` into `comms/lib/listen.bsh` (C6) -> `bashy meet dm` -> `ntfy.bsh send` reply on the same topic/thread.

### Software Shaping & Shaping Hooks
- **Named shaping hooks:** Action button presets (labels, HTTP/view action templates for Approve/Deny/Open/Copy), priority/tag mappings, and topic routing rules are defined in declarative config / `.bsh` functions so users and agents can shape notification behavior without editing Go code.

### Acceptance
- Both directions work (agent push with Approve/Deny/Open/Copy actions -> phone -> reply or button tap -> `meet dm` / `/approve`).
- `ntfy.bsh --skill`, `ntfy.bsh --contract`, and standalone `poll --once --json` pipeline composition work on macOS, Windows, and Linux.
- CLI and web parity (C1 Channels & Composer call `ntfy.bsh status|setup|send --json`); Windows+macOS client, Linux service, iPhone+Android via official ntfy app or PWA; paired member allowed, unpaired sender gets a pair code, non-member denied; destructive verbs gated by `/approve`; new deps pass `bashy/docs/licensing-supply-chain-policy.md`; lands in `bashy/examples/comms/` only. Spec: `docs/comms-strategy.md`.

Relinked to Sprint 767 on 2026-11-30 as the phone route of V10 bell (f6075e9f9e3d). Owner direction: chat apps are a pre-AI legacy; ntfy is a delivery route for bell alerts and quick actions, not a chat channel. The comms web UI parts above are superseded by the V3 card framework and V10 status; keep the send/poll verbs and the Approve/Deny/Open actions.

## Sweep review (2026-12-02): rework still owed

Branch `s767-c3-ntfy` tip a59796ea is the reviewed commit; the security review is not addressed yet.
Rework, on current bashy main (rebase):
1. A topic message is never treated as authenticated by topic membership alone: privileged actions
   (approve/deny) bind the individual decision to the intended member and the specific request through
   the existing approval/handoff path, or open that authenticated path when the sender cannot be proven.
2. No reusable bearer credential in notification data (subject-only delivery stays).
3. Gate-host regression tests: a private topic shared by several authenticated members (one member's
   reply cannot act for another), and the delivered payload contains no reusable secret.
4. Keep the existing V10 and platform coverage green.

## Continue (conductor, 2026-12-02)

Run 108 hit the 48-minute run-time limit; its partial work is on bashy branch `s767-c3-ntfy-rework`
(b8065a0b "make the ntfy route delivery-only for approvals", on a59796ea and 608db0c2). Continue from that
branch. Keep the rework small: approve/deny is bound to the member and the request (a topic message alone
never approves); no reusable bearer credential in notification data; gate-host tests for a shared topic
and for no secret in the payload. Commit after each item so a time limit never loses work.

codex-gpt6.2-astra rejected story 46433a77: Review of a59796ea: private_topic checks anonymous denial and route reachability, which does not establish that a message was authorized by the paired phone member. normalize_ntfy_event then assigns the configured sender and marks all topic messages authenticated. Approval actions also carry a reusable bearer in subscriber-visible notification data. Keep subject-only delivery. For privileged actions bind the individual decision to the intended member and request using the existing approval/handoff path, or open that authenticated path when sender identity cannot be proven. Do not embed reusable bearer credentials in notifications. Add gate-host regression coverage for a private topic shared by multiple authenticated members and for absence of reusable secrets in the delivered payload. Preserve existing V10 and platform coverage.
