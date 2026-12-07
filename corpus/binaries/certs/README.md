# DER certs extracted from EAC binaries

Two X.509 certs pulled out of the EAC binary bundle during analysis:

| File | Size | SHA256 | Origin |
|-|-:|-|-|
| `embedded_launcher_cert.der` | 1,428 B | `552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988` | Embedded cert resource from the EAC launcher binary |
| `epic_games_cert.der` | 1,992 B | `62db4db551211d6be39734365db1735697b995cb663bb48429a69129800673cc` | Epic Games signing cert chain anchor |

## Inspect

```
openssl x509 -inform DER -in embedded_launcher_cert.der -text -noout
openssl x509 -inform DER -in epic_games_cert.der       -text -noout
```

Read `Subject:`, `Issuer:`, `Not Before:` / `Not After:`, `Subject Alt Name:`
and the full `X509v3 extensions` block. These are the trust anchors EAC
pins against; useful for spoofer / loader work that mimics a signed
component.
