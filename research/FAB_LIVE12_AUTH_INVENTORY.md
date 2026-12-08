# fab.com live-12 passive auth-surface inventory

- Generated: 2026-12-07 13:10:16 UTC
- Source: `rB_fab_fingerprint.json` (12 live hosts)
- Paths probed per host: 21
- UA: `Mozilla/5.0 (recon-passive) research-scan/1.0`
- All probes read-only GET, max 2 KiB body, redirects followed.

## Top-line findings

- Epic Account Services OAuth client_id discovered on fab.com apex + www: **xyza7891REBVsEqSJRRNXmlS7EQHM459**
- Okta client_ids discovered: **none**
- Hosts using python-social-auth `/social/complete/epic/` callback: **fab.com, www.fab.com**
- Hosts with any derived auth integration: **3/12**

## Host overview

| Host | Provider | Server | Auth integrations | Client IDs |
|---|---|---|---|---|
| `ca.email.fab.com` | apache | Apache | - | - |
| `e.email.fab.com` | apache | Apache | - | - |
| `fab.com` | cloudflare | cloudflare | epic_account_services,epic_client_id | xyza7891REBVsEqSJRRNXmlS7EQHM459 |
| `images.email.fab.com` | aws_cloudfront,aws_s3 | AmazonS3 | - | - |
| `media.fab.com` | cloudflare | cloudflare | - | - |
| `private-media.fab.com` | cloudflare | cloudflare | - | - |
| `static.fab.com` | cloudflare | cloudflare | - | - |
| `support.fab.com` | unknown |  | - | - |
| `tracking.fab.com` | unknown |  | - | - |
| `upload.fab.com` | aws_cloudfront | CloudFront | - | - |
| `view.email.fab.com` | aws_cloudfront |  | zeta_global | - |
| `www.fab.com` | cloudflare | cloudflare | epic_account_services,epic_client_id | xyza7891REBVsEqSJRRNXmlS7EQHM459 |

## Infrastructure clusters

- **apache** (2): ca.email.fab.com, e.email.fab.com
- **aws_cloudfront** (3): images.email.fab.com, upload.fab.com, view.email.fab.com
- **aws_s3** (1): images.email.fab.com
- **cloudflare** (5): fab.com, media.fab.com, private-media.fab.com, static.fab.com, www.fab.com
- **unknown** (2): support.fab.com, tracking.fab.com

## Hosts with auth integrations

### `fab.com`
- **epic_client_id** via `/login` (status 403): `xyza7891REBVsEqSJRRNXmlS7EQHM459`
- **epic_account_services** via `/login` (status 403): `https://www.epicgames.com/id/authorize?client_id=xyza7891REBVsEqSJRRNXmlS7EQHM459&redirect_uri=https%3A%2F%2Fwww.fab.com%2Fsocial%2Fcomplete%2Fepic%2F%3Fredirect_state%3DiQIVoUjqTzkpRXTlcvUZzF9o1Xu5QA9o&state=iQIVoUjqTzkpRXTlcvUZzF9o1Xu5QA9o&response_type=code&scope=basic_profile+offline_access&prom`

### `view.email.fab.com`
- **zeta_global** via `/` (status 403): `https://app.zetaglobal.net:443/`
- **zeta_global** via `/signin` (status 403): `https://app.zetaglobal.net:443/signin`

### `www.fab.com`
- **epic_client_id** via `/login` (status 403): `xyza7891REBVsEqSJRRNXmlS7EQHM459`
- **epic_account_services** via `/login` (status 403): `https://www.epicgames.com/id/authorize?client_id=xyza7891REBVsEqSJRRNXmlS7EQHM459&redirect_uri=https%3A%2F%2Fwww.fab.com%2Fsocial%2Fcomplete%2Fepic%2F%3Fredirect_state%3D17JDmLFtUUg3vaAx5t5SQ50TnTNFJNrd&state=17JDmLFtUUg3vaAx5t5SQ50TnTNFJNrd&response_type=code&scope=basic_profile+offline_access&prom`

## Per-host interesting responses

### `e.email.fab.com`
- `/` -> 200 (text/html) final=`https://e.email.fab.com/` title=``
- `/robots.txt` -> 200 (text/plain) final=`https://e.email.fab.com/robots.txt` title=``

### `fab.com`
- `/` -> 200 (text/html; charset=utf-8) final=`https://www.fab.com/` title=``
- `/robots.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/robots.txt` title=``
- `/sitemap.xml` -> 200 (application/xml) final=`https://www.fab.com/sitemap.xml` title=``
- `/login` -> 403 (text/html; charset=UTF-8) final=`https://www.epicgames.com/id/authorize?client_id=xyza7891REBVsEqSJRRNXmlS7EQHM459&redirect_uri=https%3A%2F%2Fwww.fab.com%2Fsocial%2Fcomplete%2Fepic%2F` title=``
- `/security.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/.well-known/security.txt` title=``

### `images.email.fab.com`
- `/` -> 200 (text/html) final=`https://images.email.fab.com/` title=`404 HTML Template by Colorlib`

### `media.fab.com`
- `/robots.txt` -> 200 (text/plain; charset=utf-8) final=`https://media.fab.com/robots.txt` title=``
- `/security.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/.well-known/security.txt` title=``

### `private-media.fab.com`
- `/robots.txt` -> 200 (text/plain; charset=utf-8) final=`https://private-media.fab.com/robots.txt` title=``
- `/security.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/.well-known/security.txt` title=``

### `static.fab.com`
- `/robots.txt` -> 200 (text/plain; charset=utf-8) final=`https://static.fab.com/robots.txt` title=``
- `/security.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/.well-known/security.txt` title=``

### `tracking.fab.com`
- `/favicon.ico` -> 204 () final=`https://tracking.fab.com/favicon.ico` title=``

### `www.fab.com`
- `/` -> 200 (text/html; charset=utf-8) final=`https://www.fab.com/` title=``
- `/robots.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/robots.txt` title=``
- `/sitemap.xml` -> 200 (application/xml) final=`https://www.fab.com/sitemap.xml` title=``
- `/login` -> 403 (text/html; charset=UTF-8) final=`https://www.epicgames.com/id/authorize?client_id=xyza7891REBVsEqSJRRNXmlS7EQHM459&redirect_uri=https%3A%2F%2Fwww.fab.com%2Fsocial%2Fcomplete%2Fepic%2F` title=``
- `/security.txt` -> 200 (text/plain; charset=utf-8) final=`https://www.fab.com/.well-known/security.txt` title=``
