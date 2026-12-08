---
title: CT Retry Delta — passive multi-source CT re-sweep vs 3630-host baseline
date: 2026-12-07
task: 3_ct_retry_sweep
scope: retry crt.sh with backoff + union against Round-2 inventory +
       DNS-resolve all NEW .on.epicgames.com hosts (1.1.1.1 UDP) +
       DNS spot-check NEW externals across other zones
sources:
  - https://crt.sh/?q=%25.on.epicgames.com&output=json          (status 200, rows 4335, uniq 1223)
  - https://crt.sh/?q=%25.credential.unrealengine.com&output=json (status 200, rows 33, uniq 3)
  - https://crt.sh/?q=credential.unrealengine.com&output=json    (status 200, rows 33, uniq 3)
  - https://crt.sh/?q=%25.epicgames.com&output=json             (status 200, rows 4911, uniq 986)
  - https://crt.sh/?q=%25.easyanticheat.net&output=json         (status 200, rows 341, uniq 31; 1 retry after 502)
  - https://crt.sh/?q=%25.on.epicgames.com&exclude=expired&output=json (status 200, rows 1500, uniq 942)
  - https://certificate.transparency.dev/                        (landing reachable, no stdlib-GET JSON surface)
  - https://developers.facebook.com/tools/ct/search/             (404, not-reachable-via-stdlib-passive)
baseline: C:/Users/researcher/Downloads/eac/recon/everything/G_master_hosts.txt  (3630 hosts)
artifacts:
  - scratchpad/ct_retry_sweep.py
  - scratchpad/ct_dns_followup.py
  - scratchpad/ct_retry_sweep.json
evidence_tier: [byte] for CT-row anchored hosts (each present in >=1 CT log row)
               [ext]  for DNS answer records (1.1.1.1 UDP A/AAAA)
confidence: byte for host existence (CT is append-only); high for resolve/NXD split
---

# CT Retry Delta Report

## §0 Thesis

crt.sh recovered on all six queries on this pass (Round-3/4 502s were
transient). Union of the six crt.sh queries = **2351 unique sub-FQDNs**.
Compared against the 3630-host EPIC_INFRA_INVENTORY baseline, the sweep
surfaces **1266 NEW hosts** that were not in the Round-2 union — a 35%
expansion on top of the 3630 baseline (**total surface = 4896 unique
hosts** after this merge).

Google's `certificate.transparency.dev` landing page is reachable but
offers no stdlib-GET JSON surface for sub-FQDN enumeration; Facebook's
CT search tool returns 404 to an unauthenticated GET — both documented
below as `not-reachable-via-stdlib-passive`.

771 of the 1266 new hosts sit under `.on.epicgames.com`. DNS-probing
all 771 against 1.1.1.1 UDP returned **46 resolving (6.0%)** and **725
NXDOMAIN/timeout (94.0%)**, confirming that `.on.epicgames.com` is a
split-horizon zone whose CT-logged names overwhelmingly do not exist
in public DNS. The 46 that do resolve are the public slices of the
internal cluster taxonomy and are categorized below.

## §1 Per-source CT response matrix

| Source | HTTP | Rows | Unique FQDN | Note |
|---|---:|---:|---:|---|
| crtsh:`%.on.epicgames.com` | 200 | 4335 | 1223 | ok (first try) |
| crtsh:`%.credential.unrealengine.com` | 200 | 33 | 3 | ok (first try) |
| crtsh:`credential.unrealengine.com` (exact) | 200 | 33 | 3 | ok — confirms host existence |
| crtsh:`%.epicgames.com` (large) | 200 | 4911 | 986 | ok, no 5 MB truncation |
| crtsh:`%.easyanticheat.net` | 200 | 341 | 31 | 1 retry after HTTP 502 then ok |
| crtsh:`%.on.epicgames.com` `&exclude=expired` | 200 | 1500 | 942 | ok — 281 fewer uniq than full |
| google_ct_dev_landing | 200 | 0 | 0 | landing reachable, no documented stdlib GET/JSON |
| fb_ct_search_landing | 404 | 0 | 0 | not-reachable-via-stdlib-passive |

Round-3/4 502s were transient; no backoff was needed except the one
502 on the `easyanticheat.net` query which recovered after the 3 s retry.

## §2 Delta table — NEW hosts by zone

| Zone | NEW hosts | Union/zone | % of NEW | Notable finding |
|---|---:|---:|---:|---|
| `.on.epicgames.com` | **771** | 1222 | 60.9% | cluster-ID taxonomy (85 unique 4-char tokens) + region/env grid |
| `.epicgames.com` | **436** | 982 | 34.4% | reveals `.ol.epicgames.com` parallel zone (110 hosts) and `.it.` + `.it-entapps-dev.` IT plane |
| other (`.epicgames.net`, `.unrealengine.com`, `.eac-cdn.com`, misc) | 33 | 115 | 2.6% | `p4-swarm`, `netbox`, `jira-stage`, `fleetman.ol.epicgames.net`, `eac-cdn.com` |
| `.easyanticheat.net` | 26 | 31 | 2.1% | reveals EAC backend service names: `hydra`, `scout`, `gossip`, `mattermost` |
| **total** | **1266** | 2350 | 100% | — |

## §3 `.on.epicgames.com` cluster taxonomy — inferred

Breakdown of the 771 NEW hosts by token:

**Env tokens** (count of hosts carrying the token):
`dev=554`, `live=83`, `ci=20`, `stage=12`, `livefn=2`, `prod=2`, `test=1`

**Region tokens** (AWS availability-zone shorthand):
`use1a=519` (us-east-1a), `euc1a=1` (eu-central-1a) — single-region
dominant, likely because CT publication is skewed toward the primary
cluster.

**Cluster-ID tokens** — 85 unique 4-char tokens, top 15 by host count:
`bbaf=243`, `live=83`, `rtcp=68`, `qstv=50`, `dead=39`, `ceee=23`,
`adda=18`, `cdca=15`, `cceb=13`, `feec=10`, `adad=9`, `eeef=9`,
`fcdd=8`, `dcaf=8`, `bdeb=7`.

Some tokens are hex-English words (`dead`, `beef`, `feec`, `dabe`,
`fabd`, `ffce`), suggesting a hand-curated 4-char hex-ish cluster
naming convention rather than a pure hash prefix. Several tokens
(`rtcp`, `qstv`, `live`) are mnemonic rather than hex.

**Known service-plane clusters** identified among the 46 publicly
resolving hosts:

| Plane | Cluster | Role | Resolver evidence |
|---|---|---|---|
| ecosystem security | `ecosec.on.epicgames.com` | hcaptcha, publickey-service, emerald-service, egpi-filter, badger, ip-data-service | all on Cloudflare `104.18.22.33`/`104.18.23.33` anycast pair |
| real-time comms | `rtcp.on.epicgames.com` | `gw-sae1-prod`, `prometheus-mes1` (metrics), `rtcp-depot-service-ci`, `rtcp-manager-service-ci` | mix of AWS EC2 and Epic ASN (`15.184.13.130`, `157.241.68.49`) |
| Quest TV? / dev-community | `qstv.on.epicgames.com` | `epic-developer-community`, `cdn-ch` | AWS CloudFront `18.154.185.*` for dev community; AWS EC2 for cdn-ch |
| social presence | `social.{live,dev}.on.epicgames.com` | `presence-internal-service-*`, `presence-public-service-*` | public endpoints on AWS; internal endpoints NXDOMAIN |
| game-platform services | `ogs.{live,dev}.on.epicgames.com` | `fn-svc-discovery-*` (Fortnite service discovery), `vk-asmr-service-*` (Rocket League Sideswipe) | AWS EC2 us-east-1 ranges |
| store | `store-dev.on.epicgames.com` | `egs-platform` (NXD), `store-site-backend` (resolves) | AWS EC2 `32.194.105.189`, `23.21.129.213` |
| marketing | `marketing.dev.on.epicgames.com` | `rocketleague`, `sideswipe.rocketleague`, `cache-spike` | Cloudflare `104.18.22.192`/`104.18.23.192` |
| infosec | `infosec.on.epicgames.com` | `cs-image-report` (container image scan reports) | AWS EC2 |
| substrate (platform) | `substrate.on.epicgames.com` | `charts`, `service-endpoint-api-dev` | AWS EC2 `3.223.181.86`, `34.202.212.127` |

## §4 `.ol.epicgames.com` — sibling parallel zone (NEW)

Round-2 inventory contains `on.epicgames.com` but NOT the sibling
`ol.epicgames.com`. This sweep surfaces **110 NEW hosts** under
`.ol.epicgames.com`, showing the same cluster-ID / env / region
taxonomy:

- `aecbc.{dev,live}.use1a.ol.epicgames.com` — cluster `aecbc` carries
  the identical `{env}.use1a.ol.epicgames.com` grid as `on.epicgames.com`.
- Named services under `ol.epicgames.com`:
  - `cccp-{latest-gamedev,main-prod}.ol.epicgames.com`
  - `content-service-{latest-gamedev,main-prod}.ol.epicgames.com`
  - `dvs-prod.ol.epicgames.com`
  - `epic-social-game-overlay-prod-ci.ol.epicgames.com`
  - `data-asset-directory-public-service-stage.ol.epicgames.com`
  - `ecommerceintegration-public-service-ecomprod02.ol.epicgames.com`
  - `fortnite-pub-svc-*-prod.ol.epicgames.com` (6 test flavours:
    `bluedailymaintesting`, `blueextqadevtesting`,
    `extqareleasetesting`, `extqareleasetestingb`,
    `reddailymaintesting`, plus Fortnite public service
    `bacchusplaytest`, `astro`, …)
- Also present: `cloudwatch.installer.ega.ol.epicgames.com`,
  `dev.installer.ega.ol.epicgames.com` — `ega.ol.epicgames.com` is a
  dedicated **installer / EGA (Epic Games Access?) plane**.
- `answers.epicgames-stage.ol.epicgames.com` — a staging mirror of
  `answers.epicgames.com`, confirmed by the `.ol.epicgames.com` split.

`ol.epicgames.com` apex A query: **NXDOMAIN** — zone is internal just
like `on.epicgames.com`.

## §5 `.easyanticheat.net` — 26 NEW backend-service names

| Host | Resolves externally? | Role (inferred from name) |
|---|---|---|
| `api.easyanticheat.net` | no (NXDOMAIN) | EAC client API (referenced by SDK DLLs) |
| `api-ags.easyanticheat.net` | no | AGS variant of API (AGS = Amazon GameLift? AGS=anticheat-game-server?) |
| `client.easyanticheat.net` | no | client-facing backend |
| `community.easyanticheat.net` | no | community/reporting surface |
| `dev.easyanticheat.net` | no | dev environment of main service |
| `dev-ags.easyanticheat.net` | no | dev AGS variant |
| `download.eac-cdn.com` | **yes** (CloudFront 108.156.91.44/63/71/88) | installer/update CDN |
| `download-alt.easyanticheat.net` | **yes** (same CloudFront 108.156.91.44/63/71/88) | failover alias to the eac-cdn distribution |
| `esports-front.easyanticheat.net` | no | esports frontend |
| `gossip.easyanticheat.net` | no | **"gossip" protocol — distributed agent coordination** |
| `gossip-ags.easyanticheat.net` | no | AGS gossip variant |
| `hydra.easyanticheat.net` | no | **"hydra" — multi-head detection pipeline** |
| `hydra-ags.easyanticheat.net` | no | AGS hydra variant |
| `mattermost.easyanticheat.net` | no | internal Mattermost (team chat) |
| `scout.easyanticheat.net` | no | **"scout" — pre-emptive scanner service** |
| `scout-ags.easyanticheat.net` | no | AGS scout variant |
| `www.api.easyanticheat.net` … (9 `www.`-prefixed variants) | — | SAN artifacts from legacy certs |

**Material finding:** The paired `{name}` + `{name}-ags` convention
across 4 service families (`api`, `gossip`, `hydra`, `scout`) is strong
evidence of two parallel backend fleets — likely one for consumer
clients (`.easyanticheat.net`) and one for AGS/server operators
(`-ags` suffix). None of the eight paired endpoints resolve
externally, implying they live behind a VPN or split-horizon DNS.

Only `download.eac-cdn.com` and `download-alt.easyanticheat.net` are
externally reachable, both on the same CloudFront distribution
(`108.156.91.{44,63,71,88}`) — the installer/updater path is the
only publicly-reachable EAC endpoint in the CT delta.

## §6 Other NEW infrastructure (33 hosts)

### §6.1 `.epicgames.net`

- `p4-swarm.epicgames.net` — **Perforce Swarm** (code review on P4
  depot). NXDOMAIN publicly. Internal-only.
- `netbox.it.epicgames.net` — **NetBox** (IPAM / DCIM). Internal.
- `jira-stage.epicgames.net`, `helpdesk-stage.epicgames.net` —
  Jira staging, helpdesk staging. Internal.
- `fleetman.ol.epicgames.net`, `fleetman-{service,ui}-{ci,stage}.ol.epicgames.net`,
  `fleetman-ui.ol.epicgames.net` — **"Fleet manager"** deployment-fleet
  management across ci / stage / prod. 7 hosts.
- `boomer.ol.epicgames.net`, `boomer-stage.ol.epicgames.net` —
  "boomer" platform service (unknown role).
- `content-controls-gamedev.ol.epicgames.net`
- `epicgames-ephemeral.ol.epicgames.net` — ephemeral-env coordinator.
- `ocs-03.epicgames.net` — likely Zabbix/monitoring node 03.
- `on.epicgames.net` — the `.epicgames.net` sibling of `.on.epicgames.com`.

### §6.2 `.unrealengine.com` + `.credential.net`

- `credential.unrealengine.com` — **resolves** (Cloudflare
  `104.20.39.230`, `172.66.153.149`). This is the host whose
  `%.credential.unrealengine.com` lookup had 502'd on Rounds 3-4;
  confirmed present with only one sibling in CT:
  `credentialdirectory.unrealengine.com` (Cloudflare
  `104.20.22.192`, `172.66.168.97`).
- `www8.credential.net` — SAN cross-leak from an issuer that also
  signed `credential.unrealengine.com`. Not Epic infra, but indicates
  cert reuse / shared issuer path with Accredible (`credential.net`
  is Accredible's platform domain), consistent with the earlier
  `ACCREDIBLE_FAVICON_PIVOT.md` finding.
- `staging.udn.unrealengine.com` — Unreal Developer Network staging.

### §6.3 subsidiary / acquired infra

- `epicgameskorea.com` — **resolves** (AWS EC2
  `3.231.199.116`, `44.220.124.181`, `184.194.105.141`).
  Korean subsidiary apex.
- `web-01.epicgameskorea.com` — NXDOMAIN.
- `vpn.chairentertainment.com` — VPN endpoint for Chair
  Entertainment (Epic subsidiary, developer of Infinity Blade).
  NXDOMAIN publicly.
- `apacudn.epicgames.com` — **resolves** (`44.218.155.151`,
  `184.194.209.18`, `72.44.53.242` — AWS Asia-Pacific). APAC CDN /
  user-data-network endpoint. Pairs IP-range-wise with
  `epicgameskorea.com`, consistent with a shared APAC CDN footprint.
- `apacvpn.epicgames.com` — NXDOMAIN, implied internal.

### §6.4 `devtools.epicgames.com`

8 hosts matching `{year-rev}.{aws-region}.devtools.epicgames.com`:
- `2021-1.{ap-northeast-2,ap-southeast-2,eu-central-1,us-west-2}.devtools.epicgames.com`
- `2021-2.{ap-northeast-2,ap-southeast-2,eu-central-1,us-west-2}.devtools.epicgames.com`

Pattern: **release-tagged regional deployments of an internal devtools
service.** All NXDOMAIN, so this is an internal multi-region deploy
footprint visible only through CT, not DNS.

### §6.5 `.it.epicgames.com` / `.it-entapps-dev.epicgames.com`

The `.epicgames.com` delta surfaces an enterprise-IT plane:
- `approval-bot-{2,3,admin,new,new-admin,test,v2,v2-admin}.{it,eut.it,stage.it,it-entapps-dev}.epicgames.com`
- 10+ approval-bot variants across prod/stage/dev/test — likely a
  Slack/Teams approval workflow bot.
- `eut.it.epicgames.com` — `eut` = end-user tooling? IT sub-plane.

## §7 DNS probe summary

| Group | Probed | Resolve | NXDOMAIN/timeout | Resolve rate |
|---|---:|---:|---:|---:|
| NEW `.on.epicgames.com` (full) | 771 | 46 | 725 | 6.0% |
| NEW externals (hand-picked 37) | 37 | 6 | 31 | 16.2% |

**Resolving externals:**

| Host | A records |
|---|---|
| `credential.unrealengine.com` | `104.20.39.230`, `172.66.153.149` (Cloudflare) |
| `credentialdirectory.unrealengine.com` | `104.20.22.192`, `172.66.168.97` (Cloudflare) |
| `download.eac-cdn.com` | `108.156.91.{44,63,71,88}` (AWS CloudFront) |
| `download-alt.easyanticheat.net` | `108.156.91.{44,63,71,88}` (same CloudFront) |
| `epicgameskorea.com` | `3.231.199.116`, `44.220.124.181`, `184.194.105.141` (AWS) |
| `apacudn.epicgames.com` | `44.218.155.151`, `184.194.209.18`, `72.44.53.242` (AWS APAC) |

## §8 Carryover to inventory

- Add 1266 hosts to `G_master_hosts.txt` → new total: **4896 unique
  hosts**.
- Add two sibling zone lines to the TLD breakdown: `.ol.epicgames.com`
  (110 hosts), `.ol.epicgames.net` (fleetman + boomer + content-controls
  + ephemeral + 1 misc = 12 hosts).
- Add `eac-cdn.com` as a 2nd TLD under the easyanticheat delivery
  surface, with `download.eac-cdn.com` resolving to the same CloudFront
  as `download-alt.easyanticheat.net` — infrastructure overlap evidence.
- Flag the 46 publicly resolving `.on.epicgames.com` hosts for
  follow-up HTTPS fingerprinting; the 725 NXDOMAIN hosts should be
  recorded as **CT-only, split-horizon-internal**.
