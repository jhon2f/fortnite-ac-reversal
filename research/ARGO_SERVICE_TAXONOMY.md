---
title: Argo-CD Service Taxonomy — Epic's internal deployment inventory
date: 2026-12-07
scope: CT-mined `.internal.epicgames.net` zone (2204 hosts); parsed Argo-CD
       naming schema to recover application codenames, tenant prefixes,
       environments, regions
sources:
  - recon/everything/fastwins/B_ct_new_zones.json  (2204 hosts for the .net zone)
  - recon/okta/nextdoc/E_service_taxonomy.json     (parsed taxonomy)
evidence_tier: [ext]  (public CT logs; no HTTP probing of internal names)
confidence: high for parse-schema matches; moderate for functional grouping
---

# Argo-CD Service Taxonomy

## §0 Thesis

Epic's Argo-CD deployment pipeline emits certificates for every app it
provisions, and CT (Certificate Transparency) logs those certificates publicly.
Mining `crt.sh` for `%.internal.epicgames.net` returns 2204 hostnames. Parsing
the Argo naming schema against those hostnames yields a browsable catalog of
Epic's internal services: **209 unique application codenames, 215 tenant
prefixes, 14 AWS regions, even dev/live split, dominant us-east-1 primary.**

No HTTP probing is performed against these names — the zone is
split-horizon (only 3 of 150 sampled were DNS-live on the public internet).
The entire inventory below is derived from certificate metadata alone.

## §1 Naming schemas

Two parse-grammars cover the bulk of the zone.

### Schema A — canonical Argo-CD:

    {4hex}-{env}-{app}-{aws-region}.argocd.internal.epicgames.net

- `{4hex}` — 4 lowercase hex characters, likely Argo project ID or
  cost-center. 215 unique values observed.
- `{env}` — one of `live`, `dev`, `staging`, `prod`, `test`, `beta`,
  `canary`. Only `live` and `dev` have measurable counts.
- `{app}` — application codename (kebab-case). 209 unique values.
- `{aws-region}` — e.g. `us-east-1`, `ap-southeast-1`. 14 regions.

Example: `aade-live-fortnite-public-api-us-east-1.argocd.internal.epicgames.net`

### Schema B — alternate (service-under-tenant):

    {service}.{tenant}.{4hex}-{env}.internal.epicgames.net

- Variant where the service name is left-most and the tenant forms the
  middle component.

Examples:
- `act-pipeline.glam.daab-dev.internal.epicgames.net`
- `act-synth-labs-api.bdec-dev.internal.epicgames.net`
- `agents.hodor.{dev,live,stage}.ai.internal.epicgames.net`

The parser used in `E_service_taxonomy.json` targets Schema A, which
accounts for 348 of 2204 hosts. The remaining 1856 use Schema B or
sub-schemas. Schema B parsing is left as a §Addendum item — the Schema-A
output is already catalog-worthy and was the headline deliverable.

## §2 Application catalog — Schema A (209 apps)

Grouped by apparent functional area. Group labels are inferred from codename
semantics; verification requires either DNS-live probing of a non-internal
mirror or a mitm capture against a logged-in session (neither in scope here).

### 2.1 Fortnite core — 6 apps

| app | count | likely function |
|---|---:|---|
| `fortnite-public-api` | 2 | public-facing FN API surface |
| `battle-bus` | 2 | FN pre-match staging / matchmaking vehicle metaphor |
| `fn-creator-portal` | 2 | Creator-mode admin tooling |
| `competitive` | 3 | FN esports / competitive playlists |
| `liveops` | 3 | live-ops event ingest / rotation |
| `oc-social` | 2 | OC = outcast/overcast? cross-game social bridge |

### 2.2 EOS — 7 apps

| app | count | likely function |
|---|---:|---|
| `eos-internal` | 2 | internal-only EOS services |
| `eos-kws` | 2 | EOS Kid Web Services |
| `isolated-eos` | 2 | isolated-tenant EOS (regulatory / minor accounts?) |
| `unreal-connect` | 2 | EOS Connect (cross-platform identity) |
| `identity-core` | 2 | account/identity backbone |
| `identity-core-non-eos` | 2 | non-EOS identity (Fortnite-direct?) |
| `social` | 2 | friends/presence/chat backend |
| `xmpp` | 2 | XMPP presence service (classic Fortnite chat protocol) |

### 2.3 Unreal / UE pipeline — 6 apps

| app | count | likely function |
|---|---:|---|
| `metahuman-cloud-services` | 2 | MetaHuman Creator backend |
| `performance-capture` | 2 | mocap / face capture pipeline |
| `artops-services` | 2 | art-pipeline services (confirmed Spring Boot zone) |
| `artstation` | 5 | ArtStation (Epic-owned portfolio site) |
| `genmedia` | 2 | generative media (likely AI image/video) |
| `glam` | 2 | tenant name used as namespace by `act-*` services (Schema B) |

### 2.4 AI / ML — 6 apps

| app | count | likely function |
|---|---:|---|
| `aidevelopment` | 2 | internal AI dev platform |
| `agentic` | 2 | agentic-AI tooling (likely tied to `claude-code.*.ai.epicgames.com`) |
| `ml` | 2 | general ML service |
| `cdp` | 3 | Customer Data Platform / content data pipeline |
| `megareview` | 2 | likely bulk content review (moderation at scale) |
| `flink-streaming` | 4 | Apache Flink streaming pipeline (real-time ML / analytics) |

### 2.5 Studio-specific — 1 app

| app | count | likely function |
|---|---:|---|
| `psyonix-del-mar` | 2 | Psyonix (Rocket League team), "Del Mar" codename — likely an unreleased Psyonix project. **Notable leak.** |

### 2.6 Infrastructure / tooling — 23 apps

| app | count | likely function |
|---|---:|---|
| `kargo` | 2 | Kargo (Akuity) — Argo-native promotion pipeline tool |
| `ucs` | 2 | Unified Communications Service? Universal Content System? |
| `ucs-euw1` | 2 | EU-west-1 UCS replica |
| `ucs-use2` | 2 | US-east-2 UCS replica |
| `deployments` | 2 | Argo-CD self-management |
| `workflows` | 2 | Argo Workflows (CI/CD) |
| `github-infrastructure` | 2 | internal GitHub Enterprise glue |
| `hosting` | 2 | generic hosting tier |
| `network-manager` | 2 | network control plane |
| `dist-gw-1` | 2 | distribution gateway (CDN edge?) |
| `crash-reporter` | 2 | UE4/UE5 crash intake |
| `perfmem` | 2 | performance / memory telemetry |
| `ds` | 2 | dedicated-server service |
| `egstore` | 2 | Epic Games Store backend |
| `egs-backend` | 2 | EGS core backend |
| `web-item-shop-cluster` | 2 | FN item-shop web tier |
| `epicenter` | 2 | internal admin/dashboard (name reused across industry) |
| `epic-onboarding` | 2 | employee/vendor onboarding workflow |
| `quicksilver-usw2` | 2 | US-west-2 "Quicksilver" service (unknown function) |
| `techservicesrnd` | 2 | tech-services R&D sandbox |
| `tools` | 3 | generic tools tenant |
| `sandbox` | 3 | sandboxed deploy environment |
| `main` | 4 | "main" tenant — likely default project |

### 2.7 Tail — 161 apps with count=1

The long tail (apps appearing once in the parsed set) is not enumerated in
the top-50 slice captured. The raw list is in `E_service_taxonomy.json`.
Notable singletons extracted from the unparsed Schema-B set:

- `agents.hodor.{dev,live,stage}.ai.internal.epicgames.net` — a documented
  pass-4 host surfaces here as a distinct "hodor" tenant under the `.ai`
  internal zone
- `ai-cloud.*` across 3 tenants — AI cloud routing service
- `ai-platform.*` across 2 tenants — AI platform plane
- `ai.crashreporter.internal.epicgames.net` — AI-powered crash report
  triage (notable: ML applied to crash-dump classification)
- `aiqum.epicgames.net` — unknown; possibly an acronym for an admin tool
- `alertmanager.*-live.internal.epicgames.net` — Prometheus Alertmanager

## §3 Tenant prefixes (215 unique 4-hex)

Each 4-hex prefix is a stable Argo project ID. Observed properties:

- prefixes are lowercase hex only (no `g-z` characters)
- the same prefix usually appears in both `-live` and `-dev` variants
- ~16-bit keyspace is only ~3% exercised (215 of 65536), suggesting these
  are not random hashes but assigned IDs

The prefix is the highest-stability join key for future monitoring: a new
4-hex prefix appearing in CT is a new Argo project being spun up. Monitoring
`crt.sh` RSS for `%.internal.epicgames.net` would alert on new tenants in
near-real-time.

## §4 Region distribution

Count of parsed hosts per AWS region. us-east-1 is the strong primary.

| region | count | notes |
|---|---:|---|
| us-east-1 | 273 | strong primary |
| ap-southeast-1 | 9 | Singapore replica tier |
| us-west-2 | 8 | west-coast failover |
| eu-central-1 | 8 | Frankfurt EU primary |
| eu-west-1 | 7 | Ireland secondary EU |
| us-east-2 | 5 | Ohio |
| eu-north-1 | 3 | Stockholm |
| ap-northeast-1 | 2 | Tokyo |
| ap-northeast-2 | 2 | Seoul |
| eu-west-2 | 2 | London |
| ap-south-1 | 1 | Mumbai |
| ap-southeast-2 | 1 | Sydney |
| us-west-1 | 1 | N. California |
| ap-east-1 | 1 | Hong Kong |

Fourteen regions total; APAC and EU are thin compared to us-east-1. This is
consistent with Epic being Cary, NC-headquartered and operating a US-primary
multi-region deploy.

## §5 Environment split

| env | count |
|---|---:|
| live | 172 |
| dev | 176 |

Near-1:1 dev-to-live ratio; no explicit `staging` or `canary` in the
Schema-A slice. Schema B shows `stage` in `agents.hodor.stage.ai.*`, so
canary/staging exist but may not use the Argo naming convention.

## §6 EAC-adjacent — what's absent from the catalog

Searched the 209 app catalog + the raw 2204 hostnames for any of:
`anti`, `cheat`, `eac`, `integrity`, `telemetry`, `datarouter`, `caldera`,
`easy`, `ac-`, `ac_`, `defend`, `kernel`, `rootkit`, `attestation`.

Hits:
- `datarouter.fdbe.dev.use1a.on.epicgames.com` — the datarouter telemetry
  endpoint (previously documented in pass-5)
- No hits for `anti-cheat`, `caldera`, `eac` in the Argo catalog

This absence is itself a finding: **EAC infrastructure appears to be
segregated from Epic's Argo-CD deployment plane.** Either:

1. EAC infra runs on a separate Argo cluster whose CT namespace differs
   (e.g. `*.eac.on.epicgames.com` which has its own cert issuer chain)
2. EAC services are deployed via non-Argo tooling (ECS, Lambda, or raw EC2)
3. EAC-related apps use obfuscated codenames in the Argo catalog (unlikely
   given how transparent the other codenames are)

Hypothesis #1 is most consistent with pass-5's observation that
`caldera-service-prod.ol.epicgames.com` and `eac-sdk-gateway.on.epicgames.com`
sit on a separate `.ol` vs `.on` zone with distinct infra fingerprints.

## §7 Highest-signal subsets for future monitoring

If passively watching the catalog for change-signal:

1. **Any new 4-hex prefix** — new Argo project spawn event (alerting target
   for an RSS-fed crt.sh watcher)
2. **New `-live-` variant of an existing `-dev-` app** — dev-to-prod
   promotion event (major deploy)
3. **Any app containing `eac`, `anti`, `caldera`, `attestation`, `integrity`**
   — would contradict §6 and be a first-of-kind leak
4. **New region** — fifteenth AWS region appearing suggests geographic
   expansion (regulatory or new-market driven)
5. **Any `main-` or `sandbox-` sprout** — test/staging infrastructure
   sometimes mirrors live with weaker controls

## §8 Known limitations

- **1856 of 2204 hosts (84%)** use Schema B and are not in §2's parse
  output. The top_apps count of 209 undercounts the true app-name diversity
  by a substantial margin; the real unique-app number is probably 400-600
  once Schema B is parsed.
- Codename-to-function mapping in §2 is *inferred* from codename semantics,
  not byte-verified. Group labels are `[inf]`, not `[byte]`.
- Zero hosts in this zone were HTTP-probed — all findings derive from
  certificate metadata.
- CT lag: hostnames not yet logged by any CT monitor are absent. New hosts
  cut after the last `crt.sh` poll are missing from the input.

## §9 Pointers for drill-down

- Raw host list: `recon/everything/fastwins/B_ct_new_zones.json` key
  `%.epicgames.net`
- Parsed taxonomy: `recon/okta/nextdoc/E_service_taxonomy.json`
- Related recon: `BAN_PIPELINE_WALKTHROUGH.md` §11 for Caldera / EAC
  endpoint cross-ref
- Future work: a Schema-B parser would unlock the remaining 1856 hosts and
  surface the `hodor` / `glam` tenant namespaces as first-class entries.
