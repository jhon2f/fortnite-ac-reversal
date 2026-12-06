# Cross-Vendor Anti-Cheat Baseline

**Purpose:** Compare EAC-EOS detection surfaces against other major anti-cheat systems to identify unique vs. common features.

---

## Comparison Matrix

| Feature | EAC-EOS | BattlEye | Vanguard | Hyperion | VAC | nProtect | FACEIT | Denuvo AC |
|---|---|---|---|---|---|---|---|---|
| **Kernel driver** | ✅ EasyAntiCheat_EOS.sys | ✅ BEDaisy.sys | ✅ vgk.sys | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Minifilter** | ✅ Altitude 327530 | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Process notify** | ✅ PsSetCreateProcessNotifyRoutineEx2 | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Thread notify** | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Image-load notify** | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **ObRegisterCallbacks** | ✅ Handle stripping | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **CmRegisterCallbackEx** | ✅ 25+ registry handlers | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **ETW-TI subscriber** | ✅ Microsoft-Windows-Threat-Intelligence | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **WFP callouts** | ✅ Network filtering | ❌ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **DMA / PCIe scan** | ✅ Config space + DSN/FPGA | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **IOMMU verification** | ✅ DMAR/IVRS | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **TPM fingerprint** | ⚠️ `tbs.dll` imported; exact handle unverified | ❌ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Hypervisor MSR checks** | ✅ IA32_FEATURE_CONTROL, VM_CR | ✅ | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Hardware breakpoint scan** | ✅ 1,259 DRx hits | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **VAD vs LDR diff** | ✅ scan_worker | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Manual-map detection** | ✅ Unbacked VAD flag | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Signature DB** | ✅ 41-subpattern hash DB | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| **Server-pushed scanner** | ✅ REMOTE_MODULE_LOAD | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **Telemetry ECDSA** | ✅ P256 + session cookie | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Zstd compression** | ⚠️ Reported by UC analysis; not locally byte-verified | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **96 MiB shared memory** | ✅ Global\EasyAntiCheat_EOSBin | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **96 MiB driver delivery** | ✅ Via shared memory | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **45-tag subsystem manifest** | ✅ .rdata tagged handlers | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ |
| **Cert pinning** | ✅ 1 root SPKI + 2 embedded intermediates | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **VMProtect virtualization** | ✅ Driver + usermode | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **HWID PnP fingerprint** | ✅ Enum properties GUIDs | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **SMBIOS fingerprint** | ✅ SmBf/SmMm/SmMs | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **MAC OUI check** | ✅ VM detection | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Input device audit** | ✅ kmbox/Arduino/Teensy | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| **Screenshot capture** | ✅ DXGI OutputDuplication | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ |
| **8-tier enforcement** | ✅ Kick→Soft→Shadow→Hard→HWID | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## Unique EAC-EOS Features

1. **ETW-TI subscriber** — only EAC and Vanguard use Microsoft-Windows-Threat-Intelligence.
2. **96 MiB shared-memory driver delivery** — unique to EAC.
3. **45-tag subsystem manifest** — unique organizational structure.
4. **Cert-pinning model** — 1 root SPKI pin + 2 embedded intermediate certs; rotation occurs by binary update, not runtime key roll.
5. **Zstd with 8KB dictionary** — reported by UC analysis; not locally byte-verified.
6. **TPM usage** — service imports `tbs.dll`; exact `TPM2_GetCapability` / `TPM2_ReadPublic` handle usage is not statically proven.

---

## Common Features (all major ACs)

- Kernel driver with minifilter
- Process/thread/image notify callbacks
- Handle stripping via ObRegisterCallbacks
- VAD vs LDR manual-map detection
- HWID fingerprinting (PnP + SMBIOS)
- Server-pushed scanners
- VMProtect or similar virtualization
- Multi-tier enforcement

---

## Implications for Tool Development

- Techniques that work on BattlEye/Vanguard likely work on EAC for common surfaces.
- EAC-unique surfaces (ETW-TI, shared-memory delivery, cert pinning) require custom analysis.
- Server-side trust scoring is universal; client-side evasion alone is insufficient.
