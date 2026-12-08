---
title: Actuator re-verify — corrective addendum to the fastwins "9 open Spring
       hosts" claim
date: 2026-12-07
scope: re-verifies the earlier fastwins claim that nine Epic Spring Boot hosts
       exposed `/actuator/*` unauth-open. Verdict: **the claim is wrong.**
sources:
  - recon/okta/actuator_reverify.py
  - recon/okta/actuator_reverify.json  (108 probes across 9 hosts × 12 paths)
evidence_tier: [dyn]  (live HTTPS probes, Dec 7 2026, no redirect follow)
confidence: high — all 108 probes classified against a strict decision table
---

# Actuator Re-Verify — Addendum

## §0 Thesis

A prior recon run (`recon/everything/fastwins/`) reported that nine Spring
Boot hosts in Epic's infrastructure exposed `/actuator/heapdump`,
`/actuator/env`, and `/actuator/mappings` without authentication, based on
HTTP 200 responses of ~16 KB. **Both the open-actuator claim and any
follow-on downstream claim (e.g. "Portico heapdump pullable") are wrong.**

Root cause of the false positive: the fastwins HTTP client followed 30x
redirects by default, so the 16 KB bodies observed were HTML login pages
served by Okta (after ALB OIDC redirected) or Cloudflare Access (after CF
Zero Trust redirected), not actuator JSON.

This addendum invalidates those specific fastwins claims and records the
real per-host posture.

## §1 Method

`actuator_reverify.py`, 108 probes:

- 9 hosts × 12 actuator paths
- `--max-redirs 0` (custom `NoRedirect` handler on the `urllib` opener)
- One response per probe: status, Location header, Content-Type,
  Server banner, first 220 bytes of body
- Classification decision table:

      verdict = "open"       if status==200 AND body sniffs as JSON
      verdict = "open_html"  if status==200 AND body sniffs as HTML
      verdict = "gated"      if 30x AND Location contains okta.com or
                                       /oauth2/ or idpresponse
      verdict = "redirect"   if 30x AND Location is a different host (CF
                                       Access cases get this; sub-classified)
      verdict = "denied"     if status in (401, 403)
      verdict = "missing"    if status == 404
      verdict = "network_err" if transport fails
      verdict = "erratic_<code>" for anything else

## §2 Per-host verdict counts

| Host | open | gated | denied | missing | other | Real posture |
|---|---:|---:|---:|---:|---:|---|
| `app.portico.on.epicgames.com` | 0 | 12 | 0 | 0 | 0 | ALB + Okta |
| `app.staging.portico.on.epicgames.com` | 0 | 12 | 0 | 0 | 0 | ALB + Okta |
| `collab.on.epicgames.com` | 0 | 12 | 0 | 0 | 0 | ALB + Okta |
| `collabhub.on.epicgames.com` | 0 | 12 | 0 | 0 | 0 | ALB + Okta |
| `badger.ecosec.on.epicgames.com` | 0 | 0 | 0 | 0 | 12 | **Cloudflare Access** |
| `fab-admin.daec.live.use1a.on.epicgames.com` | 0 | 0 | 0 | 0 | 12 | **Cloudflare Access** |
| `brand.epicgames.com` | 0 | 0 | 0 | 0 | 12 | public marketing SPA |
| `epicprosupport.epicgames.com` | 0 | 0 | 0 | 1 | 11 | support portal (302 → internal session endpoint) |
| `eoshelp.epicgames.com` | 0 | 0 | 0 | 0 | 12 | network err (SNI mismatch / no listener) |

**Total truly-open actuator endpoints: 0.**

All "other" counts decompose further:

- `badger.ecosec` + `fab-admin.*`: 12 redirects to `epicgamesinc.cloudflareaccess.com` (CF Access; not Okta)
- `brand.epicgames.com`: 12 `200 text/html` responses (SPA router returns
  the marketing home page on every unknown path; **not** an actuator)
- `epicprosupport`: 11 redirects to an internal `/EPI...` session
  endpoint, 1 missing (`/actuator/heapdump` 404)
- `eoshelp`: 12 `network_err` — TLS handshake fails or no listener; may
  indicate the hostname is reserved in cert transparency but not
  currently DNS-provisioned

## §3 Smoking-gun examples (first 150 chars of body sniff)

### `app.portico.on.epicgames.com/actuator/heapdump`

    HTTP/1.1 302 Found
    Location: https://epicgames.okta.com/oauth2/v1/authorize?client_id=0oa1ncdmczgMCQtpZ0x8&redirect_uri=https%3A%2F%2Fapp.portico.on.epicgames.com%2Foauth2%2Fidpresponse&response_type=code&scope=openid+profile+email+groups&state=...

(The `/oauth2/idpresponse` path is the AWS ALB OIDC plugin's
redirect-return endpoint — ALB terminates the OIDC flow then injects
identity headers into the forwarded request. See EPIC_IDENTITY_PLANES.md
§3.)

### `badger.ecosec.on.epicgames.com/actuator/env`

    HTTP/1.1 302 Found
    Location: https://epicgamesinc.cloudflareaccess.com/...
    Server: cloudflare
    Content-Type: text/html; charset=UTF-8
    Body: <html> <head><title>302 Found</title></head> <body> ...<center>cloudflare</center>

### `brand.epicgames.com/actuator/heapdump`

    HTTP/1.1 200 OK
    Content-Type: text/html; charset=UTF-8
    Body: <!DOCTYPE html><html lang="en" class="mod modLayout"><head><meta http-equiv="content-type" content="text/html; charset=u...

(This is the marketing-page HTML response body — a SPA serving its own
home page on every path. Not Spring Boot, not an actuator.)

## §4 Claims to retract across the broader doc set

Any downstream document that cites fastwins' open-actuator finding needs
to be corrected. Known claims to retract or weaken:

1. "Portico heapdump pullable unauth" — **false**. Requires an active
   Okta session that passes through the ALB OIDC redirect.
2. "9 Spring hosts leak `/actuator/mappings` + `/env` unauth" — **false**.
   Zero hosts leak these.
3. "fab-admin actuator mappings leaks admin API surface" — **false** for
   unauth access; requires CF Access login.
4. "Portico `/actuator/info` grab → Spring version + git SHA" — **false**.
   Gated by ALB+Okta before reaching the actuator handler.

This addendum supersedes those claims.

## §5 What IS real from the same set of hosts

The actuator probe wasn't a total loss — several facts survived into other
docs:

- Portico's OAuth client_id (`0oa1ncdmczgMCQtpZ0x8`), scopes
  (`openid profile email groups`), and redirect URI pattern
  (`/oauth2/idpresponse`) — captured from the 302 Location headers.
  See `EPIC_IDENTITY_PLANES.md` §1.4.
- Confirmation that two hosts (`badger.ecosec`, `fab-admin.daec`) are
  behind Cloudflare Access, not Okta. See `EPIC_IDENTITY_PLANES.md` §2.
- Confirmation that `brand.epicgames.com` is a public marketing SPA
  (not infra).

## §6 Methodology lesson for future recon

The failure mode was: default urllib behavior follows 30x redirects
transparently. The returned body is the *final* body in the chain, not the
first-hop body. Combined with the fastwins-era classifier bucketing any
200 response as "open", this produced categorical false positives.

Lesson:

- **Use `--max-redirs 0` for any posture / exposure claim.** A redirect
  is information — the destination tells you the auth plane.
- **Inspect the body with a sniff, not just the length.** 16 KB of HTML
  is not Spring Boot JSON, and a one-line sniff of the response makes
  the difference obvious.
- **Keep "verdict" as a first-class field** with a deterministic
  decision table. "200" does not mean "open".

## §7 Files

- `recon/okta/actuator_reverify.py` — the verification script
- `recon/okta/actuator_reverify.json` — full 108-probe result set
