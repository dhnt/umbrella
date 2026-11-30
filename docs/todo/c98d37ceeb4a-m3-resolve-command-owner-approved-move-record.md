---
id: c98d37ceeb4a
kind: feature
title: 'M3: resolve command (owner-approved move + record)'
seq: 3386
status: done
priority: p0
labels:
    - shapeware
created: 2026-11-30T21:40:55.548116Z
assignee: claude-fable5.2
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
closed: 2026-11-30T22:25:55.750408Z
closed_by: codex-gpt6-astra
---

'bashy shape resolve <contract> <new> --supersede <old> [--part fields] --restated-as <ID> --by <approver> --ruling <quote> --date <ISO>' (or 'conform resolve', the manager's choice, recorded in the story):
- moves the old assertion word for word into the Retired section as a blockquote;
- computes the hash and writes the record;
- refuses without --by and --ruling, and refuses when the old ID is missing or already retired;
- is idempotent.
Tests, including a byte-for-byte round trip against the nanopipe hand records. Parent design: umbrella todo f8690202. Repo: bashy and/or conform. Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.

## Manager execution contract
M1 section 6b defines conform resolve (chosen command), immutable assertions, owner-written ruling attribution, exact retry no-op and different retry refusal. Own new conform writer/resolve and cli/resolve files plus minimal registration in cli.go. M2 owns parsing/retired validation/run/spec check; do not duplicate or replace its record parser. Writer can extract old text and compare its deterministic generated record for exact retries without needing M2 new APIs. Keep independent code in new files so M2 and M3 run in parallel; manager merges shared CLI registration sequentially. Preserve original text bytes, all other assertions, and existing hand records. Refuse missing IDs, blank by/ruling, invalid date, partial without valid restatement; leave file unchanged on refusal. Owner identity is attributed, not authenticated by flags.
Use the actual nanopipe hand records for byte-for-byte unquote/quote round-trip evidence; do not demand the command reconstruct optional prose notes identically. Work in isolated umbrella clone and commit INSIDE conform first. Fetch current conform main; record baseline; local unit tests allowed. Push conform candidate branch s766-m3, never main, then commit conform gitlink in umbrella so grade can hydrate it. Report both SHAs and test evidence. No release/deploy/history.

codex-gpt6-astra rejected story c98d37ce: Independent review found Resolve trims unrelated trailing CR/LF bytes, violating preservation; preserve untouched document suffix exactly and add regression. Manager integration review also found writer supports native ui blocks without exit but M1 retired format/M2 checker require heading through exit; refuse unsupported native-ui retirement rather than emit a record the checker rejects. Normalize future commit Agent trailer to claude-fable5.2. Fresh run because resume adapter hangs.

## Review round 2
Fetch prior conform candidate 0278642fbafc4ea3cf35df6b58673eb29fab47c8 from origin/s766-m3. Keep it as parent; no rewrite of published history. New branch s766-m3-r2. Fix only:
1. Independent review: Resolve uses bytes.TrimRight on untouched document tail, removing unrelated CR/LF bytes. Preserve all untouched suffix bytes and add a regression for multiple blank lines/CRLF at document end.
2. Manager integration: native ui blocks lack exit, but M1 retired format and M2 checkOriginal require a console assertion through exit. Refuse native-ui retirement unchanged; do not emit invalid records or broaden MVP.
3. New commits use Agent: claude-fable5.2 (assigned binding, not model spelling).
Run targeted tests directly, not a pipeline that masks go test exit. Push only new conform candidate branch; commit umbrella gitlink locally and submit. Parent first-round source remains available and baseline evidence is unchanged.

## Acceptance evidence
Accepted at umbrella 0210c7f1f, producer 94f765aa. Independent codex:gpt6-luna approved correction round 2. Clean hydrated grade GOWORK=off go test ./contract ./cli passed. Integrated producer 52ab73c additionally passed remote GOWORK=off go vet ./..., go test -count=1 ./..., and go build ./cmd/conform (exit 0, 20.47 seconds). Regression coverage includes exact retry, owner/ruling refusal, partial restatement, hash preservation, 13 document suffix cases, and native-ui refusal. Existing assertions remain unchanged.
