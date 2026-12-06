# EAC Rich Header — every PE's compiler/linker fingerprint

Generated: 2026-12-06 13:18:29

Microsoft's `link.exe` writes a Rich header in the DOS stub of every PE listing every @comp.id a compiler/tool contributed.  **LLVM's `lld-link` historically omits the Rich header entirely** — so presence/absence byte-confirms the toolchain used.

## Summary

| binary | has Rich header | distinct product IDs | likely linker |
|---|---|---:|---|
| driver | **✗ (LLD / packed / stripped)** | 0 | **LLVM lld-link OR stripped** (no Rich header present) |
| bdll | **✗ (LLD / packed / stripped)** | 0 | **LLVM lld-link OR stripped** (no Rich header present) |
| adll | **✗ (LLD / packed / stripped)** | 0 | **LLVM lld-link OR stripped** (no Rich header present) |
| eossdk | ✓ | 22 | Microsoft link.exe (byte-verified via Rich) |
| launcher | **✗ (LLD / packed / stripped)** | 0 | **LLVM lld-link OR stripped** (no Rich header present) |
| svc | **✗ (LLD / packed / stripped)** | 0 | **LLVM lld-link OR stripped** (no Rich header present) |

## driver

**No Rich header found** — consistent with LLVM lld-link output or stripped/packed PE.

## bdll

**No Rich header found** — consistent with LLVM lld-link output or stripped/packed PE.

## adll

**No Rich header found** — consistent with LLVM lld-link output or stripped/packed PE.

## eossdk

XOR key: `99e8ff4e`

| prodid | name | build | count |
|---:|---|---:|---:|
| 0x93 | Implib900 | 30729 | 24 |
| 0xfd | UNK_0xfd | 35721 | 13 |
| 0x103 | UNK_0x103 | 35721 | 10 |
| 0x104 | UNK_0x104 | 35721 | 7 |
| 0x101 | UNK_0x101 | 35721 | 6 |
| 0x105 | UNK_0x105 | 33145 | 1 |
| 0x103 | UNK_0x103 | 33145 | 2 |
| 0x106 | UNK_0x106 | 33145 | 1 |
| 0x101 | UNK_0x101 | 33145 | 33 |
| 0x104 | UNK_0x104 | 33145 | 8 |
| 0x105 | UNK_0x105 | 35721 | 25 |
| 0x1 | Import0 | 0 | 722 |
| 0x104 | UNK_0x104 | 30159 | 30 |
| 0x104 | UNK_0x104 | 34823 | 122 |
| 0x105 | UNK_0x105 | 27030 | 11 |
| 0x104 | UNK_0x104 | 24234 | 557 |
| 0x0 | Unknown | 0 | 1621 |
| 0x109 | UNK_0x109 | 36260 | 125 |
| 0x100 | UNK_0x100 | 36260 | 1 |
| 0xff | Unknown-FF | 36260 | 1 |
| 0x97 | Resource | 0 | 1 |
| 0x102 | UNK_0x102 | 36260 | 1 |

## launcher

**No Rich header found** — consistent with LLVM lld-link output or stripped/packed PE.

## svc

**No Rich header found** — consistent with LLVM lld-link output or stripped/packed PE.

