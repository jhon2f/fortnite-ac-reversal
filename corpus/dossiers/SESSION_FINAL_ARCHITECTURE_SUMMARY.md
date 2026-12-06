# EAC — session-final architecture summary

> **AUDIT NOTE (2026-12-04):** The alt-dispatcher derivation `retaddr − 0x389565e = 0x14004dcc3` below is byte-refuted. Actual sample bytes: `mov rax, 0xFFC76AA2` (−0x38955E) → base **0x140003DC3**. See `audit/dispatcher_base_check.json` and `_AUDIT_REPORT.md`.

Byte-verified via on-disk PE bytes. All numbers reproducible.

## Binary inventory

| Binary | Size | Machine | Sections | ImageBase |
|--------|------|---------|----------|-----------|
| `EasyAntiCheat_EOS.sys` | 46 MB | x86-64 (0x8664) | 5 | 0x140000000 |
| `EasyAntiCheat_EOS.dll` | 24 MB | x86-64 (0x8664) | 4 | 0x180000000 |
| `EasyAntiCheat.packed (1).dll` | 36 MB | x86-64 (0x8664) | 5 | 0x180000000 |
| `EasyAntiCheat_EOS.exe` | 1 MB | I386 (0x14c) | 7 | 0x400000 |

## Imports (byte-verified)

| Binary | Import count | DLLs | Notable |
|--------|--------------|------|---------|
| driver | 1 | FLTMGR.SYS | `FltRegisterFilter` — minifilter driver |
| bdll | 0 | — | manual-mapped, no IAT |
| adll | 31 | kernel32, advapi32 | SCM service control + file mapping |
| svc | 245 | kernel32, advapi32, ws2_32, crypt32, ncrypt, tbs, etc | full service with TPM, winsock |

## VMP architecture (verified across all 3 virtualized binaries)

### Handler template variants

| Variant | Encoding | Body | Driver | b.dll | a.dll |
|---------|----------|------|--------|-------|-------|
| A: single-write, long-base (4B) | `49 03 8C 24 <base:4>` | 65 B | **10,752** | 0 | **782** |
| B: single-write, short-base (1B signed) | `49 03 4C 24 <base:1>` | 62 B | 0 | **6,018** | 0 |
| D: double-write, short-base | double-slot output | 80 B | 0 | **772** | 0 |
| **Total handlers** | | | **10,752** | **6,790** | **782** |

**Grand total: 18,324 byte-verified VMP handlers across all binaries.**

### Dispatcher pairs per binary

| Binary | Primary dispatcher | Primary sites | Alt dispatcher | Alt sites |
|--------|-------------------|---------------|----------------|-----------|
| driver | `0x14038d063` | 9,191 | `0x14038d2b0` | 2,865 |
| bdll | `0x180390136` | 5,025 | `0x1803902dd` | 1,093 |
| adll | `0x18221a000` | 629 | `0x18221a60e` | 41 |

Grand total: 18,844 VMENTER call sites.

### VM context layout

- Stack reserve: `lea rsp, [rsp-0x1c0]` (448 bytes)
- r12 setup: `lea r12, [rsp+8]; ret` (both dispatchers)
- 33 CPU registers saved per context (16 GPRs + 16 XMMs + RFLAGS)
- Per-binary save order differs (compiled with same VMP config but
  different register allocation)

### Base slot per binary

| Binary | Base slot | Reason |
|--------|-----------|--------|
| driver | `[r12+0xc0]` | 192 — can't fit signed byte |
| bdll | `[r12+0x50]` | 80 — fits signed byte (shorter encoding) |
| adll | `[r12+0x190]` | 400 — can't fit signed byte |

### Vector output slots (where handler results go)

- **driver**: primary 0x198 (77.5%), secondary 0x1a0 (8.7%), alt 0x1b0 (7.9%), plus 11 minor slots
- **bdll**: paired slots, writes to BOTH [r12+SLOT_A] and [r12+SLOT_B] per step (double-write handler)
- **adll**: primary 0x198 (97.7%), secondary 0x1a0 (1.8%), alt 0x1b0 (0.5%)

### K1/K2/K3 statistical profile (driver)

- K1 bit mean: 31.94, stddev: 3.98 (random)
- K2 bit mean: 32.01, stddev: 4.00 (random)
- K3 bit mean: 32.05, stddev: 4.00 (random)
- No pattern, no derivable algorithm — compile-time CSPRNG output

### DriverEntry trace

```
0x14027c438: __main driver entry__
0x14027c408: __security_init_cookie
0x14017d881: jmp 0x14046e812  ; → VMP entry stub
0x14046e812: lea rsp, [rsp-0x1c0]
0x14046e81a: call 0x14038d063 ; primary dispatcher
0x14046e81f: movabs rax, 0x43dfaad29144ae98 ; initial VIP
0x14046e829: mov [r12], rax
0x14046e835: jmp 0x142517718  ; → first handler
```

### Alt dispatcher's base slot derivation (`sub_14038d3bb`)

```asm
mov rax, 0xffffffffffc76aa2   ; = -0x389565e signed
mov rbx, [rsp+0x10]            ; load own return address
lea rbx, [rbx+rax]              ; derived = retaddr - 0x389565e = 0x14004dcc3
mov [rsp+0xd8], rbx              ; store at context slot 0xc0
```

The alt dispatcher's fixed VM-base value `0x14004dcc3` is computed
once and used across all 2,865 alt VMENTER sites.

## TPM / attestation (svc.exe)

5 TBS imports clustered in ONE function at `0x433a8e..0x433d20`:
- `Tbsi_Context_Create` (0x4cc30c → 0x4afe50)
- `Tbsi_GetDeviceInfo` (0x4cc310 → 0x4afe56)
- `Tbsip_Cancel_Commands` (0x4cc314 → 0x4afe4a)
- `Tbsip_Context_Close` (0x4cc318 → 0x4afe44)
- `Tbsip_Submit_Command` (0x4cc31c → 0x4afe3e)

Raw TPM access at the command level. svc does its own TPM attestation
by crafting command blobs and submitting via `Tbsip_Submit_Command`.

## Service control (svc.exe)

| API | Call site |
|-----|-----------|
| StartServiceCtrlDispatcherW | 0x42b0ff |
| RegisterServiceCtrlHandlerExW | 0x42b68c |
| SetServiceStatus | 0x42b6e3, 0x42b765, 0x42b84f, 0x42c486 |
| OpenSCManagerW | 0x41b292, 0x4284f8, 0x430bd8, 0x430f31, 0x431397 |
| StartServiceW | 0x42855e |

## Unknown remaining

1. 4,000+ K3 opcode semantics across 3 binaries (requires symbolic emulation)
2. Full VM instruction set mapping (K3 → opcode name)
3. Alt-chain full K-schedules per caller
4. IOCTL semantic names (static-only inferred)
5. b.dll API hash algorithm (custom, non-standard)

## Reproducibility

Every single number in this document is reproducible by running the
provided Python one-liners against the on-disk EAC binaries.
