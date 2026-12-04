# Sprint 783 — OpenAI app bridge pilot

Sprint 781 supplies the Bashy bridge. Sprint 779 has lifted the release freeze. Use the current accepted Bashy and sibling heads and keep hosted changes on the next eligible release train. The gateway forwards requests. The user's paired Bashy host owns approvals and runs the requested tools.

| Order | Story | Acceptance |
|---|---|---|
| 1 | O1 `1cf12acaa469` — Approve Bashy app actions inside OpenAI | Reopen the same host-owned approval, show its exact action, and accept a verifiable human decision. The host rejects a changed digest and runs an approved request once. Unsupported clients can hand the review to ChatGPT Work. |
| 2 | O2 `32bd94f82a50` — Genie end-to-end suite | Reuse Sprint 781's fixtures. Run real Genie with a scripted model through the local and test gateway paths. Verify discovery, supported routes, add/build, sign-in, approval, invocation, and removal on Windows, macOS, and Linux before the live pilot. |
| 3 | O3 `645d7d188d6e` — OpenAI pilot | Test Codex TUI, ChatGPT desktop, browser Work, mobile on iOS and Android, and Dots in one eligible workspace. Verify a real human decision reaches the paired host from browser Work and that mobile and Dots can resume the same review in Work when needed. |

Reuse the existing MCP gateway, local configuration, approval store, and idempotent execution. Verify client support before relying on elicitation as the human decision channel. Keep provider OAuth consent in the provider's own flow and credentials on the host. Use the owned sites `dhnt.io`, `niwota.info`, `tessaro.sh`, and `qiang.li` as starter examples and include a third-party fixture. Consumer distribution and Lern Tutoring Center onboarding are follow-ups.
