# Outpost pairing compatibility

The Cloudbox master responds to legacy `POST /api/register/exchange` requests
with HTTP 410 and the JSON error code `outpost_too_old`. On
`POST /api/v1/hosts/pair`, a reported release older than `v1.0.0-rc.31`
receives HTTP 422 with the same code. The error includes the installer command
for the reported operating system. Legacy requests without operating system
metadata receive both the macOS/Linux and Windows commands.

The gateway `hosts` tool reports the Outpost release when known. When a
paired host is behind the current promoted release, `hosts` and `next_steps`
offer an upgrade and reference `outpost-install-check-fix-upgrade`.
