# Claude Code plugin marketplace / Anthropic directory — prepared package (PREP ONLY)

Copy source: `docs/listing-copy-source.md` (name Bashy, publisher dhnt,
subtitle carried verbatim). Nothing here was submitted, uploaded or
published. Submission waits for story C, the owner's go per store, and
acceptance of Sprints 820 and 821.

- **Store/directory:** Claude Code plugin marketplace / Anthropic directory
- **Submission route:** Own marketplace git repo with .claude-plugin/marketplace.json, or Anthropic directory submission from claude.ai (paid plan)
- **Requirements:** plugin.json with permanent kebab-case name; claude plugin validate --strict passes
- **Status:** prepared, not submitted
- **Files prepared:** `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `mcp.json`
- **Validation:** `claude plugin validate --strict docs/listings/claude-code` (see pack README)
- **Install (after story C publishes the marketplace):** `/plugin install bashy --marketplace <owner>/<repo>` (replace `<owner>/<repo>` with the repository that holds the marketplace; one step on Claude Code 2.1.275 or later)
