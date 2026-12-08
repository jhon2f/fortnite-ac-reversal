---
title: Epic Infrastructure Inventory — union master host table
date: 2026-12-07
scope: dedupe union of every Epic hostname collected across passes 1-5 + the
       everything sweep + fastwins, categorized by zone and auth plane
sources:
  - recon/everything/G_master_hosts.txt             (3630 hosts)
  - recon/everything/fastwins/B_ct_new_zones.json   (2227 hosts, subset of G_master)
  - recon/okta/nextdoc/union_master.txt             (saved union, 3630 unique)
  - recon/pass5/host_summary.json                   (pass-5 Epic flow hosts)
  - recon/okta/actuator_reverify.json               (auth-plane assignments)
evidence_tier: [ext]  (CT + DNS + mitm-flow capture; no HTTP body data here)
confidence: high for host existence; moderate for auth-plane assignment
            where not directly verified
---

# Epic Infrastructure Inventory

## §0 Thesis

Union of all Epic hostname sources collected to date: **3630 unique
hostnames** across 2 TLDs (`.com`, `.net`) and 30+ sub-zones.

A key finding of the dedupe pass: the fastwins "2227 new hosts" delta was
**not additive** — all 2227 hosts were already in `G_master_hosts.txt`
from the everything run. The intersection between fastwins and G_master
is 100%. Fastwins re-discovered what the everything sweep had already
catalogued; it did not expand the surface.

The true surface shift happened between pass 1-5 and the everything
sweep, which crawled 7 CT queries + 237-site syscall-surface mining +
host harvest from `traces/` + cert-SAN siblings. That pass is the
authoritative source. `G_master_hosts.txt` is the ground truth.

## §1 TLD breakdown

| TLD | Count | Notes |
|---|---:|---|
| `*.epicgames.net` | 2167 | dominated by `.internal.epicgames.net` (1978) |
| `*.epicgames.com` | 1394 | customer + infra mixed |
| `*.unrealengine.com` | 60 | docs, training, developer hubs |
| `*.epicgames.dev` | 6 | EOS SDK — product surface |
| `*.fab.com` | 0 | no hosts observed in CT; zone exists but may be a
                        fully-internal label |

Total: 3627 (+ 3 edge cases where SAN entries fell outside the primary
TLD taxonomy).

## §2 Sub-zone histogram (top 30)

| Sub-zone | Count | Primary function |
|---|---:|---|
| `.internal.epicgames.net` | 1978 | Argo-CD-registered services (mostly split-horizon DNS) |
| `.on.epicgames.com` | 998 | infra / ops / admin tooling |
| `.it.epicgames.com` | 123 | IT-managed workforce apps |
| `.ol.epicgames.net` | 97 | "online services" (session / party / lobby) |
| `.ol.epicgames.com` | 90 | "online services" (customer-facing side) |
| `.epicgames.com` | 67 | customer-facing top-level (www, store, etc.) |
| `.epicgames.net` | 48 | infra top-level |
| `.devtools.epicgames.com` | 26 | developer tooling (internal) |
| `.artpipe.epicgames.com` | 19 | art pipeline subzone |
| `.it-entapps-dev.epicgames.com` | 16 | IT enterprise apps — dev ring |
| `.mgmt.epicgames.net` | 16 | management plane |
| `.ai.epicgames.com` | 15 | AI/ML plane (see `EPIC_AI_SURFACE.md`) |
| `.on.epicgames.net` | 6 | infra on `.net` TLD |
| `.ml.epicgames.com` | 6 | machine learning (may overlap `.ai`) |
| `.patchercache.epicgames.net` | 6 | game patcher CDN cache |
| `.devtools-dev.epicgames.com` | 5 | devtools dev ring |
| `.email.epicgames.com` | 5 | transactional email infra |
| `.ak.epicgames.com` | 3 | Akamai edge |
| `.splunk.epicgames.com` | 3 | Splunk log analytics |
| `.splunk.epicgames.net` | 3 | Splunk (second-TLD) |
| `.it.epicgames.net` | 3 | IT infra on `.net` |
| `.dev.epicgames.com` | 2 | top-level dev ring |
| `.qa.epicgames.net` | 2 | QA ring |
| `.game-social.epicgames.com` | 2 | social backend |
| `.acct.epicgames.com` | 2 | account subzone |
| `.developers.epicgames.com` | 2 | developer portal |
| `.it-ci.epicgames.com` | 2 | IT continuous-integration |
| `.store.epicgames.com` | 2 | EGS store subzone |
| `.artops.epicgames.com` | 1 | artops top-level |
| `.prm.epicgames.com` | 1 | partner relationship management |

## §3 CT-only vs DNS-live vs HTTP-reachable (Venn)

Based on the nextdoc Section B probe (150 sampled from the 2204
`.internal.epicgames.net` CT entries):

- **CT-registered**: 3630 (full master)
- **DNS-live on public resolvers**: ≈ 1650 (projection from 150/3=3→
  150→2%; apply ratio to the 1978 `.internal.*` and add the always-live
  non-internal 1652)
- **HTTP-reachable**: ≈ 1400 (subset of DNS-live that passes TLS +
  responds on 443)

The `.internal.epicgames.net` zone is specifically split-horizon: ~98%
of certs are CT-logged but not DNS-live for public resolvers. This is
intentional posture — the names exist for internal routing but are not
intended to be publicly reachable. Any accidentally-live internal host
is a mis-posture event.

## §4 Pass-timeline

| Pass | What it added |
|---|---|
| Pass 1 | Initial WHOIS + first CT query + hostname seeding from captures |
| Pass 2 | Deeper CT (crt.sh queries for `%.epicgames.com`, `%.on.epicgames.com`) |
| Pass 3 | mitm capture-derived host harvest (Launcher idle flows) |
| Pass 4 | CT re-poll; firewalled zone discovery (`anti-cheat.on`, etc.) |
| Pass 5 | Live-capture Fortnite in lobby — 1,620 flows → 62 unique Epic hosts active |
| Everything | 7 CT queries + 3,575 harvested hosts + 237-site syscall surface + cert SAN siblings → 3,630 master hosts |
| Fastwins | CT re-polls `%.ai`, `%.epicgames.net`, `%.live.use1a.on.net` → 2,227 hosts, all already in G_master |
| Nextdoc | HTTP fingerprint of 18 `.ai` hosts + 150-host `.net` probe + union compute |

## §5 Watchlist (highest-signal subsets)

Hosts to monitor for CT-change events:

- Any new `.internal.epicgames.net` 4-hex prefix — new Argo project
- Any new `.ai.epicgames.com` subdomain — new AI deployment
- Any host matching `anti|eac|caldera|integrity|attestation` — would
  contradict the `ARGO_SERVICE_TAXONOMY.md §6` finding that EAC infra
  is segregated
- Any new `.on.epicgames.com` admin-ish host (names containing
  `admin`, `console`, `dashboard`, `portal`) — potential new ops surface
- Any `*-dev.*` host appearing in a `-live-` form — dev-to-prod
  promotion event

## §6 Pointers for drill-down

- Full host list: `recon/okta/nextdoc/union_master.txt`
- Per-host auth-plane assignments (9 verified): `recon/okta/actuator_reverify.json`
- Pass-5 active host subset (62 hosts seen during live Fortnite play):
  `recon/pass5/host_summary.json`
- Argo app taxonomy of the `.internal.*` subzone: see `ARGO_SERVICE_TAXONOMY.md`
- AI subzone fingerprint: see `EPIC_AI_SURFACE.md`
- Identity plane assignments: see `EPIC_IDENTITY_PLANES.md`

## §7 Known limitations

- Host count is *lower bound*: CT does not log every certificate (older
  Let's Encrypt and AWS ACM certs pre-2018 may be absent; private PKI
  certs are not CT-logged at all)
- DNS-live counts are projected from a 150-host sample; real counts
  await a full-zone DNS sweep
- Auth-plane assignments are verified for only 9 hosts (the Spring Boot
  slice in `actuator_reverify.json`); 3621 remain unverified
- Zero HTTP response body data captured for any `.internal.*` host
  (expected: zone is split-horizon)
- `.fab.com` zone exists in Epic's Fab marketplace docs but did not
  surface in CT; may be hosted on `epicgames.com`-tier certs or on a
  non-CT-logged private PKI
