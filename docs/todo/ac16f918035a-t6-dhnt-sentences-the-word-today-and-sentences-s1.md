---
id: ac16f918035a
kind: doc
title: 'T6 dhnt sentences: the word today and sentences S1 to S3'
seq: 3839
status: todo
priority: p1
labels:
    - agentic-ux
created: 2026-12-08T14:14:43.351742Z
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
---

Depends on T1 (the commands must run). Do, in the dhnt language repository: add the word today under Words with a precise meaning and a situation S, Serving your person, with S1 bashy today --json, S2 bashy today seen, S3 bashy shape wish today WISH; bump the list version; add the Changes line. In bashy: copy the list byte-identical to cmd/bashy/testdata/dhnt-sentences.md, set the pinned version, update the kb page that names the version. Check: go test ./cmd/bashy -run TestDhntSentencesRun passes; the written cold test is repeated for the three new sentences with agents of three vendors.
