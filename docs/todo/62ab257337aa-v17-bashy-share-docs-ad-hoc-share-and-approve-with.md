---
id: 62ab257337aa
kind: task
title: 'V17: bashy share docs, ad-hoc share and approve with a known person or circle across vendors (the rod-not-fish composability demo). Example (owner 2026-12-01): in Muse, ''get the PDF files from X and show me with bashy share''. A Bash# skill-script example (examples/share-docs/, registered as a default command; the existing core verb ''bashy share'' gains a pointer, no collision) that ONLY composes existing verbs. (1) Collect from any supported source by composition, not adapters written here: Gmail attachments and Drive via bashy google (gws), a GitHub repo or release via bashy gh, a local folder, a URL; new sources = registered commands (bashy commands add). (2) Show: a small local app (published with outpost apps, gated, reachable through the person''s own satellite/console) listing each file with view (preview), verify (size, sha256, source, sender) and a Share button whose dropdown lists the person''s members and circles from relationship data. (3) Share = the owner''s explicit approval per file and recipient (ad hoc, no standing grant), delivered by the cheapest route available, per the thin-hub rule: a store-native read-only time-boxed link when the source supports it (Drive), else the host serves it time-boxed over the same LAN if the recipient is on it (mDNS), else peer-to-peer (sphere), else through the satellite (outpost apps share with that member), and the dhnt relay only last, size-capped, never stored. The recipient is notified in their own assistant or room (room post / bell) whatever vendor they use (dots, Duet, Spark, Muse). (4) Agents: the guide fence teaches the flow; the gateway reaches it through run/task today and typed tools later. Acceptance: fakes for sources, members and routes; one e2e with two members on two fake vendor clients: collect from a fake mail source, share one file to a circle, the other member''s client receives a time-boxed reference and reads it; route choice recorded. Docs: kb page in kb/defaults. Related: docs/design-agent-ui-portal.md (thin hub), Sprint 767 V6/V7 (rooms, apps).'
seq: 3419
status: done
priority: p1
labels:
    - share
    - example
    - composability
created: 2026-12-01T18:42:11.864354Z
assignee: claude-fable5.2
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T01:47:17.605808Z
closed_by: claude-opus5.5
---

## Design refinement (owner 2026-12-01): the share page is bashy Form

No new UI. The person says in one sentence what to get, from where, and whom to share with ("the PDFs from
X's mail, share with my family circle and Bob"). share-docs composes:

1. collect (bashy google / bashy gh / folder / URL) into a staging list with size, sha256, source, sender;
2. `bashy form add` an ad hoc share form: one checkbox row per document (title + view link + verify line),
   a recipients field listing the person's members and circles, `bashy form set --answer` pre-filling the
   circle and people named in the request, then `--open` it for the person;
3. `bashy form wait` for the answers: submitting the form IS the approval (Share button), exactly the files
   checked and the recipients chosen;
4. deliver each approved file to each recipient by the route ladder (store link, LAN, sphere, satellite,
   relay last), notify recipients in their room/assistant, and record what went where.

The form never shows the file bytes; view links are the same time-boxed references. Tests use fake sources
and `bashy form answer` to submit.
