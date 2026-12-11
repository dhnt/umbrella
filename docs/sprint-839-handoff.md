# Sprint 839 handoff: agent store distribution (2026-12-11)

Sprint 839 tracks dhnt bashy in every agent vendor's store or directory. It
stays open for a while: several listings wait on vendor queues. The sprint is
in backlog, so stories cannot be accepted until it is activated; the stories
below that say "done" are ready to close then.

## Live

| Store | Story | State |
|---|---|---|
| Official MCP Registry | 0a2c2d96 | `io.dhnt/bashy` 1.0.0-rc.51 listed |
| Claude Code plugin marketplace | 19261daa | `dhnt/claude-plugins`; clean install verified |
| Claude plugin directory (claude.ai) | 807ea6df | approved by Anthropic review and published by the owner 2026-12-11 |
| Beta privacy notice and terms | 792149ec | live at https://ai.dhnt.io/privacy and https://ai.dhnt.io/terms |

Claude plugin directory notes:
- Auto-publish is off: each new commit on `dhnt/claude-plugins` main is scanned (about every 6 hours) and waits for the owner to click Publish.
- A commit that changed the listing name (displayName) to "dhnt bashy" was refused by the directory's automatic policy check: a live plugin keeps its name unless a manual appeal is granted. The owner chose to keep "Bashy" as an accepted alias for now; the next commit restores displayName "Bashy" with "dhnt bashy" leading the description. Once its scan passes, it waits for the owner's Publish click.
- The Claude GitHub app on the dhnt organization has access to `dhnt/claude-plugins` only. Keep it that way.
- Appeal pending (sent 2026-12-11): later versions were refused by automatic checks. Any README wording change is refused because the README has code blocks, and the README's local-install line counts as an undeclared server. The owner appealed version 6da1dd5, which removes that line and leads the descriptions with "dhnt bashy". **Do not push to `dhnt/claude-plugins` until Anthropic decides**: a new version closes the appeal. The live version (6d22df5) keeps working meanwhile.

## Waiting on vendors

- **OpenCode ecosystem (5abca4b9).** PR anomalyco/opencode#69920; checks pass. It is queued behind about ten other ecosystem PRs that the maintainers merge in batches. The PR re-pads the whole table, so if another entry merges first, rebase it.
- **Gemini Connected Apps (2bba1d44).**
  - The owner submitted the preview waitlist form on 2026-12-11 through the general route. The owner's old Play developer profile was removed by Google, so do not apply through Play Console.
  - Google contacts selected partners only and publishes no fee.
  - The owner's Gemini Developer Mode connection works: 57 tools, and a "today" request answered.
  - If Google selects us:
    - serve a domain verification file at `/.well-known/google-connected-apps`;
    - confirm refresh tokens are not rotated;
    - provide seeded test accounts;
    - fix 45b34ab7.

## Held (owner decision; each story names its unblocking condition)

| Story | Store | Note |
|---|---|---|
| 032ba2db | OpenAI ChatGPT/Codex directory | |
| 428ea3ee | agy/Antigravity marketplace | curated; needs a contact at Google |
| 449715b2 | Meta AI connectors | |
| c7b9246e | Muse connector platform | |
| 12e826bb | ZCode | |

## Open work

- **45b34ab7:** read-only tools must send `destructiveHint=false`. Gemini shows them as both destructive and read-only. Fix before any Google review.
- **f8b66be4:** apply the name "dhnt bashy" to each store package at its next submission. The copy source (`docs/listing-copy-source.md`) is already updated.
- **a6cd6b4c:** the hosted sign-in step lacks context.
- **b77401db:** the chat delivery buffer conflicts with the 12-04 rule that the hub never holds a message body.

## Name rule (owner, 2026-12-11)

- The official name is **dhnt bashy**, all lowercase, following Unix. Other forms (Bashy, DHNT Bashy) are accepted for now; a live store listing named "Bashy" keeps it as an alias. dhnt avoids letter case and plurals, which are a burden for non-native English speakers.
- Write "DHNT Bashy" only where a field forces title case.
- Technical identifiers stay `bashy` and `io.dhnt/bashy`.

## Hosted hub

- Gemini Developer Mode registers six sign-in callback variants (three Google hosts, each with /r/ and /a/ paths). The hub accepted one, so registration failed.
- Production now accepts all six through configuration. The same list is the hub's built-in default from the next hosting release.
- After that release ships, the configuration override is no longer needed.

## Owner-only

- The board's needs-you item 06411c93 still recommends holding store publishing. The owner has since decided to publish.
- It appears in the owner's "today" summary. The owner should close it.
