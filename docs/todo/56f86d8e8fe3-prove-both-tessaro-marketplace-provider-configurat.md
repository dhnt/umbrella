---
id: 56f86d8e8fe3
kind: test
title: Prove both Tessaro marketplace provider configurations
seq: 3456
status: done
priority: p0
created: 2026-12-02T17:28:33.192204Z
assignee: muse-wonder
sprint: 772
sprint_id: 236075b7-a000-5527-83f5-aea5f943fde6
sprint_title: Tessaro marketplace readiness for OpenAI and Anthropic
closed: 2026-12-03T02:17:35.525894Z
closed_by: claude-opus5.5-s773
---

Demonstrate request, generation, verification, diff, isolated preview, owner approval, and rollback on a sample app. Use OpenAI defaults for every model-backed role in the OpenAI demo and Claude defaults in the Anthropic demo. Run an administrator-approved reviewer override and verify the same controls. Record the provider used by each role. Spec: docs/plan-tessaro-marketplace-listings.md.

Conductor triage (2026-12-02): depends on Sprint 773 W1/W2 (6449b0585e3c): the per-role provider defaults (OpenAI defaults, Claude defaults, the approved reviewer override) are agents provisioned into chain links; build the demo on that mechanism, not a separate one.

## Scope (conductor, 2026-12-02; directive #2: the ONE default workflow; no new mechanism)

Build on bashy main (= umbrella pin): W1 runner, W2 `workflow link/unlink/chain`, W6 `workflow check/wish/candidates/
approve/undo`. examples/ only.

1. **Sample app = the solo-creator reshape** (docs/usecase-solo-creator-release.md): an owner copy of `default` with
   roles owner (person), implementer, reviewer. The wish: "require captions and sponsor disclosure before release".
2. **Provider configuration = links.** `examples/workflow/demo/providers.yaml` maps each model-backed role to a
   registered agent binding: `openai` (implementer and reviewer: codex bindings), `anthropic` (implementer and
   reviewer: claude bindings). Applying a configuration is `bashy workflow link` / `unlink`. No vendor is hard-wired in
   code: the YAML is owner data and lists only bindings that `bashy agent show` resolves.
3. **Reviewer override = admin-approved link change.** `bashy approve request` (kind decision, admin as approver)
   must be allowed before the reviewer link changes. A denied request leaves the link unchanged.
4. **Demo script** `examples/workflow/demo/provider-demo.bsh CONFIG [--override AGENT]`: init the owner copy, apply
   CONFIG, wish (implementer via the W6 delegate path) → candidate → `check` → preview (diff of candidate vs active)
   → reviewer verdict (delegate to the reviewer link) → owner approval → active → `undo` → previous active. It writes
   an evidence JSON (role → agent → tool:model provider, each step's result, timestamps) under
   `$BASHY_HOME/workflows/demo-evidence/`.
5. **Tests with fakes only** (fake delegate/approve/agent show; no network, no model spend): both configurations, the
   approved override, the denied override, and `undo`. Every role in the openai run resolves to a codex binding, and
   every role in the anthropic run to a claude binding.

The real-model run is the conductor's job after review: once per configuration plus once with the override (draft
first, final once). Not part of this story's tests. Trailers in one block: `Sprint: #772`, `Story: #3456`,
`Story-ID: 56f86d8e8fe3`, `Agent: <you>`.

## Rework 2 (conductor, 2026-12-02 16:00 PST): bounded review loop, from real-model evidence

Real-model openai runs (attempts 1-4, evidence in the conductor's realrun archive) show the reviewer now verifies the
actual candidate (bashy 6329006a gives it the diff and the full YAML) and returns substantive findings: attempt 4
flagged that the candidate made a no-go wait for verification as well as a go. One shot is not enough. Add, in
`examples/workflow/demo/provider-demo.bsh` only:

1. **Bounded revise loop.** Round 1 = the wish. While the verdict is changes-requested and round < `--max-rounds`
   (default 3): the next round is a new `workflow wish` whose text is the original wish plus "Address these review
   findings:" and the reviewer's findings (as data). Run `check` and preview again, then re-review. Approval goes to
   the owner only after an `approved` verdict. Exhausting the rounds fails, keeping the evidence.
2. **Evidence per round:** candidate id, diff, verdict, findings, and implementer/reviewer agent and provider.
   Superseded candidates are left unactivated and recorded as superseded.
3. **Tests (fakes):** the fake reviewer rejects round 1 and approves round 2, then approve and undo; with
   `--max-rounds 1`, a rejection fails with evidence; every existing demo test still passes.

Base: bashy origin/main 936ce500+ (= umbrella pin). Targeted tests with `-count=1` (.bsh edits do not invalidate the
Go test cache). Trailers in one block: `Sprint: #772`, `Story: #3456`, `Story-ID: 56f86d8e8fe3`, `Agent: <you>`.

## Real-model run status (conductor, 2026-12-02 16:05 PST)

- **openai: PASS** with real models (bashy ad8fc2ca, read-only text delegates). implementer codex-gpt5.6-terra
  (codex:gpt5.6-terra), reviewer codex-gpt5.6-sol (codex:gpt5.6-sol), round 1 approved, owner approval, undo
  verified. Evidence kept by the conductor (realrun/run-openai).
- Root causes fixed on the way, all demo or workflow defects, none model faults: the reviewer criteria were stricter
  than the wish (a398a66e); the reviewer was given only the candidate id (6329006a); there was no revise loop
  (3a50de35); text-only delegates ran with full write authority, so the launch guard refused claude (ad8fc2ca).
- **anthropic: BLOCKED (environment).** `bashy agent workers` reports `claude missing: no subscription credential
  for vault ref claude-code-oauth-token`. Owner action: sign in with the official CLI (`claude setup-token`) and
  store the token under that vault ref. Then rerun anthropic, and then the override run, which needs an
  admin/owner allow.
