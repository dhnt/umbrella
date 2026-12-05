---
id: 146f2888ab57
kind: task
title: Tests write approval decisions into the real host decision journal (~/.bashy/decisions/decisions.jsonl)
seq: 3652
status: done
created: 2026-12-05T05:35:36.942754Z
closed: 2026-12-05T15:36:10.52094Z
---

Found 2026-12-04 counting the journal for the owner: 229 approval rows whose question names a go test temp dir (TestConfirmResumeAnswers and others) were appended to the real journal; the suites isolate the ask dir but not BASHY_HOME's decisions/. Isolate decision.Path in the bashy agentos and yoke ask test setups.
