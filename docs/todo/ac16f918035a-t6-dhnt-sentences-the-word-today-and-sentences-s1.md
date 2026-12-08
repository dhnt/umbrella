---
id: ac16f918035a
kind: doc
title: 'T6 dhnt sentences: the word today and sentences S1 to S3'
seq: 3839
status: done
priority: p1
labels:
    - agentic-ux
created: 2026-12-08T14:14:43.351742Z
assignee: codex-gpt6.2-sol
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
closed: 2026-12-08T17:57:56.728463Z
closed_by: claude-opus5.5
---

Depends on T1 (the commands must run). Do, in the dhnt language repository: add the word today under Words with a precise meaning and a situation S, Serving your person, with S1 bashy today --json, S2 bashy today seen, S3 bashy shape wish today WISH; bump the list version; add the Changes line. In bashy: copy the list byte-identical to cmd/bashy/testdata/dhnt-sentences.md, set the pinned version, update the kb page that names the version. Check: go test ./cmd/bashy -run TestDhntSentencesRun passes; the written cold test is repeated for the three new sentences with agents of three vendors.

Root cause (dev box, TestDhntSentencesRun): the unchanged v0.10 gate passed at e2904387 but exercised no Today sentences. Bisection by source isolates the coverage gap: c016ae5b introduced the Today runner, 748e8bed registered the shaped starter, and neither changed the sentence pin or fixture map. Adding S1 to S3 requires matching gate fixtures. This is a coverage gap, with no observed regression in the old list.

Confirmed on 748e8bed with only the v0.11 pin applied: TestDhntSentencesRun failed at the version guard because the gate still expected 0.10.


Accepted 2026-12-08 (manager): merged bashy 10b24efd and dhnt-lang 1b4bd9a (sentences 0.11, identical copies). TestDhntSentencesRun passes on main (S1, S2 run; S3 syntax-checked).
