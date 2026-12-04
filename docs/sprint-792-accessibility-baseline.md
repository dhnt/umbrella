# Sprint 792 Niwota accessibility baseline

**Evaluation date:** December 4, 2026

**Outcome:** One major usability defect. WCAG 2.2 AA conformance remains unverified.

This baseline evaluates only the anonymous public landing page and activation
of its **Sign in** link. Public profile and common not-found pages are sampled
only as shared-chrome regression fixtures. The provider interface after the
redirect, authenticated account pages, owner navigation, profile content and
social features are outside this evaluation.

## Evaluated candidate and evidence

The evaluated hosted dev revision is
`d6865b759770d35c84bdec5ec3975b81abf13631`. It has Git tree
`851cf7f9410ef8e5f822d7912f491bb505292ec8`, the same tree as independently
accepted A5 candidate `1fadbec0024a8763ad815d2995a786a5c294fc2e`.

This report reuses the exact-revision gate-host run recorded by A4 at umbrella
commit `af5ac20c96a137ea69177746f13846e9815b5798`; unchanged tests were not
rebuilt. The served source archive SHA-256 was
`3c0d2dbb3ffeea3413e7d37d936fa3af8a2ba2cbd5c06c8d604177e69806fe12`,
the browser runner SHA-256 was
`bdff9c231b88f64d735a105b73047a97fb7235dade39d74d46967d3bac5a790a`,
and the restricted JSON transcript SHA-256 was
`acaf01b9fb1bcbab095b200cc68cba5073d4c9cc4902132ba6cfd69de587eb2f`.
The run passed 49 profile tests and subtests plus both browser adapter tests,
with no failures or skips.

The private test-fixture revision
`d7b6fe8b677d9b7c870dd2baad5ac53f890b7edc` adds reproducible gate fixtures
to the same dev tree; it is not the product revision under evaluation. Its
source archive SHA-256 was
`e9e4fc57cdddd4ba0b1138e93050808587ff360c2640ebeba280708bf389a540`
and its restricted transcript SHA-256 was
`e7abfa5a0ed631915d9708b6aa3f46360be4ada2c67cff994adb3e83fbb7ec70`.

## Method and environment

The engineering target is [WCAG 2.2 Level AA](https://www.w3.org/TR/WCAG22/).
The evaluation follows the
representative-sample and evidence principles of
[WCAG-EM 2.0](https://www.w3.org/TR/wcag-em-2/), using Playwright for rendered
keyboard and semantics checks and axe-core for automatically detectable
failures. [WCAG 3.0](https://www.w3.org/TR/wcag-3.0/) is a Working Draft and is
not the conformance target.

| Item | Version or value |
| --- | --- |
| Venue | claimed Linux gate lane; temporary TLS listener serving the candidate router |
| Browser | Chrome 157.0.8103.78 |
| Browser automation | Playwright 1.65.3 |
| Automated rules | axe-core 4.14.1; bundle SHA-256 `29348999450cdf2849a8e70b7912fc2da85a849da39c0d0d5394f51d4a9ed95c` |
| Server tests | Go 1.27.4 |
| Assistive technology | none used; no AT version or result is available |

Nine whole-document axe scans used the WCAG 2.0, 2.1 and 2.2 A/AA tags and
reported zero violations and zero incomplete rules. A tenth case disabled page
JavaScript and exercised the public keyboard journey without an axe scan.
Automation can find failures; zero automated findings is not a conformance
verdict.

The default document is server-rendered and the exercised journey remained
usable with JavaScript disabled and with local-storage access throwing a
security exception. The page contract forbids third-party document resources,
but the retained baseline does not include a complete network-request log, so
absence of all third-party page dependencies remains unverified. Activating
**Sign in** intentionally navigates to the configured authentication provider;
that provider and its interface are outside scope.

## Contract and public journey

The baseline contract comes from Sprint 782 root story `40fd62339405` and
[the Niwota profile-page design](design-niwota-profile-page.md): anonymous
`GET /` answers 200; the header identifies niwota and offers **Sign in**;
the page explains the public account-owner card network; and unknown, hidden
and ineligible profile routes retain the common 404. The page must work without
JavaScript and share chrome with public profile and 404 pages.

The served candidate met the sampled journey:

1. Anonymous `GET /` returned HTTP 200.
2. The document exposed one banner, one main landmark, one level-one heading
   and one content-information landmark.
3. Forward Tab order was `#agents`, niwota, **Sign in**, the network link and
   **For agents**. Each sampled stop had a focus indicator, and its center
   point hit the focused element.
4. Enter on **Sign in** reached the configured provider redirect with `/` as
   the return target. The test intercepted the destination and did not evaluate
   provider authentication.
5. A public profile returned 200 and an unknown route returned the common 404;
   both retained the expected landmarks and level-one heading.

The fixture evidence additionally covers public profile selection, hidden and
unknown parity, GET/HEAD and cache behavior. Those results guard shared chrome
and routing; they do not broaden this baseline to card content or authenticated
screens.

## Route and viewport matrix

| Sample | Configuration | Result and limit |
| --- | --- | --- |
| `/` | 1280 × 800 CSS px, default settings | 200; landmarks, heading, forward keyboard path and Sign in activation passed |
| `/` | 320 CSS px plus WCAG text-spacing override | no document-level horizontal overflow; keyboard access retained; line clipping and overlap were not manually inspected |
| `/` | 200% text-only override | no document-level horizontal overflow; keyboard access retained |
| `/` | Chrome default font size doubled | **failed:** first main paragraph remained 16 px |
| `/` | dark color scheme | requested media query matched; perceptual contrast not manually verified |
| `/` | reduced motion plus increased contrast | requested media queries matched; motion behavior and perceptual contrast not manually verified |
| `/` | forced colors plus dark scheme | requested media queries matched; individual component boundaries not manually verified |
| `/` | JavaScript disabled | public keyboard journey to provider entry remained usable |
| `/` | storage access denied | public keyboard journey to provider entry remained usable |
| public profile fixture | default desktop sample | 200; expected landmarks and heading; shared-chrome regression only |
| unknown route fixture | default desktop sample | common 404; expected landmarks and heading; shared-chrome regression only |

## Finding

### A1 — fixed pixel text ignores the browser's default font size

**Severity: major.** The defect prevents a common text-only enlargement path
from changing primary content and can materially block a low-vision visitor.

**WCAG relevance:** 1.4.4 Resize Text. The browser default font preference was ignored, while the text-only override succeeded. Browser zoom remains untested. The defect may also make 1.4.10 Reflow and 1.4.12
Text Spacing harder to satisfy in combinations, but this observation alone
does not establish failures of those criteria.

**Reproduction:**

1. Serve hosted dev revision `d6865b759770d35c84bdec5ec3975b81abf13631`
   through the gate fixture.
2. Load anonymous `/` in Chrome 157.0.8103.78.
3. Through the Chrome DevTools Protocol, set `Page.setFontSizes` standard to
   32 px (double the 16 px default) while leaving page zoom unchanged.
4. Inspect the first paragraph in `main`.

**Observed:** Its computed font size remains 16 px.

**Expected pilot behavior:** author styling permits text to follow the visitor's browser text
size so it can reach an effective 200% without loss of content or function.

This is a baseline defect, not a release-train live finding. A2 must demonstrate
the correction on its own candidate and the frozen integration revision before
the disposition becomes **fixed**.

## WCAG 2.2 evidence map

| Criterion | Baseline evidence | Baseline verdict |
| --- | --- | --- |
| 1.3.1 Info and Relationships; 1.3.2 Meaningful Sequence | native landmarks, one H1 and DOM/Tab sequence sampled; axe clean | supported, not verified with AT |
| 1.4.3 Contrast (Minimum); 1.4.11 Non-text Contrast | axe clean; dark, increased-contrast and forced-colors media queries matched | supported, perceptual inspection outstanding |
| 1.4.4 Resize Text | paragraph stayed 16 px after the browser default font size doubled | Browser font preference failed. Criterion remains unverified because browser zoom was outside this run. |
| 1.4.10 Reflow | 320 CSS px sample had no document-level horizontal overflow | supported; content clipping/overlap inspection outstanding |
| 1.4.12 Text Spacing | override retained access without document-level horizontal overflow | supported; line and control inspection outstanding |
| 2.1.1 Keyboard; 2.1.2 No Keyboard Trap | forward Tab and Enter reached Sign in and provider entry with script/storage unavailable | supported; reverse and repeated operation outstanding |
| 2.4.1 Bypass Blocks | `#agents` was the first forward focus stop | mechanism observed; destination and usefulness need manual review |
| 2.4.3 Focus Order | forward order was stable and followed the sampled page journey | supported; reverse order and change-of-context behavior outstanding |
| 2.4.4 Link Purpose (In Context); 2.4.6 Headings and Labels | visible link and heading text sampled; axe clean | supported; AT and human comprehension outstanding |
| 2.4.7 Focus Visible; 2.4.11 Focus Not Obscured (Minimum) | each sampled stop had a focus indicator and center-point hit its element | supported; whole-control perceptibility and all states outstanding |
| 2.5.8 Target Size (Minimum) | sampled focus center points hit their targets | insufficient to establish target dimensions, spacing or exceptions |
| 3.1.1 Language of Page; 4.1.2 Name, Role, Value | whole-document axe scans clean; native links/landmarks sampled | supported; screen-reader announcement outstanding |

## Applicable evidence still missing

The available evidence does not verify the following applicable questions:

- Screen-reader navigation by landmark, heading and link, including whether
  names and sequence are intelligible. This leaves behavioral aspects of
  1.3.1, 1.3.2, 2.4.4, 2.4.6 and 4.1.2 open.
- Reverse keyboard operation and repeated activation, including whether focus
  or reading position becomes unpredictable. This leaves full verification of
  2.1.1, 2.1.2 and 2.4.3 open.
- Perceptual review of text, focus rings and component boundaries in light,
  dark, increased-contrast and forced-colors states. This leaves 1.4.1, 1.4.3,
  1.4.11, 2.4.7 and 2.4.11 open.
- Manual inspection for clipped lines, overlapping controls, retained content
  and operability at browser zoom, text-only enlargement, 320 CSS px and the
  full text-spacing override. This leaves 1.4.4, 1.4.10 and 1.4.12 open beyond
  the recorded font-preference defect and sampled overflow check.
- Bypass destination effectiveness, contextual link comprehension, and each
  small target's size, spacing or exception. This leaves 2.4.1, 2.4.4 and
  2.5.8 open.
- A complete browser network trace establishing that the landing document
  requests no third-party resource before the visitor activates Sign in.
- Feedback from people with disabilities on discovering Sign in, understanding
  the account-owner network and completing the entry task. Follow the W3C
  guidance on [involving users in evaluation](https://www.w3.org/WAI/test-evaluate/involving-users/).

Criteria for prerecorded media, forms, drag or pointer gestures, authentication
and status messages were not exercised because those components do not appear
in the evaluated anonymous page and entry-link sample. They must be scoped
again if the page changes.

## Historical Sprint 782 evidence

The Sprint 782 archive defines the route and shared-chrome contract and asks for
root/profile/404 axe and light/dark evidence. The archived implementation sample
did not contain the current **Sign in** journey, so it is not evidence for this
candidate. The current exact-revision run restores and exercises that link.
The December 4 read-only production observation still returned HTTP 404 at `/`;
it describes the currently released site, not the served dev candidate, and
does not change this baseline.

## Follow-up and boundaries

- A2 retests the ignored browser font preference and the applicable viewport/media rows on
  its corrected candidate. A3's reading controls require their own name, state,
  keyboard, storage-denial and preference-combination evidence. The frozen
  integration gate joins those results only when revision and inputs match.
- Manual screen-reader and participant testing remains follow-up. Record the
  candidate, browser, AT and versions, task, outcome and any correction that
  requires retest.
- If the pilot later covers owner-authored cards, attach rendered accessibility
  evidence to the existing candidate ID, revision and digest in
  `shape_verify`, expose it in the circle-isolated `shape_preview`, and rerun
  verification at approval. That applies
  [ATAG 2.0](https://www.w3.org/TR/ATAG20/)'s authoring-tool concerns without
  creating a second approval path.
- Legal and procurement applicability is not determined here. Confirm it
  independently of the engineering target; relevant regimes can include the
  [US Department of Justice web rule](https://www.ada.gov/resources/2024-03-08-web-rule/),
  the [EU Web Accessibility Directive](https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation)
  and the [European Accessibility Act](https://eur-lex.europa.eu/eli/dir/2019/882/oj).
- Production smoke is a release-train item. After an authorized deployment, a
  fresh signed-out browser must record the deployed revision and UTC time,
  confirm live `/` returns 200, inspect the expected heading and landmarks,
  Tab to **Sign in**, and verify the real provider redirect and root return
  target without retaining OAuth or session values.

Conclusions apply only to the evaluated revision, page sample and entry link.
