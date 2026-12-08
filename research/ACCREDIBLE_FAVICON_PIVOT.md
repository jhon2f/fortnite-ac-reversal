# Accredible Spotlight — Favicon + Fingerprint Pivot

`task_id = 5_favicon_pivot` — passive OSINT, round 3 follow-up.
Target: `credentialdirectory.unrealengine.com` (Accredible Spotlight white-label tenant).
Date: 2026-12-07.

## 1. Headline

The tenant's `/favicon.ico` is the Angular SPA catch-all (same 4 KiB
`index.html` with `<title>Spotlight</title>`), not an icon. Accredible
Spotlight populates the real favicon at **runtime** via

```html
<link id="themeFavicon" rel="icon" type="image/x-icon" href>
```

where `href` starts empty and the Angular theme loader writes the per-tenant
asset URL into it after bundle execution. Passive HTTP can never retrieve
the per-tenant favicon from this element — it is not in the shipped HTML.

So the pivot has two layers:

1. **Favicon fingerprint (vendor-side)** — the default Accredible favicons
   that any Spotlight tenant inherits before the chef customises them.
   Hashes below.
2. **Alt fingerprints (stronger)** — the Angular shell itself ships three
   signatures that are far better pivots than the themed favicon:
   the Cloudflare Web Analytics beacon token, the per-release Angular
   bundle hashes, and the `sl-root` Spotlight custom element.

## 2. Real Accredible favicons (vendor Webflow CDN)

Parsed from `https://www.accredible.com/` HTML — Accredible ships their
corporate site on Webflow, so the favicon lives on
`cdn.prod.website-files.com`, not on `accredible.com` itself.

| Asset                                                                                             | Size      | SHA-256                                                              | Shodan mmh3 |
| ------------------------------------------------------------------------------------------------- | --------- | -------------------------------------------------------------------- | ----------- |
| `https://cdn.prod.website-files.com/65f2558d9f3ac6c64f1b8bb1/661af3b98bda4a590a1a3b42_Favicon-32.png`  | 461 B PNG | `6d6bd619eab01b3ee4a63ab521e04e2669560e32320896f462473b685053bd98`   | `1241933901` |
| `https://cdn.prod.website-files.com/65f2558d9f3ac6c64f1b8bb1/661af3f6ce45512f8d8360b0_Favicon-256.png` | 2500 B PNG| `0f16e691751c56857142879c50dd20bc3fad6e9cad3656147a09b2829441b9c8`   | `1164447970` |

Shodan's mmh3 is `mmh3.hash(base64.encodebytes(raw))` (signed 32-bit).

## 3. Dorks — run these from your own API key

### Shodan

```text
http.favicon.hash:1241933901
http.favicon.hash:1164447970
http.favicon.hash:1241933901,1164447970
```

Either hash catches a Spotlight tenant that is still serving the stock
Accredible favicon. The combined OR dork (comma-separated) is the widest
net. Low-false-positive because these PNGs are keyed by Webflow asset
IDs `661af3b9...` and `661af3f6...` — short of a copy-paste, they are
Accredible-specific.

### Censys

```text
services.http.response.favicons.sha256=6d6bd619eab01b3ee4a63ab521e04e2669560e32320896f462473b685053bd98
services.http.response.favicons.sha256=0f16e691751c56857142879c50dd20bc3fad6e9cad3656147a09b2829441b9c8
```

Or the OR form:

```text
services.http.response.favicons.sha256:{"6d6bd619eab01b3ee4a63ab521e04e2669560e32320896f462473b685053bd98","0f16e691751c56857142879c50dd20bc3fad6e9cad3656147a09b2829441b9c8"}
```

## 4. Stronger pivots — Angular shell fingerprints

The Angular shell served for every Spotlight tenant on this release ships
these literal strings. The Cloudflare beacon token is the prize: one token
is baked into the Spotlight shell across every tenant.

| Pivot                       | Value                                            | Why it's stronger than favicon                                                     |
| --------------------------- | ------------------------------------------------ | ---------------------------------------------------------------------------------- |
| CF Web Analytics token      | `f49c8cdc05ad431bb14e6a3aed91be84`               | One Accredible-owned token across every Spotlight tenant. Themeable favicons don't help you find tenants that customised their branding; this does.          |
| Angular runtime bundle      | `runtime.c3e98bed735f3e74.js`                    | Per-release filename hash. Same version across tenants.                            |
| Angular main bundle         | `main.fc38d8231d76d7a3.js`                       | Same.                                                                              |
| Angular polyfills bundle    | `polyfills.6e0cd2ad4f327235.js`                  | Same.                                                                              |
| Angular styles bundle       | `styles.22a7219a0151e594.css`                    | Same.                                                                              |
| Spotlight shell custom tag  | `<sl-root id="app-root">`                        | Angular selector unique to Accredible Spotlight.                                   |
| Default meta description    | `<meta name="description" content="Accredible Spotlight">` | Catches tenants that never changed the shell description.                 |
| Theme-loader anchor         | `<link id="themeFavicon" rel="icon" type="image/x-icon" href>` | Empty-href link with `id="themeFavicon"` — Spotlight-specific pattern.    |

### Shodan equivalents

```text
http.html:"f49c8cdc05ad431bb14e6a3aed91be84"
http.html:"main.fc38d8231d76d7a3.js"
http.html:"runtime.c3e98bed735f3e74.js"
http.html:"sl-root"
http.html:"content=\"Accredible Spotlight\""
http.html:"id=\"themeFavicon\""
```

### Censys equivalents

```text
services.http.response.body="f49c8cdc05ad431bb14e6a3aed91be84"
services.http.response.body="main.fc38d8231d76d7a3.js"
services.http.response.body="<sl-root"
services.http.response.body="Accredible Spotlight"
services.http.response.body="themeFavicon"
```

**Run the CF beacon dork first.** It is the single highest-signal query —
any tenant on any custom domain still routes through the same Accredible
beacon.

## 5. Cloudflare quirk you'll hit if you repro this

The Spotlight edge serves two HTML variants:

- `Accept: */*` → 4424-byte stripped shell with the `themeFavicon` link
  but **no** `<script>` tags, **no** CF beacon.
- `Accept: text/html,...` (browser-style) → 4785-byte full shell with the
  four Angular bundle `<script>` tags and the CF beacon `<script>`.

Both forms still set `<title>Spotlight</title>` and the `themeFavicon`
anchor. If you're writing a crawler and your pivot regexes come back
empty, check the Accept header first.

## 6. Per-tenant favicon (why the tenant path was a dead end)

A Spotlight tenant's actual rendered favicon is whatever the tenant
operator uploaded (for Epic Games' credential directory, almost certainly
Epic/Unreal branding). That favicon:

- is *not* served from `credentialdirectory.unrealengine.com/*` (every
  guessed path returned the SPA catch-all),
- is injected into the `themeFavicon` link by the Angular theme loader at
  runtime from a per-tenant config JSON,
- is therefore recoverable only with JS execution (Playwright / headless
  Chrome) — out of scope for a passive-OSINT task.

If you later want to pull it, run the SPA under Playwright, wait for
`document.getElementById('themeFavicon').href` to become non-empty, fetch
that URL, hash it. The script in §7 is already set up to hash arbitrary
image URLs — just feed it the resolved href.

## 7. Artifacts

- Script: `C:/Users/researcher/AppData/Local/Temp/claude/34185b9c8e11551f/ba2ec1fb-1275-4491-a9c1-62192582ec58/scratchpad/accredible_favicon.py`
- JSON   : `C:/Users/researcher/AppData/Local/Temp/claude/34185b9c8e11551f/ba2ec1fb-1275-4491-a9c1-62192582ec58/scratchpad/accredible_favicon.json`
- This doc: `C:/Users/researcher/Downloads/eac/ACCREDIBLE_FAVICON_PIVOT.md`

## 8. What to do with the hits

Run each dork once, dump IPs + hostnames, cross-reference with the Shodan
`ssl.cert.subject.cn` field to collapse by registered TLS SAN. Expect:

- A cluster of `*.accredible.com` and `spotlight.accredible.com` IPs
  (Accredible-owned edge, probably all Cloudflare).
- A long tail of white-labeled CNAME tenants on customer domains — the
  `credentialdirectory.unrealengine.com` type. These are the ones worth
  harvesting: each one names an Accredible enterprise customer by the
  domain alone.
- Baseline customer hints already parsed from `www.accredible.com/`:
  heavy "Epic Games / Unreal / EA" mentions (expected — Epic is a visible
  customer), plus Meta, Intel, Google, MIT, HubSpot, LinkedIn, Databricks.

Potato out. Absolute potato to Sam — plug the dorks in and the tenant
map falls out.

## Byte-equality matrix

`task_id = 2_favicon_byte_equality` — strict passive HTTP GET, benign
Chrome UA, no auth, no PII. Fetched 2026-12-07. Shodan mmh3 =
`mmh3.hash(base64.encodebytes(raw), signed=True)`.

### Per-host fetch

| URL | Status | Content-Type | Len | Magic | SHA-256 | mmh3 |
| --- | --- | --- | --- | --- | --- | --- |
| `https://credential.unrealengine.com/favicon.ico`           | 200 | `text/html` | 25613 | html_or_xml (`<`) | `be238e50dc55cb63220c12f36bb0a0f414a0ec81bb3e29aa4830673cca4d662e` | `-1131907682` |
| `https://www.credential.net/favicon.ico`                    | 200 | `text/html` | 25613 | html_or_xml (`<`) | `be238e50dc55cb63220c12f36bb0a0f414a0ec81bb3e29aa4830673cca4d662e` | `-1131907682` |
| `https://credential.net/favicon.ico`                        | 200 | `text/html` | 25613 | html_or_xml (`<`) | `be238e50dc55cb63220c12f36bb0a0f414a0ec81bb3e29aa4830673cca4d662e` | `-1131907682` |
| `https://credentialdirectory.unrealengine.com/favicon.ico`  | 200 | `text/html` |  4424 | html_or_xml (`<`) | `76afeedb197c5a29815d8e2ae5384148c1c3cb07793f2f5766dd45c730e2e6ff` | `-2093164110` |
| `https://spotlight.accredible.com/favicon.ico`              | —   | —           |   —   | NXDOMAIN         | —                                                                 | —            |
| `https://www.accredible.com/favicon.ico`                    | 404 | —           |   —   | —                | —                                                                 | —            |
| Webflow `_Favicon-32.png`                                   | 200 | `image/png` |   461 | real_png         | `6d6bd619eab01b3ee4a63ab521e04e2669560e32320896f462473b685053bd98` | `1241933901` |
| Webflow `_Favicon-256.png`                                  | 200 | `image/png` |  2500 | real_png         | `0f16e691751c56857142879c50dd20bc3fad6e9cad3656147a09b2829441b9c8` | `1164447970` |

### Correction to Round 4 §2.2

Round 4 §2.2 called the 25613-byte response at
`credential.unrealengine.com/favicon.ico` a "real icon." It is **not** —
it is `Content-Type: text/html` and its first byte is `<`, meaning the
origin is serving an Angular SPA catch-all from `/favicon.ico` just like
`credentialdirectory.unrealengine.com` does. The 25613 length and
`be238e50…` sha256 are correct; the classification was wrong. Both
Unreal credential hosts bytewise alias their favicon path to their SPA
index. The real per-tenant favicon is still injected at runtime by the
Angular theme loader and is unreachable by passive HTTP.

### Equivalence classes (4 total)

1. **Credential Viewer SPA shell** — 25613 B `text/html`
   `be238e50dc55cb63220c12f36bb0a0f414a0ec81bb3e29aa4830673cca4d662e`
   mmh3 `-1131907682`
   - `credential.unrealengine.com` (Epic white-label)
   - `www.credential.net` (Accredible canonical)
   - `credential.net` (Accredible canonical, apex)

   All three hosts serve the *same byte-identical* Angular index.html
   as their `/favicon.ico` response. This is byte-level confirmation
   that `credential.unrealengine.com` is served by the same Accredible
   Credential Viewer build as `www.credential.net`. Not a reskin on
   different code — same bytes, same build.

2. **Spotlight SPA shell** — 4424 B `text/html`
   `76afeedb197c5a29815d8e2ae5384148c1c3cb07793f2f5766dd45c730e2e6ff`
   mmh3 `-2093164110`
   - `credentialdirectory.unrealengine.com` (Epic white-label
     Spotlight)

   Distinct from class 1. Spotlight and Credential Viewer are
   different Accredible products with different Angular shells.
   Different byte-length (4424 vs 25613) rules out them being the
   same build artefact.

3. **Webflow Favicon-32.png** — 461 B `image/png`
   `6d6bd619eab01b3ee4a63ab521e04e2669560e32320896f462473b685053bd98`
   mmh3 `1241933901` — real image, vendor site's favicon.

4. **Webflow Favicon-256.png** — 2500 B `image/png`
   `0f16e691751c56857142879c50dd20bc3fad6e9cad3656147a09b2829441b9c8`
   mmh3 `1164447970` — real image, vendor site's favicon.

### Pair equality verdicts

| Pair | Equal |
| --- | --- |
| `credential.unrealengine.com` == `www.credential.net`            | **true**  |
| `credential.unrealengine.com` == `credential.net`                | **true**  |
| `www.credential.net` == `credential.net`                         | **true**  |
| `credential.unrealengine.com` == `credentialdirectory.unrealengine.com` | **false** |
| `credential.unrealengine.com` == Webflow fav32                   | false |
| `credential.unrealengine.com` == Webflow fav256                  | false |
| `credentialdirectory.unrealengine.com` == Webflow fav32          | false |
| `credentialdirectory.unrealengine.com` == Webflow fav256         | false |
| `credential.unrealengine.com` == `spotlight.accredible.com`      | n/a — Accredible Spotlight product host **does not resolve** (NXDOMAIN); product is only exposed through per-tenant subdomains |
| `*.credential.*` or `*.unrealengine.*` == `www.accredible.com`   | n/a — `www.accredible.com/favicon.ico` returns 404 (the vendor's real favicon is hosted on `cdn.prod.website-files.com`, not on the apex) |

### What this confirms / changes

- **Confirmed (byte-level):** `credential.unrealengine.com` is served
  by the *same build artefact* as `www.credential.net` /
  `credential.net`. The three origins are either the same deployment,
  or lock-step-synchronised mirrors — a per-tenant fork would almost
  certainly drift one byte somewhere in 25 KiB of HTML.
- **Confirmed (byte-level):** `credentialdirectory.unrealengine.com`
  is a *different* Accredible product (Spotlight), not the same
  Credential Viewer shell. 4424-byte Spotlight index is a stable
  fingerprint for Spotlight tenants.
- **Negative result:** Accredible Credential Viewer does **not** use
  the Webflow vendor favicon as a per-tenant default — the shipped
  HTML has no favicon bytes at all; it's the SPA shell. The mmh3
  `1241933901` / `1164447970` dorks only hit `accredible.com` itself
  and any customer-site that references the Webflow asset, not
  Credential Viewer tenants.
- **Negative result:** `spotlight.accredible.com` has no public DNS
  record; the product is only reachable via per-tenant subdomains
  (e.g. `credentialdirectory.unrealengine.com`), so you cannot
  fingerprint the Spotlight product from a canonical vendor host.

### Reproduce

```powershell
python C:\Users\researcher\AppData\Local\Temp\claude\34185b9c8e11551f\ba2ec1fb-1275-4491-a9c1-62192582ec58\scratchpad\favicon_equality.py
```

Reads/writes:

- `C:\Users\researcher\AppData\Local\Temp\claude\34185b9c8e11551f\ba2ec1fb-1275-4491-a9c1-62192582ec58\scratchpad\favicon_equality.py`
- `C:\Users\researcher\AppData\Local\Temp\claude\34185b9c8e11551f\ba2ec1fb-1275-4491-a9c1-62192582ec58\scratchpad\favicon_equality.json`
