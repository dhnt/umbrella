# Client ID Metadata Documents (CIMD) — gateway wire contract

Sprint: #767, Story V4 (`57160913bb32`). Status: public wire contract. The
authorization-server implementation lives in the hosted repository; this
document is the only public record of its CIMD behaviour, and hosted code is
built and reviewed against it. No hosted internals are recorded here.

## Why

The MCP authorization specification revision 2026-07-28 prefers Client ID
Metadata Documents (draft-ietf-oauth-client-id-metadata-document) and
deprecates Dynamic Client Registration (DCR, RFC 7591). A newer vendor client
may therefore present only a CIMD `client_id`. The Sprint 646 gateway
authorization server supported DCR only (CIMD was a stated non-goal of todo
`65e122506d13`); this contract adds CIMD beside DCR without changing the DCR
path.

## Discovery

`GET https://<gateway-host>/.well-known/oauth-authorization-server` (RFC 8414)
advertises, in addition to every field it already carries:

```json
"client_id_metadata_document_supported": true
```

`registration_endpoint` stays advertised. A client chooses exactly one
registration model per authorization attempt:

- **CIMD**: its `client_id` is an HTTPS URL (see below); it never calls
  `registration_endpoint`.
- **DCR**: it registers as before and uses the issued opaque `client_id`.

The protected-resource document (RFC 9728) and the `/mcp` endpoint do not
change.

## The CIMD client_id

A CIMD `client_id` is a single HTTPS URL with:

- scheme exactly `https`;
- no userinfo and no fragment;
- a host that is not an IP literal in a private, loopback, link-local or
  reserved range, and not a loopback name (`localhost` or a subdomain of it).

Anything else presented as a URL-shaped `client_id` is refused with
`invalid_client` (HTTP 400 at the token endpoint, an `error` redirect or
400 at the authorization endpoint as below); it never falls back to DCR
lookup, so a failed CIMD fetch cannot be downgraded into a registration.

## Fetching the metadata document

On first use of a CIMD `client_id` (and after cache expiry) the
authorization server fetches the URL itself:

| Limit | Value |
|---|---|
| Method | `GET`, `Accept: application/json` |
| Lookup + connect + read timeout | 5 s total per fetch, including name resolution and every redirect hop |
| Response body | at most 32 KiB; a larger body is refused, never truncated-and-parsed |
| Redirects | at most 3; every hop stays `https`; the document is read from the final response |
| Status | only `200` is accepted |

Fetch failures (timeout, non-200, oversize, redirect loop, TLS failure)
refuse the request with `invalid_client`; no partial metadata is used.

SSRF discipline (enforced on the actual connection, verified with offline
resolver/dialer fakes): resolve the host once per hop under the total fetch
deadline; refuse the fetch before dialing if any resolved candidate is a
private, loopback, link-local, multicast, unspecified, reserved or other
non-public address; dial only a previously validated address, never the
name, while TLS certificate verification still uses the original hostname;
and re-run the same resolution, validation and budget checks on every
redirect hop, so neither a DNS change between check and connect nor a
redirect can steer the fetch inward. The metadata document is data, never code: it is
parsed as JSON only and none of its fields are dereferenced as URLs except
`redirect_uris` comparison strings (compared, never fetched).

## Validation

The parsed document must be a JSON object satisfying all of:

1. `client_id` is a string **exactly equal** to the requested `client_id`
   URL (byte-for-byte after fetching; no normalization beyond the fetch
   itself). A mismatch — including a document that names a different URL,
   a missing field, or a non-string — is refused with
   `invalid_client_metadata`.
2. `redirect_uris` is a non-empty array of absolute URI strings. Each
   authorization request's `redirect_uri` must be **exactly equal** to one
   entry; no prefix, pattern or default matching. A request whose
   `redirect_uri` matches no entry is refused with
   `invalid_redirect_uri` before any consent screen, and no code is issued.
3. `grant_types`, when present, contains `authorization_code`;
   `response_types`, when present, contains `code`.
4. `token_endpoint_auth_method`, when present, is `none`. CIMD clients on
   this gateway are public clients: PKCE S256 is mandatory and no client
   secret is issued or accepted for a CIMD `client_id`. A document asking
   for a secret-based method is refused with `invalid_client_metadata`.
5. `scope`, when present, is a space-separated string; requested scopes
   outside `mcp:read` / `mcp:write` are refused as before for every client.

`client_name` and other descriptive fields are display data only. Unknown
fields are ignored. Descriptive fields never widen scope, redirect or
audience decisions.

## Caching

Validated documents are cached by exact `client_id` URL:

- honour `Cache-Control: max-age`, clamped to [60 s, 3600 s];
- with no usable `max-age`, cache for 300 s;
- failures are negatively cached for 30 s, so a flapping metadata host
  cannot turn every authorization attempt into an outbound fetch;
- a cache entry is re-validated in full on expiry (rules 1–5 above);
- eviction never changes an in-flight authorization: a code already issued
  keeps the redirect and PKCE binding it was issued under.

## Authorization-code + PKCE flow (CIMD client)

Identical to the existing flow except step 1:

1. The client sends `client_id=<https URL>`, `redirect_uri`,
   `response_type=code`, `code_challenge`, `code_challenge_method=S256`,
   `resource=https://<gateway-host>/mcp` and the requested scopes to the
   `authorization_endpoint`. The server resolves the client from its
   metadata document (cache or fetch) and validates the redirect (above)
   **before** showing consent.
2. The member signs in and consents as today; the issued code is bound to
   the CIMD `client_id`, the exact `redirect_uri`, the PKCE challenge,
   the resource and the member.
3. The client redeems the code at the `token_endpoint` with
   `code_verifier` (S256 verified), `client_id` equal to the same URL and
   the same `redirect_uri`. Access and rotating refresh tokens are issued
   with the same semantics as for DCR clients.
4. The client calls `tools/list` on `/mcp` with the access token. Only the
   tools its scopes allow are listed, as for every client.

Errors reuse the existing OAuth error surface: `invalid_client`,
`invalid_client_metadata`, `invalid_redirect_uri`, `invalid_grant`
(bad verifier, replayed or expired code) and `invalid_scope`. No CIMD
failure returns a registration, a code, or a token.

## DCR regression contract

Nothing about DCR changes: `registration_endpoint` behaviour, the redirect
allowlist, issued opaque `client_id`s and their token semantics are the
Sprint 646 behaviour. A DCR client and a CIMD client may hold grants for
the same member concurrently; neither path reads the other's client store.

## Acceptance mapping

| Acceptance clause | How it is shown |
|---|---|
| Fake client using only CIMD completes authorization-code + PKCE and calls `tools/list` | Reference e2e in `script/cimd/test_cimd_contract.py` (`test_cimd_only_client_completes_pkce_flow_and_tools_list`); hosted implementation re-runs the same scenario on the gate host |
| Mismatched `client_id` or redirect refused | Same suite: document naming another URL, and a `redirect_uri` absent from the document, are each refused before a code exists |
| DCR client still passes | Same suite: `test_dcr_client_still_registers_and_completes_flow`; Sprint 646 gateway scenario stays the regression guard |
| Fleet-mirror scenario green | One fleet-mirror e2e on the gate host against the hosted implementation, recorded there; live vendor checks are operator / release-train items, not sprint acceptance |

The reference in `script/cimd/` is a contract fixture, not the gateway: it
exists so every reader can execute the rules above against fake clients
with no hosted code, no credentials and no network beyond loopback fakes
injected in-process.

## Non-goals

- No vendor-specific code or per-vendor client allowlist for CIMD; any
  conforming metadata document is accepted.
- No removal or deprecation of DCR on this gateway.
- No `private_key_jwt` or secret-based CIMD client authentication.
- No fetching of any URL from a metadata document other than the
  `client_id` URL itself.
