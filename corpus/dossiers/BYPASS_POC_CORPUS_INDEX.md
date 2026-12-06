# Bypass POC Corpus Index — `C:\Users\user\Downloads\eac\more ac\idea bypass\`

**Gap:** META6 — index the UC bypass POC corpus sitting unread in the project.
**Date produced:** 2026-12-05
**Analyst mode:** static reverse only. No binary ever executed in this
analysis; the archive was extracted under
`...\scratchpad\hd2mem_corpus\` and every claim here is anchored to raw PE
bytes, disassembly produced by capstone, UTF-16/ASCII strings extracted
with `re`, or ZIP-directory metadata produced by `zipfile.ZipFile`. No
registry key was set, no driver was ever loaded, nothing was dropped
into `%TEMP%`.

---

## 1  Corpus Inventory (every file)

### Top-level directory

| Path (absolute) | Size | Type | Verified how |
|---|---:|---|---|
| `C:\Users\user\Downloads\eac\more ac\idea bypass\hd2mem(1)_[unknowncheats.me]_.zip` | 213 952 B on disk / 204 468 B compressed per central directory | ZIP archive, "HD2 memory kit" | `zipfile.ZipFile(path).namelist()` — 19 entries (listed below) |
| `C:\Users\user\Downloads\eac\more ac\idea bypass\read.txt` | ~15 KB | Plain-text copy of UC thread *HELLDIVERS 2 → "potential bypass for eac?"* (thread 785359) and the file-details page for `hd2mem` | `Read` tool, lines 1–362 |

`read.txt` is UnknownCheats commentary, not code. Material citations: the
upload is attributed to `tlandiy` (uploaded by `Luz1ffer` on 2 Dec 2026),
file SHA-256 `dba130c5bb437bc7a9aba0736e199840eae419eb765dc421aa4d02dc45bb1ee6`
on the `hd2mem(1).zip` container, and the inner EXE SHA-256
`75f4ad7974f5ae269cf7757cb2fa64beaf596704f95ec7ad18e39b60e291f1b1` (both
quoted by rhaym, Jr. Downloads Moderator, in post #2). File-analyzer
approval means UC staff scanned it; it does **not** mean it is undetected
by EAC.

### ZIP contents — `hd2mem(1)_[unknowncheats.me]_.zip`

Extracted (to scratchpad) layout mirrors the archive's central directory:

| Served path | Uncompressed | Kind | Role |
|---|---:|---|---|
| `hd2mem/` | 0 | dir | — |
| `hd2mem/1-PREPARE.cmd` | 125 | cmd shim | elevates & invokes `1-PREPARE.ps1` |
| `hd2mem/1-PREPARE.ps1` | 5 140 | PowerShell | disables VBS/HVCI/driver blocklist |
| `hd2mem/2-MEMORY.cmd` | 123 | cmd shim | elevates & invokes `2-MEMORY.ps1` |
| `hd2mem/2-MEMORY.ps1` | 2 070 | PowerShell | launches `hd2mem.exe` via `Start-Session.ps1` broker |
| `hd2mem/3-RESTORE.cmd` | 134 | cmd shim | elevates & invokes `3-RESTORE.ps1` |
| `hd2mem/3-RESTORE.ps1` | 8 043 | PowerShell | replays snapshot, re-enables protections |
| `hd2mem/hd2mem.exe` | 400 384 | **PE32+ console EXE** | the dropper + console UI |
| `hd2mem/README.md` | 6 742 | Markdown | user-facing docs |
| `hd2mem/RECOVERY.md` | 2 897 | Markdown | WinRE recovery procedure when boot breaks |
| `hd2mem/SHA256SUMS.txt` | 78 | checksum | hashes `hd2mem.exe` |
| `hd2mem/lib/Start-Session.ps1` | 272 | PS include | thin wrapper that calls `Invoke-Hd2PipeBroker` |
| `hd2mem/lib/Pipe-Broker.ps1` | 9 804 | PS include | stdin/stdout broker around the EXE, validates text commands |
| `hd2mem/lib/Memory-Console.ps1` | 9 227 | PS include | session-dir lifecycle, SHA-256 gates the EXE before launch |
| `hd2mem/lib/Session-Lifecycle.ps1` | 5 488 | PS include | per-boot single-launch mutex (`Global\Hd2MemoryLauncher`) |
| `hd2mem/lib/Protection-State.ps1` | 4 826 | PS include | snapshot/restore of VBS/HVCI/CredGuard/blocklist registry |
| `hd2mem/lib/Broker-Reliability.ps1` | 4 974 | PS include | atomic JSON publication, bounded command-file read |
| `hd2mem/lib/Broker-Storage.ps1` | 4 463 | PS include | command log & capture reset |

Totals: 17 regular files + 2 directory entries = 19 central-directory
entries, per `zipfile.ZipFile(...).infolist()`.

---

## 2  What `hd2mem.exe` Actually Is (byte-verified)

### 2.1  Container PE

`hd2mem.exe`, 400 384 bytes.

| Field | Value | Source |
|---|---|---|
| SHA-256 | `75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1` | `hashlib.sha256` over whole file, matches `SHA256SUMS.txt` and `Pipe-Broker.ps1`/`Memory-Console.ps1` gate |
| `Machine` | `0x8664` (IMAGE_FILE_MACHINE_AMD64) | `pefile.FILE_HEADER.Machine` |
| `Subsystem` | 3 = IMAGE_SUBSYSTEM_WINDOWS_CUI | `OPTIONAL_HEADER.Subsystem` |
| `ImageBase` | `0x140000000` | `OPTIONAL_HEADER.ImageBase` |
| `AddressOfEntryPoint` | `0x2520` | `OPTIONAL_HEADER.AddressOfEntryPoint` |
| `TimeDateStamp` | `0x6B07A162` (dec 1795523938) | `FILE_HEADER.TimeDateStamp` |
| Sections | `.text 0x1000/0x22ef0`, `.rdata 0x24000/0x3b702`, `.data 0x60000/0x1d00`, `.pdata 0x62000/0x1998`, `.fptable 0x64000/0x100`, `.reloc 0x65000/0x694` | section-table enumeration |

Imports (abridged, full list dumped during analysis):

- `KERNEL32.dll` — `CreateFileA/W`, `CreateProcessA/W`, `DeviceIoControl`,
  `CreateToolhelp32Snapshot` / `Process32First` / `Process32Next`,
  `VirtualAlloc`, `GetTempPathA`, `ShellExecuteExW` (via SHELL32), console
  I/O APIs. Notably absent: `ReadProcessMemory`, `WriteProcessMemory`,
  `OpenProcess`, any `Nt*` syscall symbol.
- `ADVAPI32.dll` — `RegOpenKeyExW`, `RegQueryValueExW`, `RegSetValueExW`,
  `OpenProcessToken`, `GetTokenInformation`.
- `SHELL32.dll` — `ShellExecuteExW` (used for admin re-elevation and
  spawning the mapper).

No ntdll syscall table, no `NtOpen*` imports. All kernel contact goes
through `DeviceIoControl` once a kernel device exists.

### 2.2  Embedded payload blobs (four PE images inside `.rdata`)

Scanning the file for secondary `MZ` headers yields four valid 64-bit PEs
in addition to `hd2mem.exe` itself. Each was carved to
`...\scratchpad\carved\embedded_<offset>.bin` and parsed with pefile:

| File offset | Length | SHA-256 | Subsys | Imports | Identified as |
|---:|---:|---|---|---|---|
| `0x23820` | 26 624 | `bbe08f20fd4f7891ff2ea9257f319c35df1e3dfa74feab888a8823b832875d1f` | 1 (native driver) | `ntoskrnl.exe`, `HAL.dll` | **Intel `iQVW64.SYS` 1.03.0.7** (file-version + copyright string, `iqvw64e.pdb` path) |
| `0x2bf30` | 4 096 | `321966d6804348eea7a723c030016a80963619a565d9b1621e00fe4988b47bbc` | 1 (native driver) | `ntoskrnl.exe` | **`kdrv.sys`** — custom 4 KB RWX driver that creates `\Device\Hd2Mem3` |
| `0x2cf30` | 156 160 | `e880a551d102706e73a747d4568b3bb598f0806c692bca20c6634edaae524747` | 3 (console) | USER32, ADVAPI32, MSVCP140, ntdll, KERNEL32, MSVC runtime | **`kdmapper.exe`** — the open-source TheCruZ-style manual kernel mapper |
| `0x3ef30` | 26 624 | `bbe08f20fd4f7891ff2ea9257f319c35df1e3dfa74feab888a8823b832875d1f` | 1 (native driver) | `ntoskrnl.exe`, `HAL.dll` | **Second copy of `iQVW64.SYS`** — same bytes, embedded inside the kdmapper PE at mapper-relative `+0x12000` (its own `.rdata`) so kdmapper can drop it to `%TEMP%` |

The two Intel-driver copies have identical SHA-256, so the second is a
naturally-occurring sub-image: the outer `hd2mem.exe` contains
`kdmapper.exe` as a blob, and `kdmapper.exe` contains `iqvw64e.sys` as
its own const-data blob — so scanning for `MZ` finds both.

### 2.3  How `hd2mem.exe` chains the four images

At RVA `0x14000160a`, `hd2mem.exe` builds a 324-byte wide-character buffer
(`edx = 0x144`) using the format string
`"%s\kdmapper.exe" "%s\kdrv.sys"` (file offset `0x532d8`, VA
`0x140053ed8` — cross-reference confirmed by capstone xref scan of the
`.text` section) and then calls `CreateProcessW` (STARTUPINFOW with
`cb=0x68`, `dwFlags=0x100` = STARTF_USESTDHANDLES, three `GetStdHandle`
calls at `ecx = 0xfffffff5/0xfffffff4/0xfffffff6` =
`STD_OUTPUT_HANDLE/STD_ERROR_HANDLE/STD_INPUT_HANDLE`). So:

1. `hd2mem.exe` runs → writes three files into `%TEMP%` using
   `GetTempPathA` → `CreateDirectoryA` → `CreateFileA` + `WriteFile`:
   `kdmapper.exe`, `kdrv.sys`, and (optionally) `iqvw64e.sys` (the
   last of which `kdmapper.exe` also drops itself; the hd2mem copy is
   the backing store the mapper reads to install the Intel driver).
2. `hd2mem.exe` spawns `kdmapper.exe <temp>\kdrv.sys` as a child process
   with inherited stdio.
3. `kdmapper.exe` installs `iqvw64e.sys` as a service via
   `NtLoadDriver`, opens `\\.\Nal`, and uses the driver's
   `MmMapIoSpace` / `MmGetPhysicalAddress` / contiguous-pool IOCTLs
   (CVE-2015-2291 class — "Intel Network Adapter Diagnostic Driver"
   gives arbitrary kernel physical read/write to any admin caller) to
   allocate NonPagedPool, copy `kdrv.sys` into it, fix imports against
   `ntoskrnl.exe`, set section protections, and jump to
   `kdrv.sys!DriverEntry`. All of this is observable in the strings
   `"[+] Image base has been allocated at 0x"`, `"[+] Setting
   protection for section: "`, `"[<] Calling DriverEntry 0x"`,
   `"[+] DriverEntry returned 0x"`.
4. On the way out, kdmapper cleans its traces via its usual helpers:
   `ClearPiDDBCacheTable`, `ClearKernelHashBucketList`,
   `ClearMmUnloadedDrivers`, `ClearWdFilterDriverList` (all string
   markers present in `.rdata`). It then unloads the Intel service and
   zeroes/overwrites the dropped `.sys` on disk
   (`"[!] Error opening driver file to dump random data inside the
   disk"`, `"[+] Vul driver data destroyed before unlink"`).
5. `kdrv.sys` has created `\Device\Hd2Mem3` with symlink
   `\DosDevices\Hd2Mem3`. `hd2mem.exe` then opens `\\.\Hd2Mem3` and
   serves a text console (`r`/`w`/`a`/`pid`/`q`) over its own stdin,
   funnelled through the PowerShell broker.

### 2.4  `kdrv.sys` IOCTL protocol (disassembled dispatcher at VA `0x140001030`)

Imports (10 symbols from `ntoskrnl.exe`, no `HAL.dll`):
`RtlInitUnicodeString`, `MmGetSystemRoutineAddress`, `IofCompleteRequest`,
`IoCreateDevice`, `IoCreateSymbolicLink`, `IoGetCurrentProcess`,
`ObfDereferenceObject`, `KeStackAttachProcess`, `KeUnstackDetachProcess`,
`PsLookupProcessByProcessId`, `ZwAllocateVirtualMemory`,
`__C_specific_handler`. One name is **resolved dynamically** at
`DriverEntry` via `MmGetSystemRoutineAddress("MmCopyVirtualMemory")`
(UTF-16 string `MmCopyVirtualMemory` at `.rdata`) — that is the only
export it refuses to link statically, consistent with its role.

`DriverEntry` (VA `0x1400012b0`): resolves `MmCopyVirtualMemory`, stores
it in the `.data` section at `rip+0x1d26` (VA `0x140003000`), calls
`IoCreateDevice(..., \Device\Hd2Mem3, ..., &DeviceObject)` and
`IoCreateSymbolicLink(\DosDevices\Hd2Mem3, \Device\Hd2Mem3)`, wires
`MajorFunction[IRP_MJ_CREATE]` and `MajorFunction[IRP_MJ_CLOSE]` to a
pass-through stub at VA `0x140001000` (just `IoCompleteRequest`), and
`MajorFunction[IRP_MJ_DEVICE_CONTROL]` to the dispatcher at VA
`0x140001030`. Also clears `FO_SYNCHRONOUS_IO` by `and [rax+0x30],
0xffffff7f` on the DeviceObject->Characteristics field.

The dispatcher decodes `IoStackLocation->Parameters.DeviceIoControl.IoControlCode`
(`r13d`) against four values. Decoded with `CTL_CODE`:

| IOCTL | Function # | `DeviceType` | `Access` | `Method` | Meaning |
|---|---:|---|---|---|---|
| `0x80002004` | `0x801` | `0x8000` | `FILE_ANY_ACCESS` | `METHOD_BUFFERED` | **Allocate.** `PsLookupProcessByProcessId(PID = *(DWORD*)in)`, then `ZwAllocateVirtualMemory(ProcessHandle=-1 → current, Addr=&in+0x10, Size=in+0x10, MEM_COMMIT\|MEM_RESERVE (0x3000), PAGE_READWRITE (4))` after `KeStackAttachProcess` to the target EPROCESS. Output written to `IrpStackLocation-adjacent output buffer` at `[rdi+0x18]`. |
| `0x80002008` | `0x802` | `0x8000` | — | — | **Read.** `MmCopyVirtualMemory(SourceProcess=targetEPROCESS, Src=in+0x08, DestProcess=IoGetCurrentProcess(), Dst=out, Size=min(in+0x10, 0x2000), PreviousMode=UserMode(1), ReturnSize)`. |
| `0x8000200C` | `0x803` | `0x8000` | — | — | **Write.** Same `MmCopyVirtualMemory` call with source and destination swapped (`Src = current process = hd2mem`, `Dst = target EPROCESS`). |
| `0x80002010` | `0x804` | `0x8000` | — | — | **Ping / handshake.** Returns `STATUS_SUCCESS` immediately. Every other code gets `STATUS_INVALID_DEVICE_REQUEST` (`0xC000000D`). |

Per-call byte-cap for `0x80002008` / `0x8000200C`: `0x2000 = 8 192` bytes
(code: `cmp r12, 0x2000; jbe …; mov r12d, 0x2000`). The pipe-broker
*additionally* caps user-visible reads at 2 048 bytes and writes at 511
hex bytes = 255 bytes payload (`Pipe-Broker.ps1 Assert-PipeCommand`), so
the kernel-side limit is the harder one.

The dispatcher uses `KeStackAttachProcess` + `KeUnstackDetachProcess`
around the operation (visible in imports, confirmed by control flow
jumping to `call qword ptr [rip + 0x1d9e]` (= `MmCopyVirtualMemory`
pointer) after process acquisition). This is the textbook attach-then-
copy pattern — same shape as every PoC and every published memhack in
the last decade.

### 2.5  What `kdmapper.exe` is

Content-identified by its distinctive string set:

- `[+] Usage: kdmapper.exe [--free][--indPages][--PassAllocationPtr][--copy-header]`
- `\\\\.\\Nal` / `\\DosDevices\\Nal` / `\\Device\\Nal` (Intel driver
  symlink path) — no attempt to use a modern vulnerable driver; this is
  the vanilla Intel-Nal route.
- `[!] Failed to find MmAllocateIndependentPagesEx`,
  `MmFreeIndependentPages`, `MmSetPageProtection` — the "indPages"
  variant uses the `MmAllocateIndependentPagesEx` route on Win11 24H2+
  when `NonPagedPool` manual-mapping is ineffective against DSE.
- `ClearPiDDBCacheTable`, `ClearKernelHashBucketList`,
  `ClearMmUnloadedDrivers`, `ClearWdFilterDriverList` — the four classic
  kdmapper trace-clean passes.
- `StackCookie not defined, fix cookie skipped` / `[+] Fixing stack
  cookie` — rewrites `__security_cookie` after copying the image.
- VS_VERSION_INFO of the embedded `iQVW64.SYS`: FileVersion
  `1.03.0.7 built by: WinDDK`, CompanyName `Intel Corporation`,
  FileDescription `Intel(R) Network Adapter Diagnostic Driver`,
  InternalName `iQVW64.SYS`, Copyright `Copyright (C) 2002-2013 Intel
  Corporation All Rights Reserved.` — also present in the Intel
  driver's PDB path `c:\users\cloudbuild\337244\sdk\nal\src\winnt_wdm\
  driver\objfre_wnet_AMD64\amd64\iqvw64e.pdb` and compile date
  `Nov 14 2013`.

This is essentially the `TheCruZ/kdmapper` reference tree (or an
extremely-close fork): identical banner strings, identical cleanup
helpers, identical argument surface, identical Intel driver path.

---

## 3  What Each PowerShell Script Does (summary of byte-verified behaviour)

### `1-PREPARE.ps1`

Loads `lib\Protection-State.ps1`, optionally re-elevates via
`Start-Process -Verb RunAs`, then:

1. Takes a one-shot snapshot of the following values into
   `%LOCALAPPDATA%\Hd2Kit\protection-backup.json` (unless one already
   exists and protection already looks disabled, so a second run can't
   overwrite the only good baseline):
   - `bcdedit /enum {current}` values of `hypervisorlaunchtype` and
     `vsmlaunchtype`.
   - Registry: `HKLM\…\Control\DeviceGuard!EnableVirtualizationBasedSecurity`,
     `HKLM\…\Control\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity!Enabled`
     (HVCI, a.k.a. "Memory Integrity"),
     `HKLM\…\Control\LSA!LsaCfgFlags` (Credential Guard),
     `HKLM\…\Control\CI\Config!VulnerableDriverBlocklistEnable`.
2. Writes:
   - `bcdedit /set {current} hypervisorlaunchtype off`
   - `DeviceGuard\EnableVirtualizationBasedSecurity = 0`
   - `HypervisorEnforcedCodeIntegrity\Enabled = 0`
   - `CI\Config\VulnerableDriverBlocklistEnable = 0`
   - `LSA\LsaCfgFlags = 0` **only when it was `1`**; a UEFI-locked value
     of `2` is deliberately left alone because it is not safely reversible
     (that write path brought the `0xC0000189 STATUS_TOO_LATE` boot-break
     documented in `RECOVERY.md`).
3. Prompts for a reboot (required: all four changes only take effect at
   next boot).

### `2-MEMORY.ps1`

1. Re-elevates. Enters a named mutex `Global\Hd2MemoryLauncher` so only
   one launcher can run at a time (`lib\Session-Lifecycle.ps1`
   `Enter-Hd2LauncherLock`).
2. Reads `Win32_OperatingSystem.LastBootUpTime` and SHA-256s it to a
   file name `launch-<hex>.json` under
   `%LOCALAPPDATA%\Hd2Memory\` — one atomic reservation per Windows
   boot, written with `FileMode.CreateNew` so a second launch in the same
   boot can never succeed even if someone deletes the session folder.
3. Enumerates `hd2mem` / `powershell` / `pwsh` processes via
   `Get-Process`, matches them against `status.json` files in both
   session roots (portable + installed), and either preserves a working
   session or refuses the launch.
4. Before starting, SHA-256s `hd2mem.exe` against the hard-coded
   `75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1`
   constant (duplicated in `Memory-Console.ps1` **and** in
   `Pipe-Broker.ps1`). Mismatch → refuse.
5. Launches `powershell -File lib\Start-Session.ps1 -ToolPath
   <tool> -SessionDirectory <session>` hidden, which in turn invokes
   `Invoke-Hd2PipeBroker`.
6. Polls up to 30 s for `status.json`'s `state = "running"` and a
   stdout banner matching `DriverEntry returned 0x0` — then declares
   success.

### `3-RESTORE.ps1`

1. Reads the snapshot written by step 1. Refuses to do anything if the
   snapshot is missing (explicit: "Refusing to guess values: writing the
   wrong boot switches is exactly what breaks startup (0xC0000189)").
2. Hardware-gate: `Win32_Processor.VirtualizationFirmwareEnabled` and
   `.SecondLevelAddressTranslationExtensions` must both be true, else
   VBS/hypervisor stay off — so the script cannot re-enable protections
   the firmware can't actually run.
3. Replays the saved BCD + registry values and verifies each write by
   reading it back. Any write that failed to take is reported as such and
   the script exits with status 2.
4. Kills `hd2mem` processes via `Stop-Process -Force` (user-mode only;
   driver is not unloaded).
5. Prompts for a reboot (changes take effect on next boot).

### `lib\Pipe-Broker.ps1` — the console protocol, verified

`Assert-PipeCommand` rejects any input except:

| Regex | Meaning |
|---|---|
| `^(pid\|q)$` | print PID of helper / quit |
| `^a 0x([0-9a-fA-F]+)$` with `0 < size ≤ 0x100000` | allocate up to 1 MiB (IOCTL `0x80002004`) |
| `^r (?:0x)?([0-9a-fA-F]+) 0x([0-9a-fA-F]+)$` with `addr > 0`, `0 < size ≤ 0x800` | read up to 2 048 B (IOCTL `0x80002008`) |
| `^w (?:0x)?([0-9a-fA-F]+) ([0-9a-fA-F]+)$` with hex length ≤ 1 022, even | write up to 511 payload B (IOCTL `0x8000200C`) |

Everything else raises `Rejected console command: …`. Commands queue in
`<session>\NNNNNN.txt` files, each flushed through `stdin` to
`hd2mem.exe`; `stdout.bin`/`stderr.bin` are atomic `CreateNew` capture
streams written by `.NET CopyToAsync`. There is no second transport — the
broker is literally `hd2mem.exe` with its stdio redirected.

---

## 4  Technique Taxonomy — cheat class × mechanism × EAC coverage

Taxonomy rows are **what this specific POC uses**. For the EAC columns,
"would catch" means the detection technique is one EAC is widely
documented to ship (and that the sibling corpus at
`...\more ac\eac-eos-fortnite-analysis-main\docs\
06_Complete_Detection_Catalog_and_Flows.md` lays out — this analysis does
**not** re-verify EAC's own driver here, it only maps attack surface to
defensive surface).

Status key: **D** = this bypass actively defeats or evades this
detection. **M** = this detection would miss the bypass (bypass doesn't
touch the surface being watched). **H** = would hit if armed (see note).

### 4.1  Primary attack chain

| Stage | Cheat class | Mechanism | EAC detection that **would catch** | EAC detection that **would miss** |
|---|---|---|---|---|
| Preparation | OS-posture modification | PS scripts flip `hypervisorlaunchtype off`, `EnableVirtualizationBasedSecurity=0`, `HypervisorEnforcedCodeIntegrity\Enabled=0`, `VulnerableDriverBlocklistEnable=0` at pre-boot | **H** if EAC queries `Win32_DeviceGuard` at runtime and refuses to attach on a kernel where `VirtualizationBasedSecurityStatus=0`: the registry/BCD state is visible to any admin reader via WMI. Also **H** via `NtQuerySystemInformation(SystemCodeIntegrityInformation)` — reports `CodeIntegrityOptions & 0x20 (ENABLED)`, `0x400 (HVCI_ENABLED)` as false. | Nothing catches the *action* of flipping these; the scripts run before the game exists and leave no run-time artifact beyond the registry/BCD state itself. |
| Driver load | BYOVD (Bring-Your-Own-Vulnerable-Driver), classic Intel Nal | `kdmapper.exe` writes `iqvw64e.sys` to `%TEMP%\<random>`, `RegCreateKeyW` service entry under `HKLM\System\CurrentControlSet\Services\<random>`, `NtLoadDriver` with `SE_LOAD_DRIVER_NAME` privilege | **H** if the Microsoft vulnerable-driver blocklist (`CI\Config\VulnerableDriverBlocklistEnable=1`) is enforced — the Intel 1.03.0.7 hash **is** on Microsoft's list. **H** via `PsSetLoadImageNotifyRoutineEx` observing a kernel-image load with `iqvw64e.sys` or any 2013-signed Intel driver name. **H** via HVCI refusing to load the driver because its code pages fail CI. | The preparation phase has **already disabled all three** (blocklist off, HVCI off, VBS off). Without those three, there is no kernel-side OS objection to loading a WHQL-signed 2013 Intel driver. **D** |
| Trace clean (driver load) | PiDDBCacheTable / g_KernelHashBucketList / MmUnloadedDrivers / WdFilter RuntimeDrivers scrub | kdmapper walks `nt!PiDDBCacheTable` (RtlAvlTable keyed by driver hash+timestamp), deletes the entry for `iqvw64e.sys`; walks `ci!g_KernelHashBucketList`, unlinks hash entries; zeroes a trailing `MmUnloadedDrivers` slot; walks `WdFilter!RuntimeDrivers` and removes the entry via `MpFreeDriverInfoEx` | **H** if EAC snapshots `PiDDBCacheTable` early (before kdmapper arrives) and diffs on re-scan — and if EAC verifies `MmUnloadedDrivers` via an independent counter. **H** if EAC walks `PsLoadedModuleList` independently of these lists. | kdmapper is designed around exactly these artifacts; it also finds and locks `g_HashCacheLock` so EAC enumerating the list under lock does not see a half-removed entry. **D** against post-hoc inspection. |
| Payload driver | Manually-mapped unsigned kernel driver | kdmapper allocates `NonPagedPool` (or `MmAllocateIndependentPagesEx` on 24H2+), copies `kdrv.sys` (4 096 B), fixes imports against `ntoskrnl`, sets section protections, calls `DriverEntry` — resulting driver is **not in `PsLoadedModuleList`** because kdmapper does not call `IoCreateDriver` for it (kdrv.sys *itself* calls `IoCreateDriver` to register its own name — see string `IoCreateDriver`) | **H** via `MmGetSystemRoutineAddress`/call-site snapshots: EAC can enumerate all DRIVER_OBJECTs under `\Driver\` and will find `\Driver\Hd2Mem3`. **H** via `ObRegisterCallbacks` on process-handle opens that bypass user-mode filtering. **H** via SSDT/dispatch checks on devices that didn't exist at last boot. | If EAC only trusts `PsLoadedModuleList`, it sees nothing — the module has no entry. If EAC does not walk `\Driver` object directory by name, the symbolic `\Device\Hd2Mem3` and `\DosDevices\Hd2Mem3` names don't ring a bell. **D** against purely-ldr-list defenses. |
| Memory R/W | Kernel-assisted process R/W via `MmCopyVirtualMemory` + `KeStackAttachProcess` | user-mode `hd2mem.exe` → `DeviceIoControl(\\.\Hd2Mem3, 0x80002008/0x8000200C/0x80002004)` → kdrv.sys resolves `PsLookupProcessByProcessId(PID)` → attaches via `KeStackAttachProcess` → calls `MmCopyVirtualMemory` with `PreviousMode=UserMode(1)` | **H** if EAC hooks `MmCopyVirtualMemory` directly (uncommon but possible). **H** if EAC registers `ObRegisterCallbacks` pre-operation on PROCESS object type and refuses foreign handle opens to the game — `kdrv.sys` does not open a handle to the game at all, so that classic hook is nuked; however EAC can still watch for `KeStackAttachProcess` to the game EPROCESS by instrumenting it via a kernel-mode hook, which would hit. **H** if EAC walks the target game's VAD tree and compares against `MiGetPteAddress`-derived expected state (detects foreign allocations from IOCTL `0x80002004`). | `OpenProcess`, `ReadProcessMemory`, `NtReadVirtualMemory`, handle-stripping callbacks, debug-port checks, `DbgUiRemoteBreakin` tripwires, user-mode API hooks on `ntdll` syscall gates — **all of these miss**: `hd2mem.exe` never calls any of them. The only process APIs it touches on the game are via the toolhelp32 snapshot to find the PID. **D** against the common user-mode anti-debug/anti-RPM surface. |
| Memory R/W (continued) | — | — | — | Also missed by: `PsSetCreateProcessNotifyRoutineEx` signal watchers on `OpenProcess`, since no `OpenProcess` fires. |
| Discovery of target | PID lookup | `CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS)` → `Process32First/Next` loop in `hd2mem.exe` matching `helldivers2.exe` / `start_protected_game.exe` | **H** if EAC subscribes `PsSetCreateProcessNotifyRoutineEx` and flags any process that touched the toolhelp snapshot + opened `\\.\Hd2Mem3` within a short window (behaviour-based fingerprint). | No handles opened on the game process at all; VirtualQueryEx/ReadProcessMemory never fire. |
| Trace clean (post) | Driver blob shredding | After `DriverEntry` succeeds, kdmapper opens the on-disk `iqvw64e.sys` and overwrites it with random data before `NtUnloadDriver` (strings `Error opening driver file to dump random data inside the disk`, `Vul driver data destroyed before unlink`) | **M** — this is file-system hygiene, not run-time behaviour; EAC's live telemetry wouldn't change. **H** only in retrospective forensic analysis. | Nothing live catches this. |
| Operation lifecycle | Single-launch-per-boot | PowerShell holds `Global\Hd2MemoryLauncher` mutex, atomic per-boot reservation file keyed on `LastBootUpTime` SHA-256 under `%LOCALAPPDATA%\Hd2Memory\launch-<hex>.json` | **M** — this is attack-side reliability, not stealth. The mutex & reservation file are the *reason* to reboot before trying again, not a detection defeat. | — |

### 4.2  What the POC **doesn't** do (and therefore what it's **vulnerable to**)

- No **module-signing bypass for user mode**: `hd2mem.exe` is unsigned
  and runs plainly. EAC's user-mode scan of loaded modules in the game
  process would find nothing, because this cheat is not injected — but
  an EAC *system scanner* enumerating admin-owned user processes (seen
  in the Fortnite EAC analysis at `04_DMA_HWID_and_Hardware_Telemetry.md`
  via WMI telemetry) would see `hd2mem.exe` running.
- No **anti-debug / anti-VM** on the user side. `hd2mem.exe` runs happily
  in a VM (UC-thread discussion in `read.txt` even warns the OP against
  using a VM — because it would be *detected*, not because the tool
  would fail).
- No **I/O obfuscation**: the IOCTL codes are plain
  `CTL_CODE(0x8000, 0x801..0x804, METHOD_BUFFERED, FILE_ANY_ACCESS)`; an
  EAC kernel mini-filter inspecting `IRP_MJ_DEVICE_CONTROL` traffic
  toward `\Device\Hd2Mem3` would see them in cleartext.
- No **integrity check on itself at runtime**: `hd2mem.exe` only SHA-256s
  itself from the PowerShell broker before launch; once running, nothing
  prevents a patched copy from drifting. (This is user-side hardening,
  not an EAC concern.)

### 4.3  Classification summary

| Cheat archetype | This POC matches? | Notes |
|---|---|---|
| **Internal injected cheat** | No | Does not inject into game process; no DLL, no code lives in game address space. |
| **External RPM/WPM via usermode syscalls** | No | No `Read/WriteProcessMemory` or `Nt*VirtualMemory` ever called from user mode. |
| **Kernel BYOVD + mapped driver** | **Yes, textbook** | `iqvw64e.sys` 1.03.0.7 → kdmapper → `kdrv.sys` (`\Device\Hd2Mem3`) → `MmCopyVirtualMemory`. |
| **DMA hardware (PCIe FPGA)** | No | Software-only. No hardware dependency. |
| **Hypervisor cheat (Type-1)** | No | The POC *disables* the hypervisor; it does not install one. |
| **Debugger / kernel-mode debugger** | No | — |
| **Fault-injected / speculative-execution** | No | — |
| **Browser / Scaleform / Lua / mod-engine** | No (this kit) | `YOBALoader` (companion tool mentioned in `read.txt` but not shipped in this zip) handles the Lua/mod layer; `hd2mem` is only the R/W primitive. |

The POC's entire value proposition is "give me game process R/W without
EAC's ObRegisterCallbacks / OpenProcess hooks ever firing, by living
below them in a mapped driver, at the cost of making the user run with
VBS/HVCI/blocklist off for the whole session."

---

## 5  Byte-verified vs inferred

**Byte-verified in this gap (raw PE bytes / disasm / string extraction
/ ZIP metadata):**

- All file sizes and SHA-256s (from `hashlib.sha256`).
- All PE structural fields (via pefile).
- The embedded-PE identification (iqvw64e.sys / kdrv.sys / kdmapper.exe)
  — by VS_VERSION_INFO strings, PDB path, driver-subsystem imports, and
  for kdmapper by its unique banner strings.
- `kdrv.sys` IOCTL codes (`0x80002004/8/0C/10`), the fact that READ and
  WRITE both route through `MmCopyVirtualMemory` with
  `PreviousMode=UserMode`, and the 8-KiB-per-call hard cap — from
  disassembling the dispatcher at VA `0x140001030` with capstone.
- `kdrv.sys` creates `\Device\Hd2Mem3` and resolves `MmCopyVirtualMemory`
  dynamically — from UTF-16 strings in its `.rdata`.
- `hd2mem.exe` builds `"%s\kdmapper.exe" "%s\kdrv.sys"` and
  `CreateProcessW`'s it with inherited stdio — from .rdata string at
  VA `0x140053ed8` and its single xref at VA `0x14000160a` to
  `swprintf`+`CreateProcessW` setup.
- `hd2mem.exe` SHA-256 is referenced as a hard-coded gate in three
  places: `SHA256SUMS.txt`, `Memory-Console.ps1`, and `Pipe-Broker.ps1`.
- All PowerShell behaviour described in §3 — from `Read` of the scripts.
- The `read.txt` metadata (SHA-256s, uploader, dates, thread URL).

**Inferred (not byte-verified here):**

- **Intel iQVW64.SYS 1.03.0.7 is on Microsoft's recommended vulnerable
  driver blocklist** — this is an external claim about Microsoft's
  blocklist, not provable from this corpus; the POC's own preparation
  script treating the blocklist as something to disable is the only
  in-corpus evidence that it believes this is true. The strings `[-]
  Your vulnerable driver list is enabled and have blocked the driver
  loading…` and `[-] Set 'VulnerableDriverBlocklistEnable' as dword to 0`
  inside `hd2mem.exe/kdmapper.exe` are kdmapper's own acknowledgement
  that Microsoft's blocklist is the primary load-path obstacle.
- **The attribution to `TheCruZ/kdmapper`** — strings match the public
  tree closely but this gap did not diff against the public source; the
  identification is by banner-string fingerprint.
- **The specific EAC detection capabilities enumerated in §4** are
  described as "would catch if armed" because EAC's own behaviour on
  Helldivers 2 build 26568081 was not re-reversed in this gap; the
  mapping leans on EAC's documented general behaviour (echoed in the
  sibling Fortnite-EAC analysis that lives under the same project tree)
  and on well-known Windows kernel-mode detection techniques. The claim
  is: "this bypass raises the bar for *these specific detection
  surfaces* and lowers it for *these others*." Concrete pass/fail versus
  Helldivers 2 EAC build 26568081 is out of scope here.
- **`read.txt`'s claim that "it will be patched in a few days / mass-ban
  wave coming"** (post #4 by secretlay3r) is community commentary, not
  evidence of anything verifiable from this corpus.

---

## 6  Follow-ups this gap opened

1. **Diff `kdmapper.exe` (SHA-256 `e880a551…4747`) against public
   `TheCruZ/kdmapper` releases** to fix the exact fork/version.
2. **Verify `iqvw64e.sys` SHA-256 `bbe08f20…5d1f` against Microsoft's
   vulnerable-driver blocklist publication** (external resource — not
   something this corpus proves).
3. **Cross-reference `kdrv.sys` IOCTLs (`0x80002004/8/0C/10`) against
   any string table inside EasyAntiCheat.sys** for Helldivers 2 — if EAC
   has these codes hard-coded in a known-bad list, the "stealth" is
   paper-thin. (Sibling corpus
   `...\eac-eos-fortnite-analysis-main\samples\04_Cached_Runtime_Module_prod-fn\`
   has the EAC blob to grep.)
4. **Look for `\Device\Hd2Mem3` and `\Driver\Hd2Mem3` strings in the EAC
   kernel driver** for the same reason.
5. **Measure the per-boot-reservation guard**: would help understand
   whether a crashed session is actually recoverable without reboot or
   if the design makes mass bans more likely (one "last session", no
   retry).
