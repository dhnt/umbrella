"""Reference fixture for docs/cimd-wire-contract.md (Sprint 767 V4).

Stdlib-only executable form of the public CIMD wire contract. This is not
the gateway: the hosted authorization server implements the same rules.
Tests inject an in-process fetcher, so no network is used.
"""
from __future__ import annotations

import base64
import hashlib
import ipaddress
import json
import time
import urllib.parse
import urllib.request
from dataclasses import dataclass, field

MAX_BODY_BYTES = 32 * 1024
FETCH_TIMEOUT_SECONDS = 5.0
MAX_REDIRECTS = 3
DEFAULT_CACHE_SECONDS = 300
MIN_CACHE_SECONDS = 60
MAX_CACHE_SECONDS = 3600
NEGATIVE_CACHE_SECONDS = 30
ALLOWED_SCOPES = frozenset({"mcp:read", "mcp:write"})


class CIMDError(Exception):
    def __init__(self, error: str):
        super().__init__(error)
        self.error = error


@dataclass
class ClientMetadata:
    client_id: str
    redirect_uris: tuple
    client_name: str = ""


def _is_loopback_name(host: str) -> bool:
    return host == "localhost" or host.endswith(".localhost")


def validate_client_id_url(client_id: str) -> urllib.parse.ParseResult:
    if not isinstance(client_id, str) or not client_id:
        raise CIMDError("invalid_client")
    parts = urllib.parse.urlparse(client_id)
    if parts.scheme != "https" or not parts.hostname:
        raise CIMDError("invalid_client")
    if parts.username or parts.password or parts.fragment:
        raise CIMDError("invalid_client")
    host = parts.hostname.lower()
    if _is_loopback_name(host):
        raise CIMDError("invalid_client")
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        ip = None
    if ip is not None and not ip.is_global:
        raise CIMDError("invalid_client")
    return parts


def _max_age(cache_control: str | None) -> int:
    if cache_control:
        for directive in cache_control.split(","):
            directive = directive.strip()
            if directive.startswith("max-age="):
                try:
                    return max(MIN_CACHE_SECONDS,
                               min(MAX_CACHE_SECONDS, int(directive[8:])))
                except ValueError:
                    break
    return DEFAULT_CACHE_SECONDS


def parse_metadata(client_id: str, body: bytes,
                   cache_control: str | None = None) -> tuple:
    if len(body) > MAX_BODY_BYTES:
        raise CIMDError("invalid_client")
    try:
        doc = json.loads(body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        raise CIMDError("invalid_client_metadata") from None
    if not isinstance(doc, dict):
        raise CIMDError("invalid_client_metadata")
    if doc.get("client_id") != client_id:
        raise CIMDError("invalid_client_metadata")
    redirects = doc.get("redirect_uris")
    if (not isinstance(redirects, list) or not redirects
            or any(not isinstance(u, str) or not urllib.parse.urlparse(u).scheme
                   for u in redirects)):
        raise CIMDError("invalid_client_metadata")
    grant_types = doc.get("grant_types")
    if grant_types is not None and "authorization_code" not in grant_types:
        raise CIMDError("invalid_client_metadata")
    response_types = doc.get("response_types")
    if response_types is not None and "code" not in response_types:
        raise CIMDError("invalid_client_metadata")
    auth_method = doc.get("token_endpoint_auth_method")
    if auth_method is not None and auth_method != "none":
        raise CIMDError("invalid_client_metadata")
    name = doc.get("client_name")
    meta = ClientMetadata(client_id=client_id,
                          redirect_uris=tuple(redirects),
                          client_name=name if isinstance(name, str) else "")
    return meta, _max_age(cache_control)


def is_public_address(text: str) -> bool:
    """True only for a globally routable unicast address."""
    try:
        ip = ipaddress.ip_address(text)
    except ValueError:
        return False
    return bool(ip.is_global and not ip.is_multicast
                and not ip.is_unspecified and not ip.is_reserved
                and not ip.is_loopback and not ip.is_link_local
                and not ip.is_private)


@dataclass
class FetchResponse:
    status: int
    headers: dict
    body: bytes


class ValidatedFetcher:
    """Fetch a CIMD document enforcing destination policy at connect time.

    resolver(host, port, timeout_seconds) -> iterable of address strings
    dialer(address, port, server_hostname, timeout_seconds) -> FetchResponse
    The dialer must connect to the given validated address while verifying
    TLS against server_hostname. One deadline covers resolution, every
    redirect hop, and the body read.
    """

    def __init__(self, resolver, dialer, clock=time.monotonic,
                 timeout_seconds: float = FETCH_TIMEOUT_SECONDS):
        self._resolver = resolver
        self._dialer = dialer
        self._clock = clock
        self._timeout = timeout_seconds

    def _remaining(self, deadline: float) -> float:
        left = deadline - self._clock()
        if left <= 0:
            raise CIMDError("invalid_client")
        return left

    def __call__(self, client_id: str) -> tuple:
        deadline = self._clock() + self._timeout
        url = client_id
        for hop in range(MAX_REDIRECTS + 1):
            parts = validate_client_id_url(url)
            host = parts.hostname.lower()
            port = parts.port or 443
            try:
                literal = ipaddress.ip_address(host)
            except ValueError:
                literal = None
            if literal is not None:
                addresses = [host]
            else:
                addresses = list(self._resolver(
                    host, port, self._remaining(deadline)) or [])
            if not addresses:
                raise CIMDError("invalid_client")
            # Refuse the whole fetch if any candidate is non-public, and
            # never dial a name: only a previously validated address.
            for address in addresses:
                if not is_public_address(str(address)):
                    raise CIMDError("invalid_client")
            path = parts.path or "/"
            if parts.query:
                path += "?" + parts.query
            response = self._dialer(str(addresses[0]), port, host,
                                     self._remaining(deadline), path)
            self._remaining(deadline)
            if response.status in (301, 302, 303, 307, 308):
                if hop == MAX_REDIRECTS:
                    raise CIMDError("invalid_client")
                location = response.headers.get("location")
                if not location:
                    raise CIMDError("invalid_client")
                url = urllib.parse.urljoin(url, location)
                continue
            if response.status != 200:
                raise CIMDError("invalid_client")
            if len(response.body) > MAX_BODY_BYTES:
                raise CIMDError("invalid_client")
            return response.body, response.headers.get("cache-control")
        raise CIMDError("invalid_client")


def _socket_resolver(host, port, timeout_seconds):
    import socket
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    return sorted({info[4][0] for info in infos})


def _tls_dialer(address, port, server_hostname, timeout_seconds, path="/"):
    import socket
    import ssl
    context = ssl.create_default_context()
    raw = socket.create_connection((address, port), timeout=timeout_seconds)
    try:
        raw.settimeout(timeout_seconds)
        with context.wrap_socket(raw, server_hostname=server_hostname) as tls:
            tls.sendall(b"GET " + path.encode() + b" HTTP/1.1\r\nHost: " +
                        server_hostname.encode() +
                        b"\r\nAccept: application/json\r\n"
                        b"Connection: close\r\n\r\n")
            chunks = []
            total = 0
            while True:
                chunk = tls.recv(16384)
                if not chunk:
                    break
                chunks.append(chunk)
                total += len(chunk)
                if total > MAX_BODY_BYTES + 65536:
                    break
    except (OSError, ssl.SSLError):
        raise CIMDError("invalid_client") from None
    raw_bytes = b"".join(chunks)
    head, _, body = raw_bytes.partition(b"\r\n\r\n")
    lines = head.decode("iso-8859-1", "replace").split("\r\n")
    try:
        status = int(lines[0].split()[1])
    except (IndexError, ValueError):
        raise CIMDError("invalid_client") from None
    headers = {}
    for line in lines[1:]:
        key, _, value = line.partition(":")
        if key:
            headers[key.strip().lower()] = value.strip()
    if "chunked" in headers.get("transfer-encoding", ""):
        decoded = b""
        rest = body
        while True:
            size_line, _, rest = rest.partition(b"\r\n")
            try:
                size = int(size_line.strip() or b"0", 16)
            except ValueError:
                raise CIMDError("invalid_client") from None
            if size == 0:
                break
            decoded += rest[:size]
            rest = rest[size + 2:]
        body = decoded
    return FetchResponse(status=status, headers=headers, body=body)


def urllib_fetcher(client_id: str) -> tuple:
    """Production-shaped fetcher: validated resolution plus pinned dial."""
    return ValidatedFetcher(_socket_resolver, _tls_dialer)(client_id)


@dataclass
class MetadataCache:
    fetcher: object
    clock: object = time.monotonic
    _entries: dict = field(default_factory=dict)
    _negative: dict = field(default_factory=dict)

    def resolve(self, client_id: str) -> ClientMetadata:
        validate_client_id_url(client_id)
        now = self.clock()
        hit = self._entries.get(client_id)
        if hit and hit[1] > now:
            return hit[0]
        if self._negative.get(client_id, 0) > now:
            raise CIMDError("invalid_client")
        try:
            body, cache_control = self.fetcher(client_id)
            meta, ttl = parse_metadata(client_id, body, cache_control)
        except CIMDError:
            self._negative[client_id] = now + NEGATIVE_CACHE_SECONDS
            raise
        self._entries[client_id] = (meta, now + ttl)
        return meta

    def authorize(self, client_id: str, redirect_uri: str,
                  scopes) -> ClientMetadata:
        meta = self.resolve(client_id)
        if redirect_uri not in meta.redirect_uris:
            raise CIMDError("invalid_redirect_uri")
        if not set(scopes or ()) <= ALLOWED_SCOPES:
            raise CIMDError("invalid_scope")
        return meta


def s256_challenge(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode()).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode()


@dataclass
class FakeAuthorizationServer:
    """Minimal authorization-code + PKCE flow over CIMD and DCR clients."""

    cache: MetadataCache
    dcr_redirect_allowlist: frozenset = frozenset()
    _dcr_clients: dict = field(default_factory=dict)
    _codes: dict = field(default_factory=dict)
    _tokens: dict = field(default_factory=dict)
    _seq: int = 0

    def metadata(self) -> dict:
        return {
            "client_id_metadata_document_supported": True,
            "registration_endpoint": "https://gateway.example/register",
            "authorization_endpoint": "https://gateway.example/authorize",
            "token_endpoint": "https://gateway.example/token",
            "code_challenge_methods_supported": ["S256"],
        }

    def register_dynamic_client(self, redirect_uris) -> str:
        if not redirect_uris or any(
                u not in self.dcr_redirect_allowlist for u in redirect_uris):
            raise CIMDError("invalid_redirect_uri")
        self._seq += 1
        client_id = f"dcr-client-{self._seq}"
        self._dcr_clients[client_id] = tuple(redirect_uris)
        return client_id

    def _client_redirects(self, client_id, redirect_uri):
        if client_id.startswith("https://"):
            return self.cache.authorize(client_id, redirect_uri, ()).redirect_uris
        redirects = self._dcr_clients.get(client_id)
        if redirects is None:
            raise CIMDError("invalid_client")
        if redirect_uri not in redirects:
            raise CIMDError("invalid_redirect_uri")
        return redirects

    def authorize(self, client_id, redirect_uri, code_challenge,
                  code_challenge_method="S256") -> str:
        self._client_redirects(client_id, redirect_uri)
        if code_challenge_method != "S256" or not code_challenge:
            raise CIMDError("invalid_request")
        self._seq += 1
        code = f"code-{self._seq}"
        self._codes[code] = (client_id, redirect_uri, code_challenge)
        return code

    def token(self, code, client_id, redirect_uri, code_verifier) -> str:
        bound = self._codes.pop(code, None)
        if bound is None:
            raise CIMDError("invalid_grant")
        if bound[0] != client_id or bound[1] != redirect_uri:
            raise CIMDError("invalid_grant")
        if s256_challenge(code_verifier) != bound[2]:
            raise CIMDError("invalid_grant")
        self._seq += 1
        token = f"access-{self._seq}"
        self._tokens[token] = client_id
        return token

    def tools_list(self, access_token) -> list:
        if access_token not in self._tokens:
            raise CIMDError("invalid_token")
        return ["hosts", "run", "delegate", "task", "reply", "approve", "cancel"]
