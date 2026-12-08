# credentialdirectory.unrealengine.com — fingerprint

**Verdict:** NOT an Epic identity provider. This is **Accredible Spotlight**,
a hosted SaaS "credential directory / public credential portfolio" product,
vanity-domained onto `unrealengine.com` and fronted by Cloudflare. Accredible
powers Epic's digital-credential issuance for the Unreal Authorized
Instructor / Unreal Engine certification programs; this host is the
public-directory frontend for those issued credentials.

Confidence: **net** (direct HTML signatures and headers). Date probed:
2026-12-07.

---

## Positive signals

Served HTML (every path, including 404-equivalents — SPA catch-all serves
`index.html`):

```
<title>Spotlight</title>
<meta name="description" content="Accredible Spotlight">
<meta name="author"      content="Accredible">
<html lang="en" data-critters-container>
```

- `data-critters-container` is the marker left by the Angular `critters`
  (now `beasties`) CSS-inliner — the Spotlight front end is an Angular SPA.
- Theme CSS uses Accredible's design-system variable names
  (`--color-primary-*`, `--color-natural-*`, `--theme-outline-color`,
  Source Sans Pro font).
- Product page: Accredible Spotlight = white-label credential-showcase
  product; "Branding Package" lets customers CNAME `credentials.*` or
  equivalent at Accredible's infra.

## Network / infra

| Field | Value |
|---|---|
| A records | `104.20.22.192`, `172.66.168.97` (Cloudflare) |
| Fronting | Cloudflare (`Server: cloudflare`, `CF-RAY: …-ORD`, `CF-Cache-Status: HIT`) |
| TLS issuer | Google Trust Services `WE1` (Cloudflare-origin cert) |
| TLS SAN | `credentialdirectory.unrealengine.com` only |
| HSTS | `max-age=31536000` |
| `x-content-type-options` | `nosniff` |
| CT log hits | 43 rows for the exact name; 0 distinct sub-FQDNs under it |

The vanity-domain pattern (single-SAN cert, Cloudflare CDN, Angular
Spotlight SPA at `/`) matches Accredible's standard "Branding Package"
white-label delivery.

## Identity-endpoint probes — all false positives

Every one of the following returned HTTP 200 with the same Spotlight
`index.html` (Angular SPA catch-all, not actual OIDC/SAML/ADFS/Okta):

```
/ /.well-known/openid-configuration /.well-known/oauth-authorization-server
/.well-known/webfinger /adfs/ls/ /adfs/services/trust/mex
/adfs/.well-known/openid-configuration
/FederationMetadata/2007-06/FederationMetadata.xml /saml/metadata /sso/saml
/metadata /webhcat/v1/status /oauth2/default/v1/keys /api/v1/users/me
/auth/me /_api/ping /Oikos/Health /ping /health /robots.txt /sitemap.xml
```

Interpretation: the SPA router is wildcard. The 200s mean nothing about
the paths; they only prove the catch-all. No ADFS, Okta, Azure AD,
PingFederate, OneLogin or Auth0 signatures are present.

## What the name means

"credentialdirectory" = **directory of (educational) credentials**
(certificates/badges issued by Epic to instructors / certified users).
It is **not** an identity-store "credential directory" (LDAP/SAML/etc.).

Related adjacent host surfaced by WebSearch:
`credential.unrealengine.com` — likely Accredible's per-credential verify
page (different Accredible product, same vendor). Worth probing as a
follow-up if `EPIC_IDENTITY_PLANES.md` needs the complete set.

## Implication for EPIC_IDENTITY_PLANES.md

Remove from the identity-planes candidate list. Classify as:

- **Plane:** Partner/marketing — public credential showcase
- **Vendor:** Accredible (third-party SaaS)
- **Fronting:** Cloudflare
- **Interesting for auth research:** no

## Artifacts

- Probe script: `scratchpad/probe_credentialdirectory.py`
- Raw JSON: `scratchpad/credentialdirectory_osint.json`
