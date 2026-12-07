# Existing-capture server-policy audit

## Verdict

No server-supplied EAC detection-rule or sanction-policy payload was recovered
from the readable HTTP responses in the existing packet capture. This is a
**visibility-limited negative result**, not proof that such a feed does not
exist: 53 SNI hosts have no decrypted HTTP request in this capture, including
the previously suspected configuration and security endpoints.

No new game launch, injection, service change, or network capture was performed
for this audit.

## Source and reproduction

- Capture: `traces/EAC_Network_Trace.pcapng`
- Capture SHA-256: `B20D19928CDCA891CA5F0BDC278534B9020460EBC7CA4CDA4CA91380C7E29C0C`
- Existing TLS keys: `C:\eac_capture\sslkeys.log` (keys are not copied into the report)
- Auditor: `extract/audit_network_policy.py`
- Machine report: `extract/network_policy_audit.json`

```powershell
cd C:\Users\user\Downloads\eac
python extract/audit_network_policy.py --self-test
python extract/audit_network_policy.py
```

The auditor streams tshark output rather than relying on HTTP object filenames;
Wireshark's object export failed for some long URIs. Query values,
account-shaped path segments, JSON values, and bodies are omitted from the
machine report. Body SHA-256 values are retained for exact comparisons.

## Measured coverage

| Item | Count |
|---|---:|
| Decrypted HTTP requests | 607 |
| Responses with bodies | 500 |
| Response-body bytes | 104,773,386 |
| JSON responses | 80 |
| Text responses | 31 |
| Binary responses | 389 |
| Malformed auditor rows | 0 |
| Rule-shaped JSON responses | 7 |
| Distinct SNI hosts | 78 |
| SNI hosts without decrypted HTTP requests | 53 |

Eleven decrypted DataRouter POSTs are client telemetry uploads. They are not a
server policy response and were not reclassified as one.

## Candidate triage

All seven keyword hits are ordinary Fortnite content/event responses:

| Endpoint class | Responses | Why it is not an EAC policy record |
|---|---:|---|
| `events-public-service-live.ol.epicgames.com` event download | 2 | Tournament windows, entry requirements, and gameplay rules |
| `fortnitecontent-website-prod07.ol.epicgames.com` content pages | 1 | Game scoring rules, surveys, shop text, and tournament descriptions |
| `prm-dialogue-public-api-prod.edea.live.use1a.on.epicgames.com` MOTD target | 2 | Message-of-the-day body text containing `kicks` |
| `links-public-service-live.ol.epicgames.com` mnemonic | 2 | Island metadata/localized text containing `ban` or `scanner` |

The two event-download bodies are byte-identical. Keyword paths and body hashes
are in the machine report; no gameplay values are reproduced here.

## Undecrypted security-relevant connections

The following SNI hosts have no decrypted HTTP request in this capture:

- `configrules-live.bbca.dev.use1a.on.epicgames.com`
- `fn-hotconfigs.ogs.live.on.epicgames.com`
- `social-ban-public-service-prod.ol.epicgames.com`
- `publickey-service-live.ecosec.on.epicgames.com`
- `ip-data-service-prod.ecosec.on.epicgames.com`

SNI proves only a TLS connection. It does not establish an endpoint's purpose,
whether a policy was returned, or whether EAC consumed it. These connections
remain the network-capture gap. Advancing them requires a capture method that
actually yields plaintext for their client TLS stack; repeating the same keylog
decode cannot recover their bodies.

## Boundary

This audit does not recover Epic's backend scoring, detection-to-ban mapping,
ban duration, account/HWID scope, delayed sanctions, or a callback-to-kick causal
link. Binary responses are classified by encoding and hash; they are not claimed
to be fully decoded. No complete client or server coverage is asserted.
