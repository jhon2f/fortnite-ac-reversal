# 08 — Protection stack (VMProtect, custom VM, anti-debug, anti-VM, anti-dump, IAT)

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Driver `EasyAntiCheat_EOS.sys` TimeDateStamp `0x6AFBE7DD` = 2026-11-20 20:06:21 UTC; `FortniteClient-Win64-Shipping_EAC_EOS.exe` signed 2026-11-26; EOSSDK latest signed 2026-11-09.

The part that will slow your reversing down the most. Everything in this doc exists to make the agent harder to read, dump, hook, or lie to.

---

## VMProtect (section names stripped — present, but not advertised)

Primary obfuscator on the agent DLLs (`a.dll`, `b.dll`) and the kernel driver. VMProtect virtualizes selected functions by compiling them to a bytecode and shipping an interpreter that runs the bytecode.

- **Section-name scrub is universal** — across all 7 Epic/EAC PEs in the live install there are **zero** `.vmp0`/`.vmp1` section-name hits. The canonical VMP fingerprint has been wiped; identification is by code-shape only (entry gadget, dispatcher silhouette, unpack stub). *Source: cycle 2 META10, toolchain-provenance pass across the 7 binaries.*
- **Byte-anchored VMP evidence in `a.dll`:** the 22,272,811-byte `.data` blob at VA `0x180103000` (Shannon H ≈ 8.0000, chi² ≈ 210.9) is ciphertext-class and only decrypts through the VMP-wrapped unpack stub at VA `0x18221a000`. The primitive is not statically attributable because the decryptor is itself virtualized. *Source: cycle 2 G014.*
- **Driver IAT is near-empty:** the only static import in `EasyAntiCheat_EOS.sys` is `FLTMGR.SYS!FltRegisterFilter`. Every other kernel API the driver uses (and there are many) is resolved through a VMP-wrapped unpack stub at load time. *Source: live-verified cycle 3 LIVE_DRIVER_PE_REFINGERPRINT.md.*
- **Not everything virtualized** — virtualizing all code would make the binary unreasonably slow and would slow boot of the driver. Only sensitive routines appear to get the full VMP treatment. Candidate routines (observed call-site shape, not exhaustively enumerated against a labelled ground-truth): anti-debug sweeps, anti-VM checks, integrity-timer entry, session-auth key path, environmental-fingerprint capture. [unverified against current corpus — carried over from prior community notes; the specific routine list has not been byte-pinned.]

The rest is plain native code — flattened and obfuscated, but tractable.

### Devirt workflow

1. **Dump the DLL from memory** after init. [Scylla](https://github.com/NtQuery/Scylla) to rebuild IAT from the resolved pointers. For the driver, use kernel-mode memory capture (live debugger attach or hypervisor-level snapshot); the driver is loaded transiently via `NtLoadDriver` at game launch and unloaded on exit (there is no persistent `EasyAntiCheat_EOSSys` kernel service entry in the registry at rest — cycle 3 live).
2. **Identify virtualized regions** by their entry gadget. The classical VMP prologue (push + jump into a dispatcher) survives even when `.vmp*` section names don't, because the gadget is code, not metadata.
3. **NoVmp** each virtualized function. VTIL IL dumps out.
   - Repo: [`can1357/NoVmp`](https://github.com/can1357/NoVmp)
   - Expect partial coverage. Uncovered handlers are usually mutation variants NoVmp has not catalogued; harvest and extend.
4. **Hand-lift residual handlers** — trace symbolically with triton, or by hand with unicorn-engine. Identify the semantic (`vAdd`, `vXor`, `vShl`, `vReadMemQ`, `vCall`, etc.), add to your handler table, re-run.
5. **VTIL has a C exporter.** Output is ugly but readable.

### Handler primitives

Standard VMP vocabulary observed in the dispatched handlers:

```
vPushReg, vPopReg, vAdd, vSub, vXor, vNor, vMul, vDiv, vShl, vShr,
vReadMemB, vReadMemW, vReadMemD, vReadMemQ, vWriteMem*, vJmp, vJcc,
vCall, vRet, vPushImm, vPopFlag, vCpuid, vRdtsc
```

### Mutation examples

`vAdd` can be any of:

```
a = a + b
a = -(-a - b)
a = (a ^ b) + 2*(a & b)
a = (a | b) + (a & b)
```

Which makes handler-matching by instruction pattern fragile. Match by semantic.

---

## Candidate second-layer VM (byte-pinning incomplete)

Prior notes claimed a custom VM wrapping 2-4 sensitive routines on top of VMProtect. The current corpus has not byte-pinned an opcode table or dispatcher silhouette distinct from the VMP core. [unverified against current corpus — carried over from prior community notes.] If present, it would look like:

- No VMProtect entry gadget.
- Classic "fetch byte from table, switch on byte, execute handler" loop.
- Opcode table of 30-60 entries.

If you spot one, reversing it is easier than VMProtect — single layer, no mutation. Identify the opcode table, label handlers by behaviour, dump the embedded bytecode.

---

## Control-flow flattening

On top of VMP / native. Dispatcher-state machine:

```c
int state = INIT;
while (true) {
    switch (state) {
        case  7: /* block A */ state = 13; break;
        case 13: /* block B */ state =  2; break;
        case  2: /* block C */ state = -1; break;
        case -1: return;
    }
}
```

Unflatten with [`dnpushme/DeFlat`](https://github.com/dnpushme/Deflat) or a triton script. Heuristic: symbolic-execute the dispatcher keeping track of which case transitions to which, reconstruct the natural CFG.

Note that `EasyAntiCheat_EOS.sys` has `LoadConfig.GuardFlags = 0x100` (`IMAGE_GUARD_RF_INSTRUMENTED`) with `GuardCFFunctionCount = 0`, i.e. CFG target table absent and CFG not enforced — so the flattened dispatchers you unroll are not additionally gated by CFG check pads. *Source: live-verified cycle 3 LIVE_DRIVER_PE_REFINGERPRINT.md.*

---

## Anti-debug (continuous, not just init)

These are the classical surface checks a Windows user-mode anti-cheat agent exercises. The following table is the community-documented set; the subset actually invoked by the current agent build has not been exhaustively byte-pinned against the corpus. [unverified against current corpus — carried over from prior community notes.]

| Check | Mechanism |
|-|-|
| `PEB.BeingDebugged` | Classic. Still checked. |
| `NtGlobalFlag` | Heap debug flags set -> debugger. |
| Heap flags | Same idea, different place. |
| `ProcessDebugPort` | `NtQueryInformationProcess`; nonzero port -> debug. |
| `ProcessDebugFlags` | Same; zero -> debug. |
| `ProcessDebugObjectHandle` | Same; nonzero -> debug. |
| HWBP | `GetThreadContext` -> `Dr0..Dr3` nonzero. |
| rdtsc timing | Delta between two nop sequences; too large = being single-stepped. |
| Kernel debugger | `NtQuerySystemInformation(SystemKernelDebuggerInformation)`. |
| `ThreadHideFromDebugger` consistency | Hidden flag set but debug port still showing -> inconsistent state. |
| `ProcessInstrumentationCallback` | Zero means nobody has the kernel-callback instrumentation hook. |

**Byte-anchored side-channel surface in the driver** (cycle 2 META8, 7 sites):

| Site (VA) | Primitive |
|-|-|
| `0x1400780f4` | CPUID-sandwiched RDTSC burst (serialized timing). |
| `0x1401ae48e` | `LFENCE / RDMSR / LFENCE` sandwich. |
| `0x1400c76xx` | CPU-primitive dispatcher. |
| `0x14045efd9` | `RDPMC` handler. |
| `0x1402481c0` | RTM `XABORT_DEBUG` trap. |
| `0x140249a66` | CET `rdsspq` / `incsspq` (shadow-stack read/incr). |
| `0x140080919` | `WRMSR` / `RDMSR` verify shell. |

Byte-verified absences at the driver level: no `PAGE_GUARD`, no SGX/PKRU, no plaintext LBR/BTS/PT MSR constants.

Each check nudges a cumulative suspicion score. No single check is a ban on its own.

---

## Anti-VM

Classical anti-VM surface. Specific list of what the current agent invokes is not exhaustively byte-pinned. [unverified against current corpus — carried over from prior community notes.]

| Check | Mechanism |
|-|-|
| CPUID 0x1 ECX bit 31 | Hypervisor-present bit. |
| CPUID 0x40000000 brand | `VMwareVMware`, `KVMKVMKVM\0\0\0`, `Microsoft Hv`, `XenVMMXenVMM`, `VBoxVBoxVBox`, `QEMU\0\0\0\0\0\0\0\0`, `TCGTCGTCGTCG`, `bhyve bhyve `. |
| Registry probes | VMware Tools, VBox Guest Additions, Hyper-V Integration Services, Parallels Tools. |
| Device probes | `\\.\VBoxMiniRdrDN`, `\\.\pipe\VBoxTrayIPC`, `\\.\vmci`, `\\.\prl_pci`. |
| MAC prefix | `00:05:69`, `00:0C:29`, `00:50:56` (VMware); `08:00:27` (VBox); `00:03:FF` (Hyper-V); `00:1C:42` (Parallels). |
| Timing | CPUID cost under virtualization vs native. `rdtsc` delta across a `cpuid`, compared against cached native baseline. |
| APIC ID topology | Real hardware APIC IDs have expected topology; many hypervisors return 0 or linear sequences. |
| CPUID leaf 0x16 frequency | Must return nonzero on real modern hardware. Many hypervisors return zeros. |

None fire immediately. Score accumulates. Backend decides.

---

## Anti-dump

| Technique | Effect |
|-|-|
| Erase PE header after init | Zero `MZ`/`PE` magics in the dumped image. Naive dumpers get garbage at the base. |
| Encrypt `.text` back to packed after sensitive execution | "Snapshot of running agent" is lossy. |
| Continuous self-hash via integrity worker | Paused process with modified `.text` -> next tick catches it. |
| `PAGE_EXECUTE_WRITECOPY` on specific regions | CoW breaks naive `.text` patches. |

[unverified against current corpus — carried over from prior community notes; the specific self-hash call sites and PE-header erase site have not been pinned against the current build.]

What has been byte-pinned at the kernel layer is the user-mode-side `Nt*VirtualMemory` arbitration channel (which is the primitive any meaningful dump path has to defeat anyway):

- Signed usermode stub `eac_usermode_<13-digit-random>.dll` at `C:\Windows\System32\` (21,432 B, SHA256 `052C169C1F7384E119A75CA02E12E808237647076AC2522D0487E0A0FC527112`) hooks eight `Nt*VirtualMemory` entry points — `NtAllocateVM / NtReadVM / NtWriteVM / NtProtectVM / NtQueryVM / NtFreeVM / NtFlushVM / NtSetInformationVM`.
- Each trampoline builds a 40-byte record and submits it over IOCTL `0x22E043` (`FILE_DEVICE_UNKNOWN`, R/W, function `0x810`, `METHOD_NEITHER`) against `\\.\EasyAntiCheat_EOS`. If the driver returns `al != 0` with an override in `[rsp+0x38]` / `[rsp+0x48]`, the real `ntdll` syscall is *never* executed and the override is returned to the caller. If `al == 0`, the call forwards to the cached real `ntdll` function pointer.
- Single global in-flight counter at VA `0x18000406c`; single global bypass byte at `0x180004068` (prior "per-API" claim is byte-refuted). *Source: cycle 1 G010, cycle 3 live.*

Net effect for dumping: any read of agent memory that goes through `NtReadVirtualMemory` is on a leash held by the kernel driver.

---

## IAT protection via name hashing

Instead of calling `LoadLibraryA` directly, EAC resolves imports by hash at init. Driver side this is universal (only `FltRegisterFilter` is statically imported — see VMProtect section above). User-mode shape, community-pattern:

```c
typedef struct {
    ULONG hash;      // djb2 or fnv1a of "LoadLibraryA"
    PVOID resolved;
} EAC_IMPORT;

EAC_IMPORT g_imports[128];

void eac_resolve_imports(void) {
    for (int i = 0; i < 128; i++) {
        g_imports[i].resolved = eac_find_by_hash(g_imports[i].hash);
    }
}
```

Calls look like:

```c
((LPVOID(WINAPI*)(LPCWSTR))g_imports[LLW_IDX].resolved)(L"user32");
```

The exact hash constants in the current driver cannot be read without executing the VMP unpack stub, because the hash-table material and the resolver are both behind the VMP boundary. The two common initial-state constants to try when harvesting hashes from a dumped resolver are:

- djb2 init: `5381`
- fnv1a init: `0x811c9dc5`

Note that the previously-published claim of a kernel-image-wide custom fmix64 as the resolver hash is **wrong**: the 1,059 imm64 constants historically flagged as "unresolved hashes" are not hashes at all — they are per-call-site salts / multipliers that get `imul`'d with the hash output of a runtime register input to produce a composite table index. 51M hash evaluations x 11 schemes x 3 transforms yielded zero preimages for these values. 1,132 of 1,176 image-wide call sites confirm the custom-variant structure (M1 reused twice, variable right-shift from top-4 bits of first multiply, XOR-with-input terminator). *Source: cycle 2 G022.*

### Reversing it

1. **Find the hash function.** Search the resolver for the reused multiplier + variable-shift silhouette above, not standard Murmur3 fmix64.
2. **Precompute hashes for every export** in `ntdll`, `kernel32`, `kernelbase`, `user32`, `d3d11`, `d3d12`, `dxgi`, `winhttp`, `gdi32`, `gdi32full`.
3. **Script IDA** to replace `g_imports[i]` references with the matching API name based on the stored hash — accounting for the per-call-site salt multiplier if the lookup is composite.

Once done, the agent becomes dramatically more readable. Most of the "wtf why is this just calling a global pointer" confusion evaporates.

---

**Next:** [09 — EOS variant delta](09-eos-variant.md)
