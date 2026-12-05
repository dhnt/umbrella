---
id: 975b1e2d140d
kind: task
title: Native coverage of the seated director flow on Windows and macOS
seq: 3666
status: todo
priority: p2
created: 2026-12-05T07:22:42.545885Z
---

Follow-up from Sprint 794 (director, 2026-12-05). A host has one steward seat per OS account by design and a test must not take a real host's seat, so the starter gate runs its seated cases (dispatch, approval by genie, harness question, negatives) only in Linux containers. On Windows and macOS native, the director's dispatch is covered by unit tests and the refusal cases only. Consider later: a throwaway OS account or machine per seat on those systems. Not a test door in the product. Relevant to the owner's cross-system rule.
