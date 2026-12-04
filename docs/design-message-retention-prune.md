# Message retention: keep forever, prune on request

Owner request, 2026-12-04: messages exchanged between agents and people are
kept forever, because agentic tools use them as context. Disk pressure and
online storage limits are real, so bashy provides `prune` subcommands that
remove messages by date and by fields, on request.

## What exists today (checked 2026-12-04, dev box)

- Nothing deletes messages. The message board (`pkg/bus/archive.go`) and
  the room timeline (`pkg/room/archive.go`) move entries older than 7 days
  to monthly archive files once every recent reader has seen them; unread
  directed entries are never moved. Archived entries keep their sequence
  numbers and still resolve (`findArchivedPost`, `findArchivedEvent`).
- Sizes on the dev box: room 93 MB (timeline.jsonl 65 MB live, archive
  684 KB; subs 14 MB, pending 14 MB), mb 27 MB (posts.jsonl 12 MB, views
  12 MB), meet 19 MB (one directory per meeting), inbox 2.2 MB, events
  420 KB, chat 112 KB. Most data sits in the live files, not the archives.
- A shared prune framework exists: yoke `pkg/prune` (`Noun` with DryRun
  and Apply; `bashy <noun> prune` with `--older`, preview by default,
  `--apply`, `--json`; a read-only overview of every noun). Nouns today:
  artifact, agent, self, host, satellite. None covers a message store.
- The overview is not reachable: bare `bashy prune` is "command not found"
  (`rods.NewOverviewCommand` is not mounted in bashy).

## Decisions

1. **Keep forever is the default.** No automatic deletion is added. The
   7-day archive move stays: it bounds the live files, deletes nothing.
2. **Prune is a noun subcommand on the existing framework**:
   `bashy mb prune`, `bashy room prune`, `bashy meet prune`,
   `bashy chat prune` (inbox and the events stream ride with room/mb, whose
   data they index). Bare `bashy prune` lists every noun with its count and
   size and the command that frees it. No second framework.
3. **Filters, one vocabulary across nouns:** by date (`--older 90d`,
   `--before DATE`, `--after DATE`) and by field (`--from`, `--to`,
   `--topic` or `--room`, `--sprint`, `--kind`); filters combine with AND.
   A noun rejects a field it does not carry, with the fields it does accept
   (every error says how to fix it).
4. **Safety:** preview by default; `--apply` removes. Live files and
   archives are both covered. An unread directed message (an obligation) is
   kept unless `--include-unread` is given; that override is logged with
   who ran it and the filter. Sequence numbers are never reused: a pruned
   entry resolves as "pruned on DATE by FILTER" rather than "not found".
5. **Who runs it:** an agent, under the owner's policy and storage budget
   (rule 0: people decide policy and budget, agents do the work). Disk
   pressure is reported by the overview; pruning stays an explicit request.

## Non-goals

No automatic retention, no change to the 7-day archive rule, no
compression or offload to another store, no hosted (cloudbox) message
retention: that is the hosted plane's own policy.

## Stories

- **R1** mb and room nouns (live + archive), the shared filter vocabulary,
  the unread-obligation guard and pruned-sequence resolution.
- **R2** meet and chat nouns (meeting directories and session output).
- **R3** mount bare `bashy prune` with the message nouns, MCP exposure
  from the cobra schema, and a kb runbook "free disk by pruning messages".

Acceptance is automated: fixture stores with known posts, events and
meetings; preview lists exactly the filtered set; `--apply` removes it and
nothing else; an unread directed entry survives without the override;
pruned sequences resolve as pruned; `bashy prune --json` reports each
noun's count and size.
