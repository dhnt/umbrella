#!/usr/bin/env python3
"""Exercise gateway discovery from an origin with the V5 skill index."""

import argparse
import hashlib
import json
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener, urlopen

GATEWAY = "https://ai.dhnt.io"
CARD_PATH = "/.well-known/mcp/server-card.json"
SKILL = "bashy-shapeware"
MAX_RESPONSE = 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def check(origin, mirror, gateway_mirror=None):
    # Mirror redirects are followed in logical URL space so the portal and the
    # gateway can have distinct ingress while every request stays on the mirror.
    opener = build_opener(ProxyHandler({}), NoRedirect())

    def mirror_request(url):
        logical_origin = urlsplit(url)
        authority = urlunsplit((logical_origin.scheme, logical_origin.netloc, "", "", ""))
        require(authority in {origin, GATEWAY}, "redirect leaves discovery origins")
        target = urlsplit(gateway_mirror if gateway_mirror and authority == GATEWAY else mirror)
        address = urlunsplit((target.scheme, target.netloc, logical_origin.path, logical_origin.query, ""))
        return Request(address, headers={"Host": logical_origin.netloc})

    def fetch(url):
        for _ in range(5):
            try:
                response = opener.open(mirror_request(url), timeout=5) if mirror else urlopen(url, timeout=5)
            except HTTPError as exc:
                with exc:
                    location = exc.headers.get("Location")
                    if not mirror or exc.code not in {301, 302, 303, 307, 308} or not location:
                        raise
                    url = urljoin(url, location)
                    continue
            with response:
                body = response.read(MAX_RESPONSE + 1)
            require(len(body) <= MAX_RESPONSE, "discovery response exceeds 1 MiB")
            return body
        raise ValueError("too many mirror redirects")

    card = json.loads(fetch(urljoin(origin, CARD_PATH)))
    connection = card["connect"]
    endpoint = connection["endpoint"]
    require(endpoint == GATEWAY + "/mcp", "unexpected gateway endpoint")
    require(connection["transport"] == "streamable-http", "wrong MCP transport")
    require(connection["authentication"] == "OAuth 2.1", "wrong gateway authentication")
    require("CIMD" in connection["client_registration"], "missing CIMD discovery")

    resource = connection["oauth_protected_resource"]
    require(resource == GATEWAY + "/.well-known/oauth-protected-resource", "unexpected resource metadata URL")
    metadata = json.loads(fetch(resource))
    require(metadata["resource"] == endpoint, "resource metadata names a different endpoint")
    require(bool(metadata["authorization_servers"]), "no authorization server advertised")

    index = connection["skills_index"]
    require(index == GATEWAY + "/.well-known/agent-skills/index.json", "unexpected skill index URL")
    skills = json.loads(fetch(index))["skills"]
    matches = [entry for entry in skills if entry.get("name") == SKILL]
    require(len(matches) == 1, "skill index must have exactly one bashy-shapeware entry")
    skill = urljoin(index, matches[0]["url"])
    require(skill == connection["skill"] and skill.startswith(GATEWAY + "/"), "skill URL mismatch")
    digest = "sha256:" + hashlib.sha256(fetch(skill)).hexdigest()
    require(digest == matches[0]["digest"], "V5 skill digest mismatch")
    print(f"PASS gateway discovery from {origin}: {endpoint}, OAuth 2.1/CIMD, {SKILL} {digest}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("origin", choices=[GATEWAY, "https://dhnt.io"])
    parser.add_argument("--mirror", help="fleet mirror origin for fetching the public paths")
    parser.add_argument("--gateway-mirror", help="separate canonical gateway mirror for a portal ingress probe")
    args = parser.parse_args()
    if args.gateway_mirror and not args.mirror:
        parser.error("--gateway-mirror requires --mirror")
    try:
        check(args.origin, args.mirror, args.gateway_mirror)
    except (KeyError, TypeError, ValueError, URLError, TimeoutError) as exc:
        parser.exit(1, f"FAIL gateway discovery: {exc}\n")


if __name__ == "__main__":
    main()
