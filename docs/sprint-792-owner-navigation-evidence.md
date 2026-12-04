# Niwota owner navigation gate

On December 4, 2026, the Linux gate passed the owner-navigation checks for hosted candidate `1fadbec`, based on dev `cc0346e`. The changed Go files on the gate matched the candidate by SHA-256.

| Check | Observed result |
| --- | --- |
| Keyboard journey | Chrome 157 and Playwright 1.65.3 followed Sign in from the anonymous root. The login endpoint selected the configured provider. A fixture supplied the callback handoff, and the real handoff endpoint established the session and returned to the root. Tab and Enter opened My pages, the main profile and four named circle previews. Every opened card refreshed successfully. |
| Account configurations | Zero cards showed the setup link. A circle-only account linked its circle without a main link. A main card with two circles linked all three. Reading the list for a new account did not provision a profile. |
| Effective page | The approved circle preview matched the approved bytes. When the owner host dropped the read, the preview showed the same circle's default card. The ordinary owner URL selected the main card. |
| Privacy | Anonymous and other-account requests, including active circle members, could not open a copied owner preview. Direct GET and HEAD denials matched the common missing response. Each signed-in account saw only its own list. Responses carried private, no-store cache policy. Reading preserved the profile revision. |

The focused run used Go 1.27.4 and `go test -count=1 -run Profile ./internal/server` from the hosted hub module. All 49 tests and subtests passed with zero skips. The browser run used the candidate router over local TLS with a fixture account and paced page reloads to respect the existing rate limiter.

The hosted release playbook now includes the signed-out root, provider sign-in and return, keyboard navigation, circle preview refresh, copied-link denial and cache checks. Production verification belongs to the coordinated train.
