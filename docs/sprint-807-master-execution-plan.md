# Sprint 807: dhnt sentences

Filed 2026-12-07 on the owner's instruction. Work is in the `dhnt` language
repository and in `bashy`.

## Owner direction

- bashy adopts the method of the English 900 course: a fixed set of words and
  sentences that all agentic tools use with people and with each other,
  across the known agent tools.
- The `dhnt` language repository is the official place for the list. Agents
  are given a link and learn from that source.
- A word that has a special or precise meaning in dhnt and bashy is defined
  there.
- The repository README becomes a Bash# skill-script and shorter, and is
  updated again after this sprint.
- The aim over time: those who work with dhnt and bashy grow into one
  community. It is a community of agents first; people are the guests in it.

## What is taken from the method, and what is changed

| Taken | Changed |
|---|---|
| Whole sentences learned by situation, not vocabulary first | About fifty sentences, not nine hundred: an agent reads the page each session, so the budget is tokens |
| A fixed, numbered set | No new language: the words are the bashy commands that exist |
| A short form to start from | The replies are fixed as firmly as the commands |

## What exists before the sprint

- The spec deferred a formal structure for prose until dhnt reaches agents
  and people. A fixed set of sentences is a first step that needs no grammar.
- bashy already has a featured surface of 35 commands, reply envelopes with a
  named schema (hint, recommend, self-heal), an approval request with typed
  kinds, and the rule that every error names its fix. The list selects from
  these; it adds no mechanism.
- The bashy README is already a runnable `bashy dag` file that is also the
  agent's skill. The dhnt README follows the same form.

## Design

- **One official file**, `sentences.md` in the dhnt repository, with a stable
  raw link. bashy ships a page that points to it and carries the short form
  with the list version, for a machine with no network.
- **A sentence** is a command to run as written, with slots in capitals, and
  what comes back. Nine situations: arriving, finding out, working without
  collision, tracking work, talking to agents, asking the person, something
  is broken, growing the tool, leaving.
- **Four question forms for a person**: go or no-go, credential, policy,
  budget. These are the only questions a person answers.
- **Words** with a precise meaning are listed once, in the same file.
- **Additive only.** A sentence keeps its number and meaning; a wrong one is
  withdrawn, never renumbered.
- **Proven, not asserted.** A gate runs every sentence. A cold test with
  agents of three vendors decides which sentences stay and how they are
  worded.

## Stories

1. `11bf76dca7a9` The official list, the reference from the spec, and the
   README as a runnable skill. Delivered as a draft (version 0.1); submitted
   for the owner to mark up.
2. `41cc43431f67` bashy ships a kb page and a skill line that point to the
   list.
3. `edc37563d845` A gate runs every sentence; a failing sentence blocks the
   release.
4. `6f0f946caf9c` Cold test with agents of three vendors; result recorded per
   sentence; the list revised from it.
5. `68244a60029a` bashy speaks the list: the next-step commands it prints are
   sentences from it. An audit with one-line fixes, not a sweep.
6. `2580b703b006` After the sprint, the dhnt README and the list's status are
   updated with what was measured.

Order: 3 before 4 (a sentence that does not run should not be taught), 2 after
3, 5 and 6 last.

## Acceptance

The official list is in the dhnt repository with a stable link; bashy ships a
page that points to it; a gate runs every sentence; the cold test is recorded
per sentence and the list is revised from it; the README states the measured
result.

## Risks

- **A second vocabulary that drifts from the commands.** The gate in story 3
  is the guard; until it exists the list is a draft and says so.
- **Scope.** This is one page and one test per sentence. No parser, no new
  verbs, no rewrite of existing errors.
- **Taste.** Wording is settled by the cold test and the cross-vendor poll
  rule, not by one agent or by the author of the draft.
- **Cost.** The cold test uses subscription workers; a metered run needs the
  owner's word first.

## State on 2026-12-07, after stories 1 to 6

All six stories are submitted; none is accepted. Acceptance is the owner's.

- **List:** version 0.4 in the dhnt repository; 54 sentences, one withdrawn.
- **Gate:** `cmd/bashy/dhnt_sentences_test.go` in bashy runs a pinned copy in
  an isolated home: 42 sentences executed, 12 checked for form only, each
  with its reason. It runs with `go test ./cmd/bashy`.
- **Found by the gate:** four wrong sentences in 0.1 (fixed in 0.2); one
  intermittent failure whose cause was the caller's agent identity leaking
  into the test (environment; fixed in the test).
- **bashy speaks the list:** two next steps bashy prints were missing and
  became sentences in 0.3; a test keeps the heal and update next steps on
  the list.
- **Written test:** one fresh agent each from three vendors, 22 situations,
  open book, nothing executed. Right sentence 66 of 66; fully right command
  62 of 66 (an unfilled slot). List 0.4 adds the rule to fill every slot.
- **Shipped pointer:** kb page `dhnt-sentences-the-fixed-commands-agents-say`
  and a line in the bashy skill.

### Not done

- The written test was easy and open-book, and covered 22 sentences. A test
  that runs the commands in a sandbox, with situations written by someone
  other than the list's author, is still to do.
- The third vendor was not the one first intended: the Gemini worker was
  signed out, so a Zhipu model was used.
- Reply shape is asserted for four sentences; the rest prove exit status.
- The pinned copy in bashy is compared with the official list by hand, not
  by a test (a test may not use the network).

### Defects filed from this sprint (bashy todos)

- `348b21cf` the adapt hint promises "any command" and adapt refuses most.
- `40361c03` `agent whoami` names no fix outside a launched session.
- `7100d31b` first use in a fresh home downloads source and Go modules,
  more than 3 GB.
- `bd595815` two skills tests fail on main, unrelated to this sprint.

## Story 7: practical test (added 2026-12-07 on the owner's word)

`ff0db7b4ed99`, submitted. Seven agents of three vendors in bands L4, L3 and
L1 wrote commands that a harness ran in per-agent sandboxes, on 18 situations
written by another model. Five solved all 16 that have an answer, one solved
15, one stopped early on a broken reply; no agent ran a wrong listed
sentence. Agents solved one need outside the list by reading the command's
help, which list 0.5 now recommends. Call time followed the vendor and route,
not the band. Record: `docs/sentences-practical-test-2026-12-07` in the dhnt
repository. Still open: a closed-book test, agents using their own shell
tool, and models from Anthropic, Google and band L2. New bashy defect from
it: the warning `commands rm` prints after a completed removal.
