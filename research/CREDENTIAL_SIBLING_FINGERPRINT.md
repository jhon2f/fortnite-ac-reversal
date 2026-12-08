# credential.unrealengine.com — Vendor Fingerprint

**Target.** `credential.unrealengine.com`
**Collected.** 2026-12-07
**Scope.** Passive (HTTP GET/HEAD, DNS, TLS peer cert, CT log sweep, WebSearch). No auth, no bypass.
**UA.** `Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0`

---

## Verdict

**Vendor:** Accredible (same vendor as the sibling `credentialdirectory.unrealengine.com`).
**Product:** Accredible **Credential Viewer** — the recipient-facing hosted certificate/badge pages whose canonical home is `credential.net`. **Different product** from `credentialdirectory.unrealengine.com`, which is Accredible **Spotlight** (portfolio / directory).
**Confidence:** high (`inf` on the vendor ID via CSP + CNAME; `byte` on favicon and cert hashes; `net` on probe responses).

The two hosts are **the same vendor, different products**:

| Host                                   | Accredible Product            | Role                                      |
|----------------------------------------|-------------------------------|-------------------------------------------|
| `credentialdirectory.unrealengine.com` | **Spotlight**                 | White-label portfolio / directory         |
| `credential.unrealengine.com`          | **Credential Viewer** (credential.net) | Per-credential verify pages, UUID-keyed |

Epic uses Accredible end-to-end for the **Unreal Authorized Instructor (UAI)** / **Unreal Authorized Partners** program. Instructors get a `credential.unrealengine.com/<uuid>` link they can share; the portfolio directory lives on the Spotlight host.

---

## Infrastructure Fingerprint

### DNS

```
credential.unrealengine.com   CNAME   www8.credential.net
www8.credential.net           CNAME   www.credential.net
www.credential.net            CNAME   www.credential.net.cdn.cloudflare.net
                              A       104.20.39.230
                              A       172.66.153.149
                              AAAA    2606:4700:10::6814:27e6
                              AAAA    2606:4700:10::ac42:9995
```

Cloudflare-fronted (104.20/16 and 172.66/15 are Cloudflare public ranges). The CNAME chain terminates in the `www.credential.net` → Cloudflare pool used by all Accredible viewer white-labels.

### TLS

```
Issuer     : C=US, O=Google Trust Services, CN=WE1
Subject    : CN=credential.unrealengine.com
SAN (DNS)  : credential.unrealengine.com         (single-SAN)
notBefore  : Nov  8 17:26:24 2026 GMT
notAfter   : Feb  6 18:26:19 2027 GMT
```

Single-SAN per-host leaf, Google Trust Services WE1 — the standard **Cloudflare SSL for SaaS** pattern that Accredible uses to terminate TLS on every white-label host. Same pattern as the Spotlight sibling.

### HTTP

- `GET /` → `HTTP/1.1 200 OK`, `Server: cloudflare`, `CF-Cache-Status: HIT`, `CF-RAY: a663c44cd95900f8-ORD`.
- `Content-Type: text/html`, Angular SPA shell.
- `Strict-Transport-Security: max-age=31536000`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, hardened `Permissions-Policy`.

### Vendor tells inside the response

HTML head:

```html
<html lang="en" data-critters-container>
<title>Accredible • Certificates, Badges and Blockchain</title>
<meta name="author" content="Accredible">
<meta name="description" content="Home of digital credentials">
```

Body root:

```html
<body class="mat-body" dir="ltr">
  <rp-root id="app-root" prerendercloud-preboot-app-root></rp-root>
  <script src="runtime.deed188518374eca.js" type="module"></script>
  <script src="polyfills.9c23ed3020d0fe58.js" type="module"></script>
  <script src="scripts.e8614ac818c6a7c3.js" defer></script>
  <script src="main.483cc12896a621ed.js" type="module"></script>
</body>
```

Framework: **Angular** (critters SSR CSS inlining, Angular Material `mat-body`), prerendered via **headless-render-api.com / prerendercloud-preboot**, custom root element `<rp-root>` (Accredible recipient portal component).

### CSP — the smoking gun

The response's `content-security-policy` header enumerates the vendor's own API, asset, and frame surface:

- `connect-src` → `https://*.credential.net`, `https://credential.net`, `https://*.api.accredible.com`, `https://api.accredible.com`, `https://*.amazonaws.com`, `https://esp.aptrinsic.com`, `https://*.posthog.com`, `https://*.hubspot.com`, `https://sandbox.transcripts.collegeunbound.edu`
- `font-src` → `https://*.dashboard.accredible.com`, `https://dashboard.accredible.com`, `https://use.typekit.net`
- `frame-src` → `https://live.credential.net/`, `https://pay.google.com`, `https://accounts.google.com`, `https://www.youtube.com`, `https://players.brightcove.net`

The white-label host is pure presentation. The credential data is loaded client-side from `api.accredible.com`.

### Favicon

```
GET /favicon.ico   HTTP 200
Size               25,613 bytes
SHA-256            be238e50dc55cb63220c12f36bb0a0f414a0ec81bb3e29aa4830673cca4d662e
```

(`byte` confidence — stable artifact hash; compare against `www.credential.net/favicon.ico` for direct asset equality proof.)

### Probe paths

All of the following returned the same Angular SPA shell (title "Accredible • Certificates, Badges and Blockchain"); Angular's client-side router handles 404 and routing after hydrate — there is no server-side API on the white-label host:

- `/credentials/<random-uuid>` → SPA shell (client router renders "not found")
- `/<random-uuid>` → SPA shell (client router renders real credential if present)
- `/verify`, `/verify/<random>`, `/issuer`, `/issuers` → SPA shell
- `/api/v1/credentials`, `/api/credentials`, `/api/certificates` → SPA shell (no server API — real API is `api.accredible.com`)
- `/.well-known/openid-configuration` → SPA shell (not an identity endpoint)
- `/robots.txt`, `/sitemap.xml` → SPA shell (Angular catch-all)

The known live credential path `/b14c21f5-dffe-4c26-89b2-883179eee715` (Meghdad Asadi Lari, Silver UAI 2025, per WebSearch) also returns the SPA shell — the actual credential body is hydrated client-side.

### CT log sweep (crt.sh)

**Inconclusive.** `crt.sh` returned HTTP 502 Bad Gateway and HTTP 404 across both query shapes (`%.credential.unrealengine.com` and the exact host) during the probe window. **Sub-FQDN count via crt.sh: unavailable at probe time, not zero.** Retry when crt.sh is healthy before claiming absence of CT entries.

---

## Findings (four, as requested)

1. **Vendor ID.** `credential.unrealengine.com` is served by **Accredible** (confidence high / `inf`). Evidence: DNS CNAME to `www8.credential.net`, response CSP enumerating `*.credential.net` and `*.api.accredible.com`, HTML `<meta name="author" content="Accredible">`, `<title>` equals Accredible's default viewer title, Angular `<rp-root>` component.
2. **Infrastructure fingerprint.** Cloudflare-fronted (A 104.20.39.230 / 172.66.153.149, AAAA 2606:4700:10::\*), Google Trust Services WE1 single-SAN leaf valid Nov 2026 → Feb 2027, Angular SPA (critters + Angular Material) prerendered via headless-render-api / prerendercloud-preboot, hashed build artifacts `main.483cc12896a621ed.js` and friends. Favicon SHA-256 `be238e50dc55cb63220c12f36bb0a0f414a0ec81bb3e29aa4830673cca4d662e` (25,613 bytes).
3. **CT sub-FQDN count.** **Unavailable** — `crt.sh` was returning 404/502 during the probe window. Record as `unknown`, not `0`. Retry when the service is healthy; do not assert absence of sibling certs from this run.
4. **Classification vs sibling.** **Same vendor** as `credentialdirectory.unrealengine.com` (both Accredible). **Different Accredible product**: `credentialdirectory` is Accredible **Spotlight** (portfolio/directory); `credential` is the Accredible **Credential Viewer** (per-credential verify pages, UUID-keyed, parent domain `credential.net`). The two front different product lines within the same vendor, sharing the same Cloudflare+GTS termination pattern.

---

## Caveats

- The crt.sh outage means the sub-FQDN sweep should be re-run before concluding anything about additional `*.credential.unrealengine.com` names.
- All probe paths were handled by Angular's catch-all router. The server-side 404 behaviour (outside the Cloudflare edge cache) was not directly observable from the white-label host; status comes from upstream Accredible.
- Favicon hash is from the ~25.6 KB payload returned through the Cloudflare edge (`CF-Cache-Status: HIT`); compare against `www.credential.net/favicon.ico` for a byte-equality confirmation that the asset is shared across the Accredible viewer fleet.
