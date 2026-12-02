# Solo creator release: a reshaped owner workflow

Sprint 773 research and paper walkthrough, 2026-12-02. One accountable creator coordinates contributors and makes release decisions. This use case reshapes the **one** `default` workflow; it does not add a starter. The reference is bashy main `b9611476`, `examples/workflow/workflow.bsh` (the output of `bashy workflow show default` on that version). The installed CLI in this workspace predates that command, so the proposed diff and checks below are not CLI execution evidence.

## Public process evidence

These are individual public accounts, not representative interviews. Two podcast operators explicitly report cadence, one more describes an editor handoff, and the fourth is an adjacent publisher. The sources do not measure solo market size or willingness to pay. Where a failure is inferred rather than reported, it is labeled.

| Operator and reported current process | Costly handoff and rework |
|---|---|
| A [local-news podcaster](https://www.reddit.com/r/podcasting/comments/mg8ft7/solo_podcasters_what_is_your_workflow_like/) publishes Tuesdays. They record interviews during the week, edit Sunday, select a preview clip, record timely narration, then upload and schedule with a distributor. | Interview bank → timely narration → edit → distributor is deadline sensitive. Late news could stale the master or preview; that is an inference from the reported schedule. |
| A [biweekly solo history and literature podcaster](https://www.reddit.com/r/podcasting/comments/14q68pu/what_is_your_solo_podcast_about/) says they alone script, record, produce, edit and promote their episodes. | Script → recording → edit → promotion moves between tasks held by one person. Losing track of the final script or cut could cause rework; that is an inference, not a reported failure. |
| A [solo narrative podcaster](https://www.reddit.com/r/podcasting/comments/1auwdjt/whats_your_podcast_post_production_routine/) records a scripted show, receives an editor's cut, tightens it, listens for quality and publishes. They report occasional rerecording after a wrong or mangled word. | Editor cut → owner review is a real person handoff. A wrong line causes reported rerecording and another edit/listen. The source describes a solo show but gives no cadence. |
| The [Python Snacks newsletter publisher](https://www.reddit.com/r/Newsletters/comments/1ltl7kd/hi_i_would_like_to_read_about_how_everyone_of/) sends Wednesdays: draft Thursday, create content on the weekend, review and find links Monday, finalize and schedule Tuesday. They report 4–8 hours per issue, with Airtable for organization and Beehiiv for sending. | Draft → source links → sender crosses tools. A late changed link could force a correction; that is an inference, not a reported incident. The post presents one author but does not rule out occasional help. |

Edison reports [167 million monthly U.S. podcast consumers age 12+ in 2026](https://ssrs.com/insights/the-infinite-dial-2026/); Buzzsprout reports [111,713 active shows in October 2026](https://www.buzzsprout.com/stats). Audience and show counts measure different things and neither establishes solo owner count or purchase intent. [Riverside](https://support.riverside.com/hc/en-us/articles/13315511579037-AI-Tools-Overview) and [Descript](https://www.descript.com/tools/podcast-clips-generator) already offer media derivatives. The proposed value is a changeable release rule and verification that derivatives are current.

## Reshape the owner's default copy

The owner initializes `default`, then changes only their copy. This proposed YAML diff is against the `default` block at `b9611476`. Every actor stays `owner`; later `bashy workflow link` can add an assistant or contractor to a link without transferring release authority. The shipped budget and its escalation rule remain. The `via` values below describe paper handoffs, not existing integrations.

```diff
 name: default
-summary: One owner and one assistant carry a requirement or issue from intake to delivery.
+summary: One owner takes a recurring video podcast episode from intake to an approved release packet.
 minimum: one person holding every role, one assistant
 budget: {time: 3d, tokens: 3000000, dollars: 30}
 overdue: when any budget dimension is exhausted, escalate to the next link, then any owner
 proven_by: [Sprint 773 W1 runner]
-roles: {owner: states the requirement, sets D9 autonomy and gives go/no-go}
+roles: {owner: owns the episode, coordinates assets, sets D9 autonomy and gives release go/no-go}
 links:
   - {role: owner, holders: [owner]}
 steps:
-  - {id: intake, actor: owner, via: bashy todo, does: record the requirement or issue once, expect: one item with a clear outcome}
-  - {id: triage, actor: owner, via: bashy todo, does: classify and prioritize the item, expect: one actionable item}
-  - {id: research, actor: owner, via: bashy kb and source search, does: find relevant evidence and options, expect: a short sourced sketch}
-  - {id: shape, actor: owner, via: bashy shape, does: build a candidate within the stated scope, expect: a checkable candidate}
-  - {id: decide, actor: owner, via: bashy shape autonomy, does: apply the owner's D9 autonomy rule to the candidate, expect: a recorded go or no-go; ask the owner when the rule requires it, escalate: non-delegable atoms require the owner}
-  - {id: deliver, actor: owner, via: bashy workflow, does: deliver the approved candidate and record its outcome, expect: a delivery receipt}
+  - {id: intake, actor: owner, via: episode brief, does: record release date, destinations, sponsor terms and asset manifest, expect: one episode record with owner and revision}
+  - {id: ready, actor: owner, via: asset manifest, does: compare master, audio, artwork, transcript, captions, notes and clips with approved cut, expect: required assets present and tied to one master revision}
+  - {id: review, actor: owner, via: private preview, does: watch and listen to master and inspect captions, notes, links and sponsor copy, expect: findings resolved or release blocked}
+  - {id: decide, actor: owner, via: release decision, does: give explicit go/no-go for packet revision, expect: decision bound to checked packet; any changed asset reopens review, escalate: release approval stays with owner}
+  - {id: deliver, actor: owner, via: export packet, does: export draft title, description, show notes, clip copy and checklist to creator's existing tools, expect: drafts and checklist carry approved revision; creator publishes there}
```

The intended contract is: readiness checks existence and source revision; review checks content; approval binds to a packet digest; delivery exports **drafts** and a checklist. A missing or stale required item blocks approval and export. These semantic checks require implementation and tests elsewhere; the current runner is not claimed to enforce them. An editor may prepare assets; the owner remains approver.

## Sample episode and rule change

Fictional episode E18, “Repairing a field recorder,” is due Friday. The owner has video master `E18-v3`, matching audio, artwork, show notes, two clips and sponsor wording from the brief. Captions still refer to `E18-v2`; the video description omits the sponsor disclosure. Nothing here is exported or published.

1. **Intake.** Record destinations (video host, audio host, social scheduler), date, sponsor obligation and a manifest of asset revisions. Keep source files in the existing editor.
2. **Plain-language wish.** The owner says, “Require captions and sponsor disclosure before I release an episode.” The proposed change to the reshaped owner copy is:

   ```diff
   +requirements:
   +  captions: {required: true, match_master_revision: true, review: owner}
   +  sponsor_disclosure: {required_when: sponsor_present, locations: [show_notes, video_description], review: owner}
   ```

   `requirements` is proposed paper schema, **not a currently supported YAML key**. W6 or later work must define its parser and verifier. The candidate visibly states what blocks release.
3. **Check and isolated preview.** A proposed verifier checks YAML shape and fixtures: an unsponsored episode needs no sponsor copy; a sponsored one needs disclosure in both places; captions match the current master; approval for an older digest is stale. The candidate preview leaves the live owner copy unchanged. E18 displays **blocked** because captions are `v2` and description disclosure is missing; export is unavailable. These are scripted expected results, not executed tests.
4. **Repair and owner approval.** Regenerate and review captions from `E18-v3`, insert the agreed disclosure in show notes and video description, then review private video and audio. The proposed check turns green. The owner sees the packet diff and digest, approves that exact revision and exports draft title, description, notes, clip copy and a checked release list for manual use in existing tools. A changed asset makes approval stale and reopens review. The creator handles live publishing.
5. **Rollback.** The owner uses the existing shaping undo for the workflow candidate. The previous rule becomes active; the decision and E18 packet retain history. Undo does not retract drafts or published material or retroactively validate E18. Sponsor-brief duties remain even if the workflow rule is undone.

## Sprint 772 demo fit

This can be the sample internal-app scenario in the [Sprint 772 marketplace plan](plan-tessaro-marketplace-listings.md): wish → candidate diff → checks → isolated preview → blocked E18 → corrected packet → owner approval → undo. Run the same fixture and expectations with OpenAI models in every model-backed OpenAI role and Claude models in every model-backed Anthropic role; record the provider for each. The paper case is **not** either completed provider demo or marketplace evidence until the rule schema exists and both runs execute. The plan also requires a clean connection, scoped reviewer account and negative permission cases.

For the additional pass, a **workspace administrator approves a reviewer override** scoped to this workspace. That reviewer may inspect and verify the candidate; they cannot impersonate the owner, approve release, or cross workspace boundaries. Repeat the diff, check, preview, owner approval and undo; show that access, verification, approval and rollback behave the same way. The override is a real permission case, not a model preference. External marketplace submission remains a separate owner decision.

## Transfer and pilot

| Format | Reshaped copy and distinct risk | What would favor it |
|---|---|---|
| Video podcast | Brief → versioned media packet → private review → owner decision → draft export. Captions and sponsor copy may diverge across video, audio, notes and clips. | Public accounts expose a weekly deadline, biweekly solo production and editor-to-owner revision; the sample has two independently checkable blockers. |
| Vlog or educational video | Same steps and owner link; manifest becomes footage, thumbnail, captions, description and shorts. | Prefer it if comparable vloggers show more coordination time or escaped requirements, or podcast tools already solve the handoffs. |
| Newsletter issue | Same steps and owner link; manifest becomes draft, links, sponsor block, subject and test email. | Prefer it if text checks and manual transfers cost more than podcast media checks; simpler assets may make extra workflow setup less valuable. |

For a later pilot, recruit recurring one-owner publishers; contractors are allowed. Reconstruct **three recent releases per participant** from timestamps and a short log, then observe **three later releases** using a paper packet or separately authorized prototype. Keep baselines by format and operator. Start at an accepted brief and stop when the owner has made the decision and moved drafts/checklist into existing tools. Exclude recording, editing, writing, rendering and platform upload from the primary coordination clock; record them separately.

| Measure | Baseline and pilot method | Favorable signal |
|---|---|---|
| Hands-on minutes per release | Owner logs time at intake, asset locating/versioning, requirement check, review, rework coordination and export. Report median and range per owner. | Fewer coordination minutes without longer total release cycle. |
| Manual handoffs | Count each person or tool transfer requiring owner action, including upload, copy/paste, feedback and revised asset return; log source, destination and revision. | Fewer repeated transfers or less waiting at equal quality. |
| Missed requirements | Count missing, stale or incorrect items found after the owner's first ready claim, and separately those escaping to publication; denominator is the brief's explicit obligations. | Fewer late findings and no increase in escaped errors. |

Also record setup minutes per workflow change, false blocks, owner overrides, rollback success, tool overlap, release cadence and a direct willingness-to-pay question **after** the task. A podcast-first decision needs repeated within-owner improvement on the three measures and evidence that caption, disclosure or version mismatches recur more often or cost more to repair than vlog or newsletter equivalents. Public sources do not establish that result; the pilot is designed to test it.
