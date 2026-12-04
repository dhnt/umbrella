# Sprint 783 — OpenAI app bridge pilot

Sprint 781 supplies the Bashy bridge. Sprint 779 has lifted the release freeze. Use the current accepted Bashy and sibling heads and keep hosted changes on the next eligible release train. The gateway forwards requests. The user's paired Bashy host owns approvals and runs the requested tools.

| Order | Story | Acceptance |
|---|---|---|
| 1 | O1 `1cf12acaa469` — Approve Bashy app actions inside OpenAI | Script an MCP client decision on a disposable host. Verify that the review describes the exact action, invalid decisions leave it pending, and a valid decision lets the host run the action once. Verify the same pending task can be reopened on a separate form-capable connection. |
| 2 | O2 `32bd94f82a50` — Genie end-to-end suite | Reuse Sprint 781's fixtures. Run real Genie with a scripted model through the local and test gateway paths. Verify discovery, supported routes, add/build, sign-in, approval, invocation, and removal on Windows, macOS, and Linux before the live pilot. |
| 3 | O3 `645d7d188d6e` — OpenAI connector conformance | Run the unattended connector scenarios against the local and gateway routes using fixture accounts, hosts, and MCP capability profiles. Verify that a client without form support retains the pending task and that a form-capable client can resume it. Record the capability profiles exercised. |

Reuse the existing MCP gateway, local configuration, approval store, and idempotent execution. Verify client support before relying on elicitation as the human decision channel. Keep provider OAuth consent in the provider's own flow and credentials on the host. Use the owned sites `dhnt.io`, `niwota.info`, `tessaro.sh`, and `qiang.li` as starter examples and include a third-party fixture. Consumer distribution and Lern Tutoring Center onboarding are follow-ups.

Shapeware and software shaping target autonomous agents. The release and sprint gates run unattended. Scripted approvals are confined to test fixtures. Rollout of browser app review requires automated staging evidence of verified connector transport and operator authorization. Native UI QA in Codex TUI, ChatGPT desktop, browser Work, iOS, Android, and Dots is an optional post-live follow-up.
