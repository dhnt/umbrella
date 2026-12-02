# Consumer receipts and warranties: a reshaped owner workflow

Sprint 773 paper validation, 2026-12-02. One person, one laptop and one personal assistant are sufficient for the intended first and recurring runs. This is a proposed owner copy of the **one** Bashy `default` starter, not another starter or an executed filing tool. Reference: [Bashy's default definition](../bashy/examples/workflow/workflow.bsh) at `b9611476` or later. The current workflow runner describes steps and budgets; it does not parse filing rules, move files, keep a file-action ledger, or verify the domain checks proposed here. All files, times and outcomes below are synthetic paper fixtures. No consumer account was opened.

## Owner copy and rule boundary

`bashy workflow init default` gives the owner a copy. The following YAML diff replaces its generic steps while retaining its solo owner link and budget. `summary`, `roles`, and the existing `steps` fields are descriptive fields in the current format. `source`, `filing_rules`, `action_ledger`, and `reversal` are **proposed, unsupported keys**; they are written here to make the later implementation and verifier contract visible. `via` labels a planned route, not a working file integration. The owner link may hold the person's registered assistant; the person keeps the file-action decision.

```diff
 name: default
-summary: One owner and one assistant carry a requirement or issue from intake to delivery.
+summary: One owner files recurring sample receipts and warranty records after reviewing proposed moves.
 minimum: one person holding every role, one assistant
 budget: {time: 3d, tokens: 3000000, dollars: 30}
 overdue: when any budget dimension is exhausted, escalate to the next link, then any owner
 proven_by: [Sprint 773 W1 runner]
-roles: {owner: states the requirement, sets D9 autonomy and gives go/no-go}
+roles: {owner: chooses filing rules and approves each file-action set}
 links:
   - {role: owner, holders: [owner]}
 steps:
-  - {id: intake, actor: owner, via: bashy todo, does: record the requirement or issue once, expect: one item with a clear outcome}
-  - {id: triage, actor: owner, via: bashy todo, does: classify and prioritize the item, expect: one actionable item}
-  - {id: research, actor: owner, via: bashy kb and source search, does: find relevant evidence and options, expect: a short sourced sketch}
-  - {id: shape, actor: owner, via: bashy shape, does: build a candidate within the stated scope, expect: a checkable candidate}
-  - {id: decide, actor: owner, via: bashy shape autonomy, does: apply the owner's D9 autonomy rule to the candidate, expect: a recorded go or no-go; ask the owner when the rule requires it, escalate: non-delegable atoms require the owner}
-  - {id: deliver, actor: owner, via: bashy workflow, does: deliver the approved candidate and record its outcome, expect: a delivery receipt}
+  - {id: intake, actor: owner, via: sample folder, does: inventory files and identify repeat input, expect: one run record with source fingerprints}
+  - {id: propose, actor: owner, via: local classifier, does: propose destination and reason for each file, expect: ambiguous items in Review and no file moved}
+  - {id: decide, actor: owner, via: owner approval, does: approve an exact destination list tied to rule revision and source fingerprints, expect: one recorded go or no-go}
+  - {id: apply, actor: owner, via: local file action, does: move only approved and still-matching sources, expect: per-file result or refusal}
+  - {id: record, actor: owner, via: run ledger, does: record completed actions pending decisions and remaining files, expect: next run and browser see the same state}
+source: {folder: Sample Inbox} # PROPOSED; current workflow format does not enforce
+filing_rules: {default: Receipts, ambiguous: Review, appliance_receipt: Warranties} # PROPOSED
+action_ledger: {key: source_fingerprint_and_destination, retain_rule_revision: true} # PROPOSED
+reversal: {file_moves: owner_reviewed_separate_action} # PROPOSED
```

The rule revision and source fingerprint must be checked again immediately before moving a file. A file action is a separate approval from activating a rule. The current runner can report a run and its budget; it does not provide this domain ledger or the listed file checks. [Workflow source](../bashy/examples/workflow/workflow.bsh), [shaping gateway](../bashy/internal/agentos/mcp_gateway_shape.go), and [shaping skill](../bashy/examples/vendor-gateway/plugin/skills/bashy-shapeware/SKILL.md) are prior project evidence for the described workflow and shaping vocabulary, not proof that this use case runs today.

## Two identical paper batches on both routes

Assume **Gemini web app, personal Google account, U.S. adult, English, History on**, with an eligible custom connected app. Google documents this route but this paper exercise has **no signed-in plan or account confirmation**. For the later baseline, record the actual plan, region, app version, tool list and confirmation screens before measuring. The baseline task text is: “File these sample receipts and warranty records. Show every destination and ask me before moving anything.” Both routes receive the same synthetic contents and the same later rule wish.

| Batch and sample file | Known paper facts | Initial proposal | After rule wish |
|---|---|---|---|
| A: `cafe-01.pdf` | Cafe receipt, date and total clear | `Receipts/cafe-01.pdf` | same |
| A: `washer-01.pdf` | Appliance purchase receipt, model and date clear | `Receipts/washer-01.pdf` | `Warranties/washer-01.pdf` |
| A: `washer-terms.pdf` | Warranty terms for that model; no proof of purchase | `Warranties/washer-terms.pdf` | same |
| A: `store-note.pdf` | Cropped store note; purchase type unclear | `Review/store-note.pdf` | same |
| B: `lamp-01.pdf` | New appliance receipt, merchant and date clear | `Receipts/lamp-01.pdf` | `Warranties/lamp-01.pdf` |
| B: `washer-01-copy.pdf` | Byte-for-byte repeat of A's washer receipt, different filename | skip as already filed; show existing destination | same |
| B: `mixed-email.pdf` | Email with receipt-like line and unrelated text | `Review/mixed-email.pdf` | same |

The owner says exactly: **“Put appliance receipts in Warranties. If you cannot tell what a file is, put it in Review. Show me the moves before you do them.”** An item's facts are sufficient for the rule only when the sample clearly supports the classification. In a real pilot, ambiguous input stays in Review; an assistant must not guess an appliance from the merchant alone. Every source is retained until its move result is recorded. The repeat is detected by a content fingerprint plus an existing action record, not by its filename.

| Phase | Eligible Gemini baseline, paper script | Bashy owner copy, paper script |
|---|---|---|
| Setup | Connect allowed files or provide samples; explain folder destinations and require review. Record connection and prompt time. | Initialize `default`, connect the assistant if eligible, set a sample folder and owner rule copy; inspect the proposed action policy. Record setup time. |
| A first pass | Ask assistant for a list, correct the washer receipt after the rule wish, confirm any vendor write, inspect the folder manually. | Inventory locally; candidate rule diff, check and preview; owner approves rule revision, then the exact A actions; apply and record results. |
| B recurring pass | Reopen the task, provide B, ask it to compare against prior work; inspect destinations and confirm each write the surface requires. | Load the same rule and ledger; classify B, show repeat as skipped, ask once for the exact new action set, apply and append outcomes. |
| Handoff | Reconstruct prior actions from conversation and folders unless the assistant exposes a durable action record; verify manually. | Open the owner browser view of the same proposed ledger; another eligible assistant can read the same scoped state if connected. |

These are **paper expectations, not observed timings**. A later pilot times setup from opening the assistant to first preview, and B hands-on time from B intake through last decision. It counts manual corrections (wrong destination or unresolved ambiguity), repeated actions (second move or overwrite on one fingerprint), and original bytes and extracted facts sent to each vendor. A useful test threshold, not a predicted result, is at least 30% less B hands-on time with zero duplicate moves and no increase in correction count over the paired baseline. Both arms must include the same vendor-required confirmation clicks in their hands-on clock.

## Rule change, approval and rollback

The shaping sequence is a **paper mapping** to existing named operations. `shape_show`/`shape_pull` reads the owner copy; `shape_wish` or `shape_push` makes an isolated candidate for the plain-language wish; `shape_diff` shows the changed rules; `shape_verify` runs the trusted checks; `shape_preview` shows the proposed A and B destination tables without moving files; `shape_approve` activates only the checked rule revision; `shape_undo` restores the prior rule. The existing gateway and [skill](../bashy/examples/vendor-gateway/plugin/skills/bashy-shapeware/SKILL.md) describe owner-gated activation and undo. A verifier for the proposed `filing_rules` and a real preview of file actions would have to be built for a later pilot. A generic YAML parse or runner `expect` text is not that verifier.

Preview must show source name, fingerprint suffix, extracted classification facts, proposed destination, rule revision, ambiguity, repeat status and any conflict with an existing target. It must also show the **disclosure plan** before approval: local inventory, fingerprints and routine extraction stay on the laptop; only the minimal merchant, date, item type, warranty term and proposed paths go to the assistant when needed; originals leave the laptop only if the owner explicitly selects them for model inspection. The browser or assistant receives the scoped ledger and references, not a silent copy of every document. This is an intended control, not a current guarantee. Google warns that a connected custom app may share chat and other available context, so the pilot must inspect actual request and tool logs. [Google custom apps help](https://support.google.com/gemini/answer/17209137).

The rule approval prompt is: **“Activate rule revision R2: appliance purchase receipts → Warranties; unclear items → Review? This changes future proposals and moves no files.”** The owner's scripted answer is **“Yes, activate R2.”** The separate file prompt is: **“Approve these four A actions at R2: cafe-01 → Receipts; washer-01 and washer-terms → Warranties; store-note → Review? No other files will move.”** The owner's scripted answer is **“Approve exactly those four moves.”** On B, the prompt lists only `lamp-01 → Warranties` and `mixed-email → Review`, with the duplicate explicitly skipped. The owner answers **“Approve exactly those two moves.”** If the vendor also presents its own write confirmation, the owner must approve there; Bashy approval cannot bypass it. Any changed destination, source fingerprint or rule revision voids the action approval.

`shape_undo` returns R1 as the active **rule**, leaving the R2 decision and run record auditable. It does **not** move `washer-01.pdf` back to Receipts or reverse any other file operation. A later pilot needs a separate, owner-reviewed file-move reversal that checks current file identity, destination conflicts and intervening edits before proposing a reverse move. Undoing the rule alone must never be represented as undoing file actions.

## Handoff and duplicate test

The browser handoff is the required secondary proof when the consumer assistant cannot read, preview or write through its connector. It should show the same workflow revision and run IDs, A's four completed moves, B's two proposed or completed moves, `washer-01-copy.pdf` skipped with its earlier receipt reference, any owner decisions pending, and remaining Review files. A second eligible assistant may read this scoped view, but the solo path must work without it. The current Bashy browser and gateway shaping surfaces provide a handoff pattern; a receipts ledger and file view are proposed additions, not already verified features.

In a later execution test, feed A, interrupt after one recorded move, feed B including the byte-identical repeat, then resume first in the browser and then in a second client. Require exactly one successful move per source fingerprint and approved destination; the ledger must expose completed, pending and refused actions consistently. Retry an acknowledged action and an uncertain action separately. The uncertain case requires checking both source and destination before retrying. A changed source or occupied target must refuse and ask for a new preview. This catches duplicate moves across repeat input, interrupted runs and client handoff rather than merely comparing a final folder listing.

## Consumer access evidence, as of 2026-12-02

“Read” means access to the scoped Bashy workflow or status, “preview” the candidate, and “write” activation or a file action. Vendor documentation concerns connector eligibility and confirmation; it does not prove these exact Bashy tools are exposed in a signed-in account. The [Bashy gateway](../bashy/internal/agentos/mcp_gateway_shape.go) and [connection catalog](../bashy/internal/agentos/connect_recipes.yaml) are prior project evidence only. This story performed **no account checks**.

| Consumer surface | Read | Preview | Write and vendor confirmation | Later signed-in check or fallback |
|---|---|---|---|---|
| **Gemini web, personal U.S. account** (first route) | Google documents adding an MCP custom app by URL in web, usable in web/mobile. Eligibility: adult, U.S., English, History on; plan eligibility for the actual account remains unverified. | An exposed `shape_preview` should be callable as a custom-app tool; **not verified in account**. | Google says custom-app writes require manual confirmation. Whether `shape_approve` and file actions are admitted is **unverified**; preserve that prompt and any refusal. | Check exact plan, tool list and read/preview/write prompts in a later pilot. If unavailable, open the owner browser preview and approval. [Google help](https://support.google.com/gemini/answer/17209137). |
| **OpenAI Dots / ChatGPT consumer** | Dots are documented on Plus and Pro; Dots access does not establish custom MCP access. OpenAI documents Pro custom MCP read/fetch. | A Bashy preview on consumer Pro is **unverified**; a read/fetch boundary may exclude it. | OpenAI documents full custom MCP writes for Business and Enterprise/Edu, not consumer Pro. Do not claim a Dots write route. | Check exact Dots and connector surfaces later; use browser approval if blocked. [Dots rollout](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/) · [OpenAI custom MCP](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). |
| **Claude Duet consumer preview** | Duet says it can reuse Claude connectors and is waitlisted on eligible paid plans; Bashy connector reuse inside Duet is **unverified**. | Candidate preview in Duet is **unverified**. | Duet says consequential actions wait for the user's approval; exact Bashy write reach and confirmation are **unverified**. | Test Duet itself only if already eligible; otherwise browser handoff. [Duet product](https://claude.com/product/claude-duet). |
| **Meta Muse consumer** | Muse supports connectors; a reviewed Bashy connector and this consumer account's access are **unverified**. | Candidate preview through a reviewed connector is **unverified**. | Meta classifies reads, writes and sensitive writes; sensitive writes require Allow once on every use. A generic custom URL route is not established by the vendor docs. | Preserve Muse confirmation or refusal; use browser until a reviewed connector is available. [Meta guidelines](https://platform.muse.ai/docs). |

No plan upgrade or four-vendor live matrix is needed for this research. For a later signed-in check, record the exact product surface, plan, region, account setting, connection route, exposed tools, each confirmation or refusal and the browser fallback. Do not infer consumer write support from a model's ability to move local files in a different product surface.

## Recommendation and Sprint 772 fit

**Merits a small later pilot, conditional on a real ledger and owner-reviewed file-action verifier.** The predicted value is recurring reuse after the owner sets rules once; the paper test cannot establish saved minutes or willingness to keep using it.

| Factor | Paper judgment and pilot question |
|---|---|
| Repeat-run effort | Potentially lower when B recognizes the duplicate and presents only two new moves; measure hands-on time and confirmation count. |
| Clarity of actions | A digest-bound destination table and explicit skipped repeat are legible; test whether owners catch wrong classifications before moving. |
| Data exposure | Local extraction could disclose fewer original bytes than attaching all PDFs, but custom-app context sharing must be measured in actual logs. |
| Setup burden | The rule copy, folder permission and connector setup may outweigh gains for a tiny monthly batch; measure first-run minutes and changes needed. |
| Portability | Browser continuation is useful insurance; switching assistants is secondary to a reliable one-assistant recurring run. Verify a second client only after the solo path works. |

A personal demo can reuse [Sprint 772's shaping sequence](plan-tessaro-marketplace-listings.md): owner wish → isolated diff → verification → preview → owner activation → undo, with these sample files and a visible browser handoff. It should label destination evaluation and file moves as simulated until implemented. The demo does not satisfy or change Sprint 772's marketplace acceptance, provider configuration checks, reviewer override or submission decision.
