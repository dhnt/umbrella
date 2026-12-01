# ask-route: who to ask, and answers that become rules (Sprint 762 D1 + D3)

Choosing who to ask is itself a decision. `ask-route` is the Bash#
default custom command that makes it: it returns the chosen source and
the reason, records every choice as a D2 `route` row, and refuses to
send a person a question that fails the asking rule (with a logged
override). It ships the default rules and the recording first; the
learned ranker (nanopipe, Sprint 759/760) can take over per host later
without changing the asking-rule check, which stays authoritative.

## The order

The shared contract (`docs/agentic-constructs.md` section 5) fixes the
order: a recorded rule, the local model, an agent, then a person. The
MVP implements it as:

1. **Recorded rules** — kb pages that D3 writes (below). A hit answers
   without asking anyone.
2. **The kb** — `bashy kb search` (the D4 page
   `should-i-ask-or-decide-alone` is the inventory it draws on). A hit
   needs at least half the question's terms covered.
3. **Local model** — an empty slot, documented in the command and
   filled by Sprint 760 N3. Nothing is routed here yet.
4. **The sprint manager, then the person** — without `--to-person` the
   command names the sprint manager; with it, the person, after the
   asking-rule check.

Not in the MVP: research as a source, live-peer discovery across
hosts, the learned ranker, and routing that changes with time and
place. Each routing decision is recorded with its question kind so
the ranker has data when it arrives.

## Where recorded rules live (the D3 contract)

One kb page per rule, in the repo ring (`docs/kb/pages/`) or the host
ring (`${BASHY_KB_DIR:-$HOME/.bashy/kb}/pages/`; `ASK_ROUTE_RULE_DIRS`
adds directories). Frontmatter:

```yaml
type: rule
rule_key: <key>
```

The body is the recorded answer. The key is D2's
`decision.KeyOf` — the stable hash of the normalised question — taken
with the fixed candidate-source options (`rule`, `kb`, `model`,
`agent`, `manager`, `person`), so the route row's `key` and the rule
page's `rule_key` are the same value. Code inspected: D2 ships no key
CLI, so the command's Go fence calls `decision.KeyOf` directly; D3
must use the same options to land on the same key.

## The asking rule

A question to a person must pass all four parts, checked in order; the
first failure is printed as one line and the command exits 1:

- **Surely can answer / only they have it** — the `--kind` is one a
  person settles (`approval`, `authority`, `preference`, `personal`,
  `value`), and rules, the kb and the model slot have already missed,
  so by fall-through only the person has it.
- **Plain terms** — no internal codes, story or sprint markers, file
  paths or flags in the question.
- **Self-contained** — at least five words and a question mark, so it
  stands on its own.

`--override REASON` routes to the person anyway; the reason is logged
on the route row. The check itself is never overridden silently.

## The record

Every choice is one `route` row (`rule`, `kb`, `model`, `agent`,
`manager`, `person`, or `refused`) in `decisions/decisions.jsonl`
under the bashy home, written only through `yoke/pkg/decision`
(`decision.Append`) from the command's Go fence — no core Go. The row
carries the question, the candidate options, the choice, the reason,
the question kind (in `replay`), and the authority relied on
(`kb:<page>#<key>`, `owner`, `asking-rule`, or `override`).

## Answers become rules (Sprint 762 D3)

A person's answer is training data and the next agent's rule. Two
more verbs on the same command, no core Go, finish the loop:

```sh
ask-route answer [--kind KIND] [--by WHO] [--via VIA] [--option ID] \
    (--answer TEXT | --from-record ID) QUESTION...
ask-route accept-rule KEY [--by WHO]
```

`answer` runs when a person has answered: an `answer` given to a
question the route sent them, or an approval they decided through the
queue (`--from-record ID` reads that D2 approval row; the answer row
carries `ref: ID`). It does two things, in order:

1. **The labelled row.** One `answer` row through `decision.Append`:
   `decider.kind=person`, `labelled=true`, `authority=owner`, `via` the
   queue's value (default `human`), the same `key` as the route row
   (same question, same candidate options). `choice` is the option id
   when the person picked one, else `answered`; the text is in
   `replay.answer` with the question kind.
2. **The draft.** One rule page `rule-<key prefix>.md` at the D1
   location (the first rule directory: the host ring by default), with
   `type: rule`, `rule_key`, `status: candidate`, the question as the
   description and the answer as the body. The command prints the one
   action that accepts it. A key that already has an accepted rule is
   reported, never overwritten.

`accept-rule KEY` is that one action: it sets the draft's status to
`validated` in place, keeping `rule_key`, and writes a second `answer`
row with `choice=rule`, `authority=kb:<page>#<key>` and `ref` pointing
at the draft's row. From then on the route's step 1 finds the page and
answers without asking anyone.

Two findings fixed the shape. The route's rule lookup now skips
`status: candidate` pages, so a draft the person has not accepted never
answers a question; D1's lookup had no status check because no draft
existed yet. And `bashy kb validate` is not an accept path: it
rewrites the page frontmatter and drops `rule_key` (code inspected
2026-12-01), so the route could no longer find the page. `kb add`
also rejects `type: rule`, so the command writes the page itself; `kb
doctor` reports it as resolvable by slug only (no id/seq), which is a
warning, not a defect. The row id is minted in the fence before
`decision.Append`, which takes the record by value and would otherwise
keep the id it generates; D1 printed none, D3 links rows by it.

Not in the MVP (owner descope 2026-11-30): budget or cap files, guards,
scope tests and the naming glossary as destinations; one destination,
the kb rule the route finds.

## Use and verification

```sh
ask-route [--kind KIND] [--to-person] [--override REASON] QUESTION...
ask-route answer ... QUESTION...
ask-route accept-rule KEY
```

`GOWORK=off go test ./examples/ask-route/` is the fake-run suite (fake
`bashy` for the kb search, temp `BASHY_HOME`, no network): a rule hit
answers without asking, a question failing the asking rule is refused,
the override is logged as a route row, no rule falls through to
manager/person, and the D3 acceptance: the same question asked twice
reaches the person once, the second ask answered from the accepted
rule with a route row `choice=rule`; a draft does not answer until
accepted; an approval row drafts with `ref`. The command registers
through `bashy-defaults apply` like the other default Bash# commands.
