# EAC Usermode Stub — Preservation Record

**Gap:** G001 (CRITICAL, 0.5h)
**Date:** 2026-12-05
**Status:** CLOSED — byte-verified preservation + script port

## 1. Why this exists

`C:\Windows\System32\eac_usermode_*.dll` is the Fortnite EAC usermode shim.
The filename rotates per-install (random 11–15 digit suffix), so the
specific file on disk is unstable: an EAC reinstall, service restart, or
title update rewrites the suffix. Every prior analysis artifact that
references the live `System32` path (dllmain disasm, trampoline catalog,
`.rdata` API reconstruction) silently breaks the moment the suffix flips.

This dossier preserves ONE concrete copy, records its SHA-256, and
re-anchors the four decoder scripts to the preserved copy instead of the
rotating live file. From here on every script in `extract/eac_usermode/`
is reproducible without racing the rotation.

## 2. Original on-disk stub (as of 2026-12-05)

| Field       | Value                                                               |
|-------------|---------------------------------------------------------------------|
| Filename    | `eac_usermode_167843594496242.dll`                                  |
| Live path   | `C:\Windows\System32\eac_usermode_167843594496242.dll`              |
| Size        | 21432 bytes                                                         |
| SHA-256     | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`  |
| mtime       | 2026-12-05 04:03                                                    |

Enumeration at preservation time — five stubs co-existed in `System32`:

```
eac_usermode_167843594496242.dll   <-- picked (first listed)
eac_usermode_2969293106727.dll
eac_usermode_359545614811.dll
eac_usermode_458736112379.dll
eac_usermode_485212454814.dll
```

Multiple co-resident stubs are a known EAC pattern: the service drops a
fresh suffix on each install/update and does not always garbage-collect
the predecessors. Only the one picked here is hashed and preserved; the
others are left in place for anyone who wants to diff them later.

## 3. Preserved copy

| Field       | Value                                                               |
|-------------|---------------------------------------------------------------------|
| Path        | `C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll`       |
| SHA-256     | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112`  |

**Hash parity verified** via `certutil -hashfile ... SHA256` on both
paths — identical, byte-for-byte copy.

## 4. Ported decoder scripts

All four scripts previously lived in the volatile scratchpad at
`C:\Users\user\AppData\Local\Temp\claude\cee244da0e0ff925\62f32574-2cfe-475e-8ed3-aed366f2af10\scratchpad\`.
Each had a hard-coded `STUB = r"..."` pointing at a rotating `System32`
filename (`eac_usermode_1038365159631.dll` for three, and the current
`eac_usermode_167843594496242.dll` for the trampoline disassembler) —
both of which will evaporate on the next EAC rotation.

Ported into the repo under `C:\Users\user\Downloads\eac\extract\eac_usermode\`,
with `STUB` rewritten to the preserved copy:

| Script                               | Path                                                                                        | Purpose                                                                                   |
|--------------------------------------|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| `decode_eac_usermode_full.py`        | `C:\Users\user\Downloads\eac\extract\eac_usermode\decode_eac_usermode_full.py`             | Full-text disasm + stack-string decoder: walks `.pdata`, groups `movabs imm64` per fn, decodes to ASCII and classifies DLL / device-path / API fragments. |
| `dump_eac_stub_dllmain.py`           | `C:\Users\user\Downloads\eac\extract\eac_usermode\dump_eac_stub_dllmain.py`                | Disassembles DllMain at `0x180001b28..0x180001e19` and the paired resolver at `0x180001e19..0x18000206d`, reconstructs the stack image from every `mov [rsp+N], imm`. |
| `extract_stub_rdata_apis.py`         | `C:\Users\user\Downloads\eac\extract\eac_usermode\extract_stub_rdata_apis.py`              | Resolves the rip-relative `xmmword` loads in DllMain and the ntdll-side resolver, concatenates with the `movabs` tails, yields the full API name strings. |
| `disasm_8_trampolines.py`            | `C:\Users\user\Downloads\eac\extract\eac_usermode\disasm_8_trampolines.py`                 | Line-by-line Capstone disasm of the 8 Nt*VirtualMemory hook trampolines at `0x1800020e3..0x180002902`. |

Every `STUB` string in all four files now reads:
```python
STUB = r"C:\Users\user\Downloads\eac\binaries\eac_usermode_stub.dll"
```

## 5. Byte-level verification of the port

Ran `disasm_8_trampolines.py` against the preserved copy. Output begins
with the expected prologue for the `NtAllocateVirtualMemory` trampoline:

```
==  NtAllocateVirtualMemory  trampoline @ 0x1800020e3..0x180002207  (len 292)
  0x1800020e3  push     r15
  0x1800020e5  push     r14
  0x1800020e7  push     r13
  0x1800020e9  push     r12
  0x1800020eb  push     rsi
  0x1800020ec  push     rdi
  0x1800020ed  push     rbp
  0x1800020ee  push     rbx
  0x1800020ef  sub      rsp, 0x58
  ...
  0x1800020ff  lock inc dword ptr [rip + 0x1f66]   # arm "we are inside the hook" flag
  ...
  0x18000212f  call     0x180001659                 # pre-call check into resolver
```

The classical x64 callee-save prologue + `sub rsp, 0x58` shadow-space
reserve + the `lock inc` on a `.rdata`-adjacent flag matches the shape
documented in `EAC_USERMODE_STUB_ANALYSIS.md` — the port decoded the
same bytes the original scratchpad script did, from the preserved copy.

## 6. Reproduce

```bash
cd C:\Users\user\Downloads\eac\extract\eac_usermode
python disasm_8_trampolines.py
python decode_eac_usermode_full.py
python dump_eac_stub_dllmain.py
python extract_stub_rdata_apis.py
```

Each script is self-contained: `pefile` + `capstone` + the preserved
stub. No external toolchain state, no rotation-sensitive paths, no
assumption that the live `System32` stub still exists.

## 7. What is NOT in scope for G001

- Re-running the four scripts and capturing their full output as new
  dossier markdown — tracked by downstream gaps.
- Diffing the five co-resident `System32` stubs to see whether EAC
  rotates _content_ or only the suffix — a worthwhile follow-up but not
  part of this preservation gap.
- Hashing the other four stubs. Only the picked copy is hashed here;
  parity across stubs is not claimed.
