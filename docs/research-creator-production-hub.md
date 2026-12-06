# Research: a production hub for online creators on a paired laptop

Research note, 2026-12-05. **Status: research only.** No sprint owns this and
nothing here is authorized for implementation. It records the owner's framing,
what the stack already ships for it, what the platforms allow, and the gaps.
Follow-up todo: `creator production hub` (standalone, unscheduled).

## Owner framing

An influencer (Instagram, TikTok, YouTube, podcast) with a laptop or desktop
paired with cloudbox uses AI tools to **manage and track their productions**.
bashy integrates the external services they already use, so the work flows
across the laptop or outpost disk, online services (Drive, YouTube, Instagram,
TikTok, mail, calendar) and the phone, as one place to work.

## Who and why

- Most creators are tiny businesses: about 3 in 4 earn under $10K a year
  ([Manychat](https://manychat.com/blog/influencer-marketing-by-the-numbers/)).
  This is the consumer-laptop profile: no new subscription stack, hardware
  they own.
- AI use is shallow and contested: about a quarter use AI for editing, 21% for
  ideas ([Influencer Marketing Factory 2026](https://www.marketingdive.com/press-release/20260223-the-influencer-marketing-factory-releases-2026-creator-economy-report-highl/));
  some brand contracts forbid AI use without written consent, while platforms
  ship AI tools and penalize their output
  ([HubSpot](https://blog.hubspot.com/marketing/creator-economy-ai-reckoning)).
  41% of viewers would not support a fully AI creator.
- The phone-to-laptop handoff is a known manual chore: capture on the phone,
  transfer (often by cable because cloud sync fails on large files), confirm,
  archive, free space, never delete an original before the copy is proven
  ([Dr.Fone guide](https://drfone.wondershare.com/ai-prompts/set-up-phone-and-laptop-file-handoff-workflow-ai-prompt-guide.html),
  [CapCut hybrid workflow](https://www.capcut.com/create/cross-platform-video-editing-desktop-phone-workflow),
  [Adobe community](https://community.adobe.com/questions-729/importing-videos-from-iphone-to-desktop-premier-pro-1416377)).
  These are vendor and forum sources, not measurements.

## What the platforms allow

| Platform | Publishing | Own-account metrics | Do not |
|---|---|---|---|
| Instagram | Content Publishing API for professional accounts; `is_ai_generated` sets the AI label at publish ([changelog](https://developers.facebook.com/documentation/instagram-platform/changelog)); no story-to-highlight ([Metricool](https://help.metricool.com/de/api-einschrankungen-je-sozialem-netzwerk-n7zlr)) | Insights API; **Standard Access covers accounts the app's owner manages**, Advanced Access only for others; metrics kept up to 90 days; some need 100+ followers ([insights docs](https://developers.facebook.com/documentation/instagram-platform/insights)) | engagement automation (likes, follows, comments) |
| TikTok | Content Posting API behind an audit; feed video and photo only ([PostProxy](https://postproxy.dev/blog/social-media-platform-api-rules-rate-limits-media-specs/)) | unclear: vendor sources conflict; check TikTok's portal before planning | same |
| YouTube | Data API v3 upload with the account's own OAuth (shipped: `bashy google youtube-upload`) | Analytics API, deepest per-channel data | same |

Structural point: bashy's model is **the creator's own app credentials for
their own account** (as `youtube-upload` already does). That sits inside
Instagram's Standard Access and needs no aggregator review, because the
creator is the app's owner. The 90-day metric window is a reason to keep a
local history: the hub can track what the platform forgets.

## What the stack already ships or plans

| Need | Piece | State |
|---|---|---|
| One tree over laptop disk, other hosts, Drive, GitHub | `trove` (`dir:`, `dir:@host` via outpost SFTP, `drive:`, `gh:`), layout in the cloudbox vault | example shipped; Sprint 639 explorer and Sprint 691 hosted trove are planning only |
| Phone capture into the tree | `record` (photo, video, voice take); comms PWA and `bashy share qr` for phone to desktop | shipped; phone upload into a trove mount is not |
| Make and finish media | `video`, `media`, `cast`, `clips`, `film`, `transcribe` | shipped examples |
| Release checklist that blocks on stale captions or missing sponsor disclosure | reshaped `default` workflow, `docs/usecase-solo-creator-release.md` | paper; the `requirements` rule key does not exist |
| Hand a file to an editor or brand for a limited time | `share-docs` (approve, then an expiring reference) | shipped |
| Owned home base, shop | `site`, `vlog`, outpost app share; creator-shop starter todo `db0e4553` | shipped; starter waits on Riverside Bikes |
| Private, cheap AI on own machines | sphere pooled LLMs, local transcription | shipped |
| Talk to it from any vendor assistant | agent UI is the portal; chat/meet (Sprint 795) | in progress |
| Engagement on the person's account | kb lesson: agent prepares the page, human clicks | shipped rule |

The owner's framing is mostly **composition of what exists**. trove is the
spine: every production asset gets a trove path wherever its bytes live.

## Trove as a mount table, not a catalog

Owner direction (2026-12-05): trove holds **generic folders mounted like Unix
mount points**, not ad hoc entries. That is already trove's model:
`bashy-trove-v1` maps virtual paths to locators and resolves a path by
longest-prefix match, the way the kernel resolves a mount. A creator's layout
could be:

```text
trove mount add /studio     dir:Studio@laptop          # the outpost's local disk
trove mount add /drive      "drive:My Drive/Creator"   # a Google Drive folder
trove mount add /archive    dir:/Volumes/Raw@desktop   # another paired host
trove mount add /site       gh:creator/site            # the site repository
```

The hub then works on **ordinary folders and files** under those mounts. A
production is a folder (`/drive/productions/2026-12-e18/`) holding its media
and a small `production.json`; nothing about it is trove-specific, so the
creator can open the same folder in Finder, Drive or a phone app.

State of the mount kinds on the shipped example (bashy `examples/trove`):

| Kind | Read (`ls`, `find`, `stat`, `cat`) | Write (`put`, `add`) |
|---|---|---|
| `dir:` local path | yes | yes |
| `dir:PATH@host` outpost peer path (SFTP) | yes; exit 3 when the host is offline | **no**: refused as read-only |
| `drive:` Google Drive folder | yes; Docs/Sheets/Slides need export | new files only; an existing name is refused |
| `gh:` GitHub repository | yes, default branch and issues | no, read-only |
| `git:` | yes | no |
| S3, OneDrive, Dropbox, WebDAV | no | no |

Gaps for the generic mount table: write to `dir:PATH@host`; replace or version an
existing file on `drive:`; and one `rclone:` mount kind (a remote name plus a
path) for S3, OneDrive, Dropbox and WebDAV. The last should reuse the rclone
backend Sprint 795 is building for the drive room-store kind (todo
`9e31b467`; yoke `pkg/feed` rclone sink), not a second integration.

## The production record (the one new idea)

Per production (a post, reel, short, episode), one small `production.json` in
the production's folder under any mount, not a new store:

- **assets**: trove paths and revisions of master, captions, thumbnail,
  per-platform cuts and caption text;
- **AI-use ledger**: which tool or model touched which asset, local or hosted.
  It answers a brand's "no AI without consent" clause and sets Instagram's
  `is_ai_generated` honestly;
- **deal**: brand, deliverables, due date, disclosure wording (from the brief);
- **release**: the checklist result and the owner's go for that exact
  revision, then per-platform drafts;
- **tracking**: after posting, the post ids and own-account metrics pulled on
  a schedule, kept past the platform's window.

The creator's agent (genie or a vendor assistant) reads and updates it through
`--json` verbs; the human sees one shaped page. Phones reach that page as the
existing PWA through outpost.

## Boundaries

- Drafts and exports by default; publishing only through official APIs with
  the creator's own credentials and explicit go.
- Never automated likes, follows, comments or DMs; never scraping; never a
  synthetic likeness of the creator.
- No new storage in cloudbox: bytes stay on the creator's disks and services
  (hub storage owned by the parties).
- Do not compete with phone editors (CapCut and similar); hand off to them.

## Gaps (not filed as stories)

0. Trove mount kinds: write to `dir:PATH@host`, replace/version on `drive:`, an
   `rclone:` kind sharing Sprint 795's rclone backend (see the mount table).
1. Phone upload into a trove mount (camera roll to a `dir:PATH@laptop` mount or Drive).
2. Instagram verbs: publish draft container, insights pull, own-app setup.
3. TikTok: confirm current posting audit and metrics access first.
4. YouTube Analytics pull next to the existing upload verb.
5. The production record format and the workflow `requirements` rule.
6. A creator test case: one fake creator, sandbox fakes for every platform,
   headless e2e (no real accounts), reusing the creator-shop starter.

Order if approved: confirm TikTok access (research), then 0, then 5 and 6 on
fakes, then 1, then 2 and 4. Each needs owner approval and a sprint.
