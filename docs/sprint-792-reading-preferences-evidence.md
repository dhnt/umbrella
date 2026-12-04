# Niwota reading preferences evidence

The optional Display settings panel on the public root offers independent
Text size and Motion controls. Both start at Follow system. Larger text and
Reduce motion apply immediately. Reset restores system behavior. The page
keeps its server-rendered content and Sign in when JavaScript is disabled.

The settings persist in the browser's local storage. They are independent
of any signed-in account and leave profile visibility and publication
untouched. The setting and reset operations produced no network requests in
the browser gate. The operating system's reduced-motion setting remained
in effect when the visitor followed the system.

## Frozen gate results

The Linux gate served hosted dev
`a3ed3860abb13a2588774888a4425315d8d504b3`. This includes A3's client-only
settings change rebased onto the reviewed A2 chrome. The aggregate gate passed
53 tests and subtests with zero skips or failures. The restrictions and
exact digest are in the [release-gate evidence](sprint-792-release-gate.md).

| Check | Result |
| --- | --- |
| Keyboard controls | Native Text size and Motion radio groups exposed their names and states. Arrow keys selected all four combinations. |
| Immediate presentation and reload | Larger text raised the main paragraph from 16 px to 20 px. Each combination survived reload. Reset restored both system defaults. |
| Browser isolation | A fresh visitor started at the defaults. With storage blocked, settings worked for the current page and reload restored defaults. |
| Device and browser combinations | The gate exercised light and dark themes, reduced motion, forced colors, text spacing, 320 CSS px and 200% native Chrome zoom. |
| Default experience | With JavaScript disabled the panel stayed hidden, while the root content, skip link and Sign in remained usable. Profile and common 404 fixtures retained their existing script policy and visibility behavior. |

The preferences browser gate reported 11 axe scans with zero violations and
zero incomplete rules. These results cover Chrome 157, the tested settings and
the fixture paths. Actual screen-reader announcements and usability sessions
with people with disabilities remain follow-up, along with the applicable
criteria listed in the release-gate evidence.
