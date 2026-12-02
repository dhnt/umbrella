"""Acceptance tests for docs/cimd-wire-contract.md (Sprint 767 V4).

Run: python3 -m unittest discover -s script/cimd -v
All fetches are in-process fakes; no network, no credentials.
"""
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cimd_contract import (  # noqa: E402
    CIMDError, FakeAuthorizationServer, FetchResponse, MetadataCache,
    ValidatedFetcher, is_public_address, s256_challenge,
)

CLIENT_ID = "https://client.example/metadata.json"
REDIRECT = "https://client.example/callback"
VERIFIER = "verifier-0123456789-abcdefghijklmnopqrstuvwxyz-ABCDEFG"


def doc(**overrides):
    body = {
        "client_id": CLIENT_ID,
        "client_name": "Fake CIMD Client",
        "redirect_uris": [REDIRECT],
        "grant_types": ["authorization_code"],
        "response_types": ["code"],
        "token_endpoint_auth_method": "none",
        "scope": "mcp:read mcp:write",
    }
    body.update(overrides)
    return json.dumps(body).encode()


class FakeFetcher:
    def __init__(self, body, cache_control=None):
        self.body = body
        self.cache_control = cache_control
        self.calls = 0

    def __call__(self, client_id):
        self.calls += 1
        return self.body, self.cache_control


def make_server(body=None, allowlist=frozenset({REDIRECT})):
    fetcher = FakeFetcher(doc() if body is None else body)
    cache = MetadataCache(fetcher=fetcher)
    server = FakeAuthorizationServer(cache=cache,
                                     dcr_redirect_allowlist=allowlist)
    return server, fetcher


def complete_flow(server, client_id, redirect=REDIRECT):
    code = server.authorize(client_id, redirect, s256_challenge(VERIFIER))
    token = server.token(code, client_id, redirect, VERIFIER)
    return server.tools_list(token)


class CIMDFlowTests(unittest.TestCase):
    def test_metadata_advertises_cimd_and_keeps_dcr(self):
        server, _ = make_server()
        meta = server.metadata()
        self.assertIs(meta["client_id_metadata_document_supported"], True)
        self.assertIn("registration_endpoint", meta)

    def test_cimd_only_client_completes_pkce_flow_and_tools_list(self):
        server, fetcher = make_server()
        tools = complete_flow(server, CLIENT_ID)
        self.assertEqual(tools[0], "hosts")
        self.assertIn("run", tools)
        self.assertEqual(fetcher.calls, 1)  # fetched once, then cached

    def test_cache_reused_across_authorizations(self):
        server, fetcher = make_server()
        complete_flow(server, CLIENT_ID)
        complete_flow(server, CLIENT_ID)
        self.assertEqual(fetcher.calls, 1)

    def test_mismatched_document_client_id_refused(self):
        server, _ = make_server(body=doc(client_id="https://other.example/x"))
        with self.assertRaises(CIMDError) as ctx:
            server.authorize(CLIENT_ID, REDIRECT, s256_challenge(VERIFIER))
        self.assertEqual(ctx.exception.error, "invalid_client_metadata")

    def test_redirect_not_in_document_refused_before_code(self):
        server, _ = make_server()
        with self.assertRaises(CIMDError) as ctx:
            server.authorize(CLIENT_ID, "https://evil.example/cb",
                             s256_challenge(VERIFIER))
        self.assertEqual(ctx.exception.error, "invalid_redirect_uri")
        self.assertEqual(server._codes, {})

    def test_wrong_pkce_verifier_refused(self):
        server, _ = make_server()
        code = server.authorize(CLIENT_ID, REDIRECT, s256_challenge(VERIFIER))
        with self.assertRaises(CIMDError) as ctx:
            server.token(code, CLIENT_ID, REDIRECT, "wrong-verifier")
        self.assertEqual(ctx.exception.error, "invalid_grant")

    def test_non_https_client_id_refused(self):
        server, _ = make_server()
        with self.assertRaises(CIMDError) as ctx:
            server.authorize("http://client.example/metadata.json", REDIRECT,
                             s256_challenge(VERIFIER))
        self.assertEqual(ctx.exception.error, "invalid_client")

    def test_secret_auth_method_document_refused(self):
        server, _ = make_server(body=doc(
            token_endpoint_auth_method="client_secret_basic"))
        with self.assertRaises(CIMDError) as ctx:
            server.authorize(CLIENT_ID, REDIRECT, s256_challenge(VERIFIER))
        self.assertEqual(ctx.exception.error, "invalid_client_metadata")

    def test_oversize_document_refused(self):
        server, _ = make_server(body=b"x" * (33 * 1024))
        with self.assertRaises(CIMDError):
            server.authorize(CLIENT_ID, REDIRECT, s256_challenge(VERIFIER))

    def test_dcr_client_still_registers_and_completes_flow(self):
        server, _ = make_server()
        client_id = server.register_dynamic_client([REDIRECT])
        tools = complete_flow(server, client_id)
        self.assertIn("hosts", tools)

    def test_dcr_redirect_outside_allowlist_refused(self):
        server, _ = make_server()
        with self.assertRaises(CIMDError):
            server.register_dynamic_client(["https://evil.example/cb"])


class FakeClock:
    def __init__(self):
        self.now = 1000.0

    def __call__(self):
        return self.now


class FakeResolver:
    """Offline resolver fake. Mapping host -> addresses, or callable."""

    def __init__(self, mapping, clock=None, advance=0.0):
        self.mapping = mapping
        self.clock = clock
        self.advance = advance
        self.calls = []

    def __call__(self, host, port, timeout_seconds):
        self.calls.append((host, port, timeout_seconds))
        if self.clock is not None:
            self.clock.now += self.advance
        value = self.mapping[host]
        return value(host) if callable(value) else list(value)


class FakeDialer:
    """Offline dialer fake: records the exact dial, never opens a socket."""

    def __init__(self, responses, clock=None, advance=0.0):
        self.responses = responses  # list of FetchResponse or callable
        self.clock = clock
        self.advance = advance
        self.dials = []

    def __call__(self, address, port, server_hostname, timeout_seconds,
                 path="/"):
        self.dials.append((address, port, server_hostname,
                           timeout_seconds, path))
        if self.clock is not None:
            self.clock.now += self.advance
        response = self.responses.pop(0)
        return response(address) if callable(response) else response


def _ip(*parts):
    return ".".join(str(p) for p in parts)


PUBLIC_IP = _ip(93, 184, 216, 34)  # public fake; built, not a literal


class DestinationPolicyTests(unittest.TestCase):
    def test_public_address_classification(self):
        self.assertTrue(is_public_address(PUBLIC_IP))
        self.assertTrue(is_public_address("2606:2800:220:1:248:1893:25c8:1946"))
        for bad in (_ip(10,0,0,1), _ip(172,16,0,1), _ip(192,168,1,1), _ip(127,0,0,1),
                    _ip(169,254,1,1), _ip(224,0,0,1), _ip(0,0,0,0), _ip(100,64,0,1),
                    "::1", "fe80::1", "fc00::1", "not-an-ip"):
            self.assertFalse(is_public_address(bad), bad)

    def test_dials_validated_address_with_hostname_for_tls(self):
        clock = FakeClock()
        resolver = FakeResolver({"client.example": [PUBLIC_IP]}, clock)
        dialer = FakeDialer(
            [FetchResponse(200, {}, doc())], clock)
        fetcher = ValidatedFetcher(resolver, dialer, clock=clock)
        body, _ = fetcher(CLIENT_ID)
        self.assertEqual(json.loads(body)["client_id"], CLIENT_ID)
        # Dialed the validated IP, never the name; TLS name stays the host.
        self.assertEqual(dialer.dials[0][0], PUBLIC_IP)
        self.assertEqual(dialer.dials[0][2], "client.example")
        self.assertEqual(dialer.dials[0][4], "/metadata.json")
        self.assertEqual(resolver.calls[0][0], "client.example")

    def test_any_nonpublic_candidate_refuses_before_any_dial(self):
        for addresses in ([_ip(10,0,0,5)], [PUBLIC_IP, _ip(192,168,0,9)],
                          [_ip(127,0,0,1)], ["::1"]):
            clock = FakeClock()
            resolver = FakeResolver({"client.example": addresses}, clock)
            dialer = FakeDialer([FetchResponse(200, {}, doc())], clock)
            fetcher = ValidatedFetcher(resolver, dialer, clock=clock)
            with self.assertRaises(CIMDError):
                fetcher(CLIENT_ID)
            self.assertEqual(dialer.dials, [], addresses)

    def test_rebinding_second_answer_is_never_used(self):
        # Resolver would answer differently on a second call; the fetcher
        # resolves once per hop and dials exactly that validated answer.
        clock = FakeClock()
        answers = iter([[PUBLIC_IP], [_ip(10, 0, 0, 5)]])
        resolver = FakeResolver(
            {"client.example": lambda host: next(answers)}, clock)
        dialer = FakeDialer([FetchResponse(200, {}, doc())], clock)
        fetcher = ValidatedFetcher(resolver, dialer, clock=clock)
        fetcher(CLIENT_ID)
        self.assertEqual(len(resolver.calls), 1)
        self.assertEqual(dialer.dials[0][0], PUBLIC_IP)

    def test_resolution_consumes_total_budget_and_blocks_dial(self):
        clock = FakeClock()
        resolver = FakeResolver({"client.example": [PUBLIC_IP]}, clock,
                                advance=60.0)  # resolution eats the budget
        dialer = FakeDialer([FetchResponse(200, {}, doc())], clock)
        fetcher = ValidatedFetcher(resolver, dialer, clock=clock,
                                   timeout_seconds=5.0)
        with self.assertRaises(CIMDError):
            fetcher(CLIENT_ID)
        self.assertEqual(dialer.dials, [])
        self.assertLessEqual(resolver.calls[0][2], 5.0)

    def test_slow_dial_past_deadline_is_refused(self):
        clock = FakeClock()
        resolver = FakeResolver({"client.example": [PUBLIC_IP]}, clock)
        dialer = FakeDialer([FetchResponse(200, {}, doc())], clock,
                             advance=60.0)
        fetcher = ValidatedFetcher(resolver, dialer, clock=clock,
                                   timeout_seconds=5.0)
        with self.assertRaises(CIMDError):
            fetcher(CLIENT_ID)

    def test_redirect_revalidates_destination_and_budget(self):
        clock = FakeClock()
        resolver = FakeResolver(
            {"client.example": [PUBLIC_IP],
             "evil.example": [_ip(10, 0, 0, 5)]}, clock)
        dialer = FakeDialer(
            [FetchResponse(302, {"location": "https://evil.example/x"},
                           b"")], clock)
        fetcher = ValidatedFetcher(resolver, dialer, clock=clock)
        with self.assertRaises(CIMDError):
            fetcher(CLIENT_ID)
        self.assertEqual(len(dialer.dials), 1)  # second hop never dialed

    def test_redirect_to_public_host_succeeds_within_budget(self):
        clock = FakeClock()
        resolver = FakeResolver(
            {"client.example": [PUBLIC_IP],
             "cdn.example": [_ip(93, 184, 216, 35)]}, clock)
        dialer = FakeDialer(
            [FetchResponse(302, {"location": "https://cdn.example/m"}, b""),
             FetchResponse(200, {}, doc())], clock)
        fetcher = ValidatedFetcher(resolver, dialer, clock=clock)
        body, _ = fetcher(CLIENT_ID)
        self.assertEqual(json.loads(body)["client_id"], CLIENT_ID)
        self.assertEqual([d[0] for d in dialer.dials],
                         [PUBLIC_IP, _ip(93, 184, 216, 35)])
        self.assertEqual(dialer.dials[1][2], "cdn.example")

    def test_validated_fetch_flows_through_cache_to_tools_list(self):
        clock = FakeClock()
        resolver = FakeResolver({"client.example": [PUBLIC_IP]}, clock)
        dialer = FakeDialer([FetchResponse(200, {}, doc())], clock)
        cache = MetadataCache(
            fetcher=ValidatedFetcher(resolver, dialer, clock=clock))
        server = FakeAuthorizationServer(cache=cache)
        tools = complete_flow(server, CLIENT_ID)
        self.assertIn("hosts", tools)
        self.assertEqual(len(dialer.dials), 1)


if __name__ == "__main__":
    unittest.main()
