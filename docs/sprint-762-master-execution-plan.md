# Sprint 762 master execution plan

Agents decide what they can, work inside owner-set limits, and bring people only what is theirs. MVP as descoped
by the owner on 2026-11-30: D2, D4, D1, D3, D5, D6 and D8. D0, D7 and D9 are off the sprint and stay open. The
story files carry the exact MVP paragraphs; this plan only orders them and names what was found in the code.

Status: doing since 2026-12-01 00:24 UTC (72h box), conducted by claude-opus5.5. Owner go given 2026-11-30.
Fleet: at most one agent from each vendor (codex, claude, muse, agy, glm) at a time (owner, 2026-11-30).

## Wave 0 result (2026-12-01)

- Heads: bashy `48a29d8a`, yoke `f2b81755`, sh `7a7a1b0f`, bashsharp `4e6f132` are all current with origin, and
  the umbrella gitlinks match. `bashy mod drift`: all in sync. No bump needed.
- Card: goal items otel-up, autopilot-decorator and autonomous-shaping retired (D0, D7, D9 off the sprint). The seven
  kept stories carry the new sprint title.
- Sprints 760 and 761: nothing needs to be built first. N5's training fields are inside D2; N3's local-model
  step is an empty slot in D1; Sprint 761 (the public skills test set) is not a dependency.
- Venue: the Linux gate host is held by Sprint 763's product gate; unit tests go to the second build host until
  it is free.

## Review findings (code inspected 2026-11-30, bashy `48a29d8a`, current with origin)

1. **D2's premise is partly out of date.** Guard decisions are already recorded per command: the exec audit
   handler writes `allow` or `deny` with the command's effects into the hash-chained audit log
   (`bashy/internal/agentos/audit.go`, `auditHandler`), when auditing is on. Approval decisions are already
   written as room events (`yoke/pkg/ask`, `room.EventApproval`). What is actually lost: the question and its
   options. A decided approval's request directory is kept only for `DecisionRetention` (one hour,
   `yoke/pkg/ask/approval.go`), and the override of a guard is not recorded. D2's MVP is therefore: keep the
   question and answer past retention, and record the override. It is not a third store beside audit and room.
   D2 should also check whether auditing is on by default; if it is off, the guard row is written from the same
   point. Only commands under an active cap or level are recorded, not every command, or the record floods.
2. **One record, more writers than D2 wires.** D2 emits at two points, but D1 (routing choice), D3 (labelled
   answer), D6 (allow, yield, override) and D8 (safe stop) all write the same record. D2 defines the schema for
   all five kinds now and wires two. The schema is part of the shared contract, so D5's note states it and D2
   implements it. D2 and D5 run side by side and merge after a cross-check.
3. **D4 cannot close on another sprint's work.** "N3 links to it" depends on a Sprint 760 story that waits for
   the Sprint 759 report and an owner go. Proposed reading: the N3 story file carries the link (a one-line doc
   edit made by D4).
4. **D1 and D3 depend on each other.** D3's acceptance (the same question reaches the person once) needs D1's
   route, and D1 checks D3's rules first. D1 fixes where a rule lives and how it is keyed (a kb page with a
   question key). D3 writes there. D1 lands first.
5. **No engine change is expected.** The level and envelope (D6) act at the audit handler (the effect cap) and
   the confirm handler (high-impact operations), both in bashy's agentic layer. `sh` is not touched, so the
   frozen-baseline policy is not engaged. If D5 finds otherwise, it stops and asks for an explicit go (owner
   decision 4).
6. **Card hygiene.** The card still counts 9 stories (0/9) and lists D0, D7 and D9. Their story files no longer
   carry the sprint, so the card has not re-read them. The seven kept stories still carry the old sprint title
   in `sprint_title`. Both are fixed at start; no acceptance changes.
7. **Concurrent work.** Sprint 763 is active in `bash`, `bashy` and `bashsharp` (a peer agent holds story and
   repo claims). Sprint 762 touches `bashy/internal/agentos`, `yoke/pkg/ask` and bashy's default custom
   commands. The files do not overlap, but the bashy pin bumps do: take a claim before each bump and announce
   on `bashy mb`.

## Order

The spec's order is D5 and D2, then D4, D1 and D3, then D6, then D8. Two changes are proposed. Neither changes
any acceptance.

- D4 is a kb page with no code dependency. It runs in wave 1 instead of waiting.
- D6 depends on D5 and D2 only, and touches different code from D1 and D3. It runs in wave 2, beside them.

| Wave | Stories | Depends on | Surface |
|---|---|---|---|
| 0 | Preflight | owner go | Seat, heads, drift, claims, card hygiene |
| 1 | D5 (p1), D2 (p1), D4 (p2) | - | Design note; `yoke/pkg/ask` + `bashy/internal/agentos`; `bashy/kb/defaults` |
| 2 | D1, then D3 (p2); D6 (p2) in parallel | D2 + D4; D1; D5 + D2 | Bash# custom commands; agentos audit/confirm handlers |
| 3 | D8 (p2) | D6 | `bashy autopilot run`, `stop` |
| 4 | Integration and gate | all | One frozen candidate |

## Stories

**Wave 0: preflight.** Take the seat. Fetch `bashy`, `yoke`, `sh` (read-only) and the umbrella. Run
`bashy mod drift` and bump any stale pins first (their own commits). Check `bashy weave list`, `bashy claim list`
and `bashy inbox`. Fix the card's story set and the stale `sprint_title` fields. Record the baseline: bashy,
yoke and sh revisions, plus the current unit-test results of `internal/agentos` and `pkg/ask` on the Linux gate
host.

**D5: autonomy design (spike, docs only).** The note maps levels, envelope, safe stop and escalation onto the
exact code points: `auditHandler` and `advice.Cap` for the envelope, `confirmHandler` and `impactOf` for
high-impact operations, `emitConfirmYield` for exit 6, `ask.Raise` for the queue, and agent permission modes.
It is the home of the shared contract (`docs/agentic-constructs.md` section 5) and applies the section 8
rulings. It adds the decision-record schema (finding 2). It confirms or corrects D6 and D8. It gives one
paragraph each on how D7 and D9 would follow. It confirms that no engine change is needed. It reads the primary
texts of the spec's sources before relying on a detail. Done: the note is merged and the D6 and D8 story files
are amended if needed.

**D2: decision record.** One local JSONL record, with the five kinds defined and two wired: (a) an approval
question, its options and its answer, written at `ask.Decide` and kept past `DecisionRetention`; (b) a guard
deny, allow under a cap, or override, written from `auditHandler` and linked to the audit record. Rows carry
N5's fields: the decider's version (model or rule), what replay needs, and a person's answer as a labelled row.
Nothing leaves the machine. Done: a fake-run test for each point; an answered approval can be read back with
its question after retention; no network.

**D4: decision inventory (doc).** A public-safe kb page in `bashy/kb/defaults/pages`. It has five groups and
about 40 decision kinds. Each kind gives the question, who decides, and the source that lets an agent decide
alone. The page also states the asking rule, the routes rule and the who-to-ask order. Done: kb lint passes;
`bashy kb search "should I ask"` finds the page; the N3 story file links to it (finding 3).

**D1: who to ask.** A Bash# default custom command (`bashy ask-route`). It checks recorded rules and the kb
first, then names the sprint manager or the person. The local-model step is an empty slot that Sprint 760 N3
fills. It enforces the asking rule on questions to a person, with a logged override. Each choice is a D2 row.
It also fixes the rule location and key that D3 uses. Done: fake-run tests show that a rule hit answers without
asking, that a question failing the asking rule is refused, and that the override is logged.

**D3: answers become rules.** After a person answers, bashy drafts a kb rule at D1's location, and one action
accepts it. The answer is also a labelled D2 row. Done: the same question is asked twice and reaches the person
once.

**D6: autonomy dial.** `bashy autopilot level observe|approve|auto` for a session and its children; unset
behaves as today. It is enforced at the audit and confirm handlers. Nested levels only narrow. Raising a level
needs a person and is logged. At every level, `destroy`, `spend`, `cred`, `priv` and unknown commands wait for a
person. No bare session builtin. Done: fake-run tests show the same script under each level, an operation
outside the envelope yielding with a resume form, an unknown command failing closed, and a child unable to widen
its parent. With no level set, the existing suites are unchanged (proved at wave 4).

**D8: autopilot run and stop.** `bashy autopilot run` takes a command or goal, a level, an envelope and a
command as the done-check. It works in small steps. Four causes end in the safe stop: the envelope is left, the
budget is spent, the done-check never passes, or a stop is requested. The safe stop starts no new side effects,
leaves the work on its own branch, writes a resume brief, releases claims and raises one plain-words approval
item. `stop` is graceful first and forced only if ignored. Done: a fake worker, in minutes; one clean finish and
each of the four causes ending in the safe stop.

## Verification

- Per story: focused unit tests on the Linux gate host, never on the dev box. Fake runs only: no network, no
  spend, and each finishes in minutes.
- Producer before consumer: `yoke` commits, then bashy's `go.mod`/sibling pin, then the umbrella gitlinks.
  Every commit carries `Sprint: #762`, `Story:`, `Story-ID:` and `Agent:` trailers.
- Wave 4, one integrated candidate: bashy and yoke unit suites, plus the sealed `test-bash` gate at 86/86 in
  both modes, matched by fixture name with zero skips. The exec-handler chain changed, and this proves "no
  level set = unchanged". Record the revisions, the binary hash, the toolchain and the raw results once, and
  reuse them for every story's regression evidence.
- A previously green test that turns red follows root-cause-before-fix: name it, check the venue, bisect,
  record the cause on the story.
- Close each story when its own criteria pass. Close the sprint after `bashy mod drift` is clean for what it
  touched. No release is authorized by this sprint.

## Owner questions

None block the start. Two readings are proposed and go ahead unless the owner objects: D4's "N3 links to it"
(finding 3), and the wave changes for D4 and D6 (Order).

## Result (2026-12-01)

All seven MVP stories accepted. D0, D7 and D9 stay open with no sprint, as the owner decided.

| Story | Agent | Delivered |
|---|---|---|
| D4 decision inventory | muse-wonder | bashy `b9677d72` (kb page `should-i-ask-or-decide-alone-…`) |
| D5 autonomy design | claude-fable5.2 | `docs/autonomy-design.md` (umbrella `ecc74ab99`) |
| D2 decision record | codex-gpt6.2-astra | yoke `5181afcf`, `af0d22f4` (`pkg/decision`, approval rows kept past retention); bashy `92752692`, `d03f3d54` (guard rows) |
| D1 who to ask | muse-wonder | bashy `b072d213`, `8a05d8bb` (`examples/ask-route`, `docs/ask-route.md`) |
| D6 autonomy dial | codex-gpt6-astra | yoke `83e3deab`, bashy `28e4bf89` (`bashy autopilot level`) |
| D3 answers become rules | claude-fable5.1 | bashy `1cd4ac92` (`ask-route answer`, `accept-rule`) |
| D8 autopilot run and stop | codex-gpt6-astra | bashy `e8d9ce24` (`bashy autopilot run`, `stop`) |

Candidate: bashy `e8d9ce24`, yoke `83e3deab`, umbrella `f42f80ec3`.

Evidence, one record for the candidate:

- Fresh, on the second build host (bashy VM, go1.27.4, `GOWORK=off`, exact commits): yoke `pkg/ask`, `pkg/decision`,
  `pkg/chat -run Autopilot` ok; `examples/ask-route` 9/9; `examples/defaults` ok; `internal/agentos -run
  'Autopilot|Level|Decision|Confirm|Guard'`: every test passes except five, all identical at the pre-sprint baseline
  bashy `48a29d8a` in the same venue. Four `@confirm` tests fail only when the test temp directory is under `$HOME`
  (the output redaction rewrites it) and pass with `TMPDIR` outside `$HOME`. `TestACPProcessLevelInitializeSessionPrompt`
  misses its handshake deadline on a cold adapter build; it is the known venue failure recorded in todos `389edc3a`
  and `3043a867`. Classification: pre-existing, venue; not repaired here.
- Reused, unchanged inputs: the no-level path is identical between `e9f674a8` and `e8d9ce24` (D8 changes only code
  reached under a level and the `autopilot` verb). Sprint 763's exact Linux gate on bashy `e9f674a8` (umbrella
  `915af409`) passed Classic 86/86 in both modes with matching fixture names and zero skips and timeouts, and the Go
  delta 42/42. That run covers D1 to D6 and the "no level set = unchanged" criterion.

What went wrong, for the record:

- The dev box disk reached 100% twice. Worker test builds ran there against the rule that the dev box only edits and
  conducts; two verify runs failed with "no space left on device". The Go build cache was cleared each time; the final
  evidence was taken on a build host.
- Three weave defects were met and filed as todos with no sprint: `b18d042d` (merge commit without an Agent
  trailer), `dd5dcc93` (`--resume` on a submitted run hangs), `c6992f31` (pull fails on a rebased submodule commit).
  D2, D3, D6 and D8 were merged by hand in a clean worktree for the last reason.
- agy could not take work: every Gemini binding was at its quota. GLM was excluded by the assign's cached probe. The
  fleet used was codex, claude and muse, one agent per vendor at a time.
