# Niwota rendered accessibility gate

**Frozen hosted dev gate passed.** The Linux gate evaluated `a3ed3860abb13a2588774888a4425315d8d504b3`. This is the revision integrated to hosted dev. It passed 53 tests and subtests with zero failures or skips. The 21 axe scans reported zero violations and zero incomplete results.

## Frozen acceptance evidence

| Input or result | Identity |
| --- | --- |
| Archived hosted candidate | `266925360c9c6842fd9ae72bce8faaef49a4dfed1183af5c92b6547cc4a818e2` |
| External k3s gitlink | `a7daa5442a2b865c963a99a2e5d141edda1f6c5a` |
| Archived k3s source | `633d8e4868bb56fa92f7a375ae8e8eedc1a1ec6ea3baf5ec46ab86d90de45e99` |
| Browser runner | `c177acfeda13274ff7ad25f046fc3d11bf61a70fc31443162d30057fa2fc9344` |
| Preferences runner | `2468e57b2d7fe83244a92ec3f58b73faf7a9aba16ef4e1d60b7f66eac15981a6` |
| Restricted JSON transcript | `bc76193aabc0d9218bcdde04e44e7ae7ecf0284291f4689ee304bb1d32dfd7c5` |

The gate verified Chrome's native 200% zoom in the default and personalized
views, the real login redirect and root return target from a keyboard
activation, and optional settings at 320 CSS px, with forced colors,
and with storage denied. The harness captures the owner preview URL reached
through the browser before replaying it in anonymous and authenticated
active-member fixtures. The configured provider redirect is checked through
the local candidate fixture. Other browser DNS is denied.

The results cover the tested fixture paths and browser. See Remaining evidence
for criteria and assistive-technology behavior that the run leaves open.

## Test venue and command

On the claimed Linux gate lane, export `hub`, `go.work` and `go.work.sum` with `git archive "$CANDIDATE"`. Verify the transferred archive and the external module against its gitlink. The private hosted test adapters serve a real candidate router over local TLS and pass fixture inputs to Playwright. Fixture accounts and raw JSON transcripts stay in the hosted venue.

The rehearsals and frozen gate used Go 1.27.4, Chrome 157.0.8103.78, Playwright 1.65.3 and axe-core 4.14.1. The axe bundle SHA-256 was `29348999450cdf2849a8e70b7912fc2da85a849da39c0d0d5394f51d4a9ed95c`. From the hosted hub directory, `A4_CHROME` selects the venue browser, `PYTHONPATH` the Playwright package and `A4_AXE` the verified bundle.

```sh
go test -vet=off -p 4 -tags niwota_browser -count=1 -json -run 'Profile|^TestA[345].*Gate$' ./internal/server
go test -tags niwota_browser -count=1 -json -run '^TestA4ReadingSettingsGate$' ./internal/server
```

## Results and dependency evidence

| Sample | Observed result |
| --- | --- |
| [A1 baseline](sprint-792-accessibility-baseline.md) and [A2 default presentation](niwota-a2-accessibility-evidence.md) | At baseline the root returned 200, the public profile 200 and the common 404 its expected status. The public fixture checked landmark roles, one level-one heading, focus visibility, Tab order, keyboard Sign in and its return target. The initial gate ran nine whole-document axe scans with zero violations or incomplete rules. The later settings rehearsal retested the browser font defect and measured 16→32 CSS pixels. The first skip link moved focus into main. |
| [A3 reading settings](sprint-792-reading-preferences-evidence.md) | Arrow keys selected all four combinations in the native Text size and Motion groups. Text measured 16px at default and 20px with Larger text, immediately and after reload. Reset restored both system choices. Changes stayed isolated from a fresh visitor. With storage denied, changes applied in memory and reload restored system settings. No requests were observed from the control changes. |
| A3 browser and media combinations | Tested text spacing at 320px, light and dark schemes, increased contrast, forced colors, OS and visitor reduced motion, and 200% text-only resizing across the public and preferences suites. Chrome's native 200% page zoom reduced the layout viewport from 780 to 390 CSS pixels and doubled the device pixel ratio. Larger text, reduced motion and forced colors retained keyboard access at that zoom. The preferences suite ran eleven clean axe scans. |
| [A5 owner navigation](sprint-792-owner-navigation-evidence.md) and privacy | The signed-out keyboard journey reached the provider redirect. A fixture callback exercised the real session handoff and returned the owner to the root. Tab and Enter opened My pages, the main profile and four configured circle previews, including refresh. An offline-owner fixture showed the same circle's default. The copied-link denial fixtures returned matching 404 bytes for an anonymous visitor and an authenticated active member. The Go suite retained root GET/HEAD, hidden/unknown parity, denial/cache checks and normal viewer selection. |

## Comparison with earlier candidates

| Candidate | What changed or was learned |
| --- | --- |
| A5 integrated dev `d6865b759770d35c84bdec5ec3975b81abf13631` | Reuses the A5 tree `851cf7f9410ef8e5f822d7912f491bb505292ec8`. The served baseline passed 49 profile tests plus two browser fixtures, including nine clean axe scans. A separate browser-default font probe left the main paragraph at 16px. Archive `3c0d2dbb3ffeea3413e7d37d936fa3af8a2ba2cbd5c06c8d604177e69806fe12`, transcript `acaf01b9fb1bcbab095b200cc68cba5073d4c9cc4902132ba6cfd69de587eb2f`. |
| Private A4 harness `d7b6fe8b677d9b7c870dd2baad5ac53f890b7edc` | Added independently runnable tests for the owner session, same-circle fallback and denied previews. Passed 52 tests with zero skips. Transcript `e7abfa5a0ed631915d9708b6aa3f46360be4ada2c67cff994adb3e83fbb7ec70`. |
| A3 `5a9f848e897402807b7efbfb625719681a055f7d` with A4 tests `27b4f0675d57bc48533f20d5944dad347eeee889` | The focused settings suite passed, including 11 clean axe scans. The aggregate rehearsal exposed the older shared-chrome color token regression. The integrated candidate includes A2's correction from `f22305f`. Focused transcript `4ce8a9479f3669ca5dfb51a828d63cce5a8e82cb257d1018ca5ae9596755c826`. |

## Remaining evidence

Manual screen-reader and participant sessions are follow-up. For each, record the candidate, browser, assistive technology and version, task, observed outcome and any correction requiring retest. The following questions remain open after these sampled runs. Firefox, Safari and manual screen-reader sessions were outside the measured browser sample.

| WCAG 2.2 criteria | Evidence still needed |
| --- | --- |
| 1.3.1 Info and Relationships, 1.3.2 Meaningful Sequence, 2.4.6 Headings and Labels, 4.1.2 Name, Role, Value, 4.1.3 Status Messages | With a supported browser/screen-reader pair, navigate by heading and landmark. Check whether the names distinguish account pages and previews and whether the reading settings announce their names and current values intelligibly. Listen for the applied and reset status messages while focus stays on the control. |
| 1.4.3 Contrast (Minimum), 1.4.11 Non-text Contrast, 2.4.7 Focus Visible, 2.4.11 Focus Not Obscured (Minimum) | Inspect focus and component boundaries in all personalized states. Style and center-point checks cover sampled elements and cannot establish perceptibility across a whole control or theme. |
| 1.4.4 Resize Text, 1.4.10 Reflow, 1.4.12 Text Spacing | Inspect retained content, individual clipped lines, overlapping controls and operability across the settings states at zoom and with user spacing overrides. |
| 2.4.1 Bypass Blocks, 2.4.4 Link Purpose (In Context), 2.5.8 Target Size (Minimum) | Check how well the bypass link supports repeated journeys, whether link purposes are understandable in context, and whether each small target has sufficient spacing or an applicable exception. |
| 2.1.1 Keyboard, 2.1.2 No Keyboard Trap, 2.4.3 Focus Order | Observe how a screen-reader user moves between groups and returns to reading after reset. Ask whether focus and reading position remain predictable after changes. |

Ask participants whether they can discover Sign in, distinguish following their device from a saved preference, recover the default and identify which circle they are previewing. The test provider handoff leaves the provider's own authentication interface outside the evaluated scope. The representative sample and its limits follow the [WCAG evaluation methodology](https://www.w3.org/TR/wcag-em-2/) and [Playwright accessibility guidance](https://playwright.dev/docs/accessibility-testing).

## Later owner-card pilot and release train

For an owner-card candidate, attach the rendered check result to the existing `shape_verify` result for the candidate ID, revision and document digest. Run it against that circle's isolated, authenticated `shape_preview`. Include the tested inputs, findings and unresolved manual questions with the preview the owner reviews. A changed revision or digest requires new evidence. The owner makes the existing explicit approval decision and the trusted verifier reruns at approval. See the [owner-card shaping flow](design-niwota-profile-page.md).

After the authorized coordinated release, record the deployed revision and UTC time in the hosted train packet. In a fresh signed-out browser load the live root, verify HTTP 200 and the expected heading and landmarks, Tab to Sign in and activate it. Record the real provider redirect and root return target, without session or OAuth values. The post-release result is pending.
