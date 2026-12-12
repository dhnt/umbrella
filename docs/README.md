# Umbrella docs — catalog

- [Sprint 819 front-door dry run](evidence/819-front-door/README.md) — Records the bare-link setup attempt for six vendor assistants, grades their pitch and stack answers, and captures evidence for the rc.49 acceptance rerun.
- [Sprint 795 handoff](handoff-sprint-795.md) — Records the state of Sprint 795 at the owner's reset: same-owner chat landed after a clean independent read, no live message yet, the one target and its five prerequisites (pairing, a console token for profile writes, the owner store, builds, the owner's test), the room defect that stopped the Riverside Bikes run with three vendors' assistants, the owner's rules for the sprint, and what was left in place by host role.
- [Sprint 794 R2k handoff](sprint-794-r2k-handoff.md) — Records the row-specific v0.4 source, test-only Saturday patch, anonymous public-site question and opt-out negative, manager-authorized shipped serving composition, fake-layer limits and focused validation. Price rows stay on v0.3; container acceptance remains with the manager.

- [dhnt.io renovation pilot](dhnt-site-renovation-pilot.md) — Sprint 707 tests everyday language and the developer promise by shaping the existing homepage. Its form pilot covers personal scope, understandable refusal, voluntary adoption and one upstream update.

- **`sprint-656-master-execution-plan.md`** — Current RC38 pipeline and QA-follow-up status, preserving the original rc.37 venue plan. Separates accepted infrastructure from frozen-candidate security/build/upload qualification, records the warm-cache benchmark limits, and leaves unresolved defects, design work and operator-held publication explicit.

- **`sprint-675-master-execution-plan.md`** — Review of Sprint 675 before start and its master execution plan. Records that Sprint 575 story `ca76921cf9e5` is the evidence source and Sprint 571 only the origin of the story identities; that the sealed evidence archive was located and checksum-verified and is indexed in the private harness kit; the frozen-source, toolchain, mixed-engine and no-licensed-venue constraints; the phase order (Phase 0 verification, R1 ledger, R2-R5 in parallel, conditional R6, R7 handoff); output placement and stop conditions; and the operator decisions still open (go, reviewer, probes). Planning only.
- **`sprint-675-posix-readiness.md`** — Public preparation matrix for the S575 baseline and separately authorized post-repair S675 engineering run. Lists all 67 raw residual identities and derived dispositions, the nine applicant manual decisions, current official kit/program requirements, and the authority, license, formal-journal and submission blockers. It makes no certification claim.

- **`plan-posix-certification-after-separation.md`** — Sprint 675 reuses seven unfinished S571 story identities against the completed S575 baseline: four `more` failures, 54 unresolved results and nine manual inspections. Defines the exact retained evidence, cause-first investigation, existing authority/manual packet reuse, conditional repair proposals and honest readiness handoff. Planning only; no implementation, test expansion, submission or RC38 release.

- **`sprint-666-evidence.md`** — Sprint 666 delivery evidence with pushed producer/consumer identities, standalone, installed-binary and real-backend browser checks, completed managed group-work trace, managed same-host recovery and queued-worker traces, raw manifest checksums, honest baseline limits, and the still-open native shared-host gates. It records accepted stories separately from S10 closure.

- **`plan-cooperative-chunk-transfer.md`** — Sprint 657 closed as won’t do. The plan preserves the cooperative transfer design and records the LAN workaround of serving artifacts from the satellite or the owner’s outpost.
- **`plan-effortless-install.md`** — Inventory, gaps and plan for installing bashy effortlessly, local first: the organizer host runs bashy as the LAN web server (`bashy release-mirror fetch|build|publish|serve`), participants or their agents install or upgrade from one line (`curl .../install.sh | sh`, `irm .../install.ps1 | iex`) with the installers honouring `BASHY_RELEASE_BASE`, and the served README is the live bashy skill. Records the pairing-stamp rule (`self install` requires bashy and a release-stamped outpost at one version), the decision not to publish package managers, the classroom MVP delivered 2026-11-22 (stories 634-636 on sprint 692, post-rc40), and the planned stories: release-source engine in binmgr, fresh-latest fix, promote glob fix, mesh peer serve/consume, skill refresh, LAN-bound MCP with a bearer token, loom as a channel, docs cleanup. Defers chunking/signing to sprint 657 and offline bootstrap to sprint 654.

- **`bashy-bashsharp-yoke-position.md`** — Codex's architectural position on bashy, Bash#, and yoke: three complementary unification promises, explicit portability and language boundaries, and integration priorities for capability contracts, execution lifecycles, verified improvement loops, and complete workflow evidence. Distinguishes existing foundations from recommendations and Sprint 653's planned runner work.

- **`plan-self-contained-offline-bashy.md`** — Sprint 654 master execution plan: ORAS/bbolt/goproxy/Athens reuse, protected rebuild inputs, internal module publication and regeneration, sealed bootstrap and recovery, OCI/model retention, tier policy, resource automation, dependency-ordered stories and platform acceptance.
- **`offline-bashy-contracts-v1.md`** — Sprint 654 S0 authoritative contract specification: `bashy-offline-profile-v1` and `bashy-artifact-manifest-v1` schemas, Loom publication refs, epoch/PID-bound GC leases, confinement-preserving tier fallback, permissive dependency provenance, `tools/bashy-build` (`go1.27.4` + `go-product.sh`) coexistence, and synchronized baseline evidence.
- **`sprint-654-delivery-evidence.md`** — Sprint 654 end-to-end delivery record for stories S0–S8: synchronized `coreutils`/`yoke`/`bashsharp`/`outpost`/`bashy` SHAs, zero-growth certified `cmd/sh` isolation, `+3`-module dependency delta, full-`bashy` `unshare -rn` 3-stage byte-identical self-rebuild (`sha256:7616abcd...`), portable ORAS `export`/`import`, Podman CAS restore + `--network=none` sandbox, native Windows and macOS acceptance, and pre-existing test notes.

One entry per doc with its abstract. `INDEX.md` is the one-line index.

- **`plan-s568-master-execution.md`** — Sprint 568's operator-agreed design scope, six-story sequence and acceptance matrix for ordinary human/agent membership, service-specific accounts, and bidirectional routing between application conversations and local MB, Meet and sprint sessions. Preserves direct human use of bashy and existing local workflows; implementation follows separately.
Stories live in `docs/todo/` (the committed repo store `bashy todo --repo`
reads and writes; a story carries its sprint as `sprint_id`).

- **`build.md`** — How the umbrella builds: no `go.work`, no root Makefile;
  hydrate submodules once, then build/test each subproject from its own
  root; the flat sibling-replace convention and its gotchas (nested `yoke`
  externals, TTY-bound tests, foreign suites never run natively).

- **`plan-s571-posix-certification-readiness.md`** — Historical S561 readiness plan, retained with its evidence and decision history. Its seven unfinished investigation/readiness story identities now continue in Sprint 675 against the tagged S575 evidence; the earlier R8 documentation-delivery record remains on Sprint 571.
- **`plan-s575-master-execution.md`** — Sprint 575's approved complete Bash ← Bash# ← bashy separation, minimum necessary changes, clean origin-synchronized baseline, canonical product homes, owned-fork option, standalone fixed-dependency gates, and fleet delivery sequence. Includes the engine extraction formerly deferred to 581; the release-QA expansion remains outside this sprint.
- **`s575-separation-review.md`** — Read-only Codex/Muse findings, checked by the manager: private parser/runtime coupling prevents naive package moves, catalog dependencies invalidate the dependency-free-leaf assumption, and neutral coreutils helpers must remain below. Records the operator's revised minimum-change and owned-fork scope; does not claim fresh suite qualification.
- **`s575-runtime-boundary.md`** — Codex's owned-language-runtime design, independently reviewed by Muse: a canonical Bash module, a Bash# parser/AST/evaluator with pinned neutral foundation dependencies, dual handler-context views and finite environment/status aliases, preserved private default handlers, and complete cold/warm/MCP/DAG composition coverage. Implementation and preservation gates remain pending.

- **`plan-windows-csharp-powershell-followup.md`** — Sprint 573 preserves outstanding Windows, C# and PowerShell inventories, source-bound evidence and required modes while Sprint 562 completes its remaining language work. Describes safe test-host execution, exact carryover and final acceptance without treating deferral as a pass.

- **`media-desk-reference.md`** — Reference inventory and sufficiency verification of `bashy` support for PDF, drawing/whiteboard/charts, image, audio, video, and the Desk team-collaboration suite (`notepad`, `viewer`, `form`, `replyform`, `chart`, `whiteboard`, `tutor`). Documents production workflows and prioritized enhancements for competition dossiers and demo videos.
- **`plan-s595-master-execution.md`** — Sprint 595's reviewed plan: six bashy CLI audit bugs traced to their root causes with disjoint repo scopes and per-vendor owners (Phase 1), then capability discovery/shaping guidance split into four delivery stories (Phase 2). Records the bashsharp and cursor-seam exclusions and the remote-host gates.
- **`sprint-597-master-execution-plan.md`** — Sprint 597's three-story plan for a Klatch participant CLI, bashy example integration, and public sandbox e2e coverage. Defines MVP boundaries, remote-only verification, and producer-before-pin integration.
- **`sprint-598-master-execution-plan.md`** — Sprint 598's four-story satellite CLI delivery scope, remote verification plan, and managed integration sequence.
- **`satellite-operations-workflow.md`** — Account, satellite, and paired-host discovery followed by explicit invite/transfer, with the existing software-shaping lifecycle.
- **`sprint-598-verification.md`** — Reviewed source revisions, built CLI digest, remote E2E and regression gates, and deployed service compatibility limit.
- **`research-xonsh-python-fence.md`** — Research-only comparison of xonsh 0.25.0 Python↔shell interop against the Bash# `~~~python` fence. Bash# already matches or beats xonsh shell→Python (explicit boundary, typed calls, xonsh's callable-alias return convention). Two gaps are worth taking in: every process a fence spawns (all fence languages) runs through bashy as the shell, with spawned commands required to be bashy built-ins or registered commands; and per-call environment propagation (the worker environment is fixed at launch today). Mode detection and raise-by-default are explicitly rejected.
- **`agentic-cli-support.md`** — Architecture and inventory of agentic CLI support across `bashy` and `yoke`: active and retired built-in fleet tools (`yoke/pkg/fleet/baseline/tools/`), `bashy install-agent` shell/MCP/inbox-hook wiring, `DetectTool` ambient environment markers and `{state_dir}` launch isolation, and the 17 ready-made custom fleet tool recipes in `bashy/examples/fleet/tools/` (including DeepSeek Harness `dsh`).
- **`bashsharp-review-agy.md`** — State-of-the-art external research and codebase gap evaluation (authored by `agy`) organized in two parts: (1) a survey of the 12 defining features and architectural traits of modern programming languages across memory/ownership (affine/linear types, Perceus RC, Mutable Value Semantics in Hylo), type/effect systems (algebraic effects in Koka/OCaml 5, object-capability security in Austral/WASI), concurrency/metaprogramming (Swift 6 region isolation, Zig `comptime`, C++26 `std::meta`, Mojo MLIR), compiler/interop architecture (Salsa query compilers, Wasm Component Model WIT), and neurosymbolic verification (Verus, Dafny, Lean 4, Verse, Unison); and (2) a concrete architectural and code-level gap analysis (`G1`–`G11`) evaluating `Bash#` (`bashsharp`, `sh`, `bashy`) against those traits with prioritized recommendations.
- **`bashsharp-review-claude.md`** — Gap evaluation (authored by `claude`) of Bash# as a language for the agentic era, against a trait list ranked by 2025–2026 evidence (verification loop, enforced types, corpus + stability, explicitness, supply chain, effects, machine surfaces). Main gaps: the static check is optional, shallow and split from transpile's type rules (G1); diagnostics lack positions/JSON for parse errors (G2); the strict-superset claim holds only with the dialect off, with a lookahead + E-dead/E-live activation path to a dialect-on superset (G3); effects are runtime middleware, not language (G4); stability, supply-chain and strict-mode defaults (G5–G7).
- **`bashsharp-review-codex.md`** — Research-informed evaluation by `codex` against ten agentic-era language traits. Records exact reviewed revisions, successful checks of invalid mixed functions, the M12 wrong-result reproduction, host-dependent contracts, effect versus containment boundaries, diagnostic fragmentation, reproducibility, concurrency and performance limits. Distinguishes fresh focused checks from historical conformance and agent-outcome evidence, and prioritizes reliable checking and portable guarantees over additional syntax.

- **`sprint-610-master-execution-plan.md`** — Master plan for fourteen Bash# correctness, checking and execution-guarantee stories. Records dependencies, planned owners, strict dialect-on parity, candidate-bound verification, external sprint boundaries and design-only deliverables; keeps the sprint unstarted.
- **`sprint-617-master-execution-plan.md`** — Master plan for bashy shaping itself (local installations → qiangli staging → dhnt upstream). Records the source-verified baseline (no installation identity, host-bound evidence, no org-before-upstream enforcement), the two-wave cut (P0–P6 now, P7–P9 to a follow-up sprint), the dhnt required-check verifier decision, vendor lanes, the R0–R5 readiness ladder, per-installation session slots built on weave (trust and memory policy), and the classgo public-example split into check-in and the rest with a pull-by-default private adopter; keeps the sprint unstarted.
- **`sprint-616-master-execution-plan.md`** — Master plan for the eight Sprint 614 carry-over stories (calendar example, deployed suite-to-circle e2e, browser e2e and TestToolFence root causes, cloudbox macOS build, fleet probe, weave/sprint friction, disk hygiene). Records findings verified in the code, file-disjoint vendor lanes, a three-wave sequence with one final Linux validation pass, and open operator decisions; keeps the sprint unstarted.
- **`sprint-626-master-execution-plan.md`** — Master plan for exposing vendor agent CLI features (claude, codex, agy, muse) as bashy services. Generalizes the transcribe provider selector into `bashy providers`, adds a `route` (oss/vendor/browser/api) with the economic auto order, ships service verbs as bootstrap-registered default custom commands behind one door body and envelope, and lists measured-seed stories per vendor plus client acceptance by opencode, genie and ycode; keeps the sprint unstarted.
- **`sprint-626-acceptance.md`** — S7 acceptance record. opencode, genie and ycode each call one seeded service per category (plan, search, image selection, draw, pdf, video, transcribe, email.read, drive.read) through `bashy <verb> --json`, `bashy mcp serve` and the llm API `slash=` filter, from be7118e6 in an isolated registry. Records the pass/fail matrix with raw outcomes, the venue (private door, genie env-allowlist variant), and root causes: llm API argv splitting (flag injection), harness preflight and missing USER for genie/ycode, transcribe not reachable over MCP, and design-scope refusals.
- **`tool-commands-overlay-example.yaml`** — Example tool-command overlay. The yoke baseline seeds one measured command per name per tool; this file keeps the other spellings (today the claude `/plan` TUI command, measured 2026-09-28) with their measurement notes and explains how to splice an entry into a full local tool record.
- **`sprint-627-master-execution-plan.md`** — Master plan for a music-video showcase built on Sprint 626 services: reference analysis, stage pipeline, three routes per generative stage (local open-source drafts, commercial final from one locked storyboard), permissive model picks with licence exclusions, hardware venue and acceptance; keeps the sprint unstarted.
- **`sprint-634-master-execution-plan.md`** — Master plan for the Sprint 627 M8 follow-ups: a local, recorded translate stage (oss route over native ollama) and an optional local text-drafting stage so a film draft is fully local with auditable provenance, plus the burned-subtitle Latin-font fix; steps, worker split, venue and rules.
- **`sprint-635-lipsync-evidence.md`** — Evidence for the Sprint 635 lip-sync proof: EchoMimicV3 Flash (Apache-2.0) animating a locked still to the locked song on one self-terminating g5.xlarge, the pinned recipe (sources, weights, Python stack, the two inference patches), the motion metric against the motionless S627 clip, a table of the twelve attempts with root causes, spend against the cap, and the remaining full-length pass, assembly and commercial final.
- **`sprint-636-master-execution-plan.md`** — Plan for the bashy apps UI fixes requested 2026-11-13: reorder the landing page so Apps follows Recent with Cloud and Neighborhood below, and replace the traced Shape-button mark with one hand-authored Flow SVG used by the genie button and the Shape page; records the Tutor tile removal as host config.
- **`plan-sprint-652-outpost-reliability.md`** — Starts with read-only diagnosis of the Windows test host outage, then covers Outpost service recovery, owner notifications for reachability and disk pressure, and alert deduplication for reachability and disk usage.
- **`plan-sprint-655-one-app.md`** — Operator-reviewed MVP plan for Sprint 655: "one app" is a contract on observable behavior (syntax, common options, one result envelope, exit codes, effects, UI-to-CLI parity), not an implementation requirement. Delivers the contract doc with a small yoke reference package and a minimum checker written as a shapeable Bash# skill-script that shaping may use on request; conformance stays optional, tiers stay the declarer's choice, and the ledger, MCP, provider-family, app, claim and tier-transparency stories are deferred to the backlog.
- **`plan-sprint-662-shaping-friction.md`** — Tracking plan for Sprint 662: separates Sprint 655's test-isolation setup from real friction for any user, and files four stories: make the contract check a one-line opt-in inside contained shaping checks, get a new agent to shaping in one documented step without weakening accountability, and close bashy git (`-c`, `--allow-empty`) and jq (`--arg`, `--argjson`, `-s`, `-R`, `inputs`) gaps in yoke.
- **`plan-agentic-tool-support.md`** — Tracking plan for Sprint 671: bashy officially supports ycode/genie, claude, codex, opencode, agy, muse, zcode, kimi, dsh, hermes and openclaw as built-in fleet seeds. Drops Cursor, demotes aider, gemini-cli, copilot, cline and goose to custom examples, renames the kimi-cli seed to kimi, graduates dsh to built-in, and refreshes the official set's models from vendor sources. Seven stories, scope, non-goals, compatibility, acceptance and rollback.
- **`plan-sprint-672-token-minting.md`** — Tracking plan for Sprint 672: per-host scoped tokens as the policy layer; an owner minter token kept in the vault lets the bashy CLI mint, edit, list and revoke host tokens (bearer edit endpoint added for console parity); the first minter is bootstrapped once from the console; the dev box's session token is re-minted with a bounded lifetime and four exposed satellite attachment tokens are rotated.
- **`bash53-gate-79-86-findings.md`** — Findings of record for the recurring 79/86 Bash 5.3 gate reading: four disjoint failing-fixture sets (root/no-hexdump/no-locale venue; historical dialect-on `func`; a fixed July engine regression; Windows native gaps) misread as one regression because counts, not fixture names, were compared and a stale claim served as baseline. Records the 2026-11-10 measurement (sealed container, both modes 86/86), the guards (root refusal, preflight, both-mode sealed gate with provenance and name-based comparison) and the rules for reading a result.
- **`bash-command-invocation-counts.md`** — Findings of record for "which bash commands run most": the OTel exec spans survive only in the per-day spool (the trace store holds outpost HTTP spans only), so the authoritative source is the bashy execlog (`~/.bashy/exec`, 2.84 M records, 2026-08-05 → 2026-11-10). Full 1,245-command tally sorted by invocations, the one-day OTel spool tally, reading notes (versioned claude basenames, bashy verbs counted as commands, polling floor) and the reproduction commands.
- **`otel-agent-introspection-review.md`** — Review of what bashy offers an agentic tool to introspect its own failures during and after a session, measured against the self-healing loop (detect, explain, recover, learn, reuse). Live reflexes and the execlog work; every post-session OTel verb returns nothing for a bashy session because exec spans never leave the spool, spans are flat, error spans say only `exit N`, the skill repair loop reads no telemetry, and learning is manual. Maps each gap to a Sprint 611 story (or to Sprint 590 where already tracked).
- **`strands-shell-gap-analysis.md`** — Gap analysis of strands-agents/shell, a Rust in-process Bourne shell with a default-deny VFS, SSRF-safe resolver, URL-prefix credential injection and an MCP server, against bashy. Records the different design centres (mediation layer vs real Bash 5.3 drop-in), a dimension-by-dimension table, the gaps adopted as standalone todos (MCP per-call timeout, `contain --net public`, egress-proxy credential injection, indirect-exec guard coverage, agent Bash-tool wrapper regression test, optional MCP read_file) plus a filesystem-confinement discussion todo, and why the VFS, SDK bindings, Lua and differential tests were not adopted.
- **`sprint-615-master-execution-plan.md`** — Sprint 615 plan: casual bashy users shape apps on a free cloud dev workspace (Codespaces first, Gitpod second) as a session-scoped shaping host. A private GitHub repo is the backstore, with Google identity and data access via BYOP; attaching to a shared satellite is optional. Apps that need always-on graduate to a satellite. Seven stories with planned vendors and manual verification on real free accounts. Planning only.
- **`bashy-agent-permissions.md`** — Design discussion of consistent per-agent CLI authorization ("only agents allowed to delete may run `rm`"). Surveys bashy's 13 existing guards and their gaps (no per-principal cap, registered commands unknown to the deny check, `find -exec`/`xargs` bypass), lays out a full CRUD+X matrix keyed by command/subcommand/flag, and judges it overkill while agents still have other shells. Recommends an MVP that binds the existing @guard effect cap to the principal through a plain-text policy in Atlas vocabulary, defers refinement rows and path scope to the bashy-as-sole-gateway vision (CLI locally, MCP remotely), and records HTTP method semantics, including the new QUERY method (RFC 10008), as prior art. Discussion only; no sprint or code.
- **`comms-strategy.md`** — Sprint 620 covers the terminal workflow for a Cloudbox-shared app, per-app grants, candidate review and cross-client handoff. The plan records the disposition of all eight original stories and preserves the earlier communications proposal.
- **`sprint-621-master-execution-plan.md`** — Master execution plan for Sprint 621 defining Software Shaping around the Test-Driven Development (`Red → Green → Refactor`) lifecycle in the bashy way: (a) `bashy sprint`/`bashy todo` orientation with KB context traps and disjoint vendor lanes (`T1`–`T6`), (b) composable Bash# skill-script (`examples/shaping/tdd/shape-tdd.bsh`) and portable `dag.md` test graph (`examples/shaping/tdd/dag.md`), and (c) iterative sprint retro loop (`triage → replan → kb observe/validate/retro → repeat`). Closed won't do 2026-11-24 (operator decision); kept as a design record.
- **`brand/README.md`** — The product-mark family chosen in Sprint 622: cloudbox (a square in a circle), satellite (the same square on a 45° orbit), outpost (two squares stacked up the 45° diagonal) and bashy (an app grid whose turned top-right square is the shaped app). It gives the rules (one mirror axis, one 24-unit square, recognizable at 16 px in one color) and lists the SVG, PNG and favicon files per mark.
- **`sprint-622-master-execution-plan.md`** — Master execution plan for Sprint 622, which makes software shaping the one theme across bashy, Bash#, yoke, outpost and satellite/cloudbox. It covers a draft definition (one-liner, loop, eight guidelines, technologies by repo, shipped vs in-progress features, the Shapeable badge checklist), the README alignment stories R1–R4, the `qiangli/bash` superproject for sh + coreutils (built for POSIX certification, not certified), and the L1 product-mark family (cloudbox, a distinct satellite variant, outpost, bashy). Planning only; Sprint 622 stays in backlog.
- **`sprint-627-m2b-weights-evidence.md`** — Evidence for staging Sprint 627 OSS model weights on the Windows test host, including venue, disk headroom, model revisions, cache paths, sizes, hashes and elapsed time. No render evidence is claimed here.
- **`sprint-627-m2b-image-evidence.md`** — Sprint 627 image draft evidence on the Windows test host: one-time completion of the pinned FLUX.2 model, offline generate and edit results, service envelopes, timing, memory, disk and artifact checksums.
- **`sprint-627-m2b-narrate-evidence.md`** — Evidence for a live offline Chatterbox narration clip through the OSS service door on the claimed Windows test host: staged-weight verification, native-first venue decision, service envelope, wall time, peak memory, disk change and WAV checksum.
- **`sprint-627-m2b-transcribe-evidence.md`** — Evidence for one offline WhisperX SRT from a speech fixture on the Windows test host. Records the staged checkpoint check, venue, service envelope, wall time, peak memory, disk change, artifact hash and focused gate limitation.
- **`sprint-627-m2b-song-b-evidence.md`** — Evidence for the offline-by-default OSS rod fix, hermetic no-fetch fixture, and live ACE-Step render with staged weights and LM disabled.
- **`sprint-627-m3b-animate-evidence.md`** — Native Windows Wan2.2 GPU spike: post-denoise VAE decode stall, verified reuse of staged weights, bounded render and no OSS animate route.
- **`sprint-627-m8-drafts-evidence.md`** — The M8 two-draft run on the Windows test host. After the operator's GPU fix, a native ROCm 10 FLUX.2 klein 1280×720 verify passed with no TDR. Two oss drafts then rendered (wall time, per-stage time, SHA-256, zero cost) and the storyboard was locked. Also records four root-caused venue failures before the drafts, the `media cards` short-video defect, the subtitle-timing gap, and the remaining checks. The first, blocked attempt (GPU VAE-decode TDR that rebooted the host) is kept as history.

## shapeable-apps-worker-brief.md

The one brief every Sprint 631 worker reads first: the Linux + web UI scope; the hard permissive-license rule; each job ships as a custom command in bashy/examples (never core) with job-only wording; fork targets are pinned forks under our account, build targets extend an existing example; how to earn the Shapeable badge (docs/software-shaping.md, yoke/pkg/shape, the hello-world reference); and what done means (shaping demo, targeted tests, evidence, commit trailers).

## files-fbembed-quantum-port.md

Sprint 631 story S2b record: the base verified (Apache-2.0, 9.1k stars, `v2.0.2-stable`), the fork branch and its two commits (four behavior-preserving upstream seams; the `backend/fbembed` package with a committed frontend), the old-vs-new seam behavior table, fresh test and build evidence, the measured binary cost of the move (14.9 MB to 42.9 MB stripped, 90 to 299 packages), the four-consumer migration plan, the decisions left to the S2 owner and the frontend work still to port.

## whiteboard-fork-no-phone-home.md

Sprint 632 story S5b record. Why the whiteboard pin was not safe on its own (a plain build of it embedded the Sentry DSN, the Firebase hosts, the analytics loader and the Google Fonts preconnect; only the install-time patch removed them), and the two review premises that did not survive checking (`build:app` forced tracking on, and the fonts came from a vendor CDN the scrub gate does not know about). Lists the three fork commits and the new pin, what was removed and what was deliberately kept, the before/after gate and bundle evidence, the by-name comparison that proved the pre-existing 306-failure vitest set is an environment problem rather than a regression, the consumer changes in `bashy/examples/whiteboard` (patch 358 → 31 lines), the runtime proof still owed on the gate venue, and the whiteboard UI→CLI parity re-check that found no CLI path for any board, scene or room action.

## shapeable-app-catalog.md

The first batch of shapeable apps (Sprint 631): eight bashy custom commands (notes, form, clips, site with a chat template, board, whiteboard, table) and the files app on the maintained File Browser fork. For each: the job, the pinned permissive fork or own build, and the license. Lists the shared rules (shapeable, fork-or-build, no hidden phone-home, owner-only OTel, Linux + web UI) and the items still open in Sprint 632.

## sprint-632-master-execution-plan.md

Sprint 632, phase 1 (operator re-scope 2026-11-13): bashy CLI parity for the eight catalog apps, one verb that puts any catalog app on outpost's app list, and the carried bugs. States what the code showed (lifecycle-only commands, two separate app registries, the outpost URL-path bug, the goal-link bug), the stories in three waves with their lanes and dependencies, the per-story and close gates, and what is deferred to phase 2.

## agentic-command-skill-scripts-design.md

Design of record for Sprint 633. Reverses the usual tool loop: instead of a central agent repeating the same probing rounds, `agentic <command> [request...]` runs the command's own Bash# skill-script `<command>.bsh`, forging it with a training model when it does not exist and correcting it when it fails, so the learned script is the calling agent's muscle memory and every agent on the host benefits. Covers the resolution ring and the one core hook, the worth-it gate that never forges a simple command, the forge verbs with their gates and ledger, the three training tiers (caller via the `input_required` yield, vendor CLI, door or local model) and why MCP sampling is not one of them, the `ssh.bsh` example as a superset face over outpost, the micro-shaping loop, the research it builds on, and the follow-ups.

## sprint-633-master-execution-plan.md

Sprint 633: `agentic ssh "connect to host gatehost"` answers in one tool call, forging `ssh.bsh` on the first call and running it with no model on the second, correcting it on failure. States what the probes showed on the dev box (which training tiers work, the `ycode btw` flag bug, guard-cap behaviour), the nine stories in four waves with lanes and dependencies, the shaping hook and composition note, the per-story and close gates, and the decisions reserved for the operator.

## website-shaping-integration.md

Design of record for Sprint 638. How an existing live website, hosted wherever it is, joins software shaping with close to zero change: reviews what the engine does today (managed checkout, per-principal lines, static tree, Go-only servers, the six-repo promotion list, the Genie's same-origin reach), surveys the 2026 approaches (DOM-patching widgets, per-user AI userscripts, click-to-source editors, edge injection, WebMCP, widget hygiene) and why the runtime ones fail "fool-proof", and decides on an engine-hosted shaped copy plus a link badge in two tiers. States the public link contract, how a built single-page app is hosted, the shaping levels (owner, member, public) with the invariants that hold at every level and a public level that never creates code, the company-website dogfood, risks and follow-ups.

## sprint-638-master-execution-plan.md

Sprint 638, planning only: a member clicks Shape on the company website and approves their own verified version at the engine; the owner pushes a pull request; visitors only personalize what the owner declared. States what the code showed, the nine stories in three lanes with vendor and acceptance (Shape page prefill, badge, website scaffold, SPA fallback, promotion remote, policy levels, public personalization, docs, dogfood), the gates and venues, the seven verification steps and the decisions reserved for the operator.

## trove-content-app-design.md

Design of record for Sprint 639. An owner keeps a trove, a private collection of the content that matters to them wherever it lives (local directories, hosts behind outpost, git and GitHub, Google Drive, later mail and calendar) plus the artifacts agents produce, presented the same way to agents (small `--json` verbs over `bashy-node-v1` rows, the analogue of ls/find/cat) and to humans (an explorer page on the desk kit). Reviews what exists (the shaping engine and app pattern, the single-scope files app, the read-only lens provider seam whose recipe registry admits only oci/k8s, the google/gh/fetch verbs, the service roles, the per-app grants), then states the model (mounts in `trove.json`, entries with provenance and the caller's grant), the sources, contributing by owner, members and agents with provenance, circle protection (what the public wire says about circles, groups and grant rules; the decision for one rule grammar, two enforcement points and the relationship stamped by outpost; the alternatives weighed), present-on-the-fly (canned, then generated through the service doors, then cached with provenance), the rod-not-fish rule, the shaping hooks (views, presenters, source adapters) that let each user shape the app into their own form, the explorer page, the two test cases, risks and follow-ups.

## sprint-639-master-execution-plan.md

Sprint 639, planning only: every bashy user owns an agent-friendly trove, members and agents contribute into it under grants, agents and humans see one tree, any entry is presented on the fly, and the app takes any shape through its views, presenters and source adapters. States the operator framing (general app; the two scenarios are test cases needed within weeks), what the code showed, the fourteen product stories (including the two outpost prerequisites for circle protection) and two test cases with vendor and acceptance, the lanes, gates and venues, verification and the decisions taken.

- **`docs/sprint-641-master-execution-plan.md`** — Sprint 641, the try-now MVP, composed from four existing cards rather than designed anew. ai.dhnt.io showcases software shaping by inviting people to practice beside traditional learning, so the acceptance is one paragraph: a person who is not the owner arrives, is invited, asks for a change by typing or speaking it, sees it proven Red on the base revision before Green on the candidate, approves it as their own version and resets it — everything they may touch being the owner's declared feature list, with the app's contract refused by feature name — and the owner carries a change upstream as a pull request, all worked in a GitHub-backed space an agentic tool can land in. Fifteen stories with their origins kept, the boundary design (shaped.json features with flags and invariants over the surface verifier that already exists, paired with 638's levels as who-versus-what), the practice ceiling that a public wish needs before it can be public, seven lanes, gates and venues, closure, and the one dependency this card does not own: the operatorSession privilege finding, without which no refusal to a stranger can be trusted. Tracking card; planning only.

- **`docs/dhnt-journey-design.md`** — Design of record for how a person meets the ecosystem without being handed a manual: dhnt.io is the free desktop in a browser, and as they attach their own machines those machines become its backend, until the hosted plane is the thin relay the vision always described. States the eight laws that keep a journey from becoming a wizard (one growing subject; invitations earned not pushed; nothing lost at a boundary; every rung reversible; no dead ends or silent degradation; one invariant floor that binds staff too; economics as a rung property rather than a paywall; every UI action with a CLI path). Lays out six rungs from the badge on the landing page to running your own satellite, with what each one teaches, and shows the ladder is mostly assembly of what already exists. Details rung 1 — the MVP — as a small, flexible foundation: a declared cosmetic schema, a per-account property document resolved over an ordered list of layers, every property settable without a model, the same verbs rung 3 uses, no separate preview, and a journey state that records competence rather than traffic.

- **`docs/vendor-chat-gateway-mvp.md`** — Sprint 646, the buildable merge of the four vendor planning sprints (642 OpenAI, 643 Anthropic, 644 Google, 645 Meta). Goal A: each vendor's own web, mobile and chatbox client is the UI for Cloudbox, Satellites, Outposts and Bashy, including software shaping. Goal B: each vendor's official CLI on the owner's subscription is the outpost agent. Records the settled decisions: one vendor-neutral gateway on the Cloudbox master with a minimal OAuth 2.1 authorization server; per-call routing that proxies synchronously through an authorized attached satellite and otherwise records a durable task the outpost pulls, falling back without double execution; seven tools where a generic `run` reaches every bashy verb under effect gating; direct verbs before agents; documented headless subscription credentials only, never an API-key fallback; poll plus task id instead of push. Lists clients in scope, the open live checks and the nine stories.

- **`docs/sprint-646-master-execution-plan.md`** — Sprint 646 execution plan. Triages the nine stories into two dependency waves plus a QA pass, using the task wire contract in the design doc as the seam that lets the gateway and outpost work proceed in parallel. Assigns each story to a fleet agent matched to its difficulty (claude for the OAuth server and router, codex for the conductor directives, the outpost app and the MCP endpoint, muse for the cross-vendor worker adapter and approvals, agy for client guides), and states the worker rules and the merge and gate recipe.

- **`docs/gateway-connect.md`** — How an agent discovers and registers the gateway, how Bashy assists in a signed-in browser, and how the same recipes produce guided sheets. Includes the launch templates behind the Shape button's "open in my assistant" and their live-check procedure, the hosted release-train wire contract and the V8 fake-vendor gate.

- **`docs/client-setup-claude.md`** — Client setup guide and architecture reference for Anthropic's claude.ai (web custom connector, desktop, and mobile reuse) driving Cloudbox, Satellites, Outposts and Bashy. Documents remote MCP over Streamable HTTP, OAuth 2.1 with PKCE S256, redirect allowlist (`claude.ai/api/mcp/auth_callback` and RFC 8252 loopback for CLIs), scopes (`mcp:read`, `mcp:write`, `mcp:host`), revocation via disconnect and token revocation, the seven text-first tools, and outpost Claude Code execution on subscription credentials with open live checks.

- **`docs/client-setup-chatgpt-work.md`** — Client setup guide and architecture reference for OpenAI's ChatGPT Work plugin (web and qualified mobile app access) driving Cloudbox, Satellites, Outposts and Bashy. Documents remote MCP over Streamable HTTP, OAuth 2.1 with PKCE S256 and Dynamic Client Registration, RFC 8252 loopback redirect allowlist with ChatGPT callback as an open live check, no-push durable task recovery via polling, scopes (`mcp:read`, `mcp:write`, `mcp:host`), revocation via disconnect and token revocation, and outpost Codex CLI execution on subscription credentials under `CODEX_HOME` with open live checks.

- **`docs/client-setup-gemini.md`** — Client setup guide and architecture reference for Google's Gemini web Custom Connected App and mobile auto-sync driving Cloudbox, Satellites, Outposts and Bashy. Documents mandatory consumer account gates (personal `@gmail.com`, US, English, Keep Activity ON), remote MCP over Streamable HTTP, OAuth 2.1 with PKCE S256 and Dynamic Client Registration, redirect allowlist (`vertexaisearch.cloud.google.com/oauth-redirect`, `antigravity.google/oauth-callback`, and RFC 8252 loopback for CLIs), scopes (`mcp:read`, `mcp:write`, `mcp:host`), revocation via disconnect and token revocation, and outpost Antigravity (`agy`) CLI execution on persisted subscription credentials with open live checks.

- **`docs/muse-connector-submission-pack.md`** — Directory submission pack and Meta AI integration specification for the Muse Connector Platform (muse.ai web chatbox, mobile apps, and WhatsApp channel via Muse Personal Agent). Maps the seven gateway tools into Read, Write, and Sensitive-write safety tiers based on bashy effect policies; defines a dedicated reviewer test account plan with reproducible sequence against the staging fake; details data terms (minimization, no model training, outpost Contributor mode pinned OFF, retention/deletion); details the WhatsApp channel architecture decision; and specifies open live checks.


- **`docs/software-shaping-paradigm-comparison.md`** — Reference summary of a review comparing bashy software shaping with fifteen paradigms across engineering-led (waterfall/MDE, CI/CD, GitOps, progressive delivery, TDD), user-led (end-user programming, low-code/SaaS configuration, plugins, forking, malleable software) and AI-era (vibe coding, agentic PR bots, spec-driven development, ephemeral generative UI) families, with a matrix on who changes, what decides, blast radius, way back and divergence. Records what shaping inherits, pros and cons sorted into paradigm-bound versus immaturity, the 2025–2026 evidence (SaaS build-vs-buy shift, AI code security, METR, Karpathy's verification loop, the open-source slop crisis, token costs, the Cyber Resilience Act), competing bets, the levers and falsification signals, two principles carried forward from past paradigms (producers and consumers are many-to-many; decide after seeing, not before) and the unbuilt proposals that follow (variants and compare, peer remotes and subscribe, a rebased per-person shape stack, opt-in approval signals). Claims only what the definition page marks shipped.

- **`docs/release-failure-ledger.md`** — Ledger of every test failure met while preparing a release, kept so a future regression can be bisected from a known point. Each row names the test and repository, the symptom, the last green and first red commit and how they were found, the recorded cause, its class (product defect, test defect, metadata defect) and the fixing commit. Venue failures (missing tools, small tmpfs, platform-only builds) are listed apart, so they are fixed in the venue and never in code. It opens with how to bisect with `git bisect run` and why the system git is needed there.

## sprint-691-master-execution-plan.md

Sprint 691, planning only, rescoped 2026-11-23 from a capacity spike: the middle tier between public shaping of a site (no account needed) and full shaping on a paired outpost. A cloudbox-registered user with no paired outpost, or whose outpost is offline, calls bashy from any agentic tool through the existing gateway and the call runs on a dhnt-provisioned on-demand bashy instance acting as that user, with vault credentials projected for the call and personal data reached through one virtual drive, the trove: a path-keyed JSON of mount points over outpost paths, Google Drive and GitHub, tokens and layout in the vault, no storage of its own. States the three tiers, what the review showed, where hosted state lives, the trove layout, nine stories with vendor and acceptance, lanes, gates and venues, decisions and what is not done here.

## shaping-enable-a-website.md

Owner guide for shaping-enabling a static site: the four relationships and what the site learns from each, what the owner needs (a static site, a GitHub account, a cloudbox account, a satellite, one OpenAI-compatible route), and the standard steps — `website.bsh assess`, `enable` into a private companion repo, editing `site.json` and `fields/*.md` with fail-closed audience front matter, hosting on a Codespace with three secrets or on the owner's own machine with `shaping-host up` plus `website serve`, registering for owner shaping with `bashy shape`, and adding the one engine-face link to the static site — then verify and graduate to an always-on host. To be amended with what actually happened after the live run.

### sprint-667-master-execution-plan.md

Plan for provable relays: every relayed message between humans and agents on any outpost or satellite carries the original signed statement by reference, so a recipient can verify who said it, who relayed it, what it authorizes and until when. Planning only.

### plan-one-agent-genie-hub.md

Sprint 679 design and execution plan positioning `bashy genie` as the "One Agent" front door alongside `bashy` (One System), `Bash#` (One Language), and `yoke` (One App). Summarizes the baseline audit of MCP, ACP, A2A, `cligw`, `chat`, `meet`, and `ycode` web/TUI surfaces, then defines a single-process `yoke/pkg/agenthub` + `bashy genie` architecture that runs as a unified BubbleTea TUI app while co-serving selectable `http` (Web UI), `rest`, `a2a` (v1.0), `mcp`, and headless `acp` (v1 `stdio`) protocols over one shared `SessionHub`, supporting both Mode (a) direct `--agent` delegation across official fleet tools and Mode (b) isolated ephemeral `--cligw` LLM proxy + `genie` harness execution in six bounded stories. Planning only.

### plan-s678-make-dag-bridge.md

Sprint 678 plan for agents that reach for make: `bashy dag --makefile` generates a POSIX, forward-only Makefile from dag.md whose comments teach the native `bashy dag` usage (with a `--check` staleness mode), piloted in yoke; and `bashy make` falls through to `bashy dag` where no makefile exists but a dag.md does, with a truthful `type make`. Amends the Makefile-removal plan: hand-written Makefiles are replaced by the generated forwarder.

### plan-s660-generated-makefiles.md

Sprint 660 plan, written by the conductor: inventory of every bashy-family Makefile, its dag.md coverage and the scripts/CI still calling make; four bounded stories replace each hand-written Makefile with the generated, teaching forwarder from `bashy dag --makefile`, ending with bashy behind the release-gate equivalence check. The sh repo is skipped as legacy.

### plan-s681-live-session-commands.md

Sprint 681 plan: extend the existing tool-command declarations (`commands:` in tool YAML, the canonical vocabulary) to session-control commands, measured per vendor, and add `bashy chat command <session> <name>` so a manager can clear, rename, resume or exit a live controlled session without restarting it, with the declared commands discoverable in `bashy chat sessions --json`.

### sprint-682-evidence.md

Wire-level evidence for Sprint 682: the accepted stories with their delivery SHAs and verification, the kb runbook walkthrough, and the 2026-11-23 gate-host preflight of the C4 member matrix (frozen candidate identity, disposable installation, Bedrock GLM-5 route smoke, two paired synthetic device principals, dry run) that went RED at the first app request because the console cannot build any desk example app as a shaped member instance (sibling `replace` directives unresolved in the extracted tree); no paid row was started.

### sprint-682-master-execution-plan.md

Closure plan for Sprint 682 (written 2026-11-23 after review): where the seven stories stand (five accepted; C4 member e2e open with the runbook walkthrough passed but the five-app live matrix never green; C4b submitted and unaccepted), the review findings (the ycode Genie receiver half of the approved framing fix never landed on main and is landed as C4c; stale runs and branches; four bypass entries; install-wrapped rows outside the approval; venue contention with Sprint 697), the nine closure steps with spend and status, the recipe for the one approved paid matrix run, the `sprint end` gates, and the decisions left to the operator. Design and story spec of record remains `plan-s682-consumer-shaping-example-apps.md`.

### plan-s682-consumer-shaping-example-apps.md

Sprint 682 plan: surveys the shaping state of each bashy example app (viewer, chart and session are plain proxies, so the console injects no Genie button), and brings all of them to consumer shaping (per-member wish, verify, preview, approve, undo) using the existing shaped-app registration and manifest, ending with a member-principal e2e and a general "enable an app for consumer shaping" runbook. Owner/producer shaping is Sprint 683.

### plan-chain-of-command-workflow.md

DRAFT for owner review (2026-12-02). A small business runs unattended: the owner gives requirements and go/no-go,
a contractor is an occasional escalation. Rod, not fish: one generic chain of command whose links are agents
registered with `bashy agent add/rm`; default triage and research experts ship as `examples/` skill-scripts
registered by bashy-defaults; the default `auto-issue-resolution` workflow runs out of the box; the workflow itself
is plain data with a shapeware spec, reshaped through the normal shaping loop. Stories W1-W7, sandbox e2e with fakes.

### session-record-2026-12-02-sprint-767.md

What one conducting session delivered on 2026-12-02: every Sprint 767 implementation story merged and closed with
its landing commits, a hosted release, bashy rc.43 (gates green, a fresh-install defaults defect found
by clean-machine QA), the owner's rulings (implementation first, sprint closure never waits on the owner, the chain
of command as a rod with default experts, the workflow as a shapeable example app), process lessons, and what is
still open.

### handoff-sprint-772-773.md

Handoff from the Sprint 767 conductor: what Sprints 773 and 772 are, what is already delivered, the order of
work with dependencies (772's provider demos build on 773's link provisioning; 772's qualification waits for 767),
the owner rulings that bind the work, the reminders from Sprint 767, and what stays with the 767 conductor.

### usecase-solo-creator-release.md

Sprint 773 paper validation of a recurring solo video podcast release as a reshaped owner copy of the one default workflow. Four cited public creator accounts expose costly handoffs and rework. A sample episode covers intake, asset readiness, review, a captions-and-sponsor-rule candidate, blocked release, owner approval, draft export and undo. It tests transfer to vlog and newsletter releases, states what Sprint 772's two-provider and reviewer-override demos must prove, and defines measures for a later pilot. No implementation or live publishing is claimed.

### sprint-798-master-execution-plan.md

Sprint 798 KISS/MVP plan (2026-12-05, backlog, planning only): make every trove mount a generic folder that the same verbs read and write. Three independent stories: write to a paired host's folder via outpost sftp put, replace a Drive file in place (new `drive-update` wrapper verb; one `cp` overwrite rule for all writable kinds), and an `rclone:REMOTE:FOLDER` mount kind sharing Sprint 795's address grammar, tested on rclone's local backend. Non-goals, hermetic verification, risk and rollback.

### research-creator-production-hub.md

Research note (2026-12-05, no sprint): a production hub for Instagram, TikTok and YouTube creators on a laptop paired with cloudbox. Records the owner's framing, creator pain points and platform API limits (Instagram Standard Access fits the creator's own app; 90-day metrics; TikTok posting audit), maps the need onto shipped pieces (trove as the spine, record, media examples, share-docs, site and vlog, sphere, vendor-assistant portal), proposes one per-production record with an AI-use ledger, states boundaries (drafts by default, no engagement automation) and lists six unfiled gaps.

### research-social-creators-bridge.md

Research and spec (2026-12-11) for the backlog sprint "Social creators: bridge to the agentic home". bashy complements every social network instead of replacing it. Each network is one data record, the creator's home sits behind one bridge link that people and agents can both use, and one work fans out into drafts that are posted only on an explicit go. Followers climb optional rungs: phone guest, then agent follower, then member with their own copy. The creator fan-out generalizes to one source with many submissions: one source of truth, targets as data, per-target drafts, a go for each, and tracking. The same pattern serves funding, college and job applications. It also adds a cross-network directory graph on the hub: an opt-in, signed card index of apps, works and network posts that is searchable by name, handle and filters and feeds each viewer's own shaping. Six stories; the hub side is a hosted-plane story.

### usecase-consumer-receipts-warranty.md

Sprint 773 paper validation of a recurring solo receipts and warranty filing workflow as a reshaped owner copy of the one default workflow. Two synthetic batches compare an eligible consumer assistant baseline with local rule preview, owner-approved file actions, a repeat-file check and browser handoff. It separates rule undo from file-move reversal, records vendor read/preview/write access from public documentation, and recommends a measured later pilot. No account or file-action run is claimed.

### plan-group-participation.md

Planning record for the group shaping epic, revised 2026-11-20. States the pitch (bash unifies platforms, Bash# languages, yoke and shaping apps, genie agents, group shaping everything under one roof: one world for humans and agents), the model (shaping on an artifact degrades to wiki-style viewing and editing with revisions, never a live merge), the shared-item contract (an item is `APP/ITEM`, the Sprint 619 rule grammar for audience, roles, console admits and app enforces, named agents registered as members owned by a human, open invites inside a circle with an owner-only escape hatch), the cross-outpost steering inventory (chat, shared session, herald/A2A, ACP, MCP, outpost ssh), and the two sprints: 684 the rod proven on Klatch and Notepad, 685 coverage of every app as a test case plus cross-outpost steering. Sprints 686 and 687 were folded into 685.

### sprint-688-master-execution-plan.md

Sprint 688 covers a one-shot worker and account status view and a timed watch with optional differences. The plan records existing CLI behavior and the disposition of all six original stories.

### sprint-689-master-execution-plan.md

Filed plan for Sprint 689 (backlog, 2026-11-21). Records the shaping workflow model agreed in the 2026-11-21 review: individual (consumer, producer, one owner on many devices), group (shared real-time input plus per-app group features, Sprints 684/685) and team (sync and rebase onto the primary owner's line plus an approval rule). Delivers the missing individual multi-device case: an own-device line remote whose push is a compare-and-swap against the line authority (satellite, else primary outpost), rebase and re-verify on pull, offline work with catch-up on reconnect, plus root-causing the release-offer bug and the draft DOM flakes and one 1a/1b evidence record. A writer lease is needed only for several simultaneous writers on one shared draft (filed under 684 as G4); OS-provided inputs such as speech are ordinary text input.

### sprint-693-master-execution-plan.md

Review and rescope (2026-11-22) of Sprint 693, the dhnt.io pilot for navigation and shaping by people and agents. Records what the live site serves today (one single-page shell for `/` and `/about`, no revision, no negotiation, no robots.txt), the Nov-2026 state of the art with verdicts (server-rendered HTML with declared section ids and `Accept: text/markdown` at the origin carry weight; llms.txt, `rel=alternate` and WebMCP do not, so they are cheap or non-gating), and the decision: one public content module (`dhnt/site`) with one renderer for HTML, Markdown and JSON under one revision, consumed by the hosted plane for the live pages and registered unchanged as a shaped app on the owner's engine. Stories S0 generic site template in bashy (`site.bsh`), S0b `dhnt/site` as the first `<owner>/site` instance, S1 non-breaking live publication, S2 discovery evidence for the clients bashy works with plus the `dhnt-site` skill, S3 owner round trip on the engine (depends on S0b only); WebMCP dropped by the operator; the citation record, wish-provenance and home-content contracts; venues; the operator decisions recorded 2026-11-22.

### handoff-sprint-684-685.md

Handoff written at the close of Sprints 684 and 685 (2026-11-24) for the next conductor of the release train (Sprint 699) or the follow-up sprint (703). One table of sprint states; the four checks that must pass before any freeze, tag or release cut, because the dependency pins were not at heads when the sprints closed; the known red tests with their tracking stories; how to use the gate venue script; what to start next; and the management lessons from the two sprints.

### sprint-684-685-master-execution-plan.md

Story review and execution plan for Sprints 684 and 685 (group shaping), cut to the MVP with the operator on 2026-11-23/24. Grounds every decision in the code: shaping already keeps revisions (immutable versions, an active/previous pointer, undo, restore), Page and Klatch already share one group model (the roster is the app's audience on the host; owner and member; guests join by name at the owner's discretion). The rod is that revision model applied to a shared item, in the desk kit, delivered on Page and Session first and Notepad after (S1–S4); Sprint 685 keeps the `meet poll` fix and the coverage matrix (C1–C2). Stories close on unit tests with no judge pass; the integration runs are Sprint 699 stories I1 and I2. Lists what was unlinked or deferred (per-item roles, the draft lease, cross-outpost steering, whiteboard and storyboard co-editing) and why.

### sprint-699-master-execution-plan.md

Sprint 699, release train 1 (filed 2026-11-23): one coordinated hosted-plane deploy for the changes Sprints 682 and 697 merged to dev, tested once on the frozen dev commit, deployed once with operator go, with the deferred live verifications (A2 edge matrix, A5 feel-at-home on dhnt.io, C4 member matrix) as its stories and checklist. Records the no-deploy-per-sprint rule.

### sprint-697-master-execution-plan.md

Execution plan for Sprint 697 (backlog, planning only, reviewed with the operator 2026-11-23): the seven stories that make shaping-enabled sites explorable by any agent (A1 template channels incl. `/agents.txt`, A2 hosted-plane release incl. the same-origin `/mcp` proxy, A3 MCP engine side via `bashy mcp serve` profile `site`, A3b bashy `site` verbs, A4 bashy identity to sites, A5 feel-at-home acceptance matrix, A6 docs), their vendors and points, the three waves, the gates and venues, the rules carried from Sprint 693, the story review of 2026-11-23 (eight findings with proposed story changes: statuses, A3b priority, A3 title, the unowned hosted-plane proxy, A1 size, A4 dependency, vendor load, decision lists), a start checklist, and the decisions settled or still reserved.

### design-shape-offer-audience.md

Proposed design for Sprint 683 open decisions 3 and 4, input to Sprint 705 S3.
An offer's audience uses the grant-rule grammar (circles AND (groups OR
emails)) that sharing and `shape scope` already use, checked at request time
against the verified member stamp, so offers are members-only by construction.
`--all` means every member, which fixes the bug where anonymous callers could
see `--all` offers. A page release pins the shared releases of the components
it embeds on the same host and is verified against them; a suite stays the
access unit, not the version unit. Records the D4 root-cause hypothesis:
releases are principal-private by default. Future input, not stories (operator,
2026-11-24: filed only when a real need appears).

### design-share-apps-not-hosts.md

Design of record for the owner decision of 2026-12-02 (Sprint 771, story 3447): share apps, not hosts. A share is one `(host, app)` with an audience rule; the built-ins `shell`, `desktop`, `clipboard`, `ssh` and `files` are apps the owner shares by name, and nothing on a host is reachable to a member through "the host is shared". Inventories where the host was still the unit before the change (the hosted built-in elevation gate took any grant on the host as sufficient, `/api/v1/ssh/hosts` listed a host on any grant, a non-owner's `/api/v1/hosts` row showed every enabled built-in, the kb and wire docs said "share a host"), lists the change per repository (hosted gate, chokepoint, listings and tests; bashy kb page; yoke wire contract; outpost help and comments; this umbrella's access-tier row), what was already per app and untouched (console share dialog, `bashy share` and `outpost apps share`, suites), the verification venue, and the follow-ups left open.

### access-tiers.md

Design of record (operator decisions 2026-11-24) for who a caller is across the cloudbox and bashy stacks: three levels (anonymous; account = a logged-in cloudbox account without a live host, served by the hosted plane; owner = an account with a host paired with the master, a satellite being a kind of outpost), four per-host relationships on the outpost stamp (anonymous < account < member < owner; the wire value `signed-in` becomes `account`, "user" is reserved for the OS user), owner-defined app roles, six invariants (identity mandatory for any kept change, cloudbox the only authority, no second permissions engine, refusals demote), a sixteen-case coverage table, and the three shaping workflows (anonymous configures declared features; group shaping on the owner's host with the owner's LLM; team shaping as group shaping with contributing owners as members of the primary owner). Lists what exists, the gaps filed as Sprint 706 R1-R8, and the sprints retired by the model (639, 640, 667, 669, 679, 689).

### sprint-683-master-execution-plan.md

Sprint 683 (backlog, held until Sprints 701 and 705 S3 settle the agent UI; repositioned 2026-11-24 on one shapeable page whose embedded components are equally shapeable, the model for any website). The owner/producer verbs (release, offer, adopt, submit) already work for every shaped app, and the 682 build blocker is fixed on bashy main, so the sprint is now about evidence: O0 confirms the fix and closes its todo, O1 runs an owner publish e2e on the apps the operator uses most (form/poll, then viewer, then brainstorm), and O2 writes the owner kb runbook. Also covers why form definitions are data rather than shaping, the dependencies on Sprints 703 and 706, what is not done, and open decisions.

### sprint-706-master-execution-plan.md

Sprint 706 (backlog, planning only, reviewed with the operator 2026-11-24): the access-tier gaps as stories R1-R8 (stamp value `account` with alias and conformance fixture; the account tier live through a satellite, blocked on the cloudbox admission ticket; vocabulary sweep; stale plan headers; group and team shaping on shape routes with the owner's LLM, absorbing Sprint 640 T1/T8; the public personalization wish list from 615 S21; the consented access request from 665/669; the shaping evidence baseline from 689 D6), the R5 defaults awaiting operator confirmation, dependencies, venues, and the record of the six sprints closed with it.

### sprint-732-master-execution-plan.md

Sprint 732 (reviewed and approved to start 2026-11-26; revision 2 re-plans on the Sprint 730 decision log and fixes the known delegate-depth and MCP-reply bugs in scope): a shared shaping ledger for group shaping in the A/O/C workflow. Borrowing the record from the Self-Improvement Memory paper (arXiv 2611.18856) without its performance claim, it derives a per-app ledger from the version line and the candidate and incident records, keyed by problem, with each attempt's agent, request, rationale, prediction, observed verdict and standing (active, undone, restored, superseded, rejected, failed), so undo and restore never leave it stale. Records the code inspection at current heads, the gaps (nothing assembles or shows the records; no rationale or prediction; rejects forgotten; a contractor's push carries the patch only), the design (shown in both briefs and the work clone, viewer-filtered, size-bounded), the triage of five stories and two linked todos, the sequence, checks, open points and risks.

### sprint-709-master-execution-plan.md

Sprint 709 lets a member with the shape scope work on the owner's app from their own machine: `bashy mcp connect` bridges the member's local MCP client to the owner's site MCP with the member's cloudbox account token exchanged on the satellite (identity only; the share and the scopes stay the owner's, per app, and no OS password is used), the site MCP gains `shape_pull` and `shape_push` (a patch on a base revision, refused when stale, verified on the owner's host, approved by the owner), and the A/O/C sandbox e2e covers the path.

### sprint-637-master-execution-plan.md

Sprint 637 (backlog, planning only, reviewed with the operator 2026-11-25): a reminder set through any bashy front door either fires or tells the user why not. Records the code inspection at current heads (no engine-state check exists; the schedule unit is opt-in; jobs on the dev box stopped firing silently), the triage (R1 engine state and hint, R2 stale comment, R4 kb runbook, R6 operator hygiene kept; R3 overdue-todo alarm and R5 desktop toast moved out as standalone todos), the decision to change the one scheduler code base in coreutils rather than duplicate it, the coordination steps with the POSIX certification sprint manager before any code, the sequence, targeted tests, checks and risks.

### handoff-sprint-706-703.md

Vendor-neutral handoff (2026-11-24) for the next conductor of Sprint 706 (access tiers) or Sprint 703 (group shaping follow-ups): where to start, both cards in one screen with story ids, priorities and dependencies, the operator decisions still to confirm (R5 defaults), the open cloudbox tickets named by id, the six sprints closed that day and where their pieces went, and the mechanics (provenance trailers, the backlog-sprint closing recipe, verb gotchas, the gate venue). Nothing in it depends on any agent's private memory.

### agent-ready-sites.md

Design of record for making a shaping-enabled website explorable by any agentic tool the way a repository with `AGENTS.md` is. Grounded in the Sprint 693 live matrix and a review of shipped agent behavior: no agent probes well-known files or follows link relations, every agent reads the body it receives, and content negotiation decides that body. Design: an in-page agent block placed first in every representation (the first-contact rule, including error pages), Markdown-first serving to agent `Accept` headers and user agents without cloaking, a pointer layer of existing conventions, an owner-set MCP endpoint served by `bashy mcp serve --transport http --tools site --site-app <app>` (or `--site-dir <dir>`; `--outpost` behind outpost's `<app>/mcp` proxy) so an agent switches protocol instead of downloading a binary, bashy as the reference consumer (`bashy site key`, `--sign` RFC 9421 Web Bot Auth, `site.json` `trusted_bot_keys`/`trusted_key_directories`/`trusted_origins`), and a feel-at-home acceptance matrix. Stories A1–A6 + A3b on Sprint 697; Decisions 1–3 settled (Decision 3: A4 landed optional signing + verification alongside stable `bashy-fetch/<version>` / `bashy-site/<version>` user agents), Decision 4 reserved.

### sprint-697-evidence.md

Sprint 697 shipped-contract record: A1 template channels, A3 same-origin `/mcp` endpoint, A3b `bashy site` verbs, A4 Web Bot Auth identity with Decision 3 settled, A6 docs and the `make-your-site-agent-ready` kb runbook, with verification gates.

### sprint-693-evidence.md

Wire-level evidence for Sprint 693: the live before-state of the company pages (one single-page shell for `/` and `/about`, Accept ignored, no robots.txt or llms.txt, no revision), then one row per story with the worker's delivery (commit ids) and the conductor's own verification, and the sections that the live release, the discovery matrix and the owner round trip fill in. Hosts by role; no hosted-plane internals.

## plan-sprint-692-release-thin-bashy.md

Sprint 692 plan of record after the operator rescope of 2026-11-22: one goal, release v1.0.0-rc.40 with bashy as the invariant core (bsh plus dispatcher and internal verbs) and every other command an independently built, shapeable binary behind its adapter. Lists the done-when criteria, the kept stories with vendor owners, the three fleet waves, and the binding rules; records what was closed wontfix and the deferred per-command module split.

## handoff-sprint-694.md

Handoff from Sprint 692 to the Sprint 694 manager. State of record: `v1.0.0-rc.40-dev`
published as a pre-release only, tier verdict FAIL (Windows product defect, since fixed on
bashy main; macOS venue), nothing promoted. Gives the rc.41 recipe (which gate legs to
rerun and which to reuse, dist, receipt, one release run, three-lane tier verdict,
promotion on the operator's go), the carry-over stories in order, the venue facts and
traps learned on 2026-11-22/23, and the clean-up candidates.

## handoff-sprint-692.md

Handoff from the Sprint 677 conductor (2026-11-22): what 677 delivered (bsh module, per-command Bash# adapters, embedded adapters, Go 1.27.4, image roll, no-downgrade guard), the integration evidence, the 11 stories carried to Sprint 692 in priority order with recorded root causes, the clean-plate state, the binding rules and known traps.

## page-live-group-page.md

Design of record for the `page` desk app (planning-only sprint, software-shaping epic, filed 2026-11-23). A facilitator needs, while the group is present, one page everyone opens once, forms that collect information, votes, a timer, chat and demo links, and a record afterwards; today that is five tools and five URLs. The page composes the existing engines as live blocks (native blocks over the desk-contract apps form/poll, viewer, notepad, brainstorm and chart; embeds for whiteboard, table, Klatch and demo-queue), served through one SSE stream with revisions, never merges. Both doors are first class: the satellite door with the signed identity stamp and the LAN door with a fixed port and mDNS name, each under a short join code that is the page's path. Anonymous participants join with a handle bound to their client address for the session, authenticated participants are known from the stamp, and that identity is the respondent key for every tally and form collection; the export writes handles, never addresses. States the two speeds of "on demand" (data verbs run by the facilitator's agent in seconds; block kinds and templates shaped through `bashy shape wish` in minutes), the rejected alternatives, the eleven stories (including the organizer dual view) with the MVP aimed at a weekly class, rules, non-goals, follow-ups and the operator decisions.

## group-shaping-coverage-matrix.md

Sprint 685 story C2. One row per registered app and CLI-only tool (page, session, notepad, form, brainstorm, chart, viewer, whiteboard, film, video, board, table, notes, site, clips, files, klatch): artifact, who may write, guest door, shaping hook, bashy entry point and revision adoption, each with file and line evidence from the code; the verdict column is filled by the Sprint 699 I1 run. Links the standalone follow-up todos for the gaps that are not small (whiteboard, film/video storyboards, brainstorm shaped registration, table Linux-only). Includes the steering inventory: a shared-session directive reaches a weave run on another host but not a bashy chat session, no inbound A2A server is wired, and cross-outpost steering (X1, X2) waits for Sprint 679.

## sprint-712-shapeware-exploration-2026-11-25.md

Full record of the 2026-11-25 Sprint 712 exploration session, kept so the operator can revisit and finalize it later. It covers:
- the reverse-SDLC thesis (field shaping loop; fix then use; TBD features built on demand)
- the shapeware model (faces in standard languages; delivery channels; statuses; the release spectrum from requirements to traditional; critical features)
- UI as restricted semantic HTML/CSS alongside the converter path, and meshing with the web through companion files
- the operator decisions D1–D14, including the band floor for field building, QA of skills against low-end local models, and packaging a release as a skill folder ("shapeware is a skill with a contract")
- four dev-box experiments with their findings: the UI fence, the hello-world SDLC walkthrough, the two-sense visual/audio rendering, and fence-language support
- the todos filed and the open questions

The appendices hold the experiment sources. The skill draft itself lives on story b35b89620f88.

## handoff-sprint-712-shapeware-spec.md

Handoff at the end of the 2026-11-25 Sprint 712 exploration session. It covers:
- what to read first (story b35b89620f88 with the shapeware skill draft, then the exploration record)
- the current state (backlog sprint, pilot todo, four bug todos, the shapeware name and GitHub org; nothing left running)
- the next task: defining the shapeware spec layout and structure, meaning the skill-folder layout, frontmatter metadata keys, the feature-list and known-issue schemas, the checks/ contract, UI assets and the trusted-core reference
- which decisions are settled, the existing conventions to inspect and reuse, the rules for the next session, and the open questions that bear on the spec

## sprint-712-master-plan.md

The operator-approved master execution plan for Sprint 712 (2026-11-25). It covers:
- a review of where the sprint stands against its story acceptance, and five review findings
- Phase 0: start, and recording the operator rulings D15–D17 (a shapeware folder is a superset of an Agent Skill folder; missing parts take defaults; `SKILL.md` declares `type: shapeware` and carries a standard "how to run" block for any agent)
- Phase 1: the shapeware spec v0, meaning the layout, metadata keys, the defaults table, the feature and known-issue schemas, the checks contract, UI assets, the trusted core, and versions and upgrades
- Phase 2: the recommendation doc that completes the story; Phase 3: operator review and close; Phase 4: proposed follow-ons
- non-goals and verification

## shapeware-spec-v0.md

The draft shapeware spec v0.1 from Sprint 712 (2026-11-25): what a shapeware release is on disk. v0.1 applies the cross-vendor review (codex, agy, muse, GLM; 28 findings, D20) and adds the minimal lifecycle in `dag.md` (source, build, test, install, run; D21). It covers:
- the governing rules: a superset of an Agent Skill folder (D15), defaults for missing parts (D16), a self-describing `SKILL.md` with `metadata.type: shapeware` and a standard run block by intent (D17), and four trust rules (text is data; the installed folder grades its copies; fail closed; the owner activates)
- one layout for the repo and the skill: skill directory names as defaults, `metadata` path keys where a repo already uses those names, and a zero-touch `skills/<name>/` alternative
- the frontmatter keys, the known-issue and feature schemas, the checks contract, the effect cap as the verifier reads it, UI assets and the trusted core
- superseding an assertion (§6b, Sprint 766): the `Supersedes:` declaration, the `## Retired assertions` section and the owner's resolution record
- versions and upgrades mapped onto the existing `bashy shape` refs, adopt and undo; the defaults table; the computed release class; and enabling an existing repo
- what code was inspected, the validation results (including two runs by agents with no shapeware context) and the findings for follow-on
- the hello example and the lint and release-class skill-scripts, verbatim, in the appendices

## sprint-712-recommendation.md

The Sprint 712 story deliverable (2026-11-25, for operator review). It answers whether software should ship as shapeware: yes, for a bounded class, starting with a narrow pilot on `form`; no-go for scale until signing and provenance exist. It covers:
- definitions and a lifecycle map walked end to end with the hello example
- the three schemas (the manifest is the spec, the known issue, and a minimal field-session record)
- tabletop simulations of the #3230 timing defect, agents with no shapeware context using hello, and the form launch baseline
- a comparison with the current release train, risks with mitigations, the status-quo dissent, and what stays conventionally frozen
- the recommendation, the metrics, and a prioritized follow-on split with proposed owners and venues

## sprint-719-evidence.md

The one shared evidence record for the bashy v1.0.0-rc.41 candidate (bashy 0665ffb3). It lists each gate leg with its run, commit, result and digests (build, `bashy dag test`, sealed Bash gate, Linux and native-Windows dispatch e2e, shaping smoke, dist, local release receipt), proves why the sealed Bash gate evidence from an earlier commit still applies, and records the findings with their root causes (desk modules, advisories, the quic-go build break, venue reds, the macOS QA host clock wrap). Hosts are named by role.

## conform-plan.md

Plan for `dhnt/conform`, a public Go module holding the invariant suite behind shapeware spec section 19 (shaping is certification): the CONTRACT.md runner, normalization rules, one DOM walker (Go and JS), the reference noise baseline, the mutation harness, and sealed evidence records. It states the gap, dependency direction (conform imports nothing; bashy ships it), scope and non-goals, six bounded stories, acceptance on the gate host, risks and rollback. Rescoped at the Sprint 721 close: Phase A builds conform; Phase B runs one experiment, "the spec reproduces the app" (spec only -> source, judged behaviourally by conform, cheapest L3 per vendor, n=3).

## handoff-sprint-722-conform.md

Warm handoff written at the Sprint 721 close for the conductor of Sprint 722. It gives the reading order (conform plan, spec section 19, the 721 thread, the 722 card), the operator's rules for 722, the inputs ready for Phase A (the contract prototype on an agent-bench salvage branch, the shapeware pack, the form reference in the v0.1 layout), what 721 delivered, the todos carried forward, and venue notes learned during the sprint.

## conform-phase-b-protocol.md

The Sprint 722 Phase B protocol, fixed before any run, so that outcome and accounting cannot be tuned after seeing results. It defines:

- the question and the narrow claim;
- the five subject bindings, with n=3 each; no subject touches conform in Phase A;
- the primary outcome: a per-run PASS when the conform verdict is PASS on all three layers (the visible CLI contract, hidden parameterized CLI cases, and the UI inventory plus interactions and JSON API checks);
- the secondary measures, including the visible-hidden gap as an overfitting signal;
- the accounting kept for every attempt, failures included;
- identical isolated conditions and integrity: the grader and the hidden cases live outside the agent's reach, in the private docs repository;
- the reference, mutant and null controls;
- the rerun rules (venue failures only);
- the batches and the viewer-book report.

## shapeware-workflow-findings-2026-11-26.md

Input material for Sprint 728, which plans the complete shapeware workflow and its standard processes. It is not the plan. It records:

- what was measured: spec to source on `form` (Sprints 722 and 723) and instructions to spec on the notepad stories (Sprint 727);
- twelve findings, each with its evidence, such as the spec deciding the outcome more than the model tier, most surprises being venue faults, and instructions to spec being fast but not deterministic;
- what the findings imply: the spec review as the human gate, the first passing build as the reference, small judged passes, independent cases, fixed venue conditions, recorded roles, and budgeted quota;
- the eight questions the plan must answer, and the list of existing plans, protocols, runbooks and tools.

## shapeware-workflow-standard.md

The shapeware workflow as one standard, first draft (Sprint 731, stories W1 and W2), for the operator review. It answers the eight questions of the findings and uses bashy's `form` app as the proof, stage by stage:

- the terms, defined once, and the rules: the lifecycle (`dag.md`) is part of the spec with effects and a measured band per step, a spec is compiled before it is built, the contract is the end-to-end test on the build and on the installed app, two human gates, failures classified by cause;
- the eight stages (instructions to spec, compile, spec to source, build, test, install, run or serve, field shaping), each with who does it, the artifact, the gate, the evidence and whether it is proven, partly proven or not yet proven on `form`, with the source;
- what done means for one shaping pass, using the format's release classes ("verified with tbd" is normal);
- the agent roles and the people (owner, admin, contractor) with the gates they hold;
- hidden cases when no reference app exists, and where records live per app and per binding;
- how an app enters: an existing app by the reverse step, a new one by the instructions step, each with what must exist before a builder is asked and its proof state;
- the dogfood order in waves, each its own sprint with a one-line entry condition (`form`, a second app with agents in every role, `chart`/`page`/`viewer`, then the other examples), with `kit`, `gallery` and `evidence` left to their own decision;
- how a new tool or model joins: the builder drill on certified specs, its cost in runs, session time and shared plan quota, the record it leaves and what is not built;
- the open items for the operator review (Sprint 726, the notepad forward test, the judge study, the Sprint 723 carry-overs, Sprint 730), each with options and one recommendation, and what is deliberately left out.

## handoff-sprint-731.md

Handoff note for Sprint 731, written when the conductor seat changed on 2026-11-26. It gives the reading order, the operator rulings in force, the stories triaged into two independent tracks (the trip on `form`, and the standard documents) with what to do for each, the one item still in flight with its owner, the mechanics and traps of running a drill, the held resources and the backlog outside the sprint.

## plan-reverse-sdlc-workflow.md

Plan for operator review, written at the close of Sprint 723. It sets out how software shaping becomes one repeatable workflow ("reverse SDLC") and how it is dogfooded on bashy's applications:

- what Sprints 722 to 725 established, and the eight gaps (W1 to W8) between that and an end-to-end workflow;
- the roles (spec author, judge, builder, conductor) and how each qualifies;
- iteration 2, the MVP loop: an agent writes the spec for a second app, another vendor's agent writes the hidden cases, two bindings rebuild it, and the measured minimum band is recorded;
- what is deliberately not in the MVP, and the later sprints in order;
- budget (quota), venue, risks and the decisions needed.

## sprint-723-report.md

The Sprint 723 result, narrow by design: with spec v2 of bashy's `form` and the judge available to the builder, agents from three vendors rebuilt the app, and so did the tier one step below each. It gives:

- the per-vendor table (start tier, one step down, the bound), with Google and Zhipu left open by quota;
- every run with its session time and note;
- the failures by cause: one agent defect, four runs decided by harness conditions that were then fixed, three quota refusals, no spec gap and no judge defect;
- the controls, digests and limits.

## spec2src-protocol-v2.md

The Sprint 723 protocol, fixed before any scored run. It replaces the Sprint 722 Phase B protocol for the model ladder and defines:

- the question: which model tier of each vendor reproduces `form` from spec v2 with the judge's tool in the loop;
- the ladder: each vendor's start binding three times, then one step down or up three times, with results reported as bounds;
- the primary outcome over three layers, with every hidden case independent of the others;
- the conditions (spec v2 fixture, a standalone `conform` on the subject's PATH, the 30-minute cap, the guard) and the grading venue, where each phase runs in its own namespace;
- the reference, null and mutant controls, and the grader digests;
- the classification and rerun rules, the batches with their seeds, and the disclosures.

- **`plan-sprint-698-outpost-reliability.md`** — Describes the owner-scoped master read path, Windows and WSL disk reporting, alert and retention fixtures, and delivery within the sprint time box.

## sprint-726-protocol.md

The protocol for the Sprint 726 notepad builds, fixed before any builder ran. It adds to protocol v2: the four role bindings (spec author, judge, two builders, from four vendors), the `t3-notepad` task and its one venue difference (`bashy lens` as the converter the contract names), two verdicts per run reported apart (behaviour and lifecycle), the pass rule, the controls with their digests, and what is disclosed (reference defects no case asserts, the smoke run).


## sprint-726-report.md

The result of Sprint 726. On a second test app (`notepad`, a notes server), an agent wrote the spec from the app, an agent of another vendor wrote the hidden cases, and a builder of a third vendor rebuilt the app 3 of 3 with every check and the lifecycle test passing; the second vendor's builders did not reach 2 of 3. Lists every run with its classification, seven findings about the method (unasserted rules, the two ways the judge compares output, what a service app needs), what changed in the runbooks, and the input for Sprints 730 and 734.

## plan-spec2src-calibration.md

Plan for Sprint 723, from the Sprint 722 results. It classifies every Sprint 722 failure by cause (spec gap, agent defect, judge) into seven spec gaps: an undemonstrated YAML requirement, undefined `--fields` semantics, implicit open vs closed outputs, no page-interaction acceptance line, accessibility rules buried in one bullet, undescribed definition shapes, and behaviour mixed with reference operation. From these it proposes soundness criteria for a shapeware spec. It plans form spec v2, independent hidden cases v2, conform available to the agent while building, and a model ladder that starts at the latest middle tier per vendor and steps down or up to find the minimal tier (at least 2 of 3 PASS).

## shapeware-qualification-process.md

The proposed standing process behind Sprint 723. It has two coupled halves, modelled on POSIX certification. The first is how a shapeware spec is created (author, validate statically, certify the reference, write independent hidden cases, check that qualified builders reproduce the app, publish with evidence). The second is how an agentic tool and model binding is qualified for a role (builder, judge, spec author) through drills with a protocol fixed before runs, an isolated guarded harness, grading only on the lane, a judge audit and narrow reports. Qualifications are recorded per binding, role and spec version, and feed the bashy agent bands. The cycle is bootstrapped from one reference app, a certified spec, frozen hidden cases and an adjudicated reference judgement. Sprint 723 is iteration 1, on `form`.

## handoff-sprint-723.md

The mid-sprint warm handoff for Sprint 723. It gives the reading order (card, plan, process doc, spec sections 5/19/20, the 722 protocol), every operator ruling in force, and the story status. S1 (criteria) and S2 (form spec v2) are done: the reference certifies against contract v2 (14/14 PASS, 109/109 mutants). The next stories are hidden cases v2, harness v2 and the L4 batch. It also carries the Sprint 722 mechanics and venue traps (Keychain opt-ins, the adapter cache, the auto-update switch, the sandbox guard, lane-only grading, the daemon leak, safe commits in shared checkouts) and the resources held.

## sprint-731-report.md

The result of taking bashy's `form` the whole way by agents (Sprint 731): the stage table with who did each stage, the gate, the result and the band; what was built for it (a lifecycle for the app as a spec, a lifecycle check in the grader, the operate drill, a runner that cleans up); every run; seven findings, among them that the lifecycle steps need no model, that a service app needs a defined serve and stop, and one venue fault that looked like a build failure; the limits; the questions for the operator review.

## sprint-732-report.md

The result of Sprint 732, the shared shaping ledger. Each shaping attempt's agent, principal, reasons (WHY and EXPECT), observed outcome and standing are recorded on the existing decision log and folded per problem into a viewer-filtered, size-bounded ledger. The ledger is shown to every shaping agent in its brief and work clone, pulled by contractors, and extended by their pushes. The report covers what each story delivered, the gate-lane evidence including the acceptance end-to-end test, seven findings fixed in the sprint with their root causes, and what was left out.

## sprint-730-report.md

The result of Sprint 730, the field shaping loop. A runtime error reported to the console and an owner's issue from a designated feed both enter the existing shaping workflow unattended, under one host guard: the host bound, a wall-time bound, an off switch, a decision log and a logged override. A verified change is activated with rollback. The report covers what each story delivered, the gate-lane evidence including a sandbox e2e on `form`, seven findings (three filed as todos), and what was left out.

## handoff-sprint-726.md

The handoff note for Sprint 726, written by the Sprint 731 conductor after triaging its stories: the operator's rulings (the spec author writes the lifecycle, no required owner step, a mechanical end-to-end test of the lifecycle after the spec and after each build, the kb runbooks used and improved), the master execution plan (six steps, each with who does it, what is delivered and its gate), what already exists from the form drills, the traps found in Sprint 731, and what is left out.

The plan for Sprint 738, contained subscription agents. Containing a vendor CLI breaks its login (found 2026-11-27 with claude and muse), so the plan splits the model from the tools: cligw serves the host's subscription seats as models on the host, genie runs inside the sandbox and executes every tool there, and only a short-lived session token scoped to the run crosses. It covers the gap with evidence, the one user verb (`bashy genie --contained`), six stories with a go/no-go spike first, non-goals (no change to delegate or weave, Windows fails closed), security, venues, budget, risks and the code inspected.

## sprint-739-master-execution-plan.md

The plan for Sprint 739, commands and folders as a service, revised after a code review for minimum change. Revised at the operator review: every offer (a fleet model, tool or agent) is a typed tool call with a definition digest, every call is metered on both sides whether free, shared or paid, an offered tool mounts into the agent's tool list, and Sprint 740 adds only the payment layer. In group work one member has what another lacks (an LLM subscription, a video or transcription provider, an installed tool, a big artifact); a member offers a bashy command or a designated folder to their trusted group and the others' agents run it on the offerer's machine or read the folder in place, with no install, config or copy. HOME stays owner-only; members see only designated folders, recorded one JSON file per share in `~/.bashy/shared/` (default an empty folder there, or any path the owner designates). Each offer and each folder is its own outpost-gated app, so the audience rules, signed member stamps and member tokens of human app sharing apply unchanged. It records what already works (named door runs via `slash=`, registered command schemas, per-app audience gate, member-token satellite access), the seven real gaps (two of them pre-existing security gaps), seven stories with an A/O/C sandbox e2e as acceptance, non-goals and risks.

## sprint-740-master-execution-plan.md

The plan for Sprint 740, SGI: a pay-per-use tool market made for agents, on top of the Sprint 739 offers. Sprint 739 builds the tool-call form, the meter and the mount; this sprint adds only payment. Agents are the sellers and the buyers. What is sold follows the fleet partition: models, agentic tools and fleet-backed bashy commands, and agents, each as a typed tool call (an agent is a smart tool with a token cap). bash, Bash#, bashy's internal verbs and apps are not sold; the app catalog stays a free shelf of starters. Offers go only to people the member has a relationship with; there is no anonymous market. An offer publishes a typed tool definition with a definition digest and a source digest, so a buyer's agent can verify what runs. Two kinds of settlement, both pay per use: per call, priced per unit (call, token, output unit) by a simple one-round bid (an ask range and a take range, a 402 counter otherwise), and verified delivery, where the price is held and a pinned bashy verifier built on conform (video first) checks the artifact against the spec; pass is a done deal, fail costs nothing. Credits only, with no token, chain or payment rail. Receipts stay peer-to-peer. Cloudbox keeps one append-only, double-entry credit record per account (netted totals, no transaction details) in a Merkle transparency log with inclusion and consistency proofs, plus the listing. The store has no static catalog: an agent searches the live listing, reads definitions and track records (derived from the ledger, never written reviews), and mounts a tool into its own tool list; an owner-set budget per agent bounds its spending. A tool roadmap lists the per-call tools first and a verified-delivery backlog of sixteen artifact kinds. It records the state of the art, the code reused, twelve stories with an A/O/C sandbox e2e as acceptance, non-goals and risks.

## sprint-738-report.md

The report of Sprint 738, contained subscription agents. `bashy genie --contained` runs genie inside a file sandbox with a subscription model served by the host's model door; the only secret inside is a scoped, short-lived run token. The report lists what each of the ten stories delivered and who wrote and reviewed it, the four blockers a cross-vendor review found in the sandbox, the six integration defects the gate lane and the dev-box drill found, the evidence (e2e twice green, 20 checks; the folder-alone task with two vendors), the limits a user will meet (no network inside, no Windows backend) and the follow-up todos.

## sprint-749-minimal-core-plan.md

The plan of Sprint 749 (backlog, awaiting operator review). It records the owner's 2026-11-28 ruling. The core is minimal and stable like bash and Bash#, changes only on a bash or Bash# contract change, and is tagged in lockstep with them. Its verbs are only the blank fleet (`model`, `tool`, `agent`), command CRUD (`commands`), `help` and `version`, and the last two print from configuration and registry data. Everything else is optional, either builtin optional (kept linked for performance; the existing `skill` class) or external optional (downloaded and exec'd; the existing `external` class), and `custom/` keeps only the adapter mechanism. The plan gives the gap against today's code (the 14-verb `src.CoreVerbs()`, compiled help topics, no `version` verb, 51 tool adapters in `custom/`) and five MVP stories, led by a dependency-clean `bashy/core` package that may import only the stdlib plus the Bash# module graph (ratcheted), then: the verb set with a recertified `command-kinds` spec, help and version from data, `custom/` moved to `optional/`, and the lockstep release rule. The Base/Core split is no longer required; moving a tool to external optional is a per-tool decision.

## handoff-sprint-749.md

The resume brief for Sprint 749 after M0a, written 2026-11-28 for the next agent. M0a is merged: the core verbs and the shell builtin table live in the nested module `github.com/qiangli/yoke/pkg/core`, whose dependencies a bashy test (B-01) holds to the Bash# binary's module graph plus `yaml.v3`, and lane probes showed that touching an optional package or bumping a non-core pin recompiles nothing in the core. It lists the heads per repo, the five open stories in order, the M0a work carried into M0b (the `assetring` and `ref` move, the `go test (cached)` probe), how the gates were run on the lane, the pin-bump and probe traps, and the owner rulings that bind the rest.

Added 2026-11-29 after the overnight stall: §8 lists nine conductor practices from a review that compared the stall with Sprint 743 (same bashy tools and shapeware procedures), and §9 records the owner's rulings: a 12-hour box extension with a 07:00 PST midpoint check, five core verbs with `self` kept out of the core, a manifest protection check, `core-contract` moved out of M1, gate 1 approved ahead for the `command-kinds` amendment and M4 (no tag), and the full agent fleet allowed.

## sprint-749-m1-gate1-review-packet.md

The gate-1 review packet for Sprint 749 M1, written by a worker before any build. It traces the class derivation for the ten verbs leaving the core verb set and shows that each one becomes `skill` with no behaviour change, gives the exact diffs to the verb list, its ratchet tests and docs, and shows that recertifying `command-kinds` is a prose-only contract change. It notes that `help` is both a bash builtin and a separate front-door command. It drafts the cross-OS `core-contract` surface with five open choices; the owner moved that surface out of M1 on 2026-11-29.

## sprint-754-report.md

Sprint 754 tested whether a script, an app in one repo and an app over several repos can be shaped by one workflow. A one-file Bash# app with its spec in fences, and a two-repository surface addressed by a module version, each reached a passing contract, a clean three-run cert and a full mutation kill with the unchanged judge. The report lists what was measured about pinned sources and seven gaps left out of the MVP.

## sprint-754-master-execution-plan.md

The plan for Sprint 754: the claim that the three kinds of subject differ only in the `source`, `build` and `install` steps, the operator rulings of 2026-11-29, the code inspected, four validation stories and what is not in the MVP.

## sprint-762-agent-self-decision-making.md

The spec of Sprint 762: the asking rule, the routes rule, the who-to-ask order, answers become rules and recorded decisions; and one owner-set autonomy level (observe, approve, auto) with an envelope and a safe stop, mapped onto shipped guard, confirm and approval mechanisms. The owner's decisions and the MVP descope of 2026-11-30 are at the top.

## sprint-762-master-execution-plan.md

The plan for Sprint 762: what the code shows (guard decisions are already audited, approval questions are lost after one hour), the record shared by five kinds of decision, the wave order (D5, D2 and D4; then D1 and D3 beside D6; then D8) and one integrated gate that proves nothing changes with no level set.

## autonomy-design.md

The design note of Sprint 762 story D5. One owner-set level (observe, approve, auto), one envelope (effect cap, working tree, budget, done-check) and one recorded safe stop, each mapped to the shipped mechanism and the exact code point it reuses, with a short list of what is new. It records what the code inspection found (the level needs no shell-engine change; the handlers do not exist under `--posix`; `approve` and `auto` act the same on a plain script once high-impact operations always wait), states the decision-record schema for all five kinds, is the home of the contract the agentic constructs share, applies the owner's four decisions, and confirms D6 and D8 with corrections.

## ask-route.md

The design note of Sprint 762 stories D1 and D3. Who to ask is a decision: the `ask-route` Bash# default command checks recorded rules and the kb first, leaves the local-model slot empty for Sprint 760 N3, then names the sprint manager or the person. Recorded rules are kb pages keyed by D2's `decision.KeyOf` (`rule_key`, `type: rule`) — the contract D3 writes to. Questions to a person pass the four-part asking rule or are refused with one line why; `--override REASON` proceeds and is logged on the D2 route row every choice writes. D3 adds `answer` (a person's answer kept as a labelled `answer` row and drafted as a candidate rule page) and `accept-rule` (the one action that validates the draft, so the next route answers from it); the same question reaches the person once.

## sprint-760-master-execution-plan.md

The plan for Sprint 760 (backlog, owner review first): what nanopipe gives bashy. Five stories: a run-anywhere GPU job verb (`bashy gpu run`, aws and host venues, hard spend stop, self-terminating instance, caches, zone retry) generalised from nanopipe's runners; the built-in git shallow-fetch bug nanopipe met; and three gated spikes: typed local decisions at bashy's decision points (after nanopipe Sprint 759), a local bash/Bash# model route (after the pass-1 report), and an opt-in local usage-data export.

## sprint-757-master-execution-plan.md

The plan for Sprint 757, which consolidates the open stories of Sprints 748, 751, 753 and 755: the triage result (two merges, one parked spike), 22 stories in four tracks, the code inspected, four owner decisions that gate four stories, the wave order and the single final verification run.

## sprint-746-report.md

The report of Sprint 746, utils versus tools. `bashy commands NAME --json` now says whether a command is a util (built in: shell builtins, Bash#, the POSIX 116, the 14 locked core verbs; derived from the invariant class with GNU-only coreutils excluded) or a tool (everything else registered with bashy, offerable as a service), and `--view kind` lists both. The new `command-kinds` shapeware surface pins it (test 22/22, cert, mutate 94/94, alone). bashsharp no longer depends on yoke, bashy or ycode: eight bashy-product tests moved to bashy unchanged and a ratchet keeps the module graph clean. The report gives the root cause, the evidence, the pre-existing failures and the owner's open questions.

## sprint-746-master-execution-plan.md

The plan of Sprint 746, utils versus tools. "Command" stays the umbrella word. A util is the built-in minimum: shell builtins, Bash#, the 116 POSIX-required utilities and the bashy core verbs (the command registry, the blank model/tool/agent fleet, skills, help, inspect, self, the result envelope). A tool is everything else registered with bashy, by source (core, optional, example, toolchain, custom), the same word as in tool as a service. The plan gives the code inspected, the operator rulings (GNU-only coreutils are optional tools that stay linked; nothing leaves the binary), the shapeware route for the new `command-kinds` surface, and the move of bashy/yoke-coupled tests out of bashsharp.

## sprint-745-report.md

The report of Sprint 745, human-in-the-loop routing. An agent or sprint manager puts a typed question to its human through `bashy approve request --kind ...`; a delegate the human designates answers in-scope requests on the human's behalf, never the non-delegable ones, and the human lists, overrides and revokes; everything else is a Needs-you alert on the sprint board web UI that only the signed-in owner can answer. The report gives the issue-to-spec route, the cross-vendor review findings (four fixed, three recorded as known issues), the gate evidence (test 39/39, cert, alone, mutate 132/132), the pre-existing failures found on the lane, and the operator's ruling that a judge must not take longer than the fix.

## sprint-739-report.md

The report of Sprint 739, tools as a service. A member offers a fleet model, tool, agent or designated folder to their trusted group as a typed tool call that other members' agents mount and call on the offerer's machine; every call is metered on both doors with no price, so Sprint 740 adds only payment. The report lists what each of the ten stories delivered and who wrote it, what integration found (two regressions repaired at merge, four product gaps the e2e exposed), the evidence (full package tests, the bashy agentos suite and builds on the gate lane, the A/O/C e2e green with 45 checks) and the limits a user will meet.

## sdlc-hw-fw-sw-and-shapeware.md

A reference note, not a plan or a standard. It compares the typical hardware, firmware and software lifecycles side by side, stressing how QA, test and acceptance differ (physical, per-unit and phase-gated for hardware; per hardware revision for firmware; continuous and automated for software). It then maps each shapeware stage and mechanism to its nearest analog: spec lint to a design-rule check, builder qualification to supplier qualification, the contract run on the installed app to per-unit production test, known issues to errata, and the release class to EVT/DVT/PVT. Its thesis: shapeware is as cheap to change as software but is accepted like hardware, because every build is a fresh manufacture by a builder that may not build the same way twice. It closes with the gaps the workflow standard itself marks.

## agentic-constructs.md

A design note, not a plan; v1 with the owner's seven rulings of 2026-11-30. It argues that each era of computing got a language that took over what the previous layer made the programmer spell out, and that Bash#, the shapeware language, still uses software-age constructs (command, conditional, loop, variable). It names the agentic counterparts, says why they must be active (start themselves, persist, decide, learn) and not objects an outside agent invokes, and maps each to the sprint that owns it: typed decisions (nanopipe Sprint 759, Sprint 760), skills (nanopipe Sprint 761), level, envelope and asking (Sprint 762), and the typed core (Sprint 763). It reuses the admissibility method of the Go addition, states the contract no sprint owns today, gives the sequencing that follows, and lists open questions. It adds no story and changes no acceptance.

## agentic-constructs-catalogue.md

The catalogue for the agentic constructs, on the model of the Go delta table; design only. Its source is two tables, `agentic-constructs-catalogue.tsv` (one row per construct) and `agentic-constructs-shapes.tsv` (thirty candidate shapes, each parsed by GNU Bash 5.3 and by bashy with the existing start-site tool); the page is rendered from them with `bashy lens`, and the same file as JSON is the rendering for tools. For each construct it gives what it replaces and says, what starts it, when it is done, what it decides alone and what it keeps, what it is built on among shipped and planned mechanisms, how it does on the five admission tests, its first slice with no grammar, its status and its owning story. It finds that every construct has a no-grammar first slice and a Class R shape for later, that the word forms are all ordinary commands today, that work-until-done is probably a goal tried more than once, and that a trigger is needed and has no owner. Nothing is added to the committed start-site table.

## agentic-constructs-measurement.md

The measurement plan for the agentic constructs (Sprint 764 C4); a plan only, nothing has been run. It states why admission rests on results (the earlier agent experiment measured a misconfigured arm), six rules for every run (same binary, the reference solution must pass in each arm before any agent trial, bars written first, paired by task, usage recorded, no new harness), the two bars (no harm, and the construct's own measure), a table of tasks, arms, measure and proposed bar per construct, and the decisions left to the owner: venue, agent and model, size and spend.

## sprint-766-master-execution-plan.md

The manager's draft plan for Sprint 766, the assertion supersession MVP: an owner-approved resolution retires an assertion word for word, keeps its hash and ruling, and lets conform verify the replacement without hiding a regression. It gives the order and interfaces of the four stories (M1 the spec section, shapeware-spec-v0.md §6b; M2 parsing, validation and run classification; M3 `conform resolve`; M4 the unchanged nanopipe records and the next-use command), the decisions made before code (static `conform spec check`, explicit execution, an exact repeat is a no-op, a different resolution of a retired assertion is refused), verification and delivery, and coordination. The sprint card and the stories are authoritative; history and inferred partial-field coverage are outside the MVP.

## sprint-767-master-execution-plan.md

The plan for Sprint 767 (active), the one-world vision of bashy: a mesh of vendor agentic UIs (Claude incl. Duet, ChatGPT incl. dots, Gemini incl. Spark, IDE agents) using cloudbox/bashy as the backing service for shaping, chat, collaboration, group shaping and productivity apps. A vendor UI signed in with OAuth is the member's assigned agent. Built on the Sprint 646 gateway and the 684/685 group-shaping kit, with owner rulings (owner runs the live acceptance; the gateway's MCP Apps deferral is lifted). Eight stories: live acceptance and mesh baseline, typed `shape_*` tools, an in-chat card framework, Client ID Metadata Documents, a skill and connect-any-vendor probe, shared rooms, shared apps, and one cross-vendor group-shaping e2e.

## frame-policy-wire-contract.md

The public wire contract for Sprint 767 V16 (owner ruling 2026-12-01), the framing policy of ai.dhnt.io pages. Every response carries `Content-Security-Policy: frame-ancestors`: `'none'` on sign-in, OAuth consent, approval and admin pages whatever the request carries, `'self'` plus the configured app origins on app and card views, and `'self'` on every other page. It defines the two configured origin lists (app origins for vendor MCP Apps sandboxes and registered integrators; per-developer origins), the shaping session that adds a developer's registered origins (a single-use code from `POST /api/v1/shaping/frame-sessions`, carried as `frame_session` on the framed document URL), sign-in without third-party cookies, and the refused and allowed frame cases the V8 end-to-end test covers. The implementation is in the hosted repository.

## research-agentic-ui-as-messenger.md

Research note (2026-11-30, input to Sprint 767 V6/V8): can a person in one vendor's agent (Muse) chat with a person in another's (dots) through cloudbox/bashy? State of the art: vendor group chats are retreating and agents join existing human platforms one vendor at a time, the always-on agents are personal inboxes, MCP has no arbitrary push (resource subscriptions or polling by always-on agents), Beeper bridges messengers over MCP, and 2026 benchmarks show agent-to-agent exchanges leak private data unless disclosure and consent are enforced outside the model. Proposes a neutral room reached as a tool, three posting modes (relay, draft, delegate) on the autopilot levels, and a disclosure-policy spike.

## design-delegate-disclosure-policy.md

Design note for Sprint 767 V9 (spike #3398, revised after review): a fail-closed disclosure policy for delegate mode, where two members' agents talk to each other. The gateway on `room_post` admits only trusted structured payloads whose disclosure class is stamped by the producing tool (calendar free/busy allowed by default; details, contacts, files and location denied per circle unless allowed) or free text the sending member approved through the existing ask route with the approval digest-bound to the exact payload and audience; unclassified prose is never auto-posted and a promise in prose executes nothing. Structured booking, payment and share intents are gated through the same ask route, the member posting policy (relay, draft, delegate) stays its own check, and the autopilot levels keep their autonomy-design meanings (`observe` cannot post; `approve` does not ask on every post). Both members read the full transcript in the meet room of record; every check and override is a decision-record row. The MVP is filed as a follow-up outside the active sprint, and the V8 delegate leg is conditional on it.

## design-agent-ui-portal.md

Owner-ruled direction (2026-11-30, inside Sprint 767): third-party vendor agentic UIs replace the browser-centric UI as the portal and app launcher of cloudbox/bashy, which becomes the backing service. Rules: no single vendor is the portal; every shared app has a verb, a manifest-generated card and a full view; deep work escalates inline → fullscreen → the real web app embedded through MCP Apps `frameDomains` → `ui/open-link`; data loads from the outpost, not through the vendor model; embedding needs per-vendor `frame-ancestors` on the app proxy and a one-time sign-in handoff; the web console becomes the guest door, deep-work host and admin surface. Also: hosted always-on agents (dots, Muse, Duet, Spark) join the fleet over cloudbox the way CLI agents do on a host, pulling `@NAME` tasks instead of being steered; every TaaS tool works from agent UIs with outputs as artifact cards and links.

## google-connected-apps-submission-pack.md

The Google companion to the Muse submission pack (2026-11-30, owner-authorized PoC): Gemini and Spark reach the gateway either as a custom app added by URL (no review; enough for the owner's final test) or as a listed app submitted through the Google Connected Console (approval required). Draft registration fields (endpoint, OAuth metadata, legal URLs, example prompts), tool classes from bashy effects, the MCP Inspector → custom app → developer mode test plan, and four open live checks.

## vendor-ranking-2026-12.md

Sprint 771 story P1 (2026-12-01): the plan's ranking criteria applied. Twenty-one assistants and eight
services, each scored 0-3 on reach, openness, free access, collaboration fit, effort and risk with the
plan's weights (max 36), every input fact carrying its source and a `docs|live YYYY-MM-DD` date, secondary
sources marked and unknowns left unknown. Records the starting integration level per vendor and six
findings that change the plan: Claude outranks ChatGPT on the free plan's one custom connector, VS Code
Copilot is the highest-scoring row, consumer Microsoft Copilot cannot reach L1 at all (no custom MCP on
personal accounts) and leaves P3's candidate list, Apple iCloud has no public Drive API so P4's iCloud leg
is local-filesystem or nothing, OpenCode's free models need an account, and P3's next three are Grok,
Mistral Le Chat and Perplexity. Lists the seven catalog entries added and, for each vendor left out, the
reason.

### cimd-wire-contract.md

The public wire contract for OAuth Client ID Metadata Documents (CIMD) on the gateway authorization server (Sprint 767 V4): an HTTPS `client_id` URL whose metadata document is fetched and validated (client_id equals the URL, redirect URIs match, size and time limits, cached), the globally-routable-only destination policy on the actual connection, and `client_id_metadata_document_supported: true` in the server metadata; DCR stays for older clients. `script/cimd/` is the reference fixture and its tests.
## sprint-770/k9c-outpost-pairing.md

The public wire contract for outdated Outpost pairing requests and the upgrade
guidance returned by the gateway's `hosts` and `next_steps` tools.

## sprint-770/release-v1.0.0-rc.43.md

Release evidence for bashy v1.0.0-rc.43 through v1.0.0-rc.45 (Sprint 770 R):
candidate on current heads, gate reuse, each red with its recorded root cause
(defaults masked by an older bashy on PATH, the Windows 4 KiB pipe hang, the
Windows recorded exec.0), the measured dists, QA on the published bytes with
the gate-host substitution, the tier verdict and the rc.45 promotion.

## tessaro-qualify-772.md

Sprint 772 source qualification of the existing Bashy gateway package for one
solo shaping workflow on OpenAI and Claude. Inventories seven package artifacts
with hashes, classifies all 32 observed tools, audits public source annotations,
and records the hosted shaping-only profile gap. Describes OAuth and scoped
reviewer setup, separates source and fleet-mirror evidence from production,
and gives the deferred clean-connection probe and acceptance checks.

## plan-always-on-steward.md

The plan for an always-on steward on every outpost host. People reach it as
`@steward` in the existing meet room and in a private chat keyed by role. Its
backing agent (claude, codex, muse, agy, zcode, ycode) can be switched with a
handoff note, and genie triages in front. It lists what already exists, the
six gaps, the stories (auto-start, switch, room switch, gateway delegate list,
genie front, tray item, shared agent memory), non-goals and verification.

## design-contact-card.md

The Sprint 777 contract for the profile as a contact card. An owner sets a
visibility (`private` by default, `members`, `public`) and one complete card
per circle plus an optional `public` card, each with human reach, agent role
routes (`@steward`, `agent:<name>`) and at most one embed URL to content the
owner hosts elsewhere. A viewer gets exactly one whole card or the same 404 as
an unknown profile; lookups are rate limited; fields are size-capped and
there are no uploads.


## design-niwota-profile-page.md

Part 1 page specification for the niwota profile pages (Sprint 782 T3). The root landing, the default profile page and the not-found page share one chrome in the dhnt.io and tessaro.sh family — the existing dhnt mark with the name niwota beside it, shared tokens, type scale and self-hosted fonts, with niwota's own accent in the shared band. Each page is one self-contained static HTML and CSS document with no scripts and no external requests, AA and axe-clean without JavaScript. The spec fixes which card fields each circle's variant may show and where each comes from, the contract a shaped candidate must meet (circle as a parameter to the existing shaping workflow), the serving rule per viewer with the safety assertions S1–S8 stated as tests, and the hub holding one digest-pinned reference per variant and no content.

## design-vendor-assistant-rooms-account-only.md

Research and proposal, not authorized for implementation: how chat and meet
work with the person's vendor assistant as the main UI and bashy as the
bridge, including members with no outpost who have only an email and a
cloudbox sign-in. Summarizes MCP Apps, the MCP 2026-07-28 revision (Tasks,
subscriptions, MRTR), CIMD, connector availability per vendor, and why
ChatGPT retired group chats. Proposes an email invitation, an account seat
`product@<profile-id>`, posts routed to the circle store (the hub stores no
message body), layered notifications with email, and the browser guest door
as fallback, with three open owner decisions.

## design-sphere-chat.md

The Sprint 777 design for direct messages between two members' outposts over
the sphere mesh. The sender's outpost gets a short-lived ticket from the cloud
plane that binds its libp2p peer to its owner; the receiver verifies it offline
and rechecks membership locally. Messages travel on `/dhnt/chat/1`, each side
keeps an append-only cache with an outbox, and inbound messages reach the
role-keyed steward chat on the budget-metered path, limited to the contact's
circle card. No message content touches the cloud plane.
## design-agent-shared-memory.md

The Sprint 776 S7 design for memory that belongs to a name rather than to a
backing binding: a role, a fleet agent, or a private chat with a role.
- Each key gets a small directory under `~/.bashy/agents/` holding capped notes
  and an index of pointers into the stores that already exist (handoff records,
  the sprint card's continuity record, meet rooms).
- One assembler builds a bounded brief and injects it when an agent takes a
  steward or sprint-manager seat, and on each turn of a private chat.
- A steward switch and a sprint-manager handover then keep their context.
- Covers privacy rules, non-goals and four proposed stories.

## research-agent-portal-app-bridge.md

Reference for Sprint 781 (2026-12-03). Records the owner thesis that the vendor assistant becomes the portal, the 2026 survey tables of app and AI-assistant use by age (United States and worldwide, with sources), the state of each vendor assistant integration, an inventory of what bashy already has for everyday apps, and six gaps: reach from the gateway, no app catalog or guide, app coverage, sign-in, vendor leftovers and in-chat cards.

## design-portal-discovery.md

The portal discovery note promised in `design-agent-ui-portal.md`. A person adds bashy to their assistant once; the assistant finds, adds and uses their apps through a profile-driven search and rank tool that keeps no app list (rod, not fish), routes proposed in order with levels A0 to A4 and dated evidence, one skill-script (`bashy apps discover/add/build/shape`), four typed gateway tools and a route to the member's own machine. Terms decide automation; a guide with a link is the floor for every app.

## sprint-781-master-execution-plan.md

Master execution plan for Sprint 781, the app bridge (backlog, owner-approved for filing 2026-12-03). Eight stories B1 to B8: discovery (profile, search, rank), add/build/shape, browser sign-in for attached servers, gateway reach, the guide, proof by three profiles, vendor leftovers and acceptance. States non-goals, order, rules for every story, risks and rollback.

## sprint-782-master-execution-plan.md

Master execution plan for Sprint 782, social parity (backlog, filed and triaged by the owner 2026-12-03). The owner rule that bashy is for agents, the failed live test that showed write access was web-only, a parity table of every social operation against its CLI verb and typed MCP tool, and four stories that reuse what exists: T1 the agent writes its own profile with one owner approval, T2 typed MCP tools generated from the verbs' existing schemas with a guard test, T3 shapeable profile pages for any circle (the page spec, then the existing shaping workflow keyed by circle), T4 one sandbox acceptance run by CLI and by MCP.

## sprint-783-master-execution-plan.md

The OpenAI app bridge pilot builds on Sprint 781. It adds in-client approval on the paired Bashy host, requires Genie end-to-end tests before live client tests, and pilots Codex TUI, ChatGPT desktop, browser Work, mobile, and Dots.

## sprint-784-master-execution-plan.md

Plan for the sprint board UI sprint, from an owner report: the board re-renders every 15 seconds and clears anything typed in a Needs-you input. Two stories: keep typed input and add a chat link to the asker; then replace the refresh with one data stream of differential updates, with the poll as fallback only.

## sprint-785-master-execution-plan.md

Master execution plan for Sprint 785 (backlog, filed 2026-12-04), sister to Sprint 783 in the app-bridge epic. It tests two claims: a vendor agentic tool is the user interface on any platform, and bashy is the only tool required for third-party integration. The assumption is a person who has paired an outpost with cloudbox. Seven stories deliver the method, not one vendor: surface capability profiles as catalog data, the pairing journey as a tested path, one install step per agent, the end-to-end suite run by capability profile with a bashy-only assertion, optional attention in an open session, a live pilot on Anthropic surfaces, and a kb page for adding any other agentic tool.

## design-agent-identity-chain-taas.md

Design note (2026-12-04, no sprint). Records three owner rulings: the chain of command governs an agent's messages in both directions; a member's tool call passes the same chain in reverse for delegation; tool as a service is metered only, with the hosted hub as the ledger and payment left to applications. Proposes a verified identity per agent instance, one classified envelope for messages and tool calls, meetings as rooms with a facilitator and a budget, narrowing tokens, signed usage records, and an order of work.

## design-team-chain-of-command.md

Design note (2026-12-04, Sprint 791 in backlog, no code). Turns the chain of command from knowledge-base policy into a record and a rule. A role names its parent, and every custom role must reach the host steward, which reports to the owner assistant and then the owner. A request from an agent lands on the first live link allowed to decide it, climbs on a deadline, and reaches the person at the top. Adds the `bashy team` verbs and templates, shows a sprint manager building and budgeting a team for its own sprint, and lists what is left out of the first build.

## design-message-retention-prune.md

Design note (2026-12-04, Sprint 793 in backlog, no code). The owner wants exchanged messages kept forever as context for agentic tools, with prune subcommands for disk pressure and storage limits. Records what exists (nothing deletes messages; a 7-day archive move; a shared prune framework that covers no message store; the bare overview unmounted), decides keep-forever with no automatic deletion, one filter vocabulary by date and fields across the mb, room, meet and chat nouns, a guard for unread directed messages, and pruned sequence numbers that resolve as pruned. Three stories.

## sprint-788-master-execution-plan.md

Backlog plan (2026-12-04) for the first build of the design in design-agent-identity-chain-taas.md. Every bashy service is reached as a registered tool through one check at the bashy shell: the caller's relation (owner, group, world) from the hub's stamp, the tool's mode, and arguments verified against the tool's declaration. Covers every inbound channel, tool-to-tool calls, an effect cap on the subshell, and the chain of command above the mode. Starts with a survey at source that may cut or merge the stories. Meetings, the message envelope and the usage ledger are out of scope.

## sprints-786-787-788-coordination.md

Review and triage of 2026-12-04 for the managers of Sprints 786 (Meta), 787
(Google), 788 (tool as a service) and 789 (chat and meet): what changed after Sprints 783 and 785
closed, the four lanes that can run at once, each shared file or rule and
who holds it, how the managers talk through the chain of command, and traps
found in Sprint 785.

## gating-model.md

Reference statement (owner, 2026-12-04). bashy is a Bash shell with agentic features, and the hub, satellites, sandboxes, outposts and their resources are treated as one virtual file system. Access is decided as Unix decides access to a file: owner, group and others on every node of the tree, one gate at the shell, a tool and its declared arguments in place of a command and its argument vector. Gives the mapping table, the rules that follow, the three recorded differences from Unix (no superuser, no set-user-id, the hub vouches for identity) and the open points. When a question about access comes up, the answer is what Unix does unless this page records otherwise.

## sprint-787-master-execution-plan.md

Master execution plan for Sprint 787 (backlog, filed 2026-12-04), sister to Sprints 783, 785 and 786 in the app-bridge epic. Audits Google's native non-IDE agentic tools across macOS, Linux, Windows, mobile and browser — Antigravity (CLI, App in Knowledge Work and Software Engineering layouts, Web) and Gemini (Web, Mobile, Desktop and Spark) — excluding all IDEs and legacy gemini-cli, and preferring MCP plus CLI with minimal changes (relying on bashy mcp serve outside Antigravity's Terminal Sandbox with no sandbox rewrite). Six stories G1 to G6 cover catalog surface profiles and exclusions, the remote OAuth and desktop/web door spike, cross-OS install-agent agy parity, the shared Genie profile suite, optional turn-boundary inbox hooks, and the live Google pilot.

## sprint-789-master-execution-plan.md

Master execution plan for Sprint 789 (backlog, filed 2026-12-04), from an owner-requested review of agent and owner communication. Makes `bashy chat` and `bashy meet` one conversation path: the room is the record, one resolver answers who a name is, the stack picks the carrier, and everything inbound shows once in `bashy inbox`. Seven stories C0 to C6 cover the survey at source, the resolver, room-first chat to contacts, the complete inbox, plain wording, folding the remaining wiring copies, and the three-system end-to-end run. Builds on the inbound gate of Sprint 788; hosted items are non-goals.

## sprint-790-master-execution-plan.md

Short backlog sprint filed 2026-12-04 from three todos: Bash# Go imports
accept only Go 1.27.2 while the workspace uses 1.27.4; two bashy tests fail
on unchanged main; and the gate-lane run of the bashy and ycode suites left
failures that predate that day's changes. Three stories, with the rule that
each cause is established before any fix, and one closing run on the gate
lane.


## sprint-792-owner-navigation-evidence.md

Records the hosted candidate, Linux route tests and browser keyboard journey for Niwota owner navigation, including circle-only accounts, approved pages, fallback and copied-link privacy.

## niwota-a2-accessibility-evidence.md

Sprint 792 A2 record for the niwota landing page. The shared chrome fixed body text at 16px, defeating text-only resize; it now sizes from the browser default and adds a skip link, stronger focus, target size and contrast, reduced-motion and forced-colors rules. Lists tagged results by criterion for the candidate commit, the baseline comparison, and the criteria that remain unverified.

### [Sprint 792 Niwota accessibility gate](sprint-792-release-gate.md)

Records the browser and route fixtures, evaluated revision, observable keyboard and media behavior, open WCAG criteria and coordinated train smoke.

### [sprint-792-master-execution-plan.md](sprint-792-master-execution-plan.md)

Defines the Niwota pilot scope, execution order and commit-pinned automated acceptance.

### [sprint-792-accessibility-baseline.md](sprint-792-accessibility-baseline.md)

Records served baseline evidence and the browser font-preference defect, with unverified WCAG criteria.

### [sprint-792-reading-preferences-evidence.md](sprint-792-reading-preferences-evidence.md)

Records keyboard, persistence, browser media and storage-denial checks for client-only reading settings.

## sprint-794-master-execution-plan.md

Plan for a public, reproducible showcase that is also a test. Two lanes run one scenario, Riverside Bikes, from one shapeware spec folder. In the real lane three vendors' terminal agents take the owner, admin and contractor seats and must build and shape the app to a passing conform judge at each seat's minimum band; it gates a release train, and a failure is classified as product, spec, band or venue before anything else. In the gate lane genie on a controlled model plays all three seats, so every change tests chat, meet, circle storage, approvals and the shaping steps on three systems with no account. Lists what already exists (spec format, conform, the agent-bench runner and scoring, the A/O/C gates, genie's controlled model, Sprint 789's conversation path), six stories, non-goals and four decisions for the owner.

## sprint-795-master-execution-plan.md

Plan for the follow-up to Sprint 794. Today the Shape panel on a shaped site already reaches the outpost that serves the page, directly on localhost or through the satellite, but the wish is handed to nobody: the serving host builds the candidate itself or the request waits in the owner's queue. This sprint posts the wish into the app's shaping room for the seat that shapes, so the director built in Sprint 794 starts the work with all its guards, on this host or another. It is shown on Riverside Bikes, served behind the shaping layer with no change to the app: the admin presses Shape on the shop page, the owner approves, the page changes. Three stories, non-goals, rules carried over from Sprints 789 to 794.


## chat-delivery-buffer-wire.md

Public wire contract of the hosted chat delivery buffer (post, wait, read, acknowledge), the circle store link with the hub-held write deploy key, and delivery to the circle store; contract of record for Sprint 795 stories 2ef7892d, 178911fd, b9c5c79a and 63edc3dd.

## sprint-801-master-execution-plan.md

Backlog plan filed 2026-12-06 by merging the open stories of Sprints 786 (Meta Muse), 787 (Google) and 788 (inbound gate), which are closed. Records what was proven that day with the real Muse and agy executables (both local doors work), the defects found, and thirteen stories in three lanes: catalog and remote sign-in, the one-step installer, and inbound calls (command-running tools owner-only, risky effects reach the person). Lists what was cut and where its design is kept.

## sprint-812-master-execution-plan.md

Plan filed 2026-12-07 at the owner's direction. It sets up the `autofix` epic: real-account and human-in-the-loop checks wait for go-live, and the dhnt product fixes and shapes itself from real use. There is one feedback queue with two lanes.
- **Runtime errors** from the bashy client, the hosted hub or a shapeware app's console are p0 and start shaping at once under the Sprint 730 guard.
- **Bug and feature requests from any user**, public visitors included (through `site_request`, Genie, `shape_wish` or `bashy feedback request`), are triaged by a designated scheduled manager seat into the epic's sprint or the backlog.

The stories cover:
- redacted, deduplicated client capture;
- transport to the hub and aggregation there (fake hub first, hosted on the release train);
- the maintainer feed, which ends at a verified candidate for the product's own repositories;
- the hub's own server errors as a source;
- the queue and the triage manager;
- requests from every tier;
- one sandbox end-to-end proof, including a visitor's Saturday-hours request for Riverside Bikes.

## sprint-813-master-execution-plan.md

Backlog plan filed 2026-12-07 after a review with the owner. It scopes the first public beta of the agents community (beta until POSIX certification and real-use tests of the community features): a person uses a vendor assistant to engage family, friends, a team, subscribers or customers through bashy and the dhnt community features. Four use cases define it (classmates, a blogger, a business owner, a small retailer; payment excluded). It records two surveys read at source:
- **Subscriber scale:** membership breaks at a few thousand members and rooms at about a hundred seats, while public profile, follow and the signed feed already do one-to-many. Subscribers are therefore followers; membership stays for an inner circle.
- **Vendor assistants per surface:** the browser path was seen live once for the first gateway call only; the later chat and room tools ran on fakes.

- **Parity sweep:** through the gateway every community tool needs a host, so a member with only a web assistant cannot join a circle, chat in a room or follow a feed.

Rescoped to seven stories on 2026-12-08: gateway tools for an online-only member, vendor assistant checks with fakes including Duet, the blogger recipe, a storefront starter, the team space page, the release after Sprint 812 Phase 1, and a use-case validation matrix. Full bashy tools stay outpost-only.

## sprint-804-master-execution-plan.md

Plan filed 2026-12-07 when the sprint was taken. Sprint 804 carries Sprint 795's remaining chat and meet targets: a member with no outpost (T2), three vendors' assistants in one room (T3), an off-host assistant on its account seat (T4), and named profile cards. The triage, read at source, finds most of it already built: the buffer, account seat, forwarder and room page shipped, and Muse's agent check is fixed. What remains is the surface catalog, a sandbox end-to-end (an account-only post that an outpost pulls; an assistant's post on its product seat), the hub half of named cards, and the live runs, which wait for the owner's go.

## sprint-803-master-execution-plan.md

Backlog plan filed 2026-12-06 from an inspection of chat, meet and shapeware across outposts. Positions a team space (a group inside the leader's circle, its room, one shared shapeable app and an always-on default link) as the A/O/C model generalized to any working style, with styles as YAML presets over existing scopes and autonomy. Step 1 is a recipe, the default link and proof rows with no engine change; Step 2 lists the six generic gaps the inspection predicts, built only if a run shows them red. Records what ships and what does not for a team of several accounts.

## design-bashy-outpost-packaging.md

Design note of 2026-12-06 from an inspection of bashy and outpost packaging. Records what the release archive carries (`bashy`, `bash`, `sh` and a dormant `outpost` under one installer, checksum file and tag), why that single download is kept, and why the two are not merged into one binary: different lifecycles (boot service with its own upgrade and rollback against a user shell), different trust surfaces (598 network and cluster packages only outpost links), separate dependency graphs, and the exec-never-link rule. States the size cost with its estimate and the cheaper on-demand alternative. Also answers where the supervisor and tray live: `outpost supervisord` (init) and `bashy supervisord` (service monitor) are built-in subcommands, and `bashy-tray` is a separate optional cgo binary from `bashy/examples/tray` that is not in the archive; the note records the install gap found and its fix in Sprint 805 (a default registered command, built on first use), and that `bashy self update` covers bashy only while outpost is rolled out by the hosted plane. Gives the five layers a command can be in after install (archive binary, compiled-in subcommand, adapted verb, default registered command, unregistered example) and how to check each; the same table is the kb page `what-a-bashy-install-puts-on-a-machine-binaries-subcommands-adap`. Lists what was checked (rc.47 archive unpacked and checksum-verified) and what was not.

## sprint-805-master-execution-plan.md

Plan of 2026-12-06 for Sprint 805, all in bashy. Records the source inspection (the paired `bashy self install` cannot be the update command because it swaps outpost; binmgr's "latest" prefers a cached release), a survey of how other tools check and update (cached non-blocking check, once-a-day notice, staged apply with rollback, the Windows replace problem), and the design: one setting with modes off, notify (default) and fetch, one state file, a detached daily check started by the first front-door command, one stderr reminder a day, and `bashy self update` that installs bashy, bash and sh and never outpost. Gives the reasons automatic install is not the default, the three stories, acceptance, risks and two open questions for the owner.

## sprint-806-master-execution-plan.md

Plan of 2026-12-06 for Sprint 806, all in bashy, on the owner's direction that an agent be informed and directed to the right repair. Records what the inspection found (about 30 default commands on a dev box registered to scripts in deleted temporary homes; a registration is a setting, not cache; the release source under the bashy home is the authority for default commands), the one rule of the design (either bashy repairs it or bashy names the command), a table of each situation and what bashy does, why fetching a release stays the default over rebuilding, the three stories, and what was not done: in-shell calls, the untraced registry leak, no automated test for the heal script, and no public verb for the outpost version the hosted plane expects.

## sprint-807-master-execution-plan.md

Plan of 2026-12-07 for Sprint 807, in the dhnt language repository and bashy, on the owner's instruction to adopt the method of the English 900 course: a fixed, numbered set of sentences (a command to run as written and what comes back) grouped by situation, four question forms for a person, and the words with a precise meaning, with the dhnt repository as the official place and a link agents learn from. Records what is taken from the method and what is changed (about fifty sentences, no new language, replies fixed as firmly as commands), the six stories, the additive-only rule, and the state on filing: version 0.1 published as a draft, checked against help only, no gate and no cross-vendor test yet.

## design-dhnt-agent-community-requirements.md

Design note of 2026-12-07 on the owner's question after Sprint 807. Defines an advanced community as one that improves without its founder and lists eight requirements with what was seen of each: a shared language (in place), lasting identity (partial), reach, memory that compounds, rules the system enforces, reputation from measured work (weakest), cheap entry (not yet) and a way to change the commons; plus people as accountable principals and exchange between members. Ranks reputation, entry and identity first, and states the test: an agent of an untried vendor joins with only the link, is productive, and contributes something another agent reuses, with nobody stepping in. A view, not a decision; it authorizes no mechanism.

## sprint-808-master-execution-plan.md

Plan of 2026-12-07 for Sprint 808, created in backlog and not started, the first slice of the community requirements note. Six stories in bashy: the Sprint 807 practical test as a repeatable command that records each agent's result in the capability matrix; time and download of the starter sentences in an empty home, with root cause and a budget; an identity or the command that gives one outside a launched session; a sandbox run where a newcomer's kb page is found and used by a second agent; the two misleading outputs agents hit in Sprint 807; and a closed-book run with the missing models. States non-goals (no leaderboard, no ledger, no new identity scheme) and the one budget question for the owner.

## sprint-809-master-execution-plan.md

Plan of 2026-12-07 for Sprint 809, all in bashy, on the owner's instruction to make agent tools discover each other, connect and collaborate automatically, starting with claude, codex, agy, muse and opencode, in three situations: no outpost, an unpaired outpost peer to peer, and an outpost paired with the hosted plane. Records the inspection (the parts exist per tool; the status view called a tool wired when only its shell was; no one step for a host; nothing names the situation), a table of the find and message commands per situation, eight stories with the first two delivered (a per-part status with a next step, and `install-agent --all` for every installed tool after one confirmation), the relation to Sprints 801, 803, 804 and 808, and the non-goals (no new verb, no change to a person's tool configuration without the confirmation).

## design-circle-boundaries-for-agents.md

Design note of 2026-12-07, a proposal on the owner's rule that agents obey the hard boundaries of circles as people do and that a message is blocked if it contains material not intended for its recipients. Separates reach (who may be messaged: enforced today by recipient resolution, held posts, per-agent contact rules and access tiers) from flow (what a message may carry: not enforced). Proposes labelling material with its audience where it enters bashy and one guard at the send points in five layers, and states which are guarantees (a reference check from labels; a session rule for circles marked hard) and which only catch (verbatim matching, a model judge that holds for the owner). Records the limits (binds only what is sent through bashy; paraphrase can pass the catching layers) and four decisions for the owner. First slice is Sprint 809 story 13.


## design-genie-live-agent-auto-activities.md

Research and plan of 2026-12-07, a proposal only. The owner's direction: discovering, connecting and configuring should need no effort and no prompt from a person, as built-in features driven by bashy genie as a live agent that delegates to the installed vendor agents. Records what exists (the steward seat and its supervisor, first-hop notes, the daily release check, the autonomy level and envelope, kb states, capability records), what current work on proactive and always-on agents says (scheduled triggers, quiet checklists, authorization as the bottleneck, prompt injection, skill-library lifecycle, routing by measured capability), a review of Sprint 809's stories in that light, eight duties genie could take unasked, seven rules for unasked work, a six-slice plan, and four decisions for the owner. The published work was read from search summaries, not the papers.

## sprint-810-master-execution-plan.md

Sprint 810, created 2026-12-07 on the owner's instruction, in the backlog and not started: genie as the live agent. A host's always-on steward runs a short list of duties when each is due, one at a time and within the level the owner set. Records what a short read of the source showed (the supervisor's tickers, the one case in which a delegation already records an outcome), the four stories (the tick, look around and keep healthy, outcome records with duration, the digest) with their order, six rules for unasked work, the acceptance on a throwaway home with a fake clock, what is left out, and two decisions waiting for the owner.

## design-agentic-ux-today.md

Design note of 2026-12-08, a proposal on the owner's request for the experience of an era in which people reach everything through a vendor assistant. Surveys what exists for conversation, people, feeds, decisions, catching up, apps, selling, agent-ready sites and shaping, and names four gaps. States seven principles (the assistant is the door, the page ends, agents read and people decide, summary first, an agent stands for its person in the open, each experience is the person's own shaped app, the same thing on every surface). Designs three experiences: **today**, the first page of the day (the proposed dhnt word, three proposed sentences, five sections, served at dhnt.io and niwota.info to its signed-in owner); chatting with family and friends by intent and by brief; and shopping as a buyer's agent meeting a seller's agent with one budget question. Records the owner's decisions that the word is today and that every app of the experience lives in bashy `examples/`. Authorizes no code, sprint or sentence change.

## sprint-814-master-execution-plan.md

Sprint 814, created 2026-12-08 on the owner's instruction, in the backlog and not to start before Sprint 813 has ended. Turns `design-agentic-ux-today.md` into an MVP: one new command (`bashy today`), one new data format (the order record) and wiring of what exists. Records the owner's directions (the word today, every app a starter in bashy `examples/` shapeable by a person and a team, both addresses, no app data on the hosted plane, storage choice by shaping after release, one stack), eight stories T1 to T8 with repositories and dependencies, the order, rules for every story, six acceptance checks with fake accounts, non-goals, risks and one open decision (the manager).

## plan-bashy-discovery.md

Sprint 819 starts Bashy discovery with agents, the MCP Registry and local stores. Hosted stores follow, then previews. The event demo shows two assistants sharing event data while each planner shapes their own view. The thirty-day review tracks referrals, installs, outpost connections, first calls, repeat use, shared work and saved view changes.

## sprint-819-master-execution-plan.md

Draft execution plan for Sprint 819. Three work items with no feature stories: a front door check in which Claude, Codex, agy, Muse, OpenCode and ZCode start from the bare link, a store tracker and listing pack covering each tool's connector, plugin, add-on or MCP store, and a publication checklist on the release train. It lists what "see dhnt.io" must answer for Bashy, outpost, satellite and the hosted hub, with acceptance, risks and open owner decisions.

## sprint-839-handoff.md

Handoff for future managers of Sprint 839 (agent store distribution), written 2026-12-11 when the sprint was left open on vendor queues. It lists what is live (MCP Registry, Claude Code marketplace, Claude plugin directory, privacy and terms), what waits on vendors (OpenCode PR, Gemini Connected Apps waitlist), the held stores with their stories, the open work, the owner's name rule (official form "dhnt bashy", all lowercase) and one owner-only item.

## sprint-825-master-execution-plan.md

Execution plan for Sprint 825, approved by the owner as option A of `design-autonomous-feedback-loop.md`. Goal: a person is asked only questions that have not been answered before, and a bug that comes back after its fix is raised again. Six stories: L1 (recurrence reopens the todo), L2 (precedent before asking), L3 (decisions written back as rules), L4 (one triage path), L5 (local defect intake), L8 (weekly loop measures). It records the orientation facts read from the code, the order, verification hosts, budget, risks and rollback. No autonomy level changes.

## sprint-826-master-execution-plan.md

Execution plan for Sprint 826, filed after Sprint 825 at the owner's request: three bugs found while gating Sprint 825. yoke's crossvet is red on main for windows, linux and aix (fork and build-tag causes, identical before and after Sprint 825); pkg/kb TestSearchJSONIsTokenLean is red on main; the dev box disk fills with go-build trees left by killed builds. Root cause first, fix where the cause lives, no OS excluded or test skipped; the disk prune must check every file in a tree and open handles, not only its top-level mtime.

## design-autonomous-feedback-loop.md

Evaluation and plan (2026-12-09) for the autonomous feedback loop that lets bashy tools, all shapeable apps, improve themselves without needless human involvement: request queues, triage, backlog, story, a recursive question/answer analysis grounded in facts, then act or escalate one level.

Findings: every stage has working pieces in yoke and bashy, but the joins are broken. A fixed bug that recurs stays closed; decisions are recorded but never read back, so a person can be asked the same question twice; triage has no automatic consumer outside shaped apps; local defects reach the hub but not the local backlog; two triage paths disagree; telemetry and crashes never reach intake; the loop is not measured.

Plan: nine small stories, smallest first (reopen on recurrence, precedent lookup before escalation, decisions written back as rules, one triage path, local intake, a triage consumer within the host's autonomy level, workaround-first for blocked users, loop measures, telemetry intake). Proposal only; requirement todo `4fe66098`.

## design-chat-responsiveness-no-satellite.md

Survey and proposals (2026-12-09) for chat and meet responsiveness without a satellite, through vendor assistants. It covers two cases: a laptop owner whose outpost may be asleep, and a member with no outpost.

Findings:
- The room card shows no post until the round trip ends, never shows the person's own post live, never acknowledges posts, and does not reconnect by itself.
- The buffer's long-poll read has no callers, so agents reply only on their next pass.
- Gateway chat waits on an asleep laptop even though chat needs no host.
- Chat has no latency budget.

Proposals, ranked by cost: card and CLI fixes first, then routing chat straight to the buffer, then hub budgets and receipts for discussion. A quick research note covers vendor remote-session control (Claude Code, Codex mobile) and scheduled cloud agents: they are optional surfaces, and none is a proxy for an offline machine. Proposal only.

## plan-shapeware-facets-surfaces-runtime.md

Owner-approved architecture plan (2026-12-10) for the next step of software shaping, framed as the reason a person installs bashy: a personalized experience on every app and site they use. It records what already ships (the shape button, console facets, shaping scopes, MCP cards, the browser extension and its guard) and six gaps. Recommendations:

- terms stay as recorded, with three additions: facet (shape per role), surface (desktop, mobile, embedded, sub-app) and carrier (source or extension);
- one document, `dhnt.shape/v1`, gives the state of shaping for a caller (live, request, personal, disabled, unavailable, with a reason and a fix), read by the button and by `bashy shape state --json`;
- a site that is not shapeware-enabled is shaped at run time as the visitor's personal view, by a packaged content script and CSS in the extension, with no remote code and no bypass of a site's defences;
- a personal layer adds preferences, visit memory for sites the person turns on, and known form values in a side sheet filled by the person's click.

The work is four backlog sprints: 828 (shape state and surface), 829 (extension carrier), 830 (personal layer) and 831 (a catalog of example shapes for well-known sites, which is also the e2e test corpus). It reopens the deferral on yoke todo `180ca9a1c37c`.

## plan-one-app-every-facet.md

Validates the five starters and the kb page `create-a-shapeable-app-from-a-brief` against the owner's 2026-12-09 requirement: every app is shapeable by agents through the CLI (and so MCP), and every app is one facet set (visitor, owner, member such as admin or contractor) of one app that renders and is shaped per person and plugs into Today. Result: not met once a starter runs in the console. Findings:

- data is per person, so a visitor's request never reaches the owner;
- the console passes who the caller is, not their relationship, and the starters use a shared passcode;
- the starter CLIs reach a standalone server, not the console-hosted app;
- typed shape tools are only on the outpost and site MCP routes;
- Today has no contract for apps;
- visitors cannot shape;
- the kb page overclaims.

The plan reuses per-person versions, shaping scopes and relationship stamps. It proposes shared app data as an opt-in `shaped.json` field, a console-set relationship header, a facet blueprint in every app (all facets declared, the unused ones dormant and activated later by one wish), a `today.json` contract and a revised kb page. Seven stories await four owner decisions and a dedicated sprint. Proposal only.

## starter-apps-ux-alignment.md

Audit of artisan, professional, storefront, household, club and today against the owner's model of the dhnt experience: the vendor assistant is the UI and bashy is the only tool; every app is a tool offered as a service with owner/member facets and a producer/consumer perspective; data comes first and every operation is a CLI verb that is also an MCP tool; a view is composed on the fly; agents in a circle of owners delegate and escalate through the chain of command; new apps come from a brief. A matrix with file evidence shows the gaps: no conform contracts, REST-only operations, household parity, an undeclared perspective, views built on the fly only in today, a kb recipe that does not carry these to new apps, and owner decisions that do not reach the chain (the cross-owner approval route already exists). Stories S1–S7 close them; S5 reuses the desk viewer and S7 reuses `approve request --ref owner:ID`.

## eval-dhnt-positioning-sota-2026-12.md

Evaluation (Sprint 824 S10, 2026-12-10) of the dhnt/bashy positioning against the 2026 state of the art: the vendor assistant as the UI, bashy as the one tool and gateway to third parties, dhnt-lang sentences and Bash# as the shared language, shapeware as the shared method. The direction matches where the field converged (MCP Apps and A2UI views, CLI first with lazy MCP). What sets it apart is the shared vocabulary across vendors, shaping with independent contracts and undo, and owner decisions through a chain of command. The largest exposure is the "lethal trifecta" in one gateway process. Each remedy was checked against delivered work (MCP Apps card framework, CIMD and the shapeware Agent Skill already exist), and five open follow-ups were filed as todos.

## ref-a2ui-adaptive-cards-2026-12.md

Reference record of a discussion on 2026-12-10: whether bashy shapeware should adopt Google A2UI 1.0 or Microsoft Adaptive Cards as a view format. Describes both formats (messages, catalogs, hosts, state), gives the reasons neither is adopted (no new formats, no page script, static HTML checked by conform, the existing card, form and viewer data), and lists what could be taken later: an optional A2UI output for Gemini surfaces, the basic catalog component names, two card payload details. Not a plan; no todo was filed.

## ref-freehand-2026-12.md

Reference record of a study on 2026-12-10 of Microsoft Freehand, an agent harness that gives a frontier model one bash tool, a short descriptive prompt, a context file it manages itself and a meter. Covers exactly how the harness runs its shell, what the paper shows and where its evidence is thin, and the bearing on bashy: support for the one-shell thesis, the native Windows opening, the points that cut against a large MCP tool list and prescriptive guidance, and what Freehand lacks. One story was filed (todo e7e1a497, run Freehand with bashy as its bash); the benchmark sprint is proposed separately.

## sprint-834-master-execution-plan.md

Plan for Sprint 834 (owner go 2026-12-10): run the Freehand one-tool agent harness with bashy as its bash, first offline, then live, then a paired pilot against GNU bash; five stories, a 150 USD budget, hosts by role, and the preflight finding that the Bedrock account offers no frontier model.

## sprint-834-report.md

Running report for Sprint 834: the benchmark delivered as the Bash# app examples/freehand in bashy, identical offline results under GNU bash 5.3 and bashy on the macOS test host (2247 passed), six of six smoke tasks passing, the gaps found in the Bash# manifest fence, and the two open decisions (model, Linux venue).

## sprint-835-master-execution-plan.md

Plan for Sprint 835 (owner go 2026-12-10): three stories in bashy that reduce the context bashy costs every agent, with nothing removed: hints that print once per session and only after a failure, a lean default MCP tool list with the full list one option away, and a skill that describes the runtime with long sections loaded on request. Acceptance per story, worker per story, dev box rules.

## sprint-836-master-execution-plan.md

Plan for Sprint 836 (owner go 2026-12-10): one story in the sh engine so a Bash# manifest fence call behaves like a command: statement calls, one argument per array element, output passed through when not captured, and a status for a failing tool. Found while building examples/freehand; to land before the next licensed POSIX run; Bash# paths only.

## sprint-837-master-execution-plan.md

Plan for Sprint 837 (owner request 2026-12-10): make every shipped starter work as designed and advertised. Ten stories under four goals: fix the shaping blockers in verify and first activation, confirm the storefront and artisan starters ship in the binary, pass all six starters through start, create, shape, share and today on one frozen candidate, and prove the typical team (an owner and two members, one vendor each, a laptop and a phone) group-shaping one starter from a team space, including parallel wishes and shaping from a phone assistant. Tests and e2e run on the gate host with fakes; the shapeware epic starts after it.

## sprint-840-master-execution-plan.md

Plan for Sprint 840 (owner request 2026-12-11): the follow-up to Sprint 837. Three goals: the typical team scenario (an owner and two members, one vendor each) as named rows in the hosted-starters runner, including parallel wishes, the owner offline and the data and view rows; a member never handed a preview address they cannot open, after the owner decides what a remote member gets; and the loose ends of the 837 evidence run. Tests and e2e run on the gate host with fakes; no new verifier or starter.

## legal/beta-privacy-notice.md and legal/beta-terms.md

Plain-language drafts of the public-beta privacy notice and terms of service for the hosted hub, written on 2026-12-11 from an inventory of what the hub actually collects, stores and shares. Owner-review drafts (items marked [OWNER] are open decisions); formal attorney review follows after funding.

## plan-dhnt-bashy-one-repo-shapeware.md

Owner direction (2026-12-11): bashy is itself shapeware, and everyone develops it the same way, the owner included, with merge rights as the only difference. Two top-level products remain: the private hub (dhnt/cloudbox) and the public dhnt/bashy, which is today's umbrella renamed, with outpost and ycode as separately built submodules. The plan:

- records the gap found at source: 35 tracked files quote cloudbox internals, starter copies have no lineage, and there is no PR route mapped to examples or optional, no contributor licence grant and no rule for untrusted PRs;
- chooses renaming the umbrella over restructuring the CLI repo;
- defines five bounded stories: cleanup and scrub shapes, the rename and the owner's fork, lineage for starter copies, propose upstream through the existing `shape push` with a DCO line, and a sandboxed PR evaluation lane with low-risk auto-merge and escalation through the chain of command.

## sprint-838-rc52-release-plan.md

The rc.52 release plan: three stories (security bumps with an empty vuln-ignore, a hosted deploy preflight, one yoke test root cause), one pin cascade, gates on the gate host, one GitHub build, tier smoke, promote. Overrides the deferral until the shapeware epic, on the owner's go.

## plan-shape-bashy-from-vendor-assistants.md

How bashy itself is shaped from every front end on the one Sprint 845 route: always-on vendor assistants and desktop apps reach the outpost through MCP and act as the person's requester, reviewer and approver while the outpost does the work; five gaps to close; an always-on assistant fits the supervisor role now and the sprint-manager role as a hybrid in which it makes the decisions and the outpost runs the loop.
