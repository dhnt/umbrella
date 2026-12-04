---
id: 3a52e3e3861f
kind: feature
title: 'T5: the last two social operations with no bashy verb: revoke a profile write grant; an owner''s visibility write when the machine is unpaired or offline (found by the acceptance scenario)'
seq: 3541
status: done
priority: p1
created: 2026-12-04T06:38:36.077173Z
assignee: codex-gpt6.2-sol
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-04T07:06:59.782655Z
closed_by: claude-fable5.2
---

Owner rule: every niwota.info operation has a bashy CLI path, so an agent can do it and a headless test can verify it. The Sprint 782 acceptance scenario (2026-12-03) had to call the wire directly for two operations, each marked as a gap in the scenario: (1) revoking a redeemed profile write grant (the wire has DELETE on the token; the owner or the owner's agent with an owner credential needs a verb, for example 'bashy profile grant revoke' or the existing token verb if it can address the grant: look first and reuse); (2) an owner-token write of profile visibility when the paired machine is unpaired or offline (the profile verbs resolve the pairing first; an explicit owner-credential path through bashy secret must still work, with the credential by name, never by value). Also list grants ('bashy profile grant list') so an owner can see what is outstanding. Typed MCP tools follow from the verbs' schemas (T2's guard must stay green). Tests in the sandbox fake; the token never appears in output, logs or records. Then tell the conductor so the scenario's two direct calls are replaced by the verbs. New code is Go; in the yoke submodule branch s782/t5-grant-verbs from origin/main, push it yourself; bump the bashy pin in every nested module and internal/agentos/src_mount.go on a bashy branch if bashy must change (the T2 guard and social MCP bindings); targeted tests only.
