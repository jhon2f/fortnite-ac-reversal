# FAB_DNS_DEAD_REPORT

**Task:** Confirm Round 2 §B's 17 DNS-dead `fab.com` hosts are truly dead across
multiple resolvers; use crt.sh cert history as an existence witness.

**Generated:** 2026-12-07
**Data:** `recon/okta/nextdoc2/scratchpad/fab_dns_retry.json`
**Script:** `recon/okta/nextdoc2/scratchpad/fab_dns_retry.py` (+ `fab_crtsh_retry.py` for 502 retries)
**Resolvers queried:** 8.8.8.8 (Google), 1.1.1.1 (Cloudflare), 9.9.9.9 (Quad9), 208.67.222.222 (OpenDNS)
**Records tried per resolver:** A / AAAA / CNAME / TXT

## Headline

**All 17 hosts are STALE.** Zero `INTERNAL_ONLY` candidates, zero resolve
anywhere. No currently-valid cert exists on crt.sh for any of them. The
Round-2 default-resolver NXDOMAINs are confirmed across all four public
resolvers. These hosts are decommissioned, not hidden.

| Hypothesis | Count |
|---|---|
| INTERNAL_ONLY (cert still valid, no public DNS) | **0** |
| STALE (cert history present, all expired) | **17** |
| NEVER_LIVE (no cert history at all) | 0 |
| DNS_RESOLVED_ELSEWHERE | 0 |

## 17 hosts x 4 resolvers x cert status

All 17 returned `NXDOMAIN` on A / AAAA / CNAME / TXT on every resolver —
collapsed to a single column since the result is uniform.

| Host | G | CF | Q9 | OD | Certs | Earliest NB | Latest NA | Any valid | Last issuer |
|---|---|---|---|---|---|---|---|---|---|
| design.fab.com | NX | NX | NX | NX | 5 | 2015-04-02 | 2019-04-02 | no | GoDaddy G2 |
| eu.fab.com | NX | NX | NX | NX | 3 | 2012-09-13 | 2016-04-24 | no | VeriSign EV |
| giveaway.fab.com | NX | NX | NX | NX | 60 | 2016-10-17 | 2019-01-01 | no | Let's Encrypt X3 |
| learn.fab.com | NX | NX | NX | NX | 18 | 2019-04-22 | 2020-11-08 | no | Let's Encrypt X3 |
| live.fab.com | NX | NX | NX | NX | 10 | 2019-08-02 | 2023-05-02 | no | Cloudflare ECC CA-3 |
| search.eu.fab.com | NX | NX | NX | NX | 1 | 2013-04-24 | 2016-04-24 | no | GoDaddy (legacy) |
| search.fab.com | NX | NX | NX | NX | 1 | 2013-04-23 | 2016-04-23 | no | GoDaddy (legacy) |
| supplier.eu.fab.com | NX | NX | NX | NX | 2 | 2012-09-13 | 2014-09-10 | no | VeriSign EV |
| supplier.fab.com | NX | NX | NX | NX | 3 | 2011-05-27 | 2015-05-27 | no | VeriSign EV |
| t.fab.com | NX | NX | NX | NX | 2 | 2013-11-21 | 2014-11-21 | no | GoDaddy G2 |
| uk.fab.com | NX | NX | NX | NX | 1 | 2012-06-13 | 2014-06-13 | no | VeriSign EV |
| www.design.fab.com | NX | NX | NX | NX | 5 | 2015-04-02 | 2019-04-02 | no | GoDaddy G2 |
| www.giveaway.fab.com | NX | NX | NX | NX | 30 | 2016-10-17 | 2019-01-01 | no | Let's Encrypt X3 |
| www.search.eu.fab.com | NX | NX | NX | NX | 1 | 2013-04-24 | 2016-04-24 | no | GoDaddy (legacy) |
| www.search.fab.com | NX | NX | NX | NX | 1 | 2013-04-23 | 2016-04-23 | no | GoDaddy (legacy) |
| www.t.fab.com | NX | NX | NX | NX | 2 | 2013-11-21 | 2014-11-21 | no | GoDaddy G2 |
| yoga.fab.com | NX | NX | NX | NX | 2 | 2019-03-27 | 2019-06-25 | no | Let's Encrypt X3 |

`G` = Google, `CF` = Cloudflare, `Q9` = Quad9, `OD` = OpenDNS, `NX` = NXDOMAIN on all four record types.

## Issuer-vs-status pattern

Only one status bucket populated (STALE), so the pattern is really a
chronological fingerprint of decommissioning generations:

| Issuer family | Hosts | Era |
|---|---|---|
| **GoDaddy** (G2 + legacy repository) | 8 | 2011-2015 — oldest Fab.com layer |
| **VeriSign EV** | 4 | 2011-2016 — international/B2B pages (`eu`, `uk`, `supplier*`) |
| **Let's Encrypt X3** | 4 | 2016-2020 — campaign microsites (`giveaway`, `learn`, `yoga`, `www.giveaway`) |
| **Cloudflare Inc ECC CA-3** | 1 | 2019-2023 — `live.fab.com`, the most recently alive |

Observations:
- **No Amazon / no DigiCert** on any dead host. Round 2 §B showed the *live*
  layer sitting on CloudFront (DigiCert-ish ACM path) and the current
  Cloudflare edge. The absence here is itself the pattern: the dead set is
  pre-current-stack.
- `live.fab.com` is the only host that lived past 2020. Its last cert
  expires 2023-05-02, suggesting a hard cutover in that window.
- The VeriSign EV cluster (`eu`, `uk`, `supplier*`) is the clearest "retired
  international expansion" signal. All four died before 2017.
- The `www.*` doublets (`design`/`www.design`, `search`/`www.search`,
  `search.eu`/`www.search.eu`, `t`/`www.t`, `giveaway`/`www.giveaway`) share
  issuers and date ranges in near-perfect parity — same product, two names,
  decommissioned together.

## What this means for the recon

- The 17 NXDOMAINs from Round 2 §B are confirmed hard-dead at the authority
  level, not a stub resolver quirk.
- There is **no hidden internal surface** behind this list: no cert-still-valid-
  but-DNS-missing case. If there's a shadow Fab infra, it isn't under these
  hostnames.
- Nothing to re-probe at the DNS layer. These rows can move to a "historical"
  table rather than a "retry next round" queue.
- The cert-history witness is useful out of this task: it gives a rough
  chronology of the Fab.com estate's shrinking.

## Rate-limit / methodology notes

- DNS: 17 hosts x 4 resolvers x 4 record types = 272 queries. Public
  resolvers, no backoff needed. `dns.resolver.Resolver(configure=False)` with
  `nameservers=[ip]` per probe, 3s timeout, 4s lifetime.
- crt.sh: 1 req/s baseline. 8 hosts hit `502 Bad Gateway` or socket timeout
  on the first pass (crt.sh front-end is flaky); a retry script with 60s
  timeout and 3s / 6s / 12s / 24s exponential backoff cleared all 8 on the
  retry. `supplier.fab.com` needed one retry, everything else got through
  on attempt 1 of the second pass.
- `today` reference for currently-valid check: 2026-12-07.
