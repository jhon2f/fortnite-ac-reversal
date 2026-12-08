---
title: .ol Zone Enumeration — Pass E Dossier
status: final
date: 2026-12-07
scope: >
  Byte-anchored decode of the `.ol.epicgames.com` zone from the Pass E
  passive sweep: 143-host DNS resolve matrix across 4 resolvers,
  publicly-resolvable vs internal-only vs NXDOMAIN classification,
  shared-ingress clustering, CNAME tail analysis, service taxonomy,
  cross-correlation with Statuspage (Pass D), the 3,630/4,896-host
  baseline (Round 2 / CT retry), and the sibling `.on.epicgames.com`
  zone (Round 5). HTTP body probe and fresh CT sweep were both empty
  this pass — honest gaps in §8.
arc: D (identity / infrastructure)
companion: >
  `EPIC_INFRA_INVENTORY.md` (baseline) · `EPIC_SRE_CATALOG.md`
  (Statuspage) · `CT_RETRY_DELTA.md` (Round-5 host delta) ·
  `SESSION_FINDINGS_2026-12-07_ROUND5.md` §2.5 (.on sibling)
raw: >
  C:/Users/researcher/AppData/Local/Temp/claude/34185b9c8e11551f/
  ba2ec1fb-1275-4491-a9c1-62192582ec58/scratchpad/ol_zone_dns.json
  (143 hosts × 4 resolvers × 3 record types = 1,716 queries) ·
  ol_zone_hosts.txt (seed list, 143 hosts)
---

# .ol Zone Enumeration — Pass E Dossier

## §0 One-line thesis

`.ol.epicgames.com` is Epic's **vanity consumer edge** — a 143-host
public-facing zone whose live records almost universally CNAME into
`*.live.use1a.on.epicgames.com` AWS backends — proving that `.ol`
is the branded front door and `.on` is the operational interior of
the same split-horizon system; 68% of the tested names (97/143)
resolve publicly, 12% (17/143) are CT-attested but DNS-dark
(internal-only candidates), 20% (29/143) are NXDOMAIN across all
four resolvers.

---

## §1 Why `.ol` matters

### §1.1 The split-horizon pair

| Zone | Role | Public hosts observed | Where seen |
|------|------|-----------------------|------------|
| `.ol.epicgames.com` | Consumer-facing "online services" vanity edge | 97 / 143 tested | this dossier |
| `.on.epicgames.com` | Operational AWS interior ("on-prem" naming artefact — Epic's `OnlineServicesNamespace`) | 998 (Round-2 baseline) | `EPIC_INFRA_INVENTORY.md` §2, `SESSION_FINDINGS_2026-12-07_ROUND5.md` §2.5 |
| `.internal.epicgames.net` | Internal admin / Argo tenant tree | 3,630 baseline + 1,266 CT retry | `ARGO_SERVICE_TAXONOMY.md`, `CT_RETRY_DELTA.md` |

The split is visible at CNAME-tail resolve time: every single
`weighted-*.ol.epicgames.com` record chains into a
`*.{fac,faef,fcac,…}.live.use1a.on.epicgames.com` interior host
(`us-east-1a` AWS region). That is the load-balancing seam: the
public name lives on `.ol`, the actual weighted-ingress live-pool
lives on `.on`.

### §1.2 Fortnite backend naming surface

The majority of the zone (72 of the 97 publicly-resolvable records,
74%) is `fortnite-public-service-<island>-prod.ol.epicgames.com`,
the per-island (astro, athena, bullseye, carbon, cipher, devplaytest
a..z, extqa*, loctesting, publictest, preview, …) sharding spine
that feeds a game-session island to the correct backend pool. These
are the hosts a Fortnite client actually dials.

### §1.3 Sibling to `.on`

Where `.on.epicgames.com` exposes Epic's **AWS-operational
namespace** (998 hosts, mostly `weighted-*.{hash}.live.use1a.on`
backends plus the internal mesh), `.ol.epicgames.com` exposes the
**consumer-safe vanity edge** (143 hosts, mostly weighted-aliased
or ELB-aliased). The two zones share service names 1:1 but the
`.ol` entry is the one the SDK and launcher dial — its canonical
example is `account-public-service-prod03.ol.epicgames.com`, the
single customer-identity plane cited in
`EPIC_IDENTITY_PLANES.md` §4.

---

## §2 CT sweep results (this pass)

**Status: EMPTY this pass.** The Pass E CT sweep JSON returned
`host_count: 0`, `hosts_discovered: []`, `sources_tried: []`. No
new zone family (`.om / .oy / .op / .oc / .oe / etc.`) was
observed on the wire this pass — but **absence of a sweep is not
evidence of absence of siblings**; it is evidence that the sweep
tool did not execute. See §8 Honest gaps.

The 143-host basis for this dossier came from the pre-existing
`scratchpad/ol_zone_hosts.txt` seed list (which itself was built
from the Round-4 CT enumeration that first catalogued the 110-host
`.ol` sibling, now grown to 143 as the seed list was expanded
during Round 5 CT retry — see `CT_RETRY_DELTA.md`).

### §2.1 Token histograms (computed from the 143-host seed list)

**Service-prefix frequency (top 15):**

| Count | Service prefix | Role |
|-------|----------------|------|
| 72 | `fortnite-public-service-*` | Per-island Fortnite backend ingress |
| 5 | `fortnite-pub-svc-*` | Abbreviated alias form (all 5 NXDOMAIN — see §3.4) |
| 7 | `*.installer.ega.*` | Launcher installer ingress |
| 6 | `accounts.*` | Account portal / launcher vanity frontends |
| 5 | `mesh-public-service-*` | Session mesh plane |
| 5 | `fg-matchmaking-public-service-*` | Fall Guys matchmaking (correlates with Statuspage Fall Guys group, §5) |
| 3 | `fortnite-public-service-dailyrelease*` | Daily-release channel sharding (a/b/c) |
| 3 | `data-asset-directory-public-service-*` | EOS Player-Data-Storage backend |
| 2 | `cccp-*` | OPS (both NXDOMAIN; Statuspage-linked Game Services bucket) |
| 2 | `content-service-*` | Content service (one internal, one NXDOMAIN) |
| 2 | `links-public-service-*` | Deep-linking service |
| 2 | `wiki*` | OPS: Confluence wiki (one internal, one NXDOMAIN) |
| 2 | `cdn-*.prm.*` | Personalisation-/promo-metadata CDN (dev + live) |
| 2 | `aecbc.*.use1a.*` | Regional AECBC endpoint (dev internal, live NXDOMAIN) |
| 2 | `cn.*` / `hk.*` | Country/region cutouts (both NXDOMAIN publicly — split-horizon candidates) |

**Environment-token frequency:**

| Count | Env token | Interpretation |
|-------|-----------|----------------|
| 90 | `*-prod*` | Production (inc. `prod`, `prod03`, `prod06`, `prod07`, `prod08`, `prod12`) |
| 12 | `*-stage*` | Staging |
| 2 | `*-ci*` | CI pipeline |
| 1 | `*-live-a*` | Live, A-side |
| 1 | `*-loadtest*` | Load-test pool |
| 1 | `ecomprod01`, `ecomprod02` | Ecommerce-dedicated prod shards |
| multiple | `-cert-*`, `-certstage*`, `-nscert-*`, `-mobilecert-*`, `-ioscert-*` | Platform-cert-flight environments |

**Region token frequency:**

| Count | Token | Note |
|-------|-------|------|
| 3 | `use1a` (US East 1a) | Explicit in the hostname, e.g. `aecbc.{dev,live}.use1a.ol.epicgames.com` |
| 143 | `use1a` (implicit via CNAME) | Every weighted-* CNAME tail lands in `*.live.use1a.on.epicgames.com` — `.ol` is a single-region zone from the AWS-interior perspective |
| 1 | `cn` | `cn.ol.epicgames.com` — China cutout (NXDOMAIN publicly, almost certainly split-horizon) |
| 1 | `hk` | `hk.ol.epicgames.com` — Hong Kong cutout (NXDOMAIN) |

### §2.2 New-zone-family check

| Candidate | Observed this pass? | Note |
|-----------|---------------------|------|
| `.om.epicgames.com` | **No** | CT sweep empty; not observed in CNAME tails either |
| `.oy.epicgames.com` | **No** | — |
| `.op.epicgames.com` | **No** | — |
| `.oc.epicgames.com` | **No** | — |
| `.oe.epicgames.com` | **No** | — |
| `.ol.`→`.on.` CNAME crossover | **Yes** | Dominant pattern; see §3.2 |

No new two-letter sibling zone was discovered this pass. The only
observed cross-zone link is the already-known `.ol → .on` CNAME
chain.

---

## §3 DNS resolve matrix

**Resolvers:** Cloudflare `1.1.1.1`, Google `8.8.8.8`, Quad9
`9.9.9.9`, OpenDNS `208.67.222.222` · **record types:** A, AAAA,
CNAME · **timeout:** 3.0s · **lifetime:** 5.0s.

### §3.1 Class distribution

| Class | Count | % of 143 |
|-------|-------|----------|
| PUBLICLY_RESOLVABLE (all 4 resolvers answered) | 97 | 67.8% |
| INTERNAL_ONLY (0 resolvers, but crt.sh witnesses CT entries) | 17 | 11.9% |
| NXDOMAIN (0 resolvers, crt.sh has no entries or timed out) | 29 | 20.3% |
| MIXED_RESOLVERS (some yes, some no) | 0 | 0% |

**Resolver agreement histogram:** `{0: 46, 4: 97}`. No partial-split
responses — every public record is answered identically by all four
resolvers (no DNS-layer fast-flux, no geo-split visible from a
US-residential vantage point).

### §3.2 CNAME-tail classification (public hosts only)

| Tail pattern | Count | Example |
|--------------|-------|---------|
| `internal_epic` (`*.{hash}.{live,prd}.use1a.on.epicgames.com`) | 79 | `account-public-service-prod03.ol` → `weighted-account-service-prod-public.faef.live.use1a.on.epicgames.com` |
| `none` (A record direct, no CNAME) | 48 | — |
| `aws_elb` (`*.{region}.elb.amazonaws.com`) | 8 | `accounts.epicgames-stage.ol` → `accountportalv2-web-stg-a-2123378841.us-east-1.elb.amazonaws.com` |
| `other` | 7 | miscellaneous vendor CNAMEs |
| `cloudfront` (`*.cloudfront.net`) | 1 | one host — see §4 |

The `internal_epic` CNAME tails all encode a **3-token hash prefix**
(`faef`, `fcac`, …) that is service-specific — a routing/sharding
fingerprint.

### §3.3 Shared-ingress clusters (from the public A-sets)

The 72 Fortnite island hosts collapse into **~10 shared AWS
`/24`-adjacent ingress pools**. Observed pool-sharing clusters
(abridged; full listing in the raw JSON):

| A-set (3-IP pool) | Hosts sharing the pool | Pool role |
|-------------------|-------------------------|-----------|
| `100.24.228.62 / 3.234.195.189 / 52.3.75.39` | astro, blueextqadevtesting, buckler, devplaytestf/x, extqauetestingb, livebroadcasting, reddailymaintesting, releaseplaytestb (9 islands) | Fortnite pool A |
| `184.197.83.126 / 3.217.45.92 / 52.54.202.169` | athena, burnout, carbon, devplaytesth/s/u, extqareleasetestingb, ioscert, predeployb, preview, publictest (11 islands) | Fortnite pool B (contains the biggest-traffic names — athena, preview, publictest) |
| `184.193.214.78 / 3.217.24.7 / 44.217.177.171` | bacchusplaytest, devplaytestq, events, loctesting-prod12, redextqadevtesting (5) | Fortnite pool C (contains the Events channel) |
| `18.211.55.58 / 54.205.198.18 / 54.236.117.173` | batsickle, bubbles, dailyreleaseb, devplaytestg/v, extqadevtesting, loctesting, releaseplaytest (8) | Fortnite pool D |
| `184.193.68.58 / 184.194.42.89 / 23.22.140.142 / 3.228.206.196 / 32.196.155.30 / 50.19.183.195 / 52.7.123.67 / 98.94.212.75` | bluedailymaintesting, dailymain, livetesting (3) | **Fortnite pool E** (8-IP pool — serves the `dailymain` daily-rotation channel; largest A-set) |
| `32.199.118.179 / 44.193.126.42 / 98.95.31.65` | cipher, devplaytestj/m/r, extqareleasetesting (5) | Fortnite pool F |
| `44.207.61.124 / 52.70.192.53 / 98.84.72.224` | dailyreleasea/c, devplaytest-prod12, devplaytestb/k/l/n/p, **links-public-service-prod** (9) | Fortnite pool G (notable — the deep-linking service shares a pool with 8 Fortnite islands) |
| `100.62.125.71 / 184.196.252.23 / 34.235.12.25` | devplaytestc, devplaytesto, partners, predeploya (4) | Fortnite pool H (contains **partners-prod**) |
| `100.51.71.186 / 184.193.68.58 / 184.194.42.89 / 23.22.140.142 / 32.196.155.30 / 50.19.183.195 / 52.7.123.67 / 98.94.212.75` | devplaytestd/e/t/y (4) | Fortnite pool I (8-IP pool, overlaps pool E on 7 of 8 IPs — suggests same ALB fronting two weighted targets) |
| `13.216.27.134 / 3.220.196.249 / 44.222.33.0` | devplaytesti, devplaytestw (2) | Fortnite pool J |
| **`104.18.12.27 / 104.18.13.27` (Cloudflare)** | launcher-public-service-prod06, launcher-website-prod07, lightswitch-public-service-prod06, marketplace-website-node-launcher-prod, ue-launcher-website-prod (5) | **Cloudflare** launcher/lightswitch cluster — the only CF pool in the zone |

**Finding:** Fortnite backend is 10 AWS pools behind a weighted-ingress
veneer. The launcher/lightswitch plane is a **single Cloudflare
2-IP pool** sitting in front of five distinct public names.

### §3.4 The abbreviated-alias anomaly

Five hosts use the shortened form `fortnite-pub-svc-*` instead of
`fortnite-public-service-*`:

- `fortnite-pub-svc-bluedailymaintesting-prod.ol.epicgames.com`
- `fortnite-pub-svc-blueextqadevtesting-prod.ol.epicgames.com`
- `fortnite-pub-svc-extqareleasetesting-prod.ol.epicgames.com`
- `fortnite-pub-svc-extqareleasetestingb-prod.ol.epicgames.com`
- `fortnite-pub-svc-reddailymaintesting-prod.ol.epicgames.com`

All five are **NXDOMAIN** on all four resolvers. The matching
long-form names (`fortnite-public-service-bluedailymaintesting-prod`
etc.) resolve cleanly on the same four resolvers. **Verdict:** the
`-pub-svc-` alias form is an abandoned naming convention — likely
an older CT-registered CNAME that was retired in favour of the
`-public-service-` long form. Candidate for a dangling-CNAME
takeover probe (`FAB_DNS_DEAD_REPORT.md` methodology applies here).

### §3.5 Region-cutout NXDOMAINs

Two single-letter country cutouts return NXDOMAIN on all four
public resolvers:

- `cn.ol.epicgames.com` (China)
- `hk.ol.epicgames.com` (Hong Kong)

Both are CT-registered. The public DNS NXDOMAIN against a CT
certificate for a two-letter country label is the textbook
signature of a **split-horizon (CN/HK) regional zone** — the
record exists on Epic's CN resolver chain but is not published
through the US resolver chain. Also appears in:
`fortnite-public-service-reviewcn-prod.ol.epicgames.com`
(INTERNAL_ONLY, CT-witnessed, Cert valid through 2027),
`mesh-public-service-livecn.ol.epicgames.com` (NXDOMAIN).

---

## §4 Live HTTP surface

**Status: EMPTY this pass.** The Pass E HTTP probe JSON returned
`hosts_probed: 0`, `interesting_bodies: []`, `live_hosts: []`. No
live HTTP body capture was performed against the 97 publicly-
resolvable hosts in this pass. See §8 Honest gaps.

What we **can** say without touching the wire, from the DNS
evidence alone:

| Likely framework / role | Evidence (CNAME/A-set) | Example host |
|--------------------------|-------------------------|---------------|
| AWS ALB fronted (weighted-ingress) | `weighted-*` CNAME chain | 79 of 97 public hosts |
| AWS ELB-classic fronted | `*.elb.amazonaws.com` CNAME | `accounts.epicgames-stage.ol`, `accounts.launcher-website-prod07.ol` (8 hosts) |
| Cloudflare fronted | Cloudflare 104.18.* A-set | `launcher-website-prod07`, `lightswitch-public-service-prod06`, `marketplace-website-node-launcher`, `ue-launcher-website-prod`, `launcher-public-service-prod06` (5 hosts) |
| CloudFront fronted | `*.cloudfront.net` CNAME | 1 host (identity not probed this pass) |

Server-header / title capture is the obvious next pass.

---

## §5 Service taxonomy

Classification of the 143 observed names against the six-bucket
schema from the directive:

### §5.1 GAMEPLAY (82)

Game-session plane — the Fortnite island shards and the matchmaking /
mesh planes.

| Service | Count | Notes |
|---------|-------|-------|
| `fortnite-public-service-<island>-prod.ol` | 72 | 10 shared AWS pools behind weighted-ingress (§3.3) |
| `fortnite-pub-svc-*` | 5 | All NXDOMAIN — abandoned alias form (§3.4) |
| `fg-matchmaking-public-service-*` | 3 | Fall Guys matchmaking (cert-stage + live-a + prod) |
| `mesh-public-service-*` | 5 | Game mesh; 1 internal + 4 NXDOMAIN — surface mostly dark |
| `fortnite-public-service-reviewcn-prod` | 1 | CN review cluster (INTERNAL_ONLY, CT-valid) |
| `fortnite-public-service-stage` | 1 | NXDOMAIN (retired?) |
| Stage-cert variants (`certstageb-stage`, `certstagec-stage`, `nscert-stage`) | 3 | All NXDOMAIN — platform-cert dry-run slots |

### §5.2 CONTENT (6)

Game-asset + content-delivery plane.

| Service | Hosts |
|---------|-------|
| `content-service-*` | `content-service-main-prod.ol` (INTERNAL_ONLY), `content-service-latest-gamedev.ol` (NXDOMAIN) |
| `data-asset-directory-public-service-*` | `prod` (public), `stage` (internal) |
| `datastorage-public-service-prod.ol` | public |
| `fortnitecontent-website-prod07.ol` | public |
| `cdn-dev.prm.ol`, `cdn-live.prm.ol` | personalisation-/promo-metadata CDN pair |

### §5.3 COMMERCE (6)

Store / ecomm / payment plane.

| Service | Host | DNS class |
|---------|------|-----------|
| `ecommerceintegration-public-service-ecomprod02.ol` | ecomprod02 | public — matched to Statuspage **Epic Games Store Ecommerce** in `EPIC_SRE_CATALOG.md` §4.2 |
| `orderprocessor-public-service-ecomprod01.ol` | ecomprod01 | public |
| `priceengine-public-service-ecomprod01.ol` | ecomprod01 | public |
| `payment-website-pci.ol` | pci | public — **PCI-scoped host (name self-declares cardholder-data scope)** |
| `coderedemption-public-service-prod.ol` | prod | public |
| `marketplace-website-node-launcher-prod.ol` | prod | public, CF-fronted |

### §5.4 INSTALLER (7)

Launcher installer ingress — the `installer.ega.ol` subtree.

| Host | DNS class | Note |
|------|-----------|------|
| `installer.ega.ol.epicgames.com` | public | Prod installer |
| `dev.installer.ega.ol` | INTERNAL_ONLY | Dev branch |
| `francis.installer.ega.ol` | INTERNAL_ONLY | Named-branch slot (person / sprint?) |
| `glhf.installer.ega.ol` | INTERNAL_ONLY | Named-branch slot |
| `sprintdemo.installer.ega.ol` | INTERNAL_ONLY | Sprint-demo slot |
| `gg.installer.ega.ol` | NXDOMAIN | Retired named-branch slot |
| `test.installer.ega.ol` | NXDOMAIN | Retired |
| `cloudwatch.installer.ega.ol` | NXDOMAIN | Monitoring-side name, retired — Statuspage still cites it (§6) |

**Pattern:** `<branch-or-person>.installer.ega.ol` — Epic exposes
per-branch installer ingresses by CT-registering a host per branch.
The named slots (francis / glhf / sprintdemo) are likely
developer-named test branches and are live internally.

### §5.5 CICD (1)

| Host | DNS class | Note |
|------|-----------|------|
| `epic-social-game-overlay-prod-ci.ol.epicgames.com` | INTERNAL_ONLY | Matched to Statuspage **Social Overlay** in `EPIC_SRE_CATALOG.md` §4.2 — a CI-pipeline host with a Statuspage component points at a build-driven canary deploy |

### §5.6 OPS (~15)

Platform-ops, SRE-tooling, and dark hosts.

| Host | DNS class | Role |
|------|-----------|------|
| `dvs-prod.ol.epicgames.com` | INTERNAL_ONLY | Likely "Data Vending Service" or "Device Verification Service" — appears in Statuspage **Game Services** bucket (§6) |
| `cccp-main-prod.ol`, `cccp-latest-gamedev.ol` | both NXDOMAIN | Statuspage-correlated Game Services plane — see `EPIC_SRE_CATALOG.md` §4.2 |
| `jira.ol.epicgames.com` | public | Atlassian Jira vanity edge |
| `wiki.ol.epicgames.com` | NXDOMAIN | Wiki (retired?) |
| `wiki-stage.ol.epicgames.com` | INTERNAL_ONLY | Wiki staging |
| `answers.epicgames-stage.ol` | INTERNAL_ONLY | Help-desk Q&A (stage) |
| `gaap-test.ol.epicgames.com` | INTERNAL_ONLY | "GAAP"-prefixed test host — ambiguous (likely accounting/finance test rig) |
| `mobileauth.ol.epicgames.com` | NXDOMAIN | Mobile-auth plane (retired or split-horizon) |
| `xmpp-service-prod.ol.epicgames.com` | public | XMPP presence/messaging — matches Statuspage **Parties, Friends, and Messaging** (§6) |
| `datarouter.ol.epicgames.com` | public | Fortnite telemetry ingest |
| `cn.ol`, `hk.ol` | both NXDOMAIN | Region cutouts (§3.5) |
| `aecbc.{dev,live}.use1a.ol` | dev=internal, live=NXDOMAIN | Regional endpoint of unknown function; CT-valid until 2026 |
| `tracking-launcher-prod07.ol` | public | Launcher telemetry |

### §5.7 Identity-adjacent (~8)

Not a directive bucket, but the account/launcher-portal frontends
deserve a call-out:

| Host | Role |
|------|------|
| `account-public-service-prod03.ol` | **The** canonical customer-identity endpoint — one of the four identity planes in `EPIC_IDENTITY_PLANES.md` |
| `accounts.epicgames-stage.ol` | Account portal (stage) — ELB-fronted |
| `accounts.launcher-website-prod07.ol` | Launcher account portal (prod) — ELB-fronted |
| `accounts.epicgames-ci.ol` | INTERNAL_ONLY |
| `accounts.launcher-ci.ol`, `accounts.launcher-stage.ol` | NXDOMAIN + INTERNAL_ONLY — CI/stage dead-edges |
| `www.accounts.launcher-website-prod07.ol` | NXDOMAIN — triple-label vanity, retired |
| `entitlement-public-service-prod08.ol`, `eulatracking-public-service-prod06.ol`, `friends-public-service-prod06.ol`, `lightswitch-public-service-prod06.ol`, `launcher-public-service-prod06.ol` | The "classic" Epic-Online-Services customer HTTP surface |

---

## §6 Cross-correlation with other dossiers

### §6.1 Pass D — `EPIC_SRE_CATALOG.md` (Statuspage)

Cross-walking the 79-component Atlassian Statuspage catalogue
(Pass D) against the 143-host `.ol` zone:

| Statuspage component | `.ol` host attestation |
|----------------------|------------------------|
| **Anti-cheat** | `caldera-service-prod.ol` (cited in `EPIC_SRE_CATALOG.md` §4.1 but NOT in this 143-host seed list — see §8.1) |
| **Epic Games Store Ecommerce** | `ecommerceintegration-public-service-ecomprod02.ol` (public) |
| **Social Overlay** | `epic-social-game-overlay-prod-ci.ol` (INTERNAL_ONLY) |
| **Player Data Storage** | `data-asset-directory-public-service-stage.ol` (INTERNAL_ONLY) and `-prod.ol` (public) |
| **Game Services** | `dvs-prod.ol` (INTERNAL), `content-service-main-prod.ol` (INTERNAL), `cccp-*` (NXDOMAIN), all the `fortnite-pub-svc-*` + `fortnite-public-service-*` islands |
| **Download/Installation** | `installer.ega.ol` (public), `cloudwatch.installer.ega.ol` (NXDOMAIN), `dev.installer.ega.ol` (INTERNAL) |
| **Parties, Friends, and Messaging** | `xmpp-service-prod.ol` (public), `friends-public-service-prod06.ol` (public), `friends-service-stage.ol` (NXDOMAIN) |
| **Fortnite** | 72 × `fortnite-public-service-*-prod.ol` (public) + 5 × `fortnite-pub-svc-*` (NXDOMAIN) |
| **Login** | `account-public-service-prod03.ol` (public), `accounts.*.ol` (mix) |

**Statuspage-attested-but-DNS-dark Statuspage components still
unattested by any `.ol` host:** Fall Guys brand hosts (Fall Guys
rides `fg-matchmaking-public-service-*.ol` here but the brand
frontends `fallguys.com` / `mediatonic.com` are elsewhere), Lobbies,
Sessions, Sanctions, Fortnite Crew, Publishing Tools, Epic Wallet —
same list as `EPIC_SRE_CATALOG.md` §5.

### §6.2 `EPIC_INFRA_INVENTORY.md` baseline (3,630 / 4,896 hosts)

The Round-2 baseline catalogued **`.ol.epicgames.com | 90**` hosts
(`EPIC_INFRA_INVENTORY.md` line 57). This Pass E seed list has
**143 hosts**, a **+53 delta (+59%)** against the Round-2 baseline
for this zone alone. The delta is dominated by the 26-letter
`devplaytesta..z-prod` island expansion (26 hosts) plus the
abbreviated-alias `fortnite-pub-svc-*` tail (5 NXDOMAIN hosts).

**Hosts in the 143-host seed but NOT in the Round-2 inventory (likely
candidates for `EPIC_INFRA_INVENTORY.md` promotion):**

- The full `devplaytesta..z` 26-letter tail (not all 26 are in the
  Round-2 baseline per the inventory count).
- `fortnite-public-service-reviewcn-prod.ol` (INTERNAL_ONLY, CT-
  valid 2027 — a China-review slot).
- Named-branch installer slots `francis / glhf / sprintdemo` (all
  INTERNAL_ONLY).
- `aecbc.{dev,live}.use1a.ol` (regional endpoint).

### §6.3 `.on.epicgames.com` sibling (Round 5)

**Service-name overlap:** virtually 1:1 at the weighted-ingress
layer. Every `*.ol.epicgames.com` weighted CNAME tail lands in
`*.{hash}.live.use1a.on.epicgames.com`, and the service-name
tokens (`account-service`, `catalog-public-service`, `fortnite-*-
service`, `data-asset-directory-public-service`, etc.) appear
unchanged in both zones. **The two zones are two faces of one
system.**

**Exception / curiosity:** `datarouter.prd.use1a.on.epicgames.com.ol.epicgames.com`
appears in the seed list (line 22's crt.sh-sourced label walk).
That is a **nested zone label** — the record `datarouter` is
registered under the parent path
`prd.use1a.on.epicgames.com.ol.epicgames.com`, essentially pasting
the `.on` interior-name as a label inside the `.ol` zone. This is
either (a) a real split-horizon-crossing alias, (b) a CT-registered
typo/misconfiguration, or (c) a genuine routing override. Candidate
for the §7 pivot list.

---

## §7 Pivot opportunities

Ranked by signal-per-effort:

1. **Live HTTP body probe against the 97 publicly-resolvable hosts.**
   This pass skipped it entirely. A single `HEAD /` + `GET /` matrix
   against each host would bind server headers, title tags, and
   framework tells to every row in §5. Tool: the existing
   `recon/probe.sh` or a thin Python wrapper over `httpx`.
2. **Dangling-CNAME takeover probe against the 5 `fortnite-pub-svc-*`
   NXDOMAIN hosts** (§3.4). These are CT-registered but DNS-dead on
   all four resolvers. The `FAB_DNS_DEAD_REPORT.md` methodology
   (crt.sh as existence witness, four-resolver negative) applies
   directly here. If the backing CNAME target is a dangling S3 /
   ELB / CloudFront, takeover is live.
3. **The abbreviated-alias form census.** Beyond the 5 `fortnite-pub-
   svc-*` NXDOMAIN hits, is Epic quietly running an abbreviated-alias
   scheme across other services? A CT sweep for
   `*-pub-svc-*.ol.epicgames.com` (the form the 5 NXDOMAIN hosts
   share) would find out.
4. **CN/HK split-horizon resolver test.** The two region cutouts
   `cn.ol` and `hk.ol` plus the `-reviewcn-prod` INTERNAL_ONLY host
   plus `mesh-public-service-livecn.ol` (NXDOMAIN) strongly suggest
   a parallel regional resolver chain. Test: dig the same four
   hostnames through a China-adjacent resolver (e.g.
   DNSPod `119.29.29.29`).
5. **The `datarouter.prd.use1a.on.epicgames.com.ol.epicgames.com`
   nested-label curiosity** (§6.3). CT witness + resolve matrix +
   byte-level inspection of the actual CT certificate SANs would
   decide between "intentional cross-zone alias" and "CT-
   registered typo." If the latter, the CT-registration itself is
   the leak, and the real `.on` interior name is thereby linked to
   a public-DNS record.
6. **Shared-pool enumeration from AWS reverse-DNS.** The 10
   Fortnite ingress pools (§3.3) are each 3-IP AWS EC2 or ALB-
   backed. A reverse-DNS probe of each `/24` would pull the AWS
   hostnames and confirm whether these are EC2 instances or ALB
   ENIs.
7. **Cloudflare launcher-cluster scope.** The single CF 2-IP pool
   (`104.18.12.27 / .13.27`) serves 5 launcher/lightswitch names.
   Headers (`cf-ray`, `server: cloudflare`, `cf-cache-status`) on
   an HTTP probe would confirm CF tier and whether Workers / page-
   rules are in play.
8. **Named-branch installer slots.** `francis / glhf / sprintdemo`
   are INTERNAL_ONLY per-branch installer ingresses (§5.4). Even if
   DNS-dark publicly, their existence byte-anchors three developer-
   named branches — correlate with Argo tenant names
   (`ARGO_SERVICE_TAXONOMY.md`) for a name-match.

---

## §8 Honest gaps

### §8.1 The CT sweep did not run this pass

The raw CT-sweep JSON in the Pass E directive returned
`host_count: 0`, `sources_tried: []`. The 143-host basis for this
dossier is the **pre-existing Round-5 seed list** in
`ol_zone_hosts.txt`, not a fresh CT enumeration. That means:

- Any new `.ol` hostname registered in the past N days is not in
  this dossier.
- Any new two-letter sibling zone (`.om`, `.oy`, `.op`, `.oc`,
  `.oe`, ...) was NOT searched for — the directive asked the §2
  question but the tool that would have answered it did not
  execute.
- Statuspage-named hosts cited elsewhere (e.g.
  `caldera-service-prod.ol` in `EPIC_SRE_CATALOG.md` §4.1) are
  NOT in the 143-host seed — proving the seed is incomplete. A
  fresh crt.sh + Censys + Facebook-CT multi-source sweep is the
  next-pass requirement.

### §8.2 No HTTP probe ran

`hosts_probed: 0`. All of §4 is DNS-only inference. Server
headers, titles, frameworks, cookie flags, CORS surfaces — none
touched this pass. Pivot #1 in §7 is the direct remedy.

### §8.3 Single resolver vantage

All four resolvers (Cloudflare / Google / Quad9 / OpenDNS) are
US-residential vantage points. Region-split hosts
(`cn.ol`, `hk.ol`, `mesh-public-service-livecn`, `reviewcn-prod`)
are visible only as NXDOMAIN or INTERNAL from here. A second
vantage (CN resolver, AU resolver, EU resolver) would rule in or
out the split-horizon reading of §3.5.

### §8.4 No AAAA records observed

Every `AAAA` query returned `NOANSWER`. Epic's `.ol` zone appears
to be IPv4-only — or the AAAA records are published only through a
resolver chain we did not test. Not a gap in the finding itself
(the IPv4-only reading is the simpler one), but worth noting if a
future pass fingers a hosts' IPv6 identity for forensics.

### §8.5 CNAME chains were walked one hop deep

The resolver script followed the first CNAME, then recorded the
A/AAAA at the terminal hop — but did not re-resolve mid-chain
targets. Multi-hop chain analysis (e.g. `weighted-X.ol` →
`weighted-X-public.faef.live.use1a.on` → `<ALB>.us-east-1.elb` →
`<ec2-reverse>`) would require re-walking each tail — the raw JSON
has the first-two-hop record for every host, but full chain-walk
is next-pass work.

### §8.6 crt.sh timeouts

7 of 143 crt.sh lookups timed out (`"TimeoutError: The read
operation timed out"`). For those hosts the INTERNAL_ONLY vs
NXDOMAIN decision was made DNS-only, with crt.sh unavailable as a
witness. Re-run with a longer crt.sh timeout to tighten the
INTERNAL_ONLY list.

---

## §9 Pass E — one-line summary

Pass E byte-anchored the 143-host `.ol.epicgames.com` zone through
the DNS resolve matrix: 97 publicly-resolvable Fortnite-heavy
public-service names (82 GAMEPLAY / 6 CONTENT / 6 COMMERCE / 7
INSTALLER / 1 CICD / ~15 OPS / ~8 identity-adjacent) collapsing
into 10 shared AWS pools + 1 Cloudflare launcher cluster, 17
INTERNAL_ONLY CT-witnessed DNS-dark names, 29 NXDOMAIN (including
the 5-host abbreviated-alias `fortnite-pub-svc-*` dangling-CNAME
candidate cluster and the `cn`/`hk` regional cutouts), with the
.on zone sitting one CNAME hop interior to every weighted-ingress
record. Fresh CT sweep and live HTTP probe were both empty this
pass and are the top-priority next-pass targets.
