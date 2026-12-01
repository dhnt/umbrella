---
id: acae688660a3
kind: feature
title: 'D6: autonomy dial - one level and envelope enforced at the existing guard/confirm point (bashy autopilot level, session builtin)'
seq: 3372
status: done
priority: p2
labels:
    - bashy
    - autopilot
created: 2026-11-30T17:40:55.774102Z
assignee: codex-gpt6-astra
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
closed: 2026-12-01T01:32:59.577983Z
closed_by: claude-opus5.5
---

After D5. Deliver the level (observe, approve, auto; unset = today) and the envelope for a shell session and its children: observe describes every governed operation and runs only reads; approve runs inside the envelope and sends each high-impact operation to the existing approval queue; auto runs everything inside the envelope and yields once on anything outside it. Enforced by the runtime where @guard and @confirm are enforced; nested levels only narrow; raising a level needs a person and is logged. Surfaces: bashy autopilot level, and the session builtin as D5 settles it. Each allow, yield and override is a D2 decision event. Acceptance (fake-run tests, expected and abnormal inputs): the same script under each level does what the table in the spec says; an operation outside the envelope is not run and yields with a resume form; an unknown command fails closed; a child cannot widen its parent; with no level set, the existing suites are unchanged. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Owner decision, 2026-11-30: at auto the high-impact atoms (destroy, spend, cred, priv) and unknown commands still go to the approval queue; an envelope cannot list them. The bare session builtin exists only where agentic extensions are on.

MVP, 2026-11-30 (owner: descope). One surface: bashy autopilot level, for a session and its children. The bare session builtin is not in MVP. All three levels and the fail-closed rules stay. Acceptance unchanged apart from that surface.

D5 corrections, 2026-12-01 (docs/autonomy-design.md, section 9; for the conductor to confirm). (1) Surface: bashy autopilot level LEVEL [envelope] -- COMMAND, and bashy autopilot level to print the level in force; a front-door verb cannot change the level of the shell that called it. (2) With high-impact and unknown operations waiting at every level, approve and auto act the same on a plain script; the tests that tell them apart are the permission mode given to a launched agent (ask or auto) and the refusal of an auto envelope naming destroy, spend, cred or priv. (3) Refuse to start a --posix shell with a level set: the handler chain is absent there. (4) Under a level a command is known only through the Command Atlas or the operator's registered commands; a script's own @effects declaration does not make an unknown command known. (5) Abnormal-input tests: a write-redirection at observe writes nothing; one outside the working tree is refused; eval, command, env, an absolute path, a background job and a pipeline are classified like the plain command; a child asking for a wider level is refused. Record the limit: a child program's own children are not governed without @contain. Under a level an out-of-cap operation yields (exit 6, one approval) in place of status 126; a person's allow is the logged override, redeemed once.

Conductor brief, wave 2, 2026-12-01 (plan: docs/sprint-762-master-execution-plan.md). Read docs/autonomy-design.md (D5, merged) first; its section 5 is the decision-record schema and D2 (merged: yoke af0d22f4, bashy d03f3d54) implements it in yoke/pkg/decision (decision.Append, decision.KeyOf), file decisions/decisions.jsonl under the bashy home. Write your rows only through that package. Producer first and PUSH it yourself: commit in yoke/bashy, rebase on origin default, push to origin main, then bump the consumer pin (bashy go.mod for yoke; umbrella gitlinks) and commit those in the umbrella workspace; the conductor's merge fails on an unpushed submodule commit. Focused unit tests only on your own packages; no full suites, no sealed gate (wave 4 runs it once). Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>.

D6: `bashy autopilot level LEVEL [envelope] -- COMMAND` and `bashy autopilot level` (print). Front-door verb in bashy's agentic layer (Go allowed: the owner's exception for the dial). Apply docs/autonomy-design.md sections 4.1, 4.2, 9 exactly, including the five corrections: approve and auto act the same on a plain script (differ in agent permission mode and auto refusing a high-impact envelope); refuse --posix with a level set; under a level a command is known only via atlas or operator-registered commands; abnormal inputs (eval, command, env, absolute path, background job, pipeline, write-redirection at observe writes nothing, redirection outside the tree refused, child cannot widen); level/guard rows into the D2 record (level set|narrow|raise|refuse; guard yield|override). No sh (engine) edits. With no level set both handlers return through today's first branch. Acceptance per the story, fake-run tests; the "no level = unchanged" proof is the wave-4 sealed gate, not this story.
Verify: cd bashy && go test ./internal/agentos/ -run 'Autopilot|Level|Decision' -count=1

Code inspected (D6): bashy d03f3d54 audit.go, confirm.go, agentos.go, dryrun.go and decision_record_test.go; yoke af0d22f4 pkg/decision, pkg/ask, pkg/policy/advice/cap.go and pkg/chat/acp.go; engine open-handler API read only. Root cause: no session level exists; audit accepts script vouches while confirmation trusts atlas/registered commands; write opens bypass exec handlers. Bashy fetched at origin main with its consumer pins in sync. Worker contract supersedes producer-push brief: local commits only, conductor publishes. No engine edits. Child programs' own children are not governed without @contain.

Delivery evidence (D6): Yoke `16ba7a95b58c` maps the inherited level to ACP permissions; Bashy `6e86360e` adds the front-door dial, cap/confirmation enforcement, redirection handler, inherited narrowing, D2 records, command help, and acceptance tests. Bashy pins that exact Yoke producer. No engine or bare-builtin changes. Both origin defaults were fetched again before delivery; neither had advanced beyond the story base.

Verification:
- PASS: `cd yoke && go test ./pkg/chat -run Autopilot -count=1`.
- PASS: `cd bashy && go test ./internal/agentos/ -run '^(TestAutopilot|TestGuardDecisionRecord|TestConfirm)' -count=1` (final run: 2.477s). Assertions cover all three levels, high-impact approval even inside an approve cap, unknown despite script vouch, eval/command/env/absolute/background/pipeline, observe redirection discard, outside-tree and symlink refusal, nested widening refusal, POSIX refusal, nested single-use resume, decision events, catalog discovery and absence of a bare shim. Existing confirmation and D2 guard tests pass.
- The requested unanchored `Autopilot|Level|Decision` filter was run and FAILED in the unrelated `TestACPProcessLevelInitializeSessionPrompt`: its isolated temporary module cache exhausted disk while downloading dependencies for the ACP adapter. Root cause is the test venue's cold-cache space, not a dial assertion. No test skip, product workaround, or rebaseline was introduced. The temporary cache created by this run was removed. That broader filter still needs a rerun with sufficient disk.
- No full suite or sealed gate: the no-level conformance proof remains wave 4 as directed.

Publication: the final worker contract forbids pushing, so both producer commits and umbrella gitlinks are local for conductor pickup. Publish Yoke before Bashy. The new module checksum was computed from the exact committed Git archive with Go's module zip/hash packages; a temporary local module proxy admitted that producer to the local Go cache for verification without publishing. Standalone remote resolution awaits publication.

Runtime limits remain D5's: external programs' own descendants and file effects are not contained by these hooks; use `@contain` for a hard boundary. An inherited child never raises its level; a wider owner session must begin outside that parent. Yield rows link the existing approval; an explicit person-granted override is redeemed once and logged before execution.

Published, 2026-12-01: yoke 83e3deab and bashy 28e4bf89 (rebased onto bashy 9d35f296, D1 included). Exact verify rerun after the disk was freed: cd bashy && go test -count=1 ./internal/agentos/ -run "Autopilot|Level|Decision" ok (103.3s).
