---
title: Epic Identity Planes — Okta + Cloudflare Access + ALB OIDC
date: 2026-12-07
scope: the two SSO backbones protecting Epic's internal/workforce surface,
       the ALB OIDC glue layer, enumerated OAuth app IDs, grant types,
       scopes, and the per-host auth-plane assignment
sources:
  - recon/okta/epicgames_okta_probe.txt            (Okta tenant fingerprint)
  - recon/okta/actuator_reverify.json              (per-host 302 targets)
  - recon/okta/nextdoc/C_cfaccess.json             (CF Access probe)
  - recon/pass5/target_endpoints.md                (account-public-service)
evidence_tier: [ext]/[dyn]  (passive HTTP fingerprint, no credential test)
confidence: high for tenant existence + grant types; moderate for policy
            specifics
---

# Epic Identity Planes

## §0 Thesis

Prior Epic recon assumed a single SSO front door at `epicgames.okta.com`.
Verified today: Epic operates **two distinct identity planes**, each
protecting a different class of asset, with AWS ALB's OIDC plugin as the
glue layer.

| Plane | Hostname | Protects |
|---|---|---|
| Okta | `epicgames.okta.com` | workforce apps (Portico, collab, etc.) |
| Cloudflare Access | `epicgamesinc.cloudflareaccess.com` | infra / admin apps (badger, fab-admin) |

A third plane — customer identity at `account-public-service-prod03.ol.epicgames.com` — is separate again and is extensively documented
elsewhere (pass 5 + BAN_PIPELINE_WALKTHROUGH.md §3). This doc is scoped to
the workforce + infra planes.

## §1 Okta plane — `epicgames.okta.com`

### 1.1 Confirmed existence

`GET https://epicgames.okta.com/.well-known/openid-configuration`
HTTP 200, 3006 bytes, `Content-Type: application/json`, `Server: nginx`.

Body excerpt:

    {
      "issuer": "https://epicgames.okta.com",
      "authorization_endpoint": "https://epicgames.okta.com/oauth2/v1/authorize",
      "token_endpoint":         "https://epicgames.okta.com/oauth2/v1/token",
      "userinfo_endpoint":      "https://epicgames.okta.com/oauth2/v1/userinfo",
      "registration_endpoint":  "https://epicgames.okta.com/oauth2/v1/clients",
      "jwks_uri":               "https://epicgames.okta.com/oauth2/v1/keys",
      ...
    }

### 1.2 Grant types supported

From the OIDC metadata, the tenant advertises these grant types:

- `authorization_code` — standard web/SPA/native flow
- `implicit` — legacy SPA flow (deprecated by spec)
- `refresh_token` — standard token rotation
- `password` — Resource Owner Password Credentials (ROPC). **Non-default.**
  Most hardened corp tenants disable this because it enables direct
  credential-to-token exchange from stealer logs. Exercising it requires
  a valid `client_id` of an app that accepts ROPC, which is enumerable
  but not advertised publicly.
- `urn:ietf:params:oauth:grant-type:device_code` — TV/CLI device-code flow
- `urn:openid:params:grant-type:ciba` — Client-Initiated Backchannel
  Authentication (push-to-approve on mobile)
- `urn:okta:params:oauth:grant-type:otp` — OTP exchange
- `http://auth0.com/oauth/grant-type/mfa-otp` — MFA OTP (Auth0-compat)
- `urn:okta:params:oauth:grant-type:oob` — out-of-band push MFA
- `http://auth0.com/oauth/grant-type/mfa-oob` — MFA out-of-band
- `urn:ietf:params:oauth:grant-type:token-exchange` — RFC 8693 swap

### 1.3 Token endpoint auth methods

The metadata advertises `none` in `token_endpoint_auth_methods_supported`
— meaning public clients (no client secret) are permitted. Combined with
the `password` grant this is enough to construct a credential-to-token
flow from the client side, provided a compatible `client_id` is known.

### 1.4 Known OAuth client IDs

Captured during actuator re-verify from the ALB OIDC redirect URL:

| App | client_id | redirect_uri | scopes |
|---|---|---|---|
| Portico | `0oa1ncdmczgMCQtpZ0x8` | `https://app.portico.on.epicgames.com/oauth2/idpresponse` | `openid profile email groups` |

The `groups` scope is notable: it means Epic sends each user's Okta group
memberships through to Portico. Whatever RBAC Portico enforces is driven
by Okta group names (not by Portico-internal roles).

### 1.5 /robots.txt

Okta tenants expose `/robots.txt` by default:

    User-agent: *
    Disallow: /

    User-agent: GoogleBot
    Allow: /$
    Allow: /login/login.htm
    Disallow: /

    User-agent: BingBot
    Allow: /$

Standard Okta boilerplate; allows Google to index only the login page and
blocks everything else. No per-tenant leak.

### 1.6 Known enumerable endpoints (unauth responses)

| path | response |
|---|---|
| `/.well-known/openid-configuration` | 200 + full OIDC metadata |
| `/.well-known/okta-configuration` | 405 (method not allowed; endpoint exists) |
| `/api/v1/apps` | 403 + `errorCode: E0000005 "Invalid session"` |
| `/robots.txt` | 200 + boilerplate |
| `/favicon.ico` | 200 + 5430-byte Okta default icon |
| `/login/getimage` | 400 + branded error page (confirms the tenant uses custom branding) |
| `/idps/okta` | 404 + branded error page |
| `/sso/idps/active` | 404 + branded error page |

The branded error page ("Epic Games - Bad Request" / "Page Not Found") on
`/login/getimage` confirms this is a managed Okta tenant with Epic
branding and uses the standard Okta framework.

## §2 Cloudflare Access plane — `epicgamesinc.cloudflareaccess.com`

### 2.1 Confirmed existence

During `actuator_reverify.py` (no-redirect-follow), two hosts emitted 302
responses with a Location pointing to the Cloudflare Access tenant:

- `badger.ecosec.on.epicgames.com` → `https://epicgamesinc.cloudflareaccess.com/...`
- `fab-admin.daec.live.use1a.on.epicgames.com` → `https://epicgamesinc.cloudflareaccess.com/...`

Body on the 302 is the standard Cloudflare `<html><title>302 Found</title>` stub, served by `Server: cloudflare`.

### 2.2 Per-app audience model

Cloudflare Access uses a per-app audience (`aud`) tag in the redirect URL.
Each protected service has its own Access Application record on the
Cloudflare side, with its own login URL of the form:

    https://epicgamesinc.cloudflareaccess.com/cdn-cgi/access/login/{aud-tag-or-app-slug}

The bare `/cdn-cgi/access/login` returns 404 (confirmed via nextdoc
Section C), so enumeration requires knowing or guessing the app slug.

### 2.3 Access JWKS

The Cloudflare Access JWKS endpoint convention is:

    https://epicgamesinc.cloudflareaccess.com/cdn-cgi/access/certs

The nextdoc probe did not successfully fetch this endpoint. Follow-up with
a browser User-Agent that accepts the Cloudflare JS challenge would
likely succeed. Not blocking for this doc.

### 2.4 What CF Access protects

| Host | Role |
|---|---|
| `badger.ecosec.on.epicgames.com` | ecosec-zone sibling to Caldera/Talon |
| `fab-admin.daec.live.use1a.on.epicgames.com` | Fab marketplace **admin** UI |

The Fab admin surface being CF-Access-gated (not Okta-gated) is the
headline finding: the two planes do not overlap. Admin consoles use
Cloudflare Zero Trust; workforce apps use Okta.

## §3 ALB OIDC glue layer

For Portico, staging-Portico, collab, and collabhub, the auth path is:

1. Unauth GET to e.g. `https://app.portico.on.epicgames.com/actuator/health`
2. AWS ALB returns `302 Found` with
   `Location: https://epicgames.okta.com/oauth2/v1/authorize?client_id=...&redirect_uri=https%3A%2F%2Fapp.portico.on.epicgames.com%2Foauth2%2Fidpresponse&response_type=code&scope=openid+profile+email+groups&state=...`
3. User authenticates at Okta
4. Okta redirects back to `/oauth2/idpresponse` with an auth code
5. ALB exchanges the code, injects an `x-amzn-oidc-identity` header into
   the request, and forwards to the backend service

Fingerprint: the `/oauth2/idpresponse` path is **unique to the AWS ALB
OIDC plugin**. Seeing this path in a redirect URI is a reliable signal
that the backend is behind AWS ALB (not Cloudflare, not Fastly, not NGINX
with its own OIDC filter).

## §4 Per-host auth-plane matrix

| Host | Plane | Verified by |
|---|---|---|
| `app.portico.on.epicgames.com` | ALB + Okta | actuator_reverify 12/12 gated |
| `app.staging.portico.on.epicgames.com` | ALB + Okta | actuator_reverify 12/12 gated |
| `collab.on.epicgames.com` | ALB + Okta | actuator_reverify 12/12 gated |
| `collabhub.on.epicgames.com` | ALB + Okta | actuator_reverify 12/12 gated |
| `badger.ecosec.on.epicgames.com` | Cloudflare Access | 12/12 redirect to CF |
| `fab-admin.daec.live.use1a.on.epicgames.com` | Cloudflare Access | 12/12 redirect to CF |
| `brand.epicgames.com` | **public** (marketing SPA) | 200 HTML on every path |
| `epicprosupport.epicgames.com` | internal support session | 302 to session endpoint |
| `eoshelp.epicgames.com` | TLS fails on probe (NXDOMAIN-shape) | — |

## §5 Attack-surface notes

- **Okta `password` grant enabled.** Enables credential-to-token exchange
  from any ULP credential leak, provided a matching `client_id` is known.
  In isolation this is a design choice, not a vulnerability.
- **`token_endpoint_auth_methods_supported` includes `none`.** Means
  public clients are allowed. Combined with the password grant this
  provides the raw primitives, but requires a valid app `client_id` AND a
  valid user credential AND MFA bypass.
- **MFA almost certainly enforced at tenant policy.** Any Okta token
  issued will require MFA attestation before use against most apps.
- **Federation likely**. The grant-types list includes CIBA + mfa-oob,
  typically used when federating to Entra/Workspace. If Epic federates
  employee identity to Microsoft Entra, actual auth happens at Entra and
  Okta's role is federation receiver.
- **CF Access is a per-app audience**. Each protected host maintains its
  own Access policy — a user authorized for `badger` is not automatically
  authorized for `fab-admin`.

## §6 Signals to watch

- New OAuth client_ids showing up in ALB OIDC redirects — enumerate by
  probing new `*.on.epicgames.com` hosts and reading the 302 Location
- New hosts migrating from Okta to CF Access or vice versa — indicates
  classification change (e.g. a workforce app being promoted to infra)
- Okta tenant policy changes — would show up as added/removed grant
  types or changed `token_endpoint_auth_methods_supported` values
- CF Access JWKS rotation — passive monitoring of `cdn-cgi/access/certs`
  would catch key changes

## §7 Known limitations

- Policy details (which apps require WebAuthn vs TOTP vs SMS, which
  users are MFA-exempted) are server-side configuration not exposed via
  OIDC metadata
- No credential testing performed — none of the enumerated grant types
  were exercised; exercising ROPC against the Okta tenant would generate
  one audit log entry per attempt and is outside the passive-recon scope
- `aud`-tag enumeration against CF Access is incomplete; only the hosts
  that happened to emit a 302 during actuator re-verify are catalogued

## Deep probe — 2026-12-07

Passive HTTP sweep: 5 hosts × 64 paths each (GET for data endpoints, HEAD
for `authorize`/`token`/`revoke`/`userinfo`/`idx/introspect` so the sweep
never trips an auth / rate-limit audit trail). No `Authorization`, no
`Cookie`, UA = `potato-recon/1.0`. Rate-capped ~4.5 req/s per host, hosts
in parallel. Script + raw: `scratchpad/okta_deep_probe.py`, results
`scratchpad/okta_deep_results.json`.

### D.1 Host-level roll-up

| Host | 200 | 403 | 429 | DNS | Fleet |
|---|---|---|---|---|---|
| `atlas.on.epicgames.com` | 45 | 19 | 0 | A ×3 | CNAME → `k8s-kmsserviceprod-26889e736a-1442107265.us-east-1.elb.amazonaws.com` |
| `leela.on.epicgames.com` | 21 | 0 | 43 | A ×3 | `3.212.155.159` · `32.194.201.163` · `34.199.175.97` (shared) |
| `collab.on.epicgames.com` | 21 | 0 | 43 | A ×3 | same three IPs as leela |
| `collabhub.on.epicgames.com` | 21 | 0 | 43 | A ×3 | same three IPs as leela |
| `portico.on.epicgames.com` | — | — | — | **NOERROR / NODATA** | no A/AAAA at the edge |

Three vanity domains (`leela`, `collab`, `collabhub`) share a single
backend fleet — one ingress, virtual-host routed. `atlas` is on its own
K8s ingress in us-east-1 ("kmsservice" is the namespace tag — K8s manifest
service, not AWS KMS).

### D.2 `portico.on.epicgames.com` — decommissioned at the public edge

Direct query to 1.1.1.1: `rcode=0, answers=0`. Authoritative NOERROR with
empty answer set — the record exists in the zone (so the host is "known")
but there is no public A/AAAA. Round 1 §1 attributed OAuth client_id
`0oa1ncdmczgMCQtpZ0x8` to portico via 302 redirect; that redirect source
is now unreachable from the public internet. Portico has either been
retired, moved behind CF Access with no public DNS, or restricted to
split-horizon internal resolution. Corresponding client_id likely still
present in the Okta tenant but no longer attached to a public host.

### D.3 MCP OAuth 2.1 Authorization Servers on three hosts

`leela`, `collab`, and `collabhub` all serve an RFC 8414 OAuth 2.1
authorization-server document at `/.well-known/oauth-authorization-server`
(`application/json`, 200). Identical bodies across all three:

    {
      "issuer":                 "https://<host>",
      "authorization_endpoint": "https://<host>/mcp/oauth/authorize",
      "token_endpoint":         "https://<host>/mcp/oauth/token",
      "registration_endpoint":  "https://<host>/mcp/oauth/register",
      "scopes_supported":        ["openid","profile","email","offline_access"],
      "response_types_supported":["code"],
      "grant_types_supported":   ["authorization_code","refresh_token"],
      "token_endpoint_auth_methods_supported": ["none"],
      "code_challenge_methods_supported":      ["S256"],
      "client_id_metadata_document_supported": false
    }

Fingerprint: this is a **Model Context Protocol (MCP) authorization
server**. The `/mcp/oauth/{authorize,token,register}` layout and the
"auth-code + refresh + PKCE S256 + public client + dynamic registration"
profile matches the MCP spec's recommended OAuth 2.1 shape. The
`registration_endpoint` is publicly advertised: dynamic client
registration (RFC 7591) is enabled, so any client can POST a metadata
document and receive a `client_id` without an operator in the loop.
`token_endpoint_auth_methods_supported: ["none"]` means those dynamically
registered clients are public (no client secret), and PKCE is the only
proof-of-possession at the token endpoint. No `id_token_signing_alg_values_supported`
is advertised — this is a pure OAuth 2.1 AS, not a full OIDC provider,
even though `openid` is in `scopes_supported`.

Implication: three Epic workforce subdomains are running an MCP-style
authorization server for programmatic clients, separate from the main
Okta tenant's OAuth endpoints. The sign-in widget embedded at `/` on
these hosts still points at `epicgames.okta.com` (background image and
widget config reference the main tenant), so the MCP AS almost certainly
federates to the Okta tenant for user authentication while issuing its
own tokens.

### D.4 `atlas.on.epicgames.com` — pure Okta-fronted vanity domain

Every Okta-flavoured UI/API path (`/app/UserHome`, `/enduser/`, `/admin/`,
`/idp/myaccount`, `/login/sso_iwa_auth`, `/oauth2/default/v1/clients`,
`/saml2/metadata`, `/signin/verify/okta/push`, `/idp/idx/introspect`,
`/sso/{saml,idps,oauth2}`) returns `200` with the Okta SPA sign-in widget
(title `Epic Games - Sign In`, `Server: nginx`, `x-okta-request-id` on
every response). `atlas` is reverse-proxying the Okta tenant for the
entire URL space of the Okta frontend, not just a single app route.

19 paths return `403`:

- `/.well-known/openid-configuration`, `/.well-known/openid-configuration/`
- `/.well-known/oauth-authorization-server`
- `/.well-known/webfinger`, `/.well-known/change-password`,
  `/.well-known/jwks`, `/.well-known/csaf/provider-metadata.json`
- Every `/api/v1/*` (apps, users, users/me, groups, policies, logs,
  factors, sessions/me, schemas/user/default, meta/types/user,
  meta/schemas/user/default)
- `/api/plugin/2/sites`

The 403s come back as `text/html` (no `x-okta-request-id`), consistent
with a WAF layer in front of nginx intercepting any path that would
otherwise emit JSON — i.e., the proxy serves the Okta SPA to browsers but
refuses unauthenticated API/metadata reads. This matches Round 2 §A's
"four unprotected 403s" observation and extends it: the WAF categorically
denies the `/.well-known/*` + `/api/v1/*` + `/api/plugin/*` surface.

### D.5 Client IDs — running list

| client_id | first_seen | notes |
|---|---|---|
| `0oa1i03h1pfkdGA8y0x8` | `atlas` (Round 1 §1 + body scrape today) | `atlas` SPA widget |
| `0oa1ms0cauumYGwWm0x8` | `leela` / `collab` / `collabhub` (Round 1 §1 + body scrape) | **shared across all three MCP-AS hosts** — one SSO app covers the collab fleet |
| `0oa1ncdmczgMCQtpZ0x8` | portico (Round 1 §1) | portico now DNS-dead; client likely still in tenant |
| `0oa3RMCBGBxL4qOsYvlp` | `leela` `/` + `/.well-known/openid-configuration` body | **new** — appears in the embedded sign-in widget on leela (and at least once more in body); mixed-case suffix distinguishes it from the tenant's lowercase IDs, consistent with an SPA client registered through a different mechanism (dynamic? admin UI?) |

### D.6 Header fingerprints

- Every 200 from `atlas`, `leela`, `collab`, `collabhub` carries
  `x-okta-request-id`. Confirms the Okta HTTP stack is the upstream for
  all four — not just TLS SNI routed. These are vanity Okta hostnames
  (AWS ELB + Okta-managed Cloudflare-less pipeline), not reverse proxies
  in front of a third-party service.
- No `Set-Cookie` observed on unauthenticated GETs — Okta does not seed
  session cookies on anonymous endpoint requests.
- No `Server` header leak from Okta stack (unlike `epicgames.okta.com`
  which leaks `Server: nginx` on JSON responses).
- 429s on the MCP hosts have the stock AWS WAF HTML body. First ~21
  requests landed before the WAF rate-limited us; the probe design
  (passive, 2048-byte body sniff, no retries) means all OIDC/MCP
  metadata captures landed cleanly before throttling.

### D.7 Deltas vs. Round 1 §1

- `atlas` client_id confirmed present in page body (was previously
  inferred from 302 redirect).
- `leela`/`collab`/`collabhub` share one client_id — **and** they share
  the same three ELB IPs. The "shared OAuth app" from Round 1 is because
  they are one physical service with three vanity hostnames.
- `portico` is gone from public DNS. Lost a host, not a client_id.
- **New host-class discovered**: three MCP OAuth 2.1 authorization
  servers with open dynamic-client registration. Not flagged in any
  prior round.
- **New client_id discovered**: `0oa3RMCBGBxL4qOsYvlp` on leela.

### D.8 Signals to monitor

- `/.well-known/oauth-authorization-server` on other `.on.epicgames.com`
  hosts — any host running MCP exposes this file.
- Changes to the `registration_endpoint` response (whether the endpoint
  is still open or has been locked down with an initial-access-token
  requirement).
- New A records appearing or disappearing from the shared
  `leela/collab/collabhub` fleet — scale events in the MCP service.
- `portico.on.epicgames.com` regaining a public A record — would mean
  the host is being re-exposed.
