# Framing policy for ai.dhnt.io pages: wire contract

Sprint: #767, Story V16 (`411bf7cbd191`). Owner ruling 2026-12-01. Status:
public wire contract. The implementation lives in the hosted repository; this
document is the public record of what a browser, an embedding tool and the V8
end-to-end test can rely on. No hosted internals are recorded here.

## Why

The embedding check found that ai.dhnt.io pages sent no `X-Frame-Options` and
no `Content-Security-Policy: frame-ancestors`, so any site could frame them.
That is a clickjacking risk on the sign-in, approval and console pages. This
contract closes it and names the only two exceptions.

## The header

Every response from the hosted plane carries a `Content-Security-Policy`
header with a `frame-ancestors` directive. It is sent on every status,
including redirects and errors, and on proxied app views.

| Page class | Paths | `frame-ancestors` |
|---|---|---|
| Protected | sign-in and provider callback (`/cloud/*`, operator sign-in), OAuth consent and the authorization server (`/authorize`, `/token`, `/register`, `/revoke`), approval pages, the admin and management console, the account API | `'none'`, always |
| App and card views | a shared app or card served through the plane (`/matrix/h/<host>/app/<name>/...`, `/h/<owner>/app/<name>/...`) | `'self'` plus the configured app origins |
| Page | everything else, including the public pages and the page being shaped | `'self'` |

Rules that hold for every class:

- A protected page sends `'none'` whatever the request carries. No session,
  mode, parameter or configuration entry makes it frameable.
- No wildcard is ever sent. Every allowed source is one exact origin
  (scheme, host and optional port).
- The policy is added next to any policy the page or a proxied app already
  sends. A browser enforces all of them, so the result is never wider than
  this contract and never wider than what the page itself asked for. A page
  that sends `X-Frame-Options: DENY` or `SAMEORIGIN` keeps that meaning.
- `X-Frame-Options` is also sent for older browsers when it can say the same
  thing: `DENY` with `'none'`, `SAMEORIGIN` with `'self'` alone. It is
  omitted when extra origins are allowed, because it cannot list them.

A page framed by an origin that is not listed is refused by the browser.

## The two lists

Both lists are configuration of the deployment, never code. An entry must be
an exact `https` origin (`http` is accepted only for a loopback development
tool). An entry with a wildcard, a path, a query or credentials is dropped.

1. **App origins.** Origins allowed to frame app and card views only: the
   vendor MCP Apps sandbox origins (V7) and the integrators already
   registered for app embedding. They never frame a plain page and never a
   protected page.
2. **Developer origins.** Per developer id, the origins that developer
   registered to frame their own shaping session, for example their tool or
   workbench. A developer is a member with shaping rights; having an entry in
   this list is what grants the exception.

## Shaping session

A developer origin is added only when the request for the framed document
carries a valid shaping session bound to that developer id.

1. The developer's tool, signed in as the developer, calls
   `POST /api/v1/shaping/frame-sessions`. The answer is `201` with

   ```json
   {"code": "<opaque>", "expires_in": 60, "origins": ["https://workbench.example"]}
   ```

   `403` when the caller has no registered origins, `401` when not signed in.
2. The tool frames the page with the code on the document URL:
   `https://<host>/<page>?frame_session=<code>`.
3. The response for that document sends `frame-ancestors 'self'` plus exactly
   the origins registered for that developer id, and nothing else.

The code is opaque, single-use and short-lived. A second load, an expired
code, an unknown code, or a code whose developer is no longer an active
member gets the default header, so the frame is refused. Only a `GET`
document load redeems a code. A code presented to a protected page is
ignored and stays unspent.

## Sign-in inside a frame

The sign-in, consent and approval pages are never framed, so a person signs
in and approves at the top level. A framed page gets its identity from the
single-use handoff code on its URL. The plane does not set or read a
third-party cookie for a framed page.

## What the tests assert

Unit tests in the hosted repository cover the header per page class and
mode, the refusal of an unlisted origin, the developer exception with a
valid, spent, expired and forged session, and that protected pages stay
`'none'` with a session. A guardrail test walks the route table and fails
when a sign-in, consent, approval or admin route is not in the protected
class.

The V8 end-to-end test covers two cases on the fleet mirror:

- **Refused frame**: a page on an unlisted origin frames a plane page; the
  response carries `frame-ancestors 'self'` and the browser blocks it.
- **Allowed frame**: a page on a registered developer origin mints a shaping
  session, frames the shaping page with the code, and the frame loads. The
  same URL loaded again is refused.

## Deployment notes

- Ships with the coordinated release train, not per sprint.
- Before the train deploys, every integrator that frames an app view today
  must be in the app origin list; an unlisted integrator is refused from
  that release on.
