# EAC Attack-Tree Detection Model

**Purpose:** Map attack techniques to the EAC detection surfaces that block them.

---

## Attack Tree

```
Attacker Goal: Run Cheat in Fortnite
│
├── 1. User-Mode Injection
│   ├── 1.1 DLL Injection (LoadLibrary / LdrLoadDll)
│   │   └── DETECTED BY: PsSetLoadImageNotifyRoutine (NtFL) + PEB->Ldr cross-check
│   ├── 1.2 Manual Mapping (no LDR entry)
│   │   └── DETECTED BY: VAD vs LDR diff (scan_worker) + unbacked VAD flag (NtFf)
│   ├── 1.3 Process Hollowing / Doppelgänging
│   │   └── DETECTED BY: VAD type analysis + backing file check
│   └── 1.4 Thread Hijacking / APC
│       └── DETECTED BY: ETHREAD.StartAddress whitelist (NtFf) + APC state inspection
│
├── 2. Kernel-Mode Cheat
│   ├── 2.1 Unsigned Driver Load
│   │   └── DETECTED BY: Driver signature check (pre-flight) + PsLoadedModuleList audit
│   ├── 2.2 BYOVD (vulnerable signed driver)
│   │   └── DETECTED BY: Driver blacklist (28 entries) + pbrules.bin sections 0x10/0x11
│   ├── 2.3 KDMapper / Deleted Driver
│   │   └── DETECTED BY: error_deleted_driver (backing .sys missing)
│   └── 2.4 SSDT / Inline Hook
│       └── DETECTED BY: Kernel module integrity (.text hash) + PatchGuard cohabitation
│
├── 3. Memory Tampering
│   ├── 3.1 ReadProcessMemory / WriteProcessMemory
│   │   └── DETECTED BY: ObRegisterCallbacks handle stripping (VM_READ/WRITE/OP)
│   ├── 3.2 OpenProcess + CreateRemoteThread
│   │   └── DETECTED BY: Handle stripping (CREATE_THREAD) + thread start whitelist
│   └── 3.3 Hardware Breakpoints
│       └── DETECTED BY: DR0-DR3 checks (1,259 hits in driver)
│
├── 4. DMA / External Hardware
│   ├── 4.1 PCIe FPGA (PCILeech)
│   │   └── DETECTED BY: PCIe config space scan + BME check + DSN/FPGA fingerprint
│   ├── 4.2 kmbox / USB HID Spoof
│   │   └── DETECTED BY: USB descriptor audit + RawInput interval analysis
│   └── 4.3 IOMMU Bypass
│       └── DETECTED BY: DMAR/IVRS verification + DMA remapping status
│
├── 5. Hypervisor / VM
│   ├── 5.1 Unmasked Hypervisor
│   │   └── DETECTED BY: CPUID hypervisor bit + brand string + MSR checks
│   ├── 5.2 Hypervisor Timing
│   │   └── DETECTED BY: RDTSC/CPUID/INVD cycle delta
│   └── 5.3 VM Artifacts
│       └── DETECTED BY: Registry guest additions + device/pipe probes + MAC OUI
│
├── 6. Debugger / Analysis
│   ├── 6.1 User-Mode Debugger
│   │   └── DETECTED BY: PEB.BeingDebugged + DebugPort + HeapFlags + RDTSC single-step
│   ├── 6.2 Kernel Debugger
│   │   └── DETECTED BY: SystemKernelDebuggerInformation + KdDebuggerEnabled
│   └── 6.3 Instrumentation
│       └── DETECTED BY: ProcessInstrumentationCallback + ThreadHideFromDebugger consistency
│
├── 7. Overlay / Capture
│   ├── 7.1 DXGI / Swapchain Hook
│   │   └── DETECTED BY: DXGI surface checks + frame-capture overlay flags (0x1Bxx)
│   └── 7.2 Window Overlay
│       └── DETECTED BY: Window enumeration + DWM checks (0x13xx)
│
└── 8. Telemetry Evasion
    ├── 8.1 Block Network
    │   └── DETECTED BY: Heartbeat failure → kick
    ├── 8.2 Spoof Telemetry
    │   └── DETECTED BY: ECDSA-P256 signature + session cookie XOR
    └── 8.3 Replay / Delay
        └── DETECTED BY: Server-side trust score + cross-session correlation
```

---

## Detection-to-Attack Mapping

| Detection Surface | Blocks Attack | EAC Component |
|---|---|---|
| `NtFL` image-load callback | DLL injection, unauthorized module load | Driver |
| `NtFf` thread callback | Thread hijack, shellcode start | Driver |
| `NtFB` process callback | Bad loader, process spawn | Driver |
| `Obtb` handle stripping | OpenProcess, RPM/WPM, remote thread | Driver |
| `CM*` registry callbacks | IFEO/AppInit bypass, registry tamper | Driver |
| `Flt` minifilter | File create/set-info interception | Driver |
| `EtwB` ETW-TI | Threat intelligence event subscription | Driver |
| `ViMm` VAD introspection | Manual map, unlinked image | Driver + scan_worker |
| `Devi`/`UsbC` device audit | DMA, kmbox, HID spoof | Driver |
| `Wfp*` WFP callouts | Network filtering | Driver |
| `scan_worker` | VAD/LDR diff, module census | eac_usermode |
| `integrity_worker` | .text hash, self-integrity | eac_usermode |
| `input_worker` | Synthetic aim curves | eac_usermode |
| `env_worker` | HWID drift | eac_usermode |
| Pre-flight blacklist | Known tools/drivers at launch | a.dll |
| Anti-debug loop | Debugger attachment | a.dll + eac_usermode |
| Anti-VM loop | Hypervisor/VM detection | a.dll + eac_usermode |
| Telemetry pipeline | Report to backend | telemetry_worker |
| Server trust score | Ban decision | Backend |

---

## Notes

- Every attack surface has at least one documented detection.
- Server-side correlation can catch evasions that client-side checks miss.
- The model is a DAG: bypassing one node often triggers another.
