# Evidence

Backing for the claims in the [README](README.md). Everything here is either a hash, a piece of PE metadata, or a short cleartext string lifted out of the image — the kind of factual reference you can check against your own copy. No binaries, databases, or dumps are redistributed, and build-specific virtual addresses are left out on purpose.

You can regenerate most of it against your own install: `tools/pe_triage.py` for the hash and PE layout, `tools/indicator_scan.py` for the indicator strings.

## Samples

These are the exact files the write-up is based on, from a legitimate `C:\Program Files (x86)\EasyAntiCheat_EOS\` install (EOS build, Rust). The binaries are **not** in this repo — the hashes are here so you can confirm you're looking at the same sample.

| File | Arch | Size (bytes) | SHA-256 |
|---|---|---|---|
| `EasyAntiCheat_EOS.sys` | x64 | 42,526,368 | `49e08d6d9b5e2c2e264422fa1eecf3afb2e8fb0f7e6909fe27a7f780fe4cbb0e` |
| `EasyAntiCheat_EOS.exe` | x86 | 1,039,800 | `b289b022c438cbf6b8729585eb66c247567336522e72f64c968346c95d4bf864` |
| `easyanticheat_x64.eac` (module) | — | 33,168,824 | `3f8a0e23f8d1583bdbc2838a955e8a146473948cd869b25c0e0b61bb829cb38b` |

The in-game module is a CDN blob, not a PE you can hash meaningfully until it's decrypted. Its sidecar metadata records the encrypted-blob SHA-1 and the HTTP ETag it was cached under, which is what identifies a given drop:

```
sha1 = 82b49de39aba7a55c6b678baa0be200404e9ee94
etag = "30c4f20a01420695cddf9901d528a306"
```

## The driver is virtualized (PE layout)

Two observations carry the "it's basically a VM" claim:

- **One static import.** The driver's import table resolves a single function — `FltRegisterFilter` (FLTMGR) — and nothing else. Every other kernel API is resolved at runtime by hash.
- **A ~38 MB unnamed executable section.** Past the normal `.text` (~2.3 MB) there's an unnamed, executable, high-entropy (~6.5) section of ~38 MB. That's the bytecode + handler soup of the code-virtualization protector, not linear code.

The user-mode module `easyanticheat_x64.eac` sits at **entropy 8.00** on disk — fully encrypted, nothing to read statically until it's unpacked in memory.

## WinTrust replicated in ring 0

The driver carries the WinTrust verification machinery itself instead of trusting the OS. Both standard action identifiers are present as cleartext:

- `00AAC56B-CD44-11D0-8CC2-00C04F…` — `WINTRUST_ACTION_GENERIC_VERIFY_V2`
- `F750E6C3-38EE-11D1-85E5-00C04F…` — `DRIVER_ACTION_VERIFY`

alongside the Softpub provider entry points and its own driver-policy callbacks:

```
SoftpubInitialize   SoftpubLoadSignature   SoftpubLoadMessage
SoftpubCheckCert    SoftpubAuthenticode    WintrustCertificateTrust
DriverInitializePolicy   DriverFinalPolicy   DriverCleanupPolicy
```

It reads certificates straight out of the registry stores and knows the specific root stores by name:

```
%s\SOFTWARE\Microsoft\SystemCertificates\%s\Cert
ROOT   AuthRoot   FlightRoot   TrustedAppRoot
```

Together that's a self-contained trust chain in kernel mode, with a stricter-than-default driver policy — which is how unsigned or self-signed drivers get flagged even when DSE would pass them.

## Hardware fingerprint

The format strings used to assemble the machine id are cleartext in the driver:

```
%02x:%02x:%02x:%02x:%02x:%02x     MAC address
MBR:%08x                          MBR disk signature
Part:%u                           partition number
:lun=%llx                         disk LUN
```

TPM attestation is on the service side (Microsoft Platform Crypto Provider), which is what binds this fingerprint to an account.

## Telemetry / verdict taxonomy

The verdict namespace the stack reports under, observed as cleartext:

```
AntiCheat.Error.{ IntegrityViolation, GameTrust, Theia, Bugcheck,
                  BugcheckDetailed, GameException, GameHardError,
                  ValidateError, NetworkProtocol, Launch }
AntiCheat.Info.{ DriverInitResult, DriverInitTime, Sandbox* }
AntiCheat.Warning.{ AbnormalShutdown, BadOSVersion,
                    GameTerminationAbnormal, ChunkFailure }
```

Reported to:

```
https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data ... AppID=easyanticheat
https://api.epicgames.dev/telemetry/ ... AppID=EOSSDK.AntiCheatExt.Service
```

The module is fetched from:

```
https://modules-cdn.eac-prod.on.epicgames.com/modules/{ProductId}/{DeploymentId}/win64
```

Registry keys it touches:

```
SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation
SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys
Software\EasyAntiCheat_EOS
```

## Kernel callbacks (confirmed on a live dump)

These were read out of a live Rust+EAC crash dump with Volatility, so they're confirmed as *registered at runtime* rather than inferred from imports (there are none to infer from — see above). Addresses are omitted; the point is the set:

- process-create notify
- thread-create notify
- image-load notify
- registry callback (`CmRegisterCallbackEx`)
- `DbgPrint` callback — anti-debug tell
- two bugcheck-reason callbacks — scrub the module's pages from the crash dump (anti-dump)
- IRP/IOCTL handler on a randomly-named device — the ring-3 ↔ ring-0 channel

What a static image *can't* give you is the logic inside each callback: they early-out on a runtime "active" flag that's zero at rest, so you can see what they reach for but not the thresholds they apply. That needs a real process behind them.
