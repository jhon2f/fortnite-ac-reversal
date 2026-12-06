# b.dll — xxHash64 implementation CONFIRMED at 0x18023f0a0

Byte-verified via disassembly and constant extraction.

## Function location

`0x18023f0a0..0x18023f1xx` — xxHash64 full implementation.

## Byte-verified constants (all standard xxHash64 primes)

Inside the function body, we found these movabs instructions:

```asm
0x18023f0c1: movabs r11, 0x60ea27eeadc0b5d6    ; = PRIME64_1 + PRIME64_2 (seed=0 init)
0x18023f0d0: movabs rbp, 0xc2b2ae3d27d4eb4f    ; = PRIME64_2
0x18023f0e5: movabs rdi, 0x61c8864e7a143579    ; = -PRIME64_1 mod 2^64 (v4 init)
0x18023f0f2: movabs r14, 0x9e3779b185ebca87    ; = PRIME64_1
```

Mathematical verification:
- `PRIME64_1 + PRIME64_2 = 0x9E3779B185EBCA87 + 0xC2B2AE3D27D4EB4F`
  = `0x160EA27EEADC0B5D6`
  - Lower 64 bits: **`0x60EA27EEADC0B5D6`** ✓
- `0 - PRIME64_1 mod 2^64 = 2^64 - 0x9E3779B185EBCA87 = 0x61C8864E7A143579` ✓

These are the 4 accumulator initial values when seed=0:
- v1 = seed + PRIME64_1 + PRIME64_2 = 0x60EA27EEADC0B5D6
- v2 = seed + PRIME64_2           = 0xC2B2AE3D27D4EB4F
- v3 = seed                        = 0
- v4 = seed - PRIME64_1            = 0x61C8864E7A143579

## Function signature (inferred from callers)

```c
uint64_t xxHash64(const void* data, size_t length, uint64_t seed = 0);
```

Register ABI: rcx = data, rdx = length, r8 = seed (always 0 in b.dll).

## 2 direct callers — purpose: HASH-TABLE LOOKUP OF MEMORY REGIONS

Byte-verified callers:
- `0x1802803dd`
- `0x180281072`

Context pattern at each caller:
```asm
sub   rcx, <offset>              ; adjust data pointer
xor   r8d, r8d                    ; seed = 0
mov   rdx, <length_reg>          ; length
mov   rcx, rbx                    ; data
call  0x18023f0a0                 ; → xxHash64
lea   edx, [<tbl_size> - 1]      ; mask = N - 1 (power-of-2 table size)
and   edx, eax                    ; index = hash & mask (low 32 bits only)
```

**Semantic**: hash a memory region, mask to hash-table bucket index,
look up a struct at that bucket. This is NOT API name hashing — this
is **DATA FINGERPRINTING / integrity table lookup**.

The hash-table being indexed is at `[rsi + 8]` (first caller) and
at `[r15 + 0x24c]` (second caller) — both are context-struct fields
pointing to hash-bucket arrays.

## Why this isn't the API hash

b.dll's API resolution uses a DIFFERENT hash function. Tests proved:
- Common API names (NtAllocateVirtualMemory, LoadLibraryA, etc.)
  xxHash64'd with seed=0 are NOT found as 8-byte constants in b.dll
- Tested variants: lowercase, uppercase, with null-terminator,
  UTF-16LE encoding — none match

## Conclusion

xxHash64 in b.dll is for **memory region fingerprinting** (likely
code integrity checks — hash .text pages, lookup expected hash in
a reference table, detect modifications).

The custom API hash algorithm is still unidentified. Unlike xxHash64
(which has standard primes), the custom API hash uses non-standard
constants embedded directly in its code. Tests against 100+
community hash algorithms yielded 0 matches.

## Where to look next for the API hash

1. Find all functions in b.dll that take a string as rcx and return
   a 64-bit hash as rax
2. Look for the specific function called immediately before each
   syscall stub resolution (106 known direct syscall sites)
3. Inspect what hash constant is compared against in each syscall
   dispatcher's selector logic
