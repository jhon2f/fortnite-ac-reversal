# Epic Okta client_id Catalog

**Task:** `4_clientid_correlate`
**Scope:** Passive, public-only, benign UA, up to 5 redirect hops per request, 1 req/s per host, hard cap 40 requests.
**Method:** GET root + `/login` + `/signin` for each candidate surface, follow redirects, regex `/0oa[A-Za-z0-9]{17}/` over body + parse `client_id` out of 302 `Location` query strings, plus crt.sh CT sweep for `%.on.epicgames.com`.
**Source artifacts:**

- script: `C:/Users/researcher/AppData/Local/Temp/claude/34185b9c8e11551f/ba2ec1fb-1275-4491-a9c1-62192582ec58/scratchpad/clientid_correlate.py`
- json: `C:/Users/researcher/AppData/Local/Temp/claude/34185b9c8e11551f/ba2ec1fb-1275-4491-a9c1-62192582ec58/scratchpad/clientid_correlate.json`

Target under investigation: `0oa3RMCBGBxL4qOsYvlp` (mixed-case suffix, surfaced in Round 3 §2.D from a scrape of `leela.on.epicgames.com` widget body).

---

## Target status

| client_id | Re-confirmed on this probe? | Where Round-3 saw it | Where this probe sees it |
| --- | --- | --- | --- |
| `0oa3RMCBGBxL4qOsYvlp` | **No** | `leela.on.epicgames.com` widget body (Round 3 §2.D) | Not present in root/`/login`/`/signin` bodies or redirect chains of any of the 15 probed surfaces. `leela.on.epicgames.com/` now 302s to `epicgames.okta.com/oauth2/aus1md9jabogBkLyY0x8/v1/authorize?client_id=0oa1ms0cauumYGwWm0x8&redirect_uri=https://leela.on.epicgames.com/oauth2/idpresponse&...` — the leela redirect and widget page under that flow uses `0oa1ms0cauumYGwWm0x8`, not `0oa3RMCBGBxL4qOsYvlp`. |

Three possibilities, ranked by likelihood:

1. **False-positive regex hit in Round 3.** The pattern `/0oa[A-Za-z0-9]{17}/` collides with base64-ish JS token strings. This probe found one such collision live: `0oaEv6GaYGk3BUL0JGFH` appears inside a tracking/session token in the authorize-response body (`...YC6PYm0oaEv6GaYGk3BUL0JGFH6MftueNmW...`) — the `0oa` is a substring in a Base64-URL token, not a client identifier. The Round-3 hit may be the same shape.
2. **Different Epic surface not in the candidate list.** Static assets, sub-paths (e.g. `/oauth2/idpresponse`), an admin portal, or a surface bound to a different hostname (e.g. a partner / internal portal CT does not expose).
3. **Variant flow on leela.** Widget config may differ when the authorize endpoint is hit with a `prompt=` or `device=` parameter not tried here.

Resolution path (next pass, not this one — we are at the 40-request cap): fetch the raw HTML artifact from the Round 3 scrape and confirm the surrounding bytes. If the context is `clientId: "0oa3RMCBGBxL4qOsYvlp"` inside a widget `{ ... }` block, it's real; if it's `...0oa3RMCBGBxL4qOsYvlp...` inside a token blob, it was a regex collision.

---

## Confirmed Okta client_ids (epicgames.okta.com tenant)

| client_id | Hosts / surfaces | Okta auth server | redirect_uri | Scopes | Inferred purpose |
| --- | --- | --- | --- | --- | --- |
| `0oa1i03h1pfkdGA8y0x8` | `atlas.on.epicgames.com/`, `atlas.on.epicgames.com/login` | **default** (`/oauth2/v1/authorize`) | `https://atlas.on.epicgames.com/oauth2/idpresponse` | `openid profile email groups` | **Atlas** — Epic's internal/partner portal (first-party SPA sitting behind an Okta IDP proxy; redirect goes through `/oauth2/idpresponse` which is the classic CloudFront/ALB OIDC pattern). Mixed-case suffix `pfkdGA8y0x8`. |
| `0oa1ms0cauumYGwWm0x8` | `leela.on.epicgames.com/`, `leela.on.epicgames.com/login`, `collab.on.epicgames.com/`, `collab.on.epicgames.com/login`, `collabhub.on.epicgames.com/`, `collabhub.on.epicgames.com/login` | **custom** (`aus1md9jabogBkLyY0x8` — distinct authorization server) | three distinct redirect_uris on `leela`, `collab`, `collabhub`, all `/oauth2/idpresponse` | `openid profile email groups offline_access` | **Collab / Leela / CollabHub single shared SPA client.** The three hosts are *the same Okta app* with three allowed redirect URIs — one Okta "Collab" tenant application, three branded SPA skins. The `offline_access` scope + custom auth server (`aus1md9jabogBkLyY0x8`) distinguishes it from Atlas: longer-lived refresh-token flow, a per-product OIDC policy. Mixed-case suffix `cauumYGwWm0x8`. |

---

## Non-Okta OIDC client_ids (epicgames.com Account Service)

These are **not** Okta — they are Epic Account Service (EAS, `www.epicgames.com/id/*`) OIDC/OAuth2 clients. Observed in passing while following login redirect chains:

| client_id | Issuing surface | Follows to | Inferred purpose |
| --- | --- | --- | --- |
| `b8e66790fe244b89a47f4e2c7ed77047` | `www.unrealengine.com/login` → `/auth/login?clientId=...&prompt=none` | `www.epicgames.com/id/api/login?client_id=...` → `www.unrealengine.com/auth/callback` | **UnrealEngine.com public web login** — standard EAS code-flow for the marketing/docs site, 32-hex (EAS) client format. |
| `1412c33087cc452283d371665a8e5fbc` | `dev.epicgames.com/login` (307 redirect) | `www.epicgames.com/id/login?redirectUrl=https://dev.epicgames.com&client_id=...&noHostRedirect=true` | **Developer Portal (dev.epicgames.com)** — EAS client for the dev-portal / Nimbus console. Different from the unrealengine.com client, separate app registration. |
| `xyza7891REBVsEqSJRRNXmlS7EQHM459` | `www.fab.com/login` → `/social/login/epic/` | `www.epicgames.com/id/authorize?client_id=...&scope=basic_profile+offline_access&prompt=select_account` | **Fab.com** — Epic's new unified marketplace OIDC client, 32-char mixed-case alnum, namespaced (`xyza7891...`) — appears to follow a different EAS client-ID scheme (possibly a newer "service/app" prefix). `prompt=select_account` means it's a user-facing social login flow. |

---

## Cases where a regex hit was NOT a client_id (false positives)

| string | Where it appeared | Why it's not a client_id |
| --- | --- | --- |
| `0oaEv6GaYGk3BUL0JGFH` | Embedded in a JS token string inside the body of `epicgames.okta.com/oauth2/aus1md9jabogBkLyY0x8/v1/authorize?...` (collab/leela widget page). Context: `...udmEz1UE6EnI5KTOYdzlAcii5PK0lz3b4hRtrwiAHqwyCOJJigfRhid-RwJ07qjTdY5_FECx3rkXpNEGI66QeuPc2EXR-1lqtYhtfgFDGAw2YC6PYm0oaEv6GaYGk3BUL0JGFH6MftueNmW...` | The `0oa` is an incidental substring in a Base64-URL session/state token, not an Okta identifier. Confirmed by: (a) appears in only one hop, with no `clientId:` / `client_id=` surrounding context; (b) token runs continuously on both sides of the 20-char span; (c) the page's actual `client_id` is `0oa1ms0cauumYGwWm0x8` (parsed from the URL and from an `<input class="hidden" value="...client_id=0oa1ms0cauumYGwWm0x8...">` field). |

**Takeaway:** Regex `/0oa[A-Za-z0-9]{17}/` has a measurable false-positive rate against bodies that contain opaque tokens. Anchor hits with at least one of: `clientId`/`client_id` within ~32 chars, appearance as a query-string value, or presence inside a widget `OktaSignIn({...})` config block.

---

## CT sweep — `%.on.epicgames.com`

- Endpoint: `https://crt.sh/?q=%25.on.epicgames.com&output=json`
- Result: **empty JSON `[]`.** crt.sh regularly returns an empty response under load or when the pgsql-backed query times out; it is **not** evidence that no certificates exist. A live manual retry with the HTML (non-JSON) view, or the Censys API, is the fallback — not done in this budget.

Known `.on.epicgames.com` subdomains observed across prior rounds: `atlas`, `leela`, `collab`, `collabhub`, `portico`. No new subdomains discovered on this pass.

---

## Open questions for the next round

1. Is `0oa3RMCBGBxL4qOsYvlp` a real client_id or a Round-3 regex false positive? → re-examine the Round 3 scrape artifact for surrounding bytes.
2. If real: which surface embeds it? Possible leads: `portico.on.epicgames.com`, any static asset under `*.on.epicgames.com/widget/*`, or a variant leela flow with `?response_mode=query&idp=<id>`.
3. Does the `aus1md9jabogBkLyY0x8` custom auth server expose a `.well-known/openid-configuration` that lists all its clients? (Typically Okta hides this unless the Trusted Origins/App metadata is public — worth one probe next pass.)
4. Does `portico.on.epicgames.com` use the same shared `0oa1ms0cauumYGwWm0x8` client, or its own?
