# EAC — VMP architecture is identical across all 3 virtualized binaries

Byte-verified via pattern scan `lea rsp, [rsp-0x1c0] ; call <dispatcher>`.

## The numbers

| Binary | Total VMENTER | Primary dispatcher | Primary sites | Alt dispatcher | Alt sites | P:A ratio |
|--------|---------------|-------------------|---------------|----------------|-----------|-----------|
| driver | **12,056** | `0x14038d063` | 9,191 | `0x14038d2b0` | 2,865 | 3.21 : 1 |
| b.dll  | **6,118**  | `0x180390136` | 5,025 | `0x1803902dd` | 1,093 | 4.60 : 1 |
| a.dll  | **670**    | `0x18221a000` | 629 | `0x18221a60e` | 41 | 15.34 : 1 |
| svc.exe| N/A (I386) | not applicable | — | — | — | — |

**Grand total across 3 binaries: 18,844 VMENTER call sites.**

## Structural invariants (all 3 binaries)

1. VMENTER stack reserve is always `lea rsp, [rsp-0x1c0]` (448 bytes)
2. Primary dispatcher always followed by inline `movabs rax, <seed>; mov [r12], rax` to set initial VIP
3. Alt dispatcher never has inline seed — derived internally
4. Both dispatchers end with `lea r12, [rsp+8]; ret`
5. First handler reached via caller's `jmp <handler>` after `and rsp, -0x10; sub rsp, 8`

## Seeds uniqueness

| Binary | Unique primary seeds |
|--------|---------------------|
| driver | 9,191 (100% unique) |
| b.dll  | 5,025 (100% unique) |
| a.dll  | 629 (100% unique) |

**No seed is reused across different VMENTER sites in any binary.**
That means every virtualized function has its own entry fingerprint.

## P:A ratio interpretation

The primary-to-alt ratio decreases dramatically from driver (3.21) to
a.dll (15.34). Reading it as "alt usage decreases toward the user-mode
periphery":

- **Driver** (deepest, most protected): 24% of VMENTER sites use alt
- **b.dll** (user-mode, manual-mapped): 18% use alt
- **a.dll** (user-mode, loaded from disk): 6% use alt

This suggests the alt dispatcher is used for SENSITIVE operations:
- Deeper in the stack = more sensitive = more need for alt
- Shallower = fewer sensitive paths = less alt

**Hypothesis**: alt dispatcher is used for operations where the
caller's register state carries meaningful information (parameters,
return addresses, flags) that the virtualized body consumes directly.
The primary dispatcher is used for standalone virtualized logic.

## Primary dispatcher equivalence across binaries

Each binary has its own dispatcher VA but the dispatchers appear to
be **structurally equivalent** (same context layout, same template).
This is consistent with EAC compiling all 3 binaries with the same
VMProtect configuration — the compiler generates identical dispatcher
code which then gets relocated to different addresses per binary.

## Alt dispatcher VAs relative to primary

| Binary | Primary → Alt delta |
|--------|---------------------|
| driver | 0x14038d2b0 - 0x14038d063 = +0x24d = 589 bytes |
| b.dll  | 0x1803902dd - 0x180390136 = +0x1a7 = 423 bytes |
| a.dll  | 0x18221a60e - 0x18221a000 = +0x60e = 1550 bytes |

The alt dispatcher is always slightly after the primary in the same
VMP engine code block. Primary + alt together form the "VMP engine" —
one tight code section per binary.

## Combined P+A count: ratio of code that is virtualized

Rough estimate:
- driver: 12,056 VMENTER sites in a binary with 5,702 functions
  (ratio of ~2.1 VMENTER per function on average)
- b.dll: 6,118 sites in ~3,760 functions (1.6 per function)
- a.dll: 670 sites in ~2,142 functions (0.3 per function)

a.dll is the LEAST virtualized of the three — consistent with its
role as the pre-flight / shepherd component that calls into b.dll
and svc.exe for protection logic.

## Reproducibility

```python
import pefile, re
for path in [driver, bdll, adll]:
    pe = pefile.PE(path); raw = open(path,'rb').read()
    pat = b'\x48\x8d\xa4\x24\x40\xfe\xff\xff'  # lea rsp, [rsp-0x1c0]
    sites = [m.start() for m in re.finditer(re.escape(pat), raw)]
    # For each, check byte[+8]=0xE8 and decode dispatcher VA
    # Classify primary vs alt by dispatcher VA
```

Raw matching is reproducible bit-exactly.
