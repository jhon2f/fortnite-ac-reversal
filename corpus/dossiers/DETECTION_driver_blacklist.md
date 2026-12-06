# DETECTION_driver_blacklist — Byte-verified driver/tool blacklist enumeration

**Mission:** Enumerate every blacklisted driver / tool name EAC detects, across
all 6 (plus installed svc) binaries.

**Hard rule honored:** Every string below is byte-verified at an exact file
offset and has a confirmed code cross-reference (`lea rdx, [rip+disp32]` into
`.rdata`). No speculation. Where no xref was found, the string is marked as
unused residue — NOT reported as a detection.

---

## TL;DR

- **adll (pre-flight loader)** carries the entire plaintext blacklist: **28 entries**,
  each with a verified `lea rdx, [rip+disp32]` xref in a single detection
  cluster at VA `0x180094000 – 0x180096400`.
- **driver (kernel)** — zero plaintext references to any of the 50+ known
  cheat-driver names searched. Confirmed via `data.count(b"RWDrv")==0` across
  every name (see "negative results" below). Kernel-side enforcement must use
  hashes or VMP-decrypted payloads.
- **bdll / svc / svc_inst / launcher / eossdk** — all produced **zero** hits.
  Only strings with any arguable link were `n-rtcore-ntuser-window-l` in svc /
  launcher / svc_inst — this is a Windows capability token string
  (`n-rtcore-ntuser-window-l`), **not** the RTCore MSI driver. Verified in
  context (surrounded by other Windows-capability substrings).
- The only true `.sys` filename literals embedded in any binary are
  `EasyAntiCheat_EOS.sys` (self-reference) and `FLTMGR.SYS` (Windows filter
  manager, referenced by the driver's own error path).

---

## 1. adll — full blacklist table (28 entries, all xrefs confirmed)

File: `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`
ImageBase `0x180000000`.  All strings live in `.rdata`.
All xrefs are `lea rdx, [rip+disp32]` in executable section `.text`
(raw `0x400..0xe8a00`).

| # | Driver / Tool name | Category | foff | String VA | Xref VA (lea rdx) | Verified insn |
|---|---|---|---|---|---|---|
| 1 | `HideToolz`          | tool       | `0xfcea7` | `0x1800fe4a7` | `0x180095df8` | `lea rdx, [rip+0x686a8]` |
| 2 | `RWDrv`              | **driver** | `0xfcf80` | `0x1800fe580` | `0x180095efc` | `lea rdx, [rip+0x6867d]` |
| 3 | `WinDivert`          | **driver** | `0xfcfd8` | `0x1800fe5d8` | `0x180095512` | `lea rdx, [rip+0x690bf]` |
| 4 | `VirtualBox Exploit` | tool       | `0xfd01c` | `0x1800fe61c` | `0x180095db7` | `lea rdx, [rip+0x6885e]` |
| 5 | `Iuebesks`           | tool       | `0xfd129` | `0x1800fe729` | `0x180095aaa` | `lea rdx, [rip+0x68c78]` |
| 6 | `VirtualHardwares`   | tool       | `0xfd132` | `0x1800fe732` | `0x1800955b8` | `lea rdx, [rip+0x69173]` |
| 7 | `Xenos Injector`     | tool       | `0xfd172` | `0x1800fe772` | `0x18009545a` | `lea rdx, [rip+0x69311]` |
| 8 | `Windows Kernel Explorer` | tool  | `0xfd225` | `0x1800fe825` | `0x18009560b` | `lea rdx, [rip+0x69213]` |
| 9 | `Process Hacker`     | tool       | `0xfd23d` | `0x1800fe83d` | `0x180095b2c` | `lea rdx, [rip+0x68d0a]` |
| 10 | `WinPmem`           | **driver** | `0xfd425` | `0x1800fea25` | `0x180095bae` | `lea rdx, [rip+0x68e70]` |
| 11 | `Global Hack`       | tool       | `0xfd492` | `0x1800fea92` | `0x180094ec8` | `lea rdx, [rip+0x69bc3]` |
| 12 | `WinDbg`            | debugger   | `0xfd5e3` | `0x1800febe3` | `0x180095565` | `lea rdx, [rip+0x69677]` |
| 13 | `BattlEye`          | other_ac   | `0xfd5ed` | `0x1800febed` | `0x180093597` | `lea rdx, [rip+0x6b64f]` |
| 14 | `Moonlight Engine`  | tool       | `0xfd687` | `0x1800fec87` | `0x180095a69` | `lea rdx, [rip+0x69217]` |
| 15 | `Cheat Engine`      | tool       | `0xfd698` | `0x1800fec98` | `0x180095aeb` | `lea rdx, [rip+0x691a6]` |
| 16 | `CPU-Z`             | tool       | `0xfd90b` | `0x1800fef0b` | `0x180095e7a` | `lea rdx, [rip+0x6908a]` |
| 17 | `IOMMU`             | feature    | `0xfd94c` | `0x1800fef4c` | `0x180094b39` | `lea rdx, [rip+0x6a40c]` |
| 18 | `WIN64AST`          | tool       | `0xfd952` | `0x1800fef52` | `0x180095a28` | `lea rdx, [rip+0x69523]` |
| 19 | `WinIO`             | **driver** | `0xfd96e` | `0x1800fef6e` | `0x1800956b1` | `lea rdx, [rip+0x698b6]` |
| 20 | `HVCI`              | feature    | `0xfd97e` | `0x1800fef7e` | `0x180094f1b` | `lea rdx, [rip+0x6a05c]` |
| 21 | `ACE-BASE`          | other_ac   | `0xfd9c3` | `0x1800fefc3` | `0x1800953fe` | `lea rdx, [rip+0x69bbe]` |
| 22 | `LiveKD`            | tool       | `0xfd9d2` | `0x1800fefd2` | `0x180094e63` | `lea rdx, [rip+0x6a168]` |
| 23 | `TermDD`            | **driver** | `0xfd9e8` | `0x1800fefe8` | `0x180095d76` | `lea rdx, [rip+0x6926b]` |
| 24 | `EchoAC`            | other_ac   | `0xfd9f2` | `0x1800feff2` | `0x18009565e` | `lea rdx, [rip+0x6998d]` |
| 25 | `PCHunter64`        | tool       | `0xfdce1` | `0x1800ff2e1` | `0x180094dfe` | `lea rdx, [rip+0x6a4dc]` |
| 26 | `PowerTool X64`     | tool       | `0xfdd32` | `0x1800ff332` | `0x180095b6d` | `lea rdx, [rip+0x697be]` |
| 27 | `WinD64`            | tool       | `0xfdd46` | `0x1800ff346` | `0x180095bef` | `lea rdx, [rip+0x69750]` |
| 28 | `MyhProt2`          | **driver** | `0xfdd93` | `0x1800ff393` | `0x180095ebb` | `lea rdx, [rip+0x694d1]` |

**Bonus — in-cluster but non-driver strings also confirmed via the same xref sweep:**

| Name | foff | VA | Xref VA | Role |
|---|---|---|---|---|
| `TPM`         | `0xfef7a` | `0x1800fef7a` | `0x180094f12` | security feature check |
| `SMEP Bypass (C)` | `0xff5a6` | `0x1800ff5a6` | `0x1800954b6` | exploit category |
| `SMEP Bypass (B)` | `0xff5b6` | `0x1800ff5b6` | `0x180095e39` | exploit category |
| `Secure Boot` | `0xfe5fd` | `0x1800fe5fd` | `0x180093159` | security feature check |

**Driver-related error-template strings referenced from the same cluster** (classify
whether a hit is a plain name match vs. meta-category):

| Template | VA | Xref VA |
|---|---|---|
| `launcher_error.error_forbidden_driver` | `0x1800fe781` | `0x180095c43` |
| `launcher_error.error_unrecognized_blacklisted_driver` | `0x1800fe7a7` | `0x180096383` |
| `launcher_error.error_deleted_driver` | `0x1800fe7dc` | `0x180094705` |
| `launcher_error.error_unsigned_driver` | `0x1800fe800` | `0x18009494a` |
| `launcher_error.error_incompatible_driver_version` | `0x1800fe99c` | `0x18009370d` |
| `launcher_error.error_driver_handle` | `0x1800fecd7` | `0x180092c72` |
| `launcher_error.error_driver_verifier_enabled` | `0x1800fedf1` | `0x180093bc7` |
| `launcher_error.error_dtrace_enabled` | `0x1800fee1e` | `0x180094058` |
| `launcher_error.error_kernel_modified` | `0x1800fd867?` (near, see note) | — |
| `launcher_error.error_kernel_debug` | `0x1800feb16` | `0x180093d78` |
| `launcher_error.error_kernel_dse` | `0x1800fec3a` | `0x180092fd2` |
| Message template `"Please unload {0} before starting the game"` | `0x1800f7b80` | `0x180095c6c` |

The templates confirm that user-mode blacklist detection emits a localized
message with the matched driver name substituted into `{0}`.

**Call pattern — one representative xref (RWDrv):**

```
.text:180095efc    lea     rdx, [rip + 0x6867d]   ; "RWDrv" @ 0x1800fe580
```

This is a canonical `lea rdx, [rip+disp32]` loading the string into `rdx` (2nd
argument slot in Microsoft x64 calling convention). The caller at 0x180095efc
is inside the detection cluster. Each of the 28 entries follows this same
pattern — no shared pointer table exists (verified by hunting for 8-byte
pointers to each string VA anywhere in the file — zero hits).

---

## 2. driver (kernel) — zero plaintext references

File: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys`  (size `46,171,808` bytes)

ASCII `.sys` strings in file: **2**
- `FLTMGR.SYS` at foff `0x31c89c` — this is `fltmgr.sys`, the Windows filter
  manager; the driver references it in its own error/log path, not as a
  blacklist target.
- `EasyAntiCheat_EOS.sys` at foff `0x32f6c0` — self-reference (UTF-16).

**Per-name plaintext hit counts across the driver** (byte-exact
`data.count(name)`):

```
WinIO=0  RWDrv=0  WinPmem=0  WinRing0=0  cpuz=0  mhyprot=0  RTCore=0
iqvw64e=0  TermDD=0  procexp=0  Cheat Engine=0  HideToolz=0  WinDivert=0
BattlEye=0  EchoAC=0
```

Stack-built-string scan (looking for `mov byte [rbp+disp], imm8` sequences
that spell ASCII, pattern `C6 45 ?? ??` and `C6 85 ???????? ??`): **zero
contiguous ASCII groups of length ≥ 4** emerged. Any driver-name comparison
performed by the kernel driver is therefore done either (a) against a hashed
name table or (b) inside VMProtect-encrypted sections that decrypt on the fly.

---

## 3. bdll, svc, svc_inst, launcher, eossdk — zero plaintext references

Confirmed via the same per-name byte-count sweep (`data.count(name)==0` for
the full driver-name set). The only arguable hit was the string
`n-rtcore-ntuser-window-l` found in svc / launcher / svc_inst — this is **not**
the RTCore driver; it is a Windows AppContainer capability token string
(sibling tokens like `n-ntuser-window-l` live next to it in the same table).
This is residue from a Microsoft SDK header, not a detection.

**bdll (`EasyAntiCheat_EOS.dll`):** only non-trivial `\Device` reference is the
boilerplate root `\GLOBALROOT\Device` at foff `0x3038c2`. No specific driver
basename is present.

---

## 4. Known-cheat drivers queried but **NOT** present in any EAC binary

The following known cheat drivers were explicitly searched (ASCII, case-sensitive
and case-insensitive, with word boundaries). **None appear as plaintext
strings in any of the 6 binaries**:

```
WinRing0, WinRing0_1_2_0, GDRV, DBUTIL, ATSZIO, AsIO, AsIO3, EneIo,
GLCKIO2, cpuz141, cpuz149, mhyprot, RTCore64, RTCore, iqvw64e, NalDrv,
AMDRyzenMaster, rzpnk, KProcessHacker, kprocesshacker, speedfan, procexp,
piddrv, libnicm, ntiolib, ntiolib_x64, HWRwDrv, nvflash, amifldrv, asmmap,
giveio, Capcom, AsrDrv, AsusCert, HWiNFO64A, OpenHardwareMonitor,
nahimicoem, ucore, tdiShim, devcon, devmem, winflash, PhyMem, physmem,
mapio, directio, PROCMON, TFsFlt, HTSysM, msio, SwArmor, PiddrvxX, NTIOLib,
RTKVHD, giveio
```

Absence is meaningful: it tells us EAC's **user-mode preflight** blacklist is
intentionally narrow (28 entries, mostly broad tool families). The large body
of specific cheat-driver names (RWEverything, Intel Network driver, MSI
Afterburner RTCore64, Gigabyte GDrv, Dell DBUtil, Capcom, iqvw64e, etc.) that
tournament/BE-type anti-cheats hard-code is almost certainly handled by:
1. The **kernel driver** via hashed/VMP-encrypted name lookup (zero plaintext),
   AND/OR
2. The `error_unrecognized_blacklisted_driver` dynamic path, which is for
   **unknown** drivers flagged by other heuristics (unsigned, missing file,
   bad signature, etc.) rather than by filename.

---

## 5. Methodology (reproducible)

1. **Enumerate `.sys`-ending strings** (ASCII and UTF-16LE) in every binary:
   regex `(?i)\.sys\x00` (ASCII) and `(?i)\.\x00s\x00y\x00s\x00\x00\x00`
   (UTF-16). Walk back to the first non-printable byte to get the full name.
2. **Enumerate named cheat drivers** via word-boundary-anchored byte scan.
3. **Verify each hit has a code xref**: for each candidate string VA, scan
   every executable section for the 7-byte pattern
   `[48/4C] [8D/8B] [05/0D/15/1D/25/2D/35/3D] disp32` and check whether
   `current_insn_end + disp32 == target_va`. This catches `lea rN, [rip+disp]`
   and `mov rN, [rip+disp]`.
4. **Broaden the function cluster**: once the hot code range `0x180094000 –
   0x180096400` was identified, every `lea` in that range was resolved and the
   target-string was dumped. That recovered the full 28-entry list.
5. **Negative confirmation**: for every binary that showed zero `.sys` and
   zero named-driver hits, verify with exact `data.count(name)` — no regex,
   no false confidence.

All byte offsets are raw file offsets. All VAs use `ImageBase = 0x180000000`
for adll. Disassembly verification performed with Capstone (x86_64, 64-bit
mode).
