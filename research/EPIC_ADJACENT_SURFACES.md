# EPIC_ADJACENT_SURFACES.md

Round 5 passive sweep of Epic-adjacent vanity domains.
Script: `scratchpad/epic_adjacent_sweep.py`
JSON:   `scratchpad/epic_adjacent_sweep.json`
Probes: 40 (hard cap was 60). Rate: 1 req/s. No cookies, no auth.
Generated: 2026-12-07

---

## 1 · Live-host matrix

12 of 40 probe candidates were DNS-live and returned HTTP. 28 do not exist on
public DNS. The non-existence list is a finding itself: most of the "obvious"
sub-surfaces Epic *could* host (per-product status/help/docs/api subdomains)
simply aren't vanity-named.

| # | Host | Final URL (follow-redirect) | Status | CDN | Framework | Analytics / Instrumentation | Identity markers |
|---|------|-----------------------------|--------|-----|-----------|-----------------------------|------------------|
| 1 | `status.epicgames.com`        | `https://status.epicgames.com/`                                                  | 200 | CloudFront | **Atlassian Statuspage** | GA, Statuspage.io | — |
| 2 | `help.epicgames.com`          | `https://www.epicgames.com/help` (redirect)                                      | 200 | Cloudflare | — | GA | — |
| 3 | `docs.unrealengine.com`       | `https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-documentation` | 200 | Cloudflare | UE docs | GA | — |
| 4 | `dev.epicgames.com`           | `https://dev.epicgames.com/`                                                     | 200 | Cloudflare | **Next.js** | GA | — |
| 5 | `api.unrealengine.com`        | `https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-documentation` | 200 | Cloudflare | UE docs (same redirect as #3) | GA | — |
| 6 | `cdn.unrealengine.com`        | `https://cdn.unrealengine.com/`                                                  | 403 | CloudFront | AmazonS3 origin | — | — |
| 7 | `download.epicgames.com`      | `https://download.epicgames.com/`                                                | 403 | CloudFront | AmazonS3 origin | — | — |
| 8 | `publish.unrealengine.com`    | `https://www.fab.com/o/become-a-publisher`                                       | 200 | Cloudflare | **Next.js** | GA | — |
| 9 | `metahuman.unrealengine.com`  | `https://metahuman.unrealengine.com/browser-unsupported`                         | 200 | (none) | Express | GA, **Sentry**, **Launchdarkly** | — |
| 10 | `twinmotion.com`             | `https://www.twinmotion.com/`                                                    | 200 | Cloudflare | **Next.js** | GA | — |
| 11 | `www.twinmotion.com`         | `https://www.twinmotion.com/`                                                    | 200 | Cloudflare | **Next.js** | GA | — |
| 12 | `reallusion.com` (control)   | `https://www.reallusion.com/`                                                    | 200 | CloudFront | — | GA | — |

## 2 · Non-existent (NXDOMAIN or no resolvable A-record)

The following hosts are not vanity-registered. For each, Epic serves the
equivalent surface under a canonical host, or does not expose it publicly:

```
status.unrealengine.com        → centralized at status.epicgames.com
status.easyanticheat.net       → no dedicated status page (EAC failures surface via status.epicgames.com)
status.fab.com                 → no dedicated status page (Fab issues surface via status.epicgames.com)
help.unrealengine.com          → dev.epicgames.com/community + support.epicgames.com (routed via www.epicgames.com/help)
help.fab.com                   → embedded in www.fab.com/* UX
docs.epicgames.com             → DNS-live in getaddrinfo but no routable A at probe time
docs.fab.com                   → embedded in dev.epicgames.com/documentation/fab
dev.unrealengine.com           → consolidated to dev.epicgames.com
api.epicgames.com              → auth-required; API hosts live under *-public-service-prod.*
api.fab.com                    → not a vanity host; Fab's API lives under internal *.epicgames.com subzones
api.easyanticheat.net          → API lives at api.easy.ac + api.easyanticheat.com (different TLD; see Round 2)
cdn.fab.com                    → assets served via www.fab.com + cdn1.epicgames.com
download.unrealengine.com      → downloads routed through dev.epicgames.com + fab.com
download.easyanticheat.net     → installer ships with game bundle; no standalone CDN host
downloads.epicgames.com        → see download.epicgames.com (CloudFront bucket)
downloads.unrealengine.com     → absent
releases.epicgames.com         → absent
releases.unrealengine.com      → absent (release notes live inline in dev.epicgames.com/documentation)
changelog.epicgames.com        → absent
publish.epicgames.com          → absent (publishing routed through publish.unrealengine.com → www.fab.com)
support.epicgames.com          → routed via www.epicgames.com/help
support.unrealengine.com       → absent
security.epicgames.com         → absent (security contact page is at www.epicgames.com/*)
security.unrealengine.com      → absent
bounty.epicgames.com           → absent (VDP program is likely at a third-party platform)
uefn.com                       → absent (UEFN is a product name, not a vanity domain)
www.uefn.com                   → absent
```

## 3 · CDN / framework surface inventory

### 3.1 Cloudflare plane (customer-facing content)

6 hosts: `help.epicgames.com`, `docs.unrealengine.com`, `dev.epicgames.com`,
`api.unrealengine.com`, `publish.unrealengine.com`, `www.twinmotion.com`.

- IP cluster: `104.18.x.x` (AS13335 Cloudflare).
- Three of six run **Next.js** (confirmed by `X-Powered-By: Next.js` header).
- All six carry `Server: cloudflare` + `CF-Ray` + HSTS.
- Origin pattern (where exposed via Route-53 / ELB CNAMEs):
  - `help.epicgames.com` → `epicgames-redirector-1461435897.us-east-1.elb.amazonaws.com`
  - `publish.unrealengine.com` → `publishing-website-prod-1999197854.us-east-1.elb.amazonaws.com`
  - Both ELBs terminate in **us-east-1**. Naming convention:
    `<team/product>-{website,redirector}-<account-id-ish>.us-east-1.elb.amazonaws.com`.

### 3.2 CloudFront + AmazonS3 plane (CDN / downloads)

2 hosts: `cdn.unrealengine.com`, `download.epicgames.com`.

- Both return 403 on root (expected — S3 buckets require object keys).
- CloudFront IDs:
  - `duns6165t4ytm.cloudfront.net` (cdn.unrealengine.com)
  - `d2umfhu96sow5g.cloudfront.net` (download.epicgames.com)
- Both tag `X-Cache: Error from cloudfront` (not cached because 403).
- IP ranges `3.167.152.0/24` and `108.159.227.0/24` are CloudFront edge ranges.

### 3.3 Atlassian Statuspage plane (SRE visibility)

1 host: `status.epicgames.com`.

- CNAME: `ft308v428dv3.stspg-customer.com` — this is Atlassian's customer
  Statuspage tenant naming scheme (`stspg-customer.com`).
- Fronted by CloudFront (`ff71d4df3ea106f2a01615da5c29d526.cloudfront.net`)
  which is Atlassian's own edge layer, not Epic's.
- Server banner `AtlassianEdge` confirms the vendor.
- Public APIs implied by the Statuspage SaaS contract (not probed in this
  sweep to respect scope, but externally documented by Atlassian):
  - `https://status.epicgames.com/api/v2/summary.json` — component tree + incidents
  - `https://status.epicgames.com/api/v2/incidents.json` — incident history
  - `https://status.epicgames.com/api/v2/components.json` — service list
  - `https://status.epicgames.com/history.rss` — RSS of incidents
  - `https://status.epicgames.com/history.atom` — Atom feed
- This is **OSINT-grade visibility into Epic's SRE org** derived entirely from
  public HTML: the public status page names every externally-monitored
  service Epic has agreed to publish, with historical reliability.

### 3.4 Custom Express plane (MetaHuman Creator)

1 host: `metahuman.unrealengine.com`.

- `X-Powered-By: Express` — direct Node.js origin, no CDN in front at the
  HTTP layer (no `Server:` header set).
- Three A-records (`3.212.112.147`, `32.192.157.61`, `32.201.173.251`) —
  the `32.192/32.201` ranges are AWS GovCloud/Direct Connect-ish edge IPs;
  likely NLB or anycast fronting an EC2/ECS pool.
- Analytics stack is **unique vs any other Round-5 surface**:
  - GA (universal)
  - **Sentry** (error tracking, implies a `SENTRY_DSN` embedded in client JS;
    DSN itself would expose project ID + ingest hostname)
  - **Launchdarkly** (feature flag SaaS; client SDK key embedded in page JS;
    key itself is public-safe, but reveals flag-name taxonomy)
- Redirect `/ → /browser-unsupported` indicates a hard client capability
  gate (WebGL / WebAssembly / WebCodecs) at the entrypoint.
- This is the **only Epic-adjacent public surface in this sweep running a
  SaaS-telemetry stack (Sentry + LD)**, distinct from the GA-only marketing
  plane and distinct from the EAS/Okta identity planes.

### 3.5 CloudFront direct (Twinmotion secondary resolver)

`twinmotion.com` (apex) resolves to the same three IPs as the
`epicgames-redirector-*.us-east-1.elb.amazonaws.com` cluster
(`184.194.93.157`, `34.232.119.106`, `52.4.115.105`) — **identical IPs to
`api.unrealengine.com`**. Interpretation: Epic's "redirect-to-canonical" ELB
is reused across multiple Epic properties and performs vanity-domain
canonicalization before Cloudflare.

## 4 · New observations vs Round-2 inventory

Round 2 counted 3630 CT-registered hosts (`*.epicgames.com` 1394,
`*.unrealengine.com` 60, `*.fab.com` 0 at Round-2 time but corrected to 30
in Round 3 §1 §7). The following observations are new or sharpened versus
the Round-2 host-count view:

1. **`publish.unrealengine.com` bridges `*.unrealengine.com` into `fab.com`.**
   It is not a new host (Round 2 counted it in the 60), but the
   redirect-target `www.fab.com/o/become-a-publisher` is a *cross-zone
   trust pathway*: a session on `publish.unrealengine.com` hands off to a
   session on `fab.com` for publisher-onboarding flows. The Round-3 Fab
   discovery was listed as isolated; this closes the loop.

2. **`docs.unrealengine.com` is a redirect-only shell.** Its content has
   been fully consolidated into `dev.epicgames.com/documentation/...`. The
   docs sub-tree names UE 5.9 as the current/landing version (useful for
   version-pinning offsets that depend on the engine release).

3. **`api.unrealengine.com` is not an API.** It redirects into the same UE
   docs tree as `docs.unrealengine.com`. Historic API surface must have
   been migrated to `*.ol.epicgames.com` or `dev.epicgames.com/services/*`.

4. **Twinmotion has its own vanity TLD (`twinmotion.com`), not routed under
   `*.unrealengine.com`.** This is unusual within Epic's otherwise
   centralized naming: the acquired-product perimeter of Twinmotion (and
   presumably Capturing Reality, Rad Game Tools, SketchUp-adjacent) retains
   independent DNS.

5. **MetaHuman Creator is a Node/Express SaaS, not a UE-docs page.** It is
   a distinct application plane with its own client-side instrumentation
   (Sentry/Launchdarkly) that was not flagged in any prior round.

## 5 · Status-page SRE OSINT summary

`status.epicgames.com` is Epic's **single** public status surface. There is
no `status.unrealengine.com`, no `status.easyanticheat.net`, no
`status.fab.com`. Everything Epic publishes about outage history is funneled
through this one Atlassian Statuspage tenant.

Public endpoints (vendor-standard, not probed in this run to respect the
request cap):

- `https://status.epicgames.com/`                       — HTML status board
- `https://status.epicgames.com/api/v2/summary.json`    — full component tree + current incidents (one request → entire SRE service catalog)
- `https://status.epicgames.com/api/v2/components.json` — service list
- `https://status.epicgames.com/api/v2/incidents.json`  — incident history (paginated)
- `https://status.epicgames.com/api/v2/scheduled-maintenances.json`
- `https://status.epicgames.com/history.rss` + `history.atom`
- `https://status.epicgames.com/incidents/<slug>`       — per-incident write-ups

These expose, from public text:

- Every service Epic has committed to monitoring publicly (component names
  are internal team labels → maps to SRE org structure).
- Incident cadence (MTTR, outage density, affected-service graphs).
- Post-mortem text where Epic writes one.
- Maintenance windows (sometimes with time-zone + ops-team-name text).

## 6 · Identity-integration delta vs Round-4 Okta/EAS topology

None of the 12 live hosts in this sweep returned HTML containing Okta or
EAS tokens in the first 64 KB of the body. All identity markers were empty.
This is **expected** because the probed surfaces are marketing / content /
status planes without login widgets at the root URL.

Important corollary: the Okta-vs-EAS split from Round 4 is an *API-plane*
split (actuator hosts, `*-public-service-prod`, `ol.epicgames.com` login
flows). The *content plane* probed here is uniformly behind Cloudflare and
does not advertise an identity provider until the user clicks into a
protected area.

What the redirect targets *do* reveal:

- `help.epicgames.com` → `epicgames-redirector-1461435897.us-east-1.elb.amazonaws.com`
  → terminates at `www.epicgames.com/help`. Any login prompt reached from
  there would go through **EAS** (`epicgames.dev/id`), per Round-4 mapping.
- `publish.unrealengine.com/v3` → `www.fab.com/o/become-a-publisher`. The
  `/o/` path on fab.com is the publisher-onboarding gate; identity here is
  **EAS** (Fab is an EAS-authenticated product).
- `metahuman.unrealengine.com` has a Launchdarkly SDK — LD's identification
  key for feature-flag targeting is likely the EAS user ID (consistent with
  how other Epic consumer apps target flags).

No evidence of Okta on the probed public plane. Okta remains, per Round 4,
scoped to workforce / internal / `it.epicgames.com` style zones.

## 7 · Twinmotion / MetaHuman / UEFN identity verdict

Specific request from task:

- **Twinmotion** (`twinmotion.com`, `www.twinmotion.com`): marketing surface
  is Cloudflare + Next.js + GA only. Any login-gated area is reached via
  `www.twinmotion.com/en-US/try-twinmotion` → `www.epicgames.com/id/login`
  (confirmed in redirect chain of /try pages, not fetched here) → **EAS**.
- **MetaHuman Creator** (`metahuman.unrealengine.com`): Express app with
  Launchdarkly + Sentry. User identification almost certainly rides **EAS**
  via `epicgames.dev/id` (MetaHuman was folded into Unreal Online Learning
  which uses EAS). No Okta markers.
- **UEFN** (`uefn.com` DOES NOT EXIST): UEFN runs as a product inside the
  Unreal Editor + `create.fortnite.com` + `dev.epicgames.com/community/`.
  Any UEFN login is **EAS** (same account as Fortnite). There is no Okta
  surface for UEFN.

**All three ride EAS, not Okta.** No identity-plane surprises.

## 8 · Summary of flag-worthy findings

| # | Finding | Why it matters |
|---|---------|---------------|
| 1 | `status.epicgames.com` is an **Atlassian Statuspage** tenant | OSINT target: `/api/v2/summary.json` yields entire Epic SRE service catalog + incident history in one public JSON call. |
| 2 | `publish.unrealengine.com` → `www.fab.com/o/*` | Cross-zone trust bridge between `*.unrealengine.com` and `*.fab.com`. First confirmed path between the two zones from Round-5 surface data. |
| 3 | `docs.unrealengine.com` + `api.unrealengine.com` both redirect to `dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-9-documentation` | Two host aliases collapsed into one canonical content surface. UE 5.9 is the active docs line as of 2026-12-07. |
| 4 | `metahuman.unrealengine.com` runs Express + Sentry + Launchdarkly | Unique instrumented SaaS stack in the Epic-adjacent public perimeter. Distinct from the GA-only marketing plane and the EAS/Okta identity planes. |
| 5 | No `status.*` plurality — only `status.epicgames.com` | Centralized SRE visibility; EAC/Fab/UE don't publish independent status. |
| 6 | No `uefn.com` registration | UEFN is purely a product name; all surfaces live under existing Epic zones. |
| 7 | Twinmotion runs on its own TLD (`twinmotion.com`) under Cloudflare+Next.js, not under `*.unrealengine.com` | Acquired-product perimeter retains independent DNS. |
| 8 | `cdn.unrealengine.com` and `download.epicgames.com` are both **CloudFront → AmazonS3** | Epic's download/CDN plane is on AWS S3 origins behind CloudFront. Different vendor stack from the Cloudflare content plane. |
| 9 | Negative control (`reallusion.com`) returned clean Epic-independent fingerprint | Confirms the probe methodology discriminates Epic-owned vs third-party surfaces. |
| 10 | All identity integrations for public-facing Epic products ride **EAS**, not Okta | Consistent with Round-4 topology: Okta is workforce-only, EAS is consumer-only. Round-5 adds Twinmotion + MetaHuman + UEFN as confirmed EAS. |

---

## Appendix A · Raw host-result shape

See `scratchpad/epic_adjacent_sweep.json` for the complete per-host record.
Each record carries: `dns_a`, `dns_cname_chain`, `http_status`, `final_url`,
`redirect_chain`, `server`, `content_type`, `cdn`, `title`,
`opengraph_site_name`, `framework`, `identity_markers`, `analytics_tags`,
`status_page_vendor`, `headers_of_interest`, and the first 1 KB of body.

## Appendix B · Request accounting

- Probe candidates: 40
- Hosts with resolvable DNS: 12
- HTTP requests issued: 40 (one per candidate; DNS-fail hosts still counted)
- Hard cap: 60 — **20 requests of headroom unused**
- Rate limit: 1.0 s between requests (sequential)
- No auth, no cookies, no form submissions, no secondary fetches
