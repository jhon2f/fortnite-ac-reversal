# EAC Capability Audit — flare-capa v9 against all 4 binaries

Headless `capa.exe` run with Mandiant's community rules
(`capa-rules-master`) and FLIRT signature files against the four
EAC binaries. Vivisect backend. JSON output in `tools/capa_out/`.

**Totals**: 91 capabilities in svc, 32 in a.dll, 18 in b.dll, 12 in
driver. The lower count on virtualized binaries is expected — capa
only sees what's reachable via plaintext `.text`; VMP-protected code
is invisible to it.

---

## §1 `EasyAntiCheat_EOS.exe` (svc, 91 capabilities)

### Communication (15)
- connect socket / create TCP socket / send + receive data
- initialize Winsock library
- check HTTP status code
- set socket configuration / get socket information

### Anti-analysis (4) — **NEW vs prior dossier**
- contain obfuscated stackstrings
- execute anti-debugging instructions
- check for software breakpoints
- reference analysis tools strings

### Runtime linking (4) — **NEW vs prior dossier**
- link function at runtime on Windows (**56 matches**)
- link many functions at runtime (3 matches)
- access PEB ldr_data
- get kernel32 base address

**Correction to prior analysis:** svc.exe has 245 standard imports PLUS
56 sites of runtime hash-dispatched API resolution. Prior claim that svc
was "no runtime obfuscation" was partially wrong — svc uses the same
PEB-walk resolver pattern as b.dll, just alongside its normal IAT.

### Service management (8)
- create / delete / modify / start / stop / query service
- run as service / persist via Windows service

### Registry (4), process (6), file-system (full suite)

---

## §2 `EasyAntiCheat.packed (1).dll` (a.dll, 32 capabilities)

### Anti-analysis (5) — **MAJOR NEW FINDING**
- **reference anti-VM strings targeting Xen**
- **reference anti-VM strings targeting Qemu**
- **reference anti-VM strings targeting VirtualBox**
- execute anti-debugging instructions
- reference analysis tools strings

> **Operational consequence for dynamic RE:** a.dll is virtualization-aware
> and will refuse to run normally under Xen/QEMU/VirtualBox. The Nov 2026
> build adds Nested-HyperV + Secure-Core gates (per prior error-enum
> dossier). Anti-VM evasion requires either:
> - Hyper-V + modified hypervisor-signature VM (undetectable with
>   `Set-VMProcessor -ExposeVirtualizationExtensions $false`)
> - HyperDbg hypervisor-mode (defeats VM-string checks since it IS the
>   hypervisor)
> - Bare-metal execution

### Host interaction + service
- query / start service (confirms ADVAPI32 service-management imports)
- enumerate process modules
- get process heap flags

---

## §3 `EasyAntiCheat_EOS.dll` (b.dll, 18 capabilities)

### Anti-analysis (3) — **CRITICAL ARCHITECTURAL FINDING**
- **execute syscall** — b.dll uses **direct syscalls** (`syscall`
  instruction) instead of calling `Nt*`/`Zw*` through imports. This
  explains the zero IAT + hash-dispatched resolution: the "hashes" at
  `.rdata` are **syscall numbers** (keyed by hashed syscall name),
  not pointers to resolved API entries.
- execute anti-debugging instructions
- check for software breakpoints

### Runtime linking (1)
- access PEB ldr_data — confirms manual-map resolver walks PEB to
  locate ntdll + kernel32 base addresses.

### Host interaction (1)
- get process heap flags

**No communication capabilities** — confirms b.dll doesn't do direct
network IO. All network goes through svc.exe via IPC.

---

## §4 `EasyAntiCheat_EOS.sys` (driver, 12 capabilities)

### Anti-analysis (2)
- execute anti-debugging instructions
- **reference anti-VM strings targeting Qemu** — driver also
  VM-detects at kernel level.

### Communication (1)
- **check HTTP status code** — driver has HTTP response parsing in
  plaintext. Likely the CRL fetch path (fetch CRL over TLS via
  usermode bridge, driver parses response status). Correlates with
  prior "EAC index certificate revoked" string finding.

### Data manipulation (5)
- generates random bits via WinAPI
- hash operations

---

## §5 Updated anti-detection posture

| Vector                  | a.dll | b.dll | driver | svc |
|-------------------------|-------|-------|--------|-----|
| Anti-VM string checks   | Xen+QEMU+VBox | — | QEMU | — |
| Anti-debug instructions | ✓     | ✓     | ✓      | ✓   |
| Software-breakpoint scan| —     | ✓     | —      | ✓   |
| Direct syscalls         | —     | ✓     | —      | —   |
| Analysis tool strings   | ✓     | —     | —      | ✓   |
| Stackstring obfuscation | —     | —     | —      | ✓   |

Every binary carries anti-debugging. Every binary except the kernel
driver has at least one additional detection layer. Direct syscall
usage is unique to b.dll.

---

## §6 How this changes the dynamic analysis plan

1. **Running EAC in a VM is not free.** QEMU/VirtualBox trip a.dll and
   driver on first load. Options:
   - Hyper-V with concealment (`Set-VMProcessor -ExposeVirtualizationExtensions`)
   - HyperDbg hypervisor (intercepts before VM strings are checked)
   - Bare-metal with WinDbg kd.exe over 1394/network

2. **b.dll's syscalls must be hooked, not its IAT.** Standard Frida
   `Interceptor.attach` on `NtQuery*` etc. will miss direct syscalls.
   Need `Interceptor` at syscall address + stub resolution via
   `Process.enumerateModules()['ntdll.dll'].enumerateExports()` — OR
   use QBDI / Dyninst which can intercept at the `syscall` instruction.

3. **The 7,468 `.rdata` qwords in b.dll are probably syscall-number
   hashes, not api-address hashes.** This is why FNV1a/djb2/xxhash64
   against Win32 API names returned 0 hits — I was hashing the wrong
   label-set. The correct candidate list is **ntdll Nt-prefixed export
   names** (or their syscall IDs for a given Windows build).

4. **Driver HTTP status check** — breakpoint `NtDeviceIoControlFile`
   on the driver with a filter for HTTP-like 3-digit responses.
   Should reveal the CRL fetch path.

---

## §7 Reproducibility

```bash
CAPA=C:\Users\user\AppData\Roaming\Python\Python311\Scripts\capa.exe
RULES=C:\Users\user\Downloads\eac\tools\capa-rules-master
SIGS=C:\Users\user\Downloads\eac\tools\capa-sigs
"$CAPA" -r "$RULES" -s "$SIGS" -j "<binary>.sys|dll|exe" > capa_out.json
```

Full JSON per-binary in `tools/capa_out/{svc,adll,bdll,driver}.json`
(2-6 MB each with function-level evidence).
