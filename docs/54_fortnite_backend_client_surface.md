---
title: Fortnite Backend Client Surface
layer: backend
status: draft
last_updated: 2026-12-07
extends: 37_eos_sdk_touchpoints
---

# Fortnite Backend Client Surface

**Scope:** The live Fortnite game-service REST + XMPP protocol as exercised
by an unofficial async Python client, catalogued as the backend-side
counterpart to the EAC/EOS kernel-and-SDK surface already documented in
10-49.

**Extends:** `37_eos_sdk_touchpoints`.

**Why it exists:** The existing corpus covers EAC kernel/usermode (10-35),
launcher/EasyAntiCheat services (36, 46), the EOSSDK C-API and ban
payload carve (37, 47), the datarouter telemetry channel (39), and the
backend verdict pipeline (40) — but every single one of those sits on
the **anti-cheat** side of the house. The Fortnite game itself talks to
a second, entirely separate cluster of Epic services (`account-public`,
`fortnite-public`, `party-service`, `lightswitch`, `eulatracking`,
`statsproxy`, `graphql`, `xmpp.prod.ol.epicgames.com`) that EAC does
*not* mediate. Terbau/fortnitepy is the cleanest public reversal of
those endpoints and of the XMPP party protocol layered on top. It's the
only piece of the Fortnite client stack whose protocol is not already
pinned in 00-49, and it's the surface that gates almost every
"non-EAC" soft-ban, shadow-mute, or account-level action Epic ships.

## Repos covered

### Terbau/fortnitepy — Async Fortnite backend wrapper (Python) — https://github.com/Terbau/fortnitepy

- **What it is.** An asyncio Python client (~155 stars, archive-era,
  last touched around 2021) that speaks Fortnite's live game backend:
  OAuth against `account-public-service-prod03.ol.epicgames.com`, REST
  against `fortnite-public-service-prod11.ol.epicgames.com` and its
  siblings, Mumble-free presence/parties over
  `xmpp-service-prod.ol.epicgames.com` via `aioxmpp`, and GraphQL
  against `graphql.epicgames.com/graphql`. Treat it as a reference
  implementation — the endpoints are production, the headers are
  production, the body shapes are production.

- **Unique contribution.** First: the OAuth token roles. fortnitepy
  posts to `/account/api/oauth/token` with Basic auth constructed from
  the **iOS Fortnite game clientId `3446cd72694c4a4485d81b77adbb2141`**
  (not the launcher clientId pinned in 36), grant types
  `password` / `device_auth` / `exchange_code` /
  `authorization_code` / `refresh_token`, and gets back a Bearer whose
  `in_app_id` / `displayName` / `account_id` / `client_service` fields
  drive every subsequent call. Device-auth creation goes through
  `POST /account/api/public/account/{account_id}/deviceAuth`, which
  returns `{deviceId, secret, accountId}` — long-lived, no MFA, the
  canonical way bots and cheat launchers keep a session alive without
  triggering the `/id/api/login/mfa` + `/id/api/exchange/generate`
  interactive leg. Second: the "grant access" pre-entry gate at
  `POST /fortnite/api/game/v2/grant_access/{account_id}` — undocumented
  publicly, required before party or matchmaking endpoints will accept
  the token, and the exact spot where Epic can soft-shadowban an
  account without touching EAC. Third: the auxiliary REST graph —
  `/fortnite/api/calendar/v1/timeline` (season state + event flags),
  `/fortnite/api/storefront/v2/catalog` (item shop + offer IDs),
  `/lightswitch/api/service/bulk/status?serviceId=Fortnite`
  (service-up / service-down / maintenance banner),
  `/statsproxy/api/statsv2/account/{id}` (BR stat rollups), and
  `/eulatracking/api/public/agreements/fn/version/{v}/account/{id}/accept`
  (the EULA gate that blocks matchmaking until re-accepted). Fourth,
  and the heaviest: the XMPP party protocol. The wrapper opens a
  TLS WebSocket to `wss://xmpp-service-prod.ol.epicgames.com` with
  `Sec-WebSocket-Protocol: xmpp`, SASL-PLAIN auth under `aioxmpp`
  (TLS verify disabled on the socket, keepalive ping every 60s), JID
  `{account_id}@prod.ol.epicgames.com`, and a resource string that
  encodes the game context:
  `V2:Fortnite:{platform}::{UPPERCASE_UUID4_HEX_NODASH}` — the UUID
  rotates on suspend/resume, the platform is `WIN` / `MAC` / `IOS` /
  `AND` / `PSN` / `XBL` / `SWT`. Parties live inside MUC rooms at
  `Party-{party_id}@muc.prod.ol.epicgames.com` with nicknames of the
  form `{display_name}:{account_id}:{resource}`, and the system JID
  `xmpp-admin@prod.ol.epicgames.com` injects out-of-band notifications
  of type `com.epicgames.social.party.notification.v0.*` — the full
  verb set observed is `PING`, `MEMBER_JOINED`, `MEMBER_LEFT`,
  `MEMBER_KICKED`, `MEMBER_EXPIRED`, `MEMBER_DISCONNECTED`,
  `MEMBER_NEW_CAPTAIN`, `PARTY_UPDATED`, `MEMBER_STATE_UPDATED`,
  `INITIAL_INTENTION`, `INITIAL_INVITE`. Party meta is carried in URN
  keys with Epic's `_s` / `_i` / `_u` / `_j` type-suffix convention:
  `urn:epic:cfg:build-id_s` (strip the `1:` prefix to get the
  shipping build hash), `urn:epic:conn:type_s` (`game` vs
  `disconnected`), `urn:epic:member:dn_s` (display name),
  `Default:CrossplayPreference_i`, `Default:SubGame_u`,
  `Default:MemberSquadAssignmentRequest_j` — these are the same keys
  Fortnite's UE5 client emits onto the wire, so a tracer that only
  speaks the Python wrapper's dictionary still parses a vanilla
  client's traffic. Fifth: presence. Every client publishes an
  XMPP `<status>` whose body is a JSON blob of the form
  `{"Status":"Battle Royale Lobby - 1 / 16","bIsPlaying":true,
    "bIsJoinable":false,"ProductName":"Fortnite","Properties":{...},
    "SessionId":"","sourceDisplayName":"..."}`, and `<show>` carries
  `AwayStatus` (`chat` / `away` / `extended_away` / `dnd`). Sixth:
  friends. `POST`/`DELETE` against
  `/friends/api/v1/{id}/friends/{them}` is wrapped around
  `com.epicgames.friends.core.apiobjects.Friend`,
  `BlockListEntryAdded`, and `BlockListEntryRemoved` body types, and
  a full unfriend emits `FRIENDSHIP_REMOVE` on the XMPP channel.
  Seventh: error ergonomics. The wrapper's exception taxonomy pins
  Epic's canonical `errorCode` strings:
  `errors.com.epicgames.account.oauth.invalid_token`,
  `errors.com.epicgames.common.oauth.token_verification_failed`,
  `errors.com.epicgames.common.throttled`,
  `errors.com.epicgames.common.concurrent_modification_error`,
  `errors.com.epicgames.social.party.ping_not_found`, plus the
  GraphQL 401 wrapper. Retry policy: five attempts, 65s wall
  budget, exponential backoff with base 1s × factor 1.5 capped at
  20s, treating POSIX `errno 54` (connection reset) and Winsock
  `10054` (`WSAECONNRESET`) as retryable. Mandatory headers:
  `X-Epic-Device-ID` (a per-install UUID that Epic correlates with
  HWID in the backend verdict pipeline), `x-xsrf-token` on web-flow
  calls, and `User-Agent: Fortnite/{build} {os}` where `{build}` is
  the shipping version string from the install manifest.

- **Cross-ref:** Orthogonal to 37 (which is EAC/EOS SDK, i.e. the
  anti-cheat contract). Directly adjacent to 36 (launcher services)
  and 40 (verdict pipeline) because the game-side REST surface
  described here is what delivers most account-state consequences
  that the verdict pipeline enqueues.

## Synthesis — what emerges across these repos

A single clean pattern falls out: **Epic's Fortnite account lives on
two parallel wires that both terminate at the same account_id**. Wire
one is the EAC/EOS plane — kernel driver, EAC module, EOSSDK, ban
verdict queue, telemetry channel — all pinned in 10-49. Wire two is
the "game service" plane — OAuth tokens, device auth, grant_access,
party XMPP, presence, storefront, EULA tracking, GraphQL — pinned
here. A soft action (shadow-queue, matchmaking throttle, forced EULA
re-accept, device-auth revocation, grant_access denial) rides wire
two and never touches EAC; a hard action (anti-cheat verdict) rides
wire one and lands in 40. A "ban" in colloquial usage is usually a
wire-one event, but observed-in-the-wild "silent bans" — the account
boots, launches, and simply cannot matchmake — are overwhelmingly
wire-two: `grant_access` returns 403, or the token issues under a
degraded role, or a party notification of `MEMBER_KICKED` fires with
reason `connection_lost` against a stable socket. Any instrumentation
that watches only EAC callbacks (12), ban payload carves (41), or
datarouter POSTs (39) is blind to that entire failure class.

Second emergent pattern: **`X-Epic-Device-ID` is the backend's HWID
echo**. 42 catalogs the local HWID sources (TPM EK, SMBIOS, EFI vars,
GPU PCI, disk serial, MAC); the client folds those into a
per-install UUID that it sends as `X-Epic-Device-ID` on every REST
call. The backend verdict pipeline (40) joins `X-Epic-Device-ID`
against the datarouter fingerprint (39) and against the EAC-provided
module hash. A bypass that spoofs the local HWID sources but leaks
the original `X-Epic-Device-ID` through a stale cookies jar or an
unflushed OAuth refresh token is correlatable at the backend without
EAC ever reporting a mismatch — the Python wrapper is where to go
to see the device-ID lifecycle in the clear.

Third emergent pattern: **the XMPP meta URN namespace is the party
protocol's schema and it's effectively unversioned**. The `_s` /
`_i` / `_u` / `_j` suffix convention lets the server extend the
party state without a client-side protocol bump. New flags Epic
ships (e.g. test-queue markers, cohort assignments, server region
hints, cheat-watch hints) will appear as new `urn:epic:...` keys
inside the MUC body without any announcement — grep the Python
wrapper's `party.py` for the known-key allowlist and diff against
live captures to spot new keys. New keys are a reliable leading
indicator of a new backend experiment.

Fourth, and smallest: **the iOS clientId (`3446cd72...`) exists
specifically to accept `password` grants without MFA bounce**. The
launcher clientId (34a02cf...) pinned in 36 force-routes through
the authenticator; the iOS game clientId accepts raw
`grant_type=password` with email + password and returns a token
with `client_service=fortnite` and roles
`IOS,FORTNITE_BASIC,FORTNITE_ACCESS`. Every public Fortnite bot,
every impersonation tool, every "friend requester" spammer depends
on that clientId not being revoked. It's a soft spot in Epic's
auth story that has survived the entire EAC/BattlEye/EOS
replatforming documented in 38 and 43.

Fifth: **the error-code taxonomy is dotted-reverse-domain and
stable**. Strings like
`errors.com.epicgames.common.oauth.token_verification_failed` and
`errors.com.epicgames.social.party.ping_not_found` are grep-able
across the entire Epic service mesh and are the canonical signal
for "the backend decided no" independent of HTTP status. Any future
work on the verdict pipeline (40) should harvest the fortnitepy
exception table as a starting dictionary rather than reinventing it.

## Cross-reference to existing corpus

- If you care about the launcher-side OAuth flow and
  EasyAntiCheat.Services.exe, see `36_launcher_and_easy_services`
  (different clientId, same oauth/token endpoint).
- If you care about the EAC/EOS C-API that runs parallel to this
  REST plane, see `37_eos_sdk_touchpoints` and
  `47_eossdk_full_export_walk`.
- If you care about the UE5 tamper integration that fires
  independent of either plane, see `38_ue5_antitamper_integration`.
- If you care about the telemetry POST shape that the game emits
  alongside these REST calls, see `39_telemetry_channel`.
- If you care about what the backend does with the joined
  `X-Epic-Device-ID` + datarouter + EAC fingerprint, see
  `40_backend_verdict_pipeline`.
- If you care about the enum of hard-action reasons, see
  `41_ban_taxonomy` — note the soft-action reasons described here
  are *not* in that enum, which is EAC-only.
- If you care about the local HWID sources that get folded into
  `X-Epic-Device-ID`, see `42_hwid_fingerprinting`.
- If you care about the launcher strings/errors that mirror this
  taxonomy for the launcher plane, see `48_launcher_strings_and_errors`.

## What to extract if you want to go deeper

- Terbau/fortnitepy — pull `fortnitepy/http.py` for the full REST
  endpoint catalogue (search for every `self.get`, `self.post`,
  `self.delete` method — each is a live Epic route) and `fortnitepy/xmpp.py`
  for the complete party-notification verb list and meta-URN parser.
- Terbau/fortnitepy — `fortnitepy/party.py` is the canonical
  reference for the `urn:epic:*` meta key catalogue; diff that
  allowlist against live captures to detect new backend experiments.
- Terbau/fortnitepy — `fortnitepy/auth.py` for the device-auth
  lifecycle (create / rotate / revoke), the exchange-code dance,
  and the iOS clientId constant.
- Terbau/fortnitepy — `fortnitepy/errors.py` for the full
  dotted-reverse-domain Epic error taxonomy; harvest as a starting
  dictionary for 40.
- Commit history (pre-archive) is worth a `git log -- fortnitepy/http.py`
  to see how Epic has moved routes between `fortnite-public-service-prod*`
  shards over time — the shard number is part of the URL and does drift.

## References

- https://github.com/Terbau/fortnitepy
- https://dev.epicgames.com/docs/epic-account-services/getting-started
  (public-facing Epic account services docs; the public subset of
  the account-public endpoints exercised by fortnitepy).
- https://dev.epicgames.com/docs/services/en-US/EpicAccountServices/AuthInterface/index.html
  (OAuth grant types; matches fortnitepy's grant catalogue).
- Related internal docs: `36_launcher_and_easy_services`,
  `37_eos_sdk_touchpoints`, `39_telemetry_channel`,
  `40_backend_verdict_pipeline`, `42_hwid_fingerprinting`.
