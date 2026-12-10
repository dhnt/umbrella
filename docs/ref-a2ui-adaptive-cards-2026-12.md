# Reference: A2UI 1.0 and Adaptive Cards, considered for shapeware

Discussion record, 2026-12-10. Reference only: nothing here is a story, a
plan or an authorization to build. No todo was filed.

Question asked: should bashy shapeware adopt Google's A2UI or Microsoft's
Adaptive Cards as a view format?

Answer: no to both as the format. A2UI may be worth one optional converter
later, for Gemini surfaces that draw it natively. Adaptive Cards offers
nothing beyond ideas bashy already has.

## What each one is

| | A2UI 1.0 (Google) | Adaptive Cards (Microsoft) |
|---|---|---|
| Format | A stream of JSON messages: a flat list of components with ids, and a separate data model bound by path | One JSON card: body elements and actions, with optional `${...}` templating |
| Who draws it | A renderer library per framework (React, Lit, Angular, Flutter, SwiftUI) | The host app, styled by its own host configuration |
| Code on the wire | None; functions are named entries in a catalog | None |
| Updates | Incremental (`updateComponents`, `updateDataModel`) | The card is replaced after an action; no streaming found |
| Where it runs | Gemini surfaces; elsewhere inside an MCP App that ships the renderer | Teams, Copilot, Outlook, Word, Excel, PowerPoint |
| State | 1.0 announced 2026-11-11, with breaking renames from 0.9; Gemini Enterprise and the Compose renderer were still on 0.9.1 | The open schema stops at 1.6; the open SDK's listed releases date from 2022 to 2024 |
| License | Apache 2.0 | MIT (source) |

### A2UI details

- Messages, agent to renderer: `createSurface`, `updateComponents`,
  `updateDataModel`, `deleteSurface`, `callRendererFunction`,
  `agentFunctionResponse`. Renderer to agent: `action`, `callAgentFunction`,
  `rendererFunctionResponse`, `error`.
- Components are a flat list; children are referenced by id and one
  component has the id `root`. A value is a literal, `{"@path": "..."}`
  (JSON Pointer) or `{"@call": "..."}`.
- A catalog is a JSON Schema document of components and functions. The basic
  catalog has 18 components (`Row`, `Column`, `List`, `Card`, `Tabs`,
  `Modal`, `Divider`, `Text`, `Image`, `Icon`, `Video`, `AudioPlayer`,
  `Button`, `TextField`, `CheckBox`, `ChoicePicker`, `Slider`,
  `DateTimeInput`) and 14 functions. The renderer advertises the catalogs it
  supports; the agent names one per surface.
- 1.0 added function calls in both directions, several catalogs on one
  surface, accessibility fields (`label`, `description`, `live`, `hidden`),
  and removed theming from the protocol (the host's own theme applies).
- Transports: AG-UI, an A2A extension, an MCP extension, SSE, WebSockets.
  Inside an MCP App the server ships an HTML bundle that contains the web
  renderer, and tools return `application/a2ui+json` resources.
- Reported limits: breaking changes between 0.9 and 1.0 (including the MIME
  type), agent SDK helpers missing for the new function calls, several
  renderers a version behind.

### Adaptive Cards details

- Root `AdaptiveCard` with `type`, `version`, `body`, `actions`, `speak`,
  `fallbackText`. Elements include `TextBlock`, `Image`, `Container`,
  `ColumnSet`, `FactSet`, `Table`, `Input.*`; actions include
  `Action.Submit`, `Action.Execute`, `Action.OpenUrl`, `Action.ShowCard`,
  `Action.ToggleVisibility`.
- Principle: the card author owns the content, the host owns the look. A
  renderer that meets a higher `version` shows `fallbackText`; unknown
  element types are dropped.
- Templating separates a template from its data (`$data`, `$when`, an
  expression language); SDKs exist for .NET and Node.
- The current hub lists only Microsoft 365 hosts and adds charts and newer
  actions beyond the open 1.6 schema. No MCP or agent-tool route was found.

## Why neither is adopted as the format

- The shapeware spec says no new formats and no page script
  (`docs/shapeware-spec-v0.md`). Views are semantic HTML that conform checks
  by reading the static page. Both formats need a script renderer. The same
  reasons closed the OpenUI todo (`5df1a51f`) as wontfix on 2026-12-05.
- Claude and ChatGPT do not draw A2UI themselves. The documented route is an
  MCP App that carries the A2UI renderer, which is what bashy already does
  with its own smaller card shell (`bashy/internal/mcpcard`).
- bashy already has the declarative pieces, each with one renderer and a
  text fallback: the card payload, the `bashy form` definition, and the
  `bashy viewer` template with its schema.
- Adaptive Cards is in practice a Microsoft 365 format, with a stale open
  SDK and no streaming.

## What could be taken later

- **An optional A2UI output, when a Gemini surface is a real target.** One
  self-contained converter from the existing card and form data to A2UI
  messages, for hosts that draw A2UI natively. This matches the "optionally
  emit A2UI JSON" remedy in `docs/eval-dhnt-positioning-sota-2026-12.md`
  and the open Gemini Enterprise design todo (`5b59ba65`). ycode has an A2UI
  0.9 emitter to start from. Not to be built before such a surface is
  piloted.
- **Names, not the format.** The shapeware spec names a component allowlist
  (`bashy-ui-v1`) without defining it. If it is ever defined, the A2UI basic
  catalog's component names are a ready vocabulary.
- **Two details for the card payload, if it grows:** the accessibility
  fields, and the rule that opening a link needs a gesture from the person.

## Guidelines the answer was checked against

Owner, 2026-12-10: KISS/MVP, high-value stories only; rod, not fish (bashy
enforces no form on projects); every bashy feature is self-contained,
composable and optional; in one name, the UNIX philosophy.

## Sources and gaps

- InfoQ, "Google A2UI 1.0" (2026-12-07); the Google developers blog
  announcement; a2ui.org specification, catalog and MCP Apps guide pages;
  the a2ui-project/a2ui repository.
- Microsoft Learn Adaptive Cards pages (overview, authoring, rendering, host
  configuration, templating); the microsoft/AdaptiveCards repository.
- Gaps: the A2UI specification page was read in part. The Adaptive Cards
  hub loads its content by script, so its prose was not read; its host list
  and element types were taken from its script bundle. Universal Actions,
  refresh and size limits were not verified.
