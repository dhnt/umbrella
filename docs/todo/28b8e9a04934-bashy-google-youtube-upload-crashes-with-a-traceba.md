---
id: 28b8e9a04934
kind: task
title: 'bashy google: youtube-upload crashes with a traceback on an expired youtube-slot refresh token (invalid_grant); auth-status ignores slot= and reports ready. Expected: YOUTUBE_REFUSED reason=reauth_required with the auth-login command; auth-status checks the slot with a refresh probe. Seen 2026-12-01 (slot from 11-18; OAuth client likely in Testing mode, 7-day refresh tokens).'
seq: 3432
status: todo
priority: p1
created: 2026-12-01T20:21:12.449048Z
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
---

## Scope (conductor, 2026-12-01: make the YouTube route work for every bashy user)

Found while uploading the showcase animatic with `bashy google youtube-upload`:
1. An expired slot refresh token (HTTP 400 invalid_grant) crashes with a Python traceback. Return
   `YOUTUBE_REFUSED` with `reason: reauth_required` and the exact `auth-login ... slot=youtube` command.
2. `bashy google auth-status account=A slot=youtube` ignores `slot=` and reports the main credentials as
   ready. Check the named slot, run a refresh probe, and report the granted scopes (never tokens).
3. `auth-login` with granular consent: when the returned scopes lack the requested one, keep the clear
   `SCOPE_NOT_GRANTED` error (works today) and add a hint: pick the same account as the target channel,
   and tick the permission if a checkbox is shown.
4. `youtube-upload` returns the `channelId` of the uploaded video (from the insert response), so the
   caller can confirm the channel.
5. kb `publish-a-video-to-youtube-and-link-it-from-an-app`: OAuth client in Testing mode means refresh
   tokens expire after 7 days (publish the app to stop it); Brand Accounts appear as separate entries in
   the account chooser (myaccount.google.com/brandaccounts, youtube.com/account "View all channels");
   confirm `channelId` after upload. Generic examples only (alice@example.com).
Tests with a fake token endpoint and a fake upload endpoint; no live Google calls in tests. Public bashy:
branch off main (bashy main is frozen until the rc.42 tag; the conductor merges after it).
