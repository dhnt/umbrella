# Niwota landing page accessibility — A2 fix and evidence

Sprint 792, story A2 (Story-ID 7977489fdf91). Scope: the anonymous root of the
niwota origin and its Sign in link; shared-chrome regression on a public
profile and the common 404. Authenticated screens are out of scope.

## Candidate

- Base: hosted dev `d6865b7`. Fix: private branch `sprint/792-a2`, commit
  `627a01d` (one file of chrome in `hub/internal/handlers/profile_pages.go`
  plus its pinned test). Hosted source stays private; this note holds scrubbed
  results only.
- Evidence kind: **fresh run on the dev box** against the exact page bytes
  rendered from the candidate source (the chrome, landing, 404 and a sample
  profile card), opened as local files. Not yet the served fixture on the gate
  host. The exact-candidate gate-host result appears below.
- Browser: Chrome for Testing 1243 (headless) driven by playwright-core 1.59.1;
  axe-core 4.11.4 with tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa.
  Harness sha256 prefix `b4bdef31bf09776c`. No assistive technology was run.
- Linux type-check: `GOOS=linux GOARCH=arm64 go vet` of `internal/handlers`
  and `internal/server` is clean. `go test` of those packages cannot compile on
  the dev box (Linux-only k3s), so the pinned chrome test was **not run**; the
  gate-host run below supplies that result.

## Root cause (product defect, recorded)

The shared chrome fixed `body` at `font: 16px/1.6`, so a doubled browser
default font size left text at 16px (WCAG 1.4.4). Baseline run of the same
harness on `d6865b7`: 15 of 46 checks fail (resize 200% on every page and
width; no skip link, first Tab lands on the `#agents` link; skip activation).

## Changes (shared chrome, so landing, profile and 404 all get them)

`font: 100%/1.6`; skip link to a focusable `main`; the agent-note link named
"instructions for agents" instead of `#agents`; 3px focus outline with offset
and scroll margin; 44px Sign in / My pages target; descriptive landing title;
`prefers-contrast: more`, `prefers-reduced-motion` and `forced-colors` rules.
No script, no new request. Sign in still goes to `/cloud/login/?return_to=…`;
anonymous GET/HEAD, card visibility and byte-identical 404s are untouched.

## Results on the candidate: 46 of 46 pass (baseline 31 of 46)

| Check (pages: root, 404, profile) | Criterion | Result |
|---|---|---|
| axe, light, dark, forced colors, contrast more, reduced motion (15 runs) | A/AA tag set incl. 1.4.3, 1.4.11, 4.1.2 | 0 violations |
| default font size doubled, at 1280 and 320 CSS px (6) | 1.4.4 | first paragraph 32px, no overflow or clipping |
| 320 and 256 CSS px width (6) | 1.4.10 | no horizontal scroll, nothing clipped |
| WCAG text-spacing override at 320 and 1280 (6) | 1.4.12 | no loss of content |
| keyboard on root: light with JavaScript disabled, dark, forced colors, contrast more (12) | 2.1.1, 2.4.1, 2.4.7, 2.4.11, 2.5.8 | first Tab is the visible skip link; Sign in reachable, outlined, unobscured, at least 24px; Enter requests the existing sign-in URL |
| skip link activation (1) | 2.4.1 | next Tab is Sign in |

## Gate-host confirmation

The Linux gate ran hosted candidate \`f22305f1d2de3f46262d0599ba0829841e603fd2\`
with the A4 fixture and a native Chrome font-size probe. The initial run
confirmed that Chrome grew the main paragraph from 16 px to 32 px. It also
found that the link assertion assumed exact markup and the increased-contrast
style redeclared two existing light/dark tokens. The final candidate keeps the
navigation target check and changes the high-contrast colors directly on the
affected chrome elements. The agent note remains the first body element and
its skip link is the first keyboard stop.

The final fixed candidate passed **52 tests and subtests with zero failures
or skips** using Go 1.27.4, Chrome 157.0.8103.78, Playwright 1.65.3 and
axe-core 4.14.1. Chrome's native default font setting grew the paragraph from
16 px to 32 px. The gate exercised the served root, the public profile, the
common 404, owner preview and fallback, keyboard sign-in, media settings,
spacing overrides and browser-only accessibility scans. The raw transcript
SHA-256 is \`a35d5eb7794517cfb65cfdff02fd06b906f75fa2bebb4c17719a126d2388d83f\`.
The fixture runner SHA-256 is
\`cac85b3e63e4105e988d055cbff85254313a7cddc25ed3d447a0e372244c3607\`.

## Applicable criteria left unverified

- Screen reader behavior and names as announced (4.1.2, 1.3.1, 2.4.6 beyond
  automated checks); input from people with disabilities.
- 1.4.3 and 1.4.11 contrast is axe-measured only; no manual sampling.
- 1.4.4 was tested through the browser default font size, with page zoom left for A4, in
  one browser engine; Firefox and Safari were not run.
- Live site: a release-train item, not sprint acceptance.
