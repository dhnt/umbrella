# Sprint 833: discovery front door and store listing, after the rc.50 release

Backlog; starts after Sprint 832 releases bashy/outpost rc.50 and the cloudbox
train. Carries the open work of Sprint 819 (closed as superseded by 832).

- A (d7f69fe3): re-run the front-door check from a clean profile on the released
  build for Claude Code, Codex, agy, Muse, OpenCode and ZCode. Prior evidence:
  docs/evidence/819-front-door/. Venue: a profile with no pre-installed bashy
  (separate OS user or VM on a test host); ZCode needs a model configured.
- Copy: the what-is-dhnt page and the hosted landing/start-here pages lead with
  the approved pitch (docs/listing-copy-source.md); ships on the next hosted train.
- Publication: the owner's per-store go (Needs-you 06411c93) and the checklist
  in release-train todo 76eac0ea. Nothing is submitted without that go.

Store tracker and listing pack: docs/sprint-819-master-execution-plan.md and
docs/listings/ (done in 819).
