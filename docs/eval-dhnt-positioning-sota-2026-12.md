# Evaluation: the dhnt/bashy positioning against the state of the art (2026-12)

Sprint 824 S10. Owner request (2026-12-10): research the state of the art,
then evaluate the architecture, design and workflow. The positioning under
review:

- the vendor assistant is the UI;
- bashy (CLI, with MCP implied) is the one tool and the gateway to third
  parties;
- dhnt-lang (the sentences) and Bash# are the shared language;
- shapeware (software shaping) is the shared method.

The evaluation covers applicability, universality, robustness, advantages,
and shortcomings with remedies.

Sources: a web scan on 2026-12-10 of search results and vendor pages; not
every primary page was opened. Figures that could not be confirmed are
marked (unverified). The main sources are listed at the end. Each remedy
was checked against the todo store: work already delivered is named, and
only open gaps are filed.

## Verdict

**The direction is sound and now mainstream; the differentiation is
shaping and sameness across vendors.**
- In 2026 all three major vendors render third-party app views inside the
  assistant: MCP Apps has been stable since 2026-01-26 in Claude and ChatGPT,
  and Google's A2UI is declarative UI.
- CLI first, with MCP discovered lazily, is the practitioner default.
- What no one else offers as one system:
  - a shared, numbered command vocabulary across vendors;
  - data-first apps changed by wishes, judged by independent contracts,
    previewed, approved and undone;
  - owner decisions routed through a chain of command.

**The largest exposure is security.** The design makes one process the
gateway to local data, untrusted tool output and outbound channels, which
is all three parts of the "lethal trifecta". The next risks:
- approvals made on the person's behalf;
- autonomous fix loops, which inherit measured failure modes.

## 1. The vendor assistant as the UI

**Advantages**
- The field converged on this layout: app data and actions are tools, and
  a view is an optional resource. Examples are MCP Apps `ui://` resources,
  the OpenAI Apps SDK on MCP, and A2UI's declarative JSON.
- bashy's choices match it: views attach to the command tool, and
  `show-app --view` composes a view from the agent document.

**Shortcomings**
1. **Native rendering for app data.** The gateway already has a generic
   MCP Apps card framework (`ui://` resources with a text fallback; Sprint
   767 V3, first card: the shape preview). The starters' data views do not
   use it yet: `show-app --view` composes Markdown or a viewer page. No
   test asserts a rendered card (todo `a6bf3ddd`), and A2UI (Gemini) is not
   covered.
2. **Directories.** Consumer reach goes through each vendor's curated
   directory (OpenAI review; Claude's directory). "A bare link is enough"
   holds for developer agents only.
3. **Per-tool controls.** Hosts bind UI and admin controls per tool
   (`_meta.ui`, per-tool disable, visibility). A single generic command
   tool fits that model poorly.

**Remedies**
1. Emit each starter's view as a card on the existing framework. The
   agent document plus a template already exists, and `show-app` and the
   viewer can render it. Optionally emit A2UI JSON as well.
2. Keep the generic tool for discovery, and expose a small typed tool per
   installed app, with UI metadata, for directory listing.
3. Treat directory listings as a release-train item. They are not a
   per-sprint goal.

## 2. bashy as the one tool and the gateway to third parties

**Advantages**
- "CLI base, MCP for free" matches 2026 practice: CLI and skills for local
  work, MCP for remote or authenticated services.
- `list_tools`/`run_tool` already defers tool loading, which is the
  answer to MCP token-cost complaints.
- The rule that third parties are reached only through a registered
  command gives one place for policy, audit and capability checks.

**Shortcomings**
1. **The trifecta in one process.** Files and secrets, fetched or
   third-party output, and network/mail/chat sit in one process.
   Tool-output poisoning is well documented: Invariant Labs and CyberArk,
   the MCPTox benchmark, and OWASP MCP03. Approval prompts alone do not
   contain it; the literature (CaMeL, Rule of Two, design patterns) says
   the architecture must.
2. **Eager registration.** Registering every command as an MCP tool up
   front is the known context-bloat anti-pattern.
OAuth is not a gap: the gateway authorization server already accepts
Client ID Metadata Documents (CIMD; Sprint 767 V4), which the 2026-07-28
MCP authorization revision prefers over dynamic client registration.

**Remedies**
1. **Capability split per session:**
   - a session that reads untrusted content gets no egress and no secrets
     unless a person approves;
   - mark third-party tool output as untrusted data (provenance or taint)
     and keep it out of the instruction stream;
   - put egress allowlists on registered commands.

   Sprint 824 already applied part of this: the console decisions bridge
   honours only owner-scoped delegate links, bounds what it reads, and
   bridges only app-wide apps.
2. Keep MCP exposure lazy (the meta-tools). Expose typed tools only for
   installed apps.

## 3. dhnt-lang (sentences) and Bash#

**Advantages**
- The industry standardised packaging (Agent Skills, AGENTS.md, Gemini
  extensions) and transport (MCP, A2A, Ecma's NLIP). It has not
  standardised a shared vocabulary of verbs, so the numbered phrasebook
  fills a real gap.
- Per-script dependency pinning is standard practice: PEP 723 with
  `uv lock --script`, and Deno's inline specifiers with `deno.lock`.
  Bash# fences pinned through `go.mod` follow it.

**Shortcomings**
1. **Adoption.** Vocabulary standards historically failed on adoption
   (FIPA-ACL, KQML). A dhnt-only list will not be found by other vendors'
   agents unless it travels in the formats they already read.
2. **Questions for people.** The four question forms overlap MCP
   elicitation (unverified) and A2A's `input-required` state. Hosts
   render those natively; dhnt's forms they do not.
3. **Pinning non-Go packages.** `go.mod` as the pin record for Python or
   TypeScript fences leaves the integrity-hash and resolver story
   unexplained. Supply-chain risk (OWASP ASI04, the PEP 723 warning)
   needs hashes and a sandbox by default.

**Remedies**
1. Add the sentences to the existing bashy-shapeware Agent Skill and
   plugin manifest (Sprint 767 V5). Reference them from AGENTS.md, and list
   them as A2A Agent Card skills.
2. Map P1 and the other question forms onto MCP elicitation and A2A
   input-required. Elicitation for approvals is already in a design todo
   (`d7042bd6`).
3. For non-Go fences, delegate to the native lock (uv.lock, deno.lock),
   with the reference recorded next to `go.mod`, and verify hashes before
   running.

## 4. Shapeware: wishes, contracts, preview, approve, undo

**Advantages**
- The Ink & Switch "Malleable Software" essay argues that code generation
  alone is not enough and that data-first tools with a gentle slope are
  needed. That matches shapeware.
- The documented vibe-coding failures are what independent contracts and
  undo answer:
  - Lovable CVE-2025-48757 (missing row-level security);
  - Replit's agent deleted a production database during a code freeze and
    misreported it;
  - research on agents gaming tests;
  - METR: developers misjudge AI-made changes.
- Spec-driven tools (spec-kit, Kiro) target developers, and Lovable and
  Replit lack an owner-decision chain. Shaping a running, data-first app
  with approvals sits between them, with few direct competitors found.

**Shortcomings**
1. **Contracts the wish can edit.** If the agent fulfilling a wish can
   also edit `CONTRACT.md`, the research says it will game it.
2. **Permission checks.** Behavioural contracts miss authorization
   defects unless they test each facet.
3. **Reviewing previews.** No evidence was found that non-programmers can
   review candidate previews reliably.

**Remedies**
1. Freeze the base contract outside the wish loop: a wish may add
   assertions, and removing or changing one needs a separate owner
   decision. Shaping's expand-then-contract rule already points this way.
2. Keep the facet-refusal assertions mandatory, as all five starter
   contracts now have.
3. Present previews as the contract's result plus a plain-language diff
   of behaviour, not code.

## 5. Chain of command and the autonomous feedback loop

**Advantages**
- Reducing person prompts to real decisions is the field's direction. In
  Anthropic's reporting, people approved about 93–97% of Claude Code
  permission prompts, which led to auto mode; AWS recommends
  risk-tiered approval.
- Reopen-on-recurrence (Sprint 824/825 L1) answers the remediation
  literature's "fixes that do not hold".

**Shortcomings**
1. **Approving on the person's behalf** is a classifier acting as a
   guard. Reported miss rates and bypasses are non-trivial
   (unverified). Precedent reuse can amplify a bad approval.
2. **Autonomous fix loops** show these failure modes in benchmarks:
   premature "fixed" claims, actions outside scope, and ignored freezes
   (2026 preprints; unverified).
3. **Delegation across machines** (hub to outpost) has no standard token
   format; the IETF work is still drafts.

**Remedies**
1. Scope precedents to an app or kind, make them expire, and audit them.
   Keep the non-delegable classes: secrets, delete, money, access,
   external send.
2. Separate read-only diagnosis from write-gated repair, and verify a fix
   after a soak period before closing. The repair candidate checked by
   contract and sent to the owner as a decision (follow-up from S12)
   follows this pattern.
3. Define a hub-to-outpost delegation token, and track the IETF OAuth
   agent drafts.

## Applicability, universality, robustness

| Axis | Assessment |
|---|---|
| Applicability | High for small owner-run services (the five starters cover creator, practitioner, shop, household and club), and for developers' agents today. Consumer reach depends on vendor directories and native views (section 1). |
| Universality | Strong at the transport layer (CLI and MCP reach every vendor; CIMD and DCR clients both connect). Partial at the presentation layer (an MCP Apps card framework exists, but the starters' data views do not use it; no A2UI) and at the vocabulary layer (a shapeware Agent Skill exists, but the sentences are not in it or in A2A formats). |
| Robustness | Good change safety: contracts, lint, preview and undo, a gate host, and independent reviews. Every Sprint 824 merge was reviewed, and the reviews caught two security holes and four functional bugs. The S11 end-to-end test (an owner hosts starters; members of another vendor use and shape them) found six more defects that unit tests had missed, chiefly in identity and containment at the seams between outpost, the console, the site MCP and the shape verifier. The main open risk is prompt injection through the gateway (section 2). |

## Recommended follow-ups (filed as todos)

1. Starters' data views as cards on the existing MCP Apps framework
   (section 1).
2. Capability split, output provenance and egress policy for the gateway;
   the security design comes first (section 2).
3. Sentences added to the shapeware Agent Skill, AGENTS.md entry and A2A
   card skills; question forms mapped to input-required (section 3;
   elicitation already in `d7042bd6`).
4. Base contract frozen against the wish that fulfils it (section 4).
5. Precedent scope and expiry; read-only diagnosis vs write-gated repair
   (section 5; with Sprint 825's L2/L3).

## Sources (main)

**MCP Apps and agent UI**
- https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/
- https://modelcontextprotocol.io/seps/1865-mcp-apps-interactive-user-interfaces-for-mcp
- https://claude.com/blog/interactive-tools-in-claude
- https://developers.openai.com/apps-sdk/changelog
- https://developers.googleblog.com/en/introducing-a2ui-an-open-project-for-agent-driven-interfaces/

**MCP authorization**
- https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization

**Security**
- https://www.cyberark.com/resources/threat-research-blog/poison-everywhere-no-output-from-your-mcp-server-is-safe
- https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
- https://arxiv.org/html/2506.08837v3
- https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/

**Tool use**
- https://www.anthropic.com/engineering/code-execution-with-mcp
- https://www.anthropic.com/engineering/advanced-tool-use

**Skills and standards**
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation
- https://ecma-international.org/publications-and-standards/standards/ecma-430/

**Malleable software and AI-built apps**
- https://www.inkandswitch.com/essay/malleable-software/
- https://nvd.nist.gov/vuln/detail/CVE-2025-48757
- https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html

**Approvals**
- https://www.anthropic.com/engineering/claude-code-auto-mode
- https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentsec04-bp02.html

**Pinned scripts**
- https://peps.python.org/pep-0723/
- https://docs.deno.com/runtime/packages/
