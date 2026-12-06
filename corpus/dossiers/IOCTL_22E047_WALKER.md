# IOCTL `0x22E047` — keyed PE section resolver/walker

**Containing native function:** `0x1400CC694..0x1400CC7F1`  
**Parser body:** `0x1400CC729..0x1400CC7DC`  
**Driver SHA-256:** `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`

## Recovered boundary

This is a native six-argument function, not a no-argument state query. It derives a key from its first two arguments, prezeros two output qwords, and calls an indirect resolver. Only the resolver's nonzero return in `RAX` is then treated as a PE image base. The resolver target is runtime-encoded in global `0x140315038`; its offline qword is `0x2EACA5BEEBB823A9`. No direct relative call to the containing function was found in the driver's executable sections.

Accordingly, the **native parser body is verified**, but the resolver, actual input module, and caller-to-IOCTL contract are not recovered. This is not a fully recovered standalone leaf.

## Native argument and output roles

Roles below come from the prologue at `0x1400CC694` and the two stack loads at `0x1400CC6D1`/`0x1400CC764`, using the Windows x64 ABI.

| Location | Recovered role |
|---|---|
| `RCX` | Low 32 bits of an opaque 64-bit resolver/key input |
| `RDX` | High 32 bits; combined as `x = RCX_low32 \| (RDX_low32 << 32)` |
| `R8` | Initial section-name qword, later modified with argument 5 |
| `R9` | `uint64_t *size_out`; prezeroed, then receives zero-extended `VirtualSize` |
| `[entry RSP+0x28]` | Argument 5; shifted left 25 and ORed into the section-name qword |
| `[entry RSP+0x30]` | Argument 6, `uint64_t *address_out`; prezeroed, then receives `image + VirtualAddress` |

The effective comparison key is `R8 | (argument5 << 25)`, not a C string. All eight bytes of `IMAGE_SECTION_HEADER.Name` must match. The first two arguments are not proven to be a direct image pointer: the parsed image pointer comes from the indirect call's return value.

The key derivation is:

```c
uint64_t t = x * 0xFF51AFD7ED558CCDULL;
uint64_t k = ((((t >> 32) >> (t >> 60)) ^ t)
              * 0xFF51AFD7ED558CCDULL) ^ x;
```

All arithmetic is modulo 2^64. The parser uses `k` in keyed header checks and section-table arithmetic.

The resolver target is `global_0x140315038 - k*0xAADCD184541EF810` modulo 2^64. Combining the offline global with the normal-layout test key yields `0x43C4AED3DFDBE619`, outside the driver image. Therefore the normal-layout key does not resolve the on-disk call target; live global state or a real caller transition is still required. A 30-second Z3 attempt to invert the key schedule returned `unknown`, so no caller input is inferred.

## Parser algorithm

For a normal-layout test key `k = 0x0C47394295C18059`, direct arithmetic proves:

- the genuine `MZ` and `PE\0\0` signatures satisfy the keyed comparisons;
- the encoded section-table bias simplifies to `0x18`;
- the encoded loop decrement simplifies to `1`;
- the success return is `0x11195901`.

Under that key, the parser is equivalent to:

```c
if (*(uint16_t *)image != 0x5A4D) return 0;
nt = image + *(int32_t *)(image + 0x3C);
if (*(uint32_t *)nt != 0x00004550) return 0;
count = *(uint16_t *)(nt + 6);
if (count == 0) return 0;
section = nt + 0x18 + *(uint16_t *)(nt + 0x14);

for (i = 0; i < count; ++i, ++section) {
    if (section->VirtualAddress == 0 || section->VirtualSize == 0)
        continue;
    if (read_u64(section->Name) == target_name) {
        *address_out = image + section->VirtualAddress;
        *size_out = section->VirtualSize;
        return 0x11195901;
    }
}
return 0;
```

The native code does not first simplify to this C source for arbitrary keys; the equivalence is specifically proven for the stated normal-layout key. On parser failure after the prologue, the caller-visible outputs remain zero. No image-length or section-table bounds argument is visible in this function.

## Verification

`python extract/probe_ioctl_22e047.py` executes the actual parser bytes with Unicorn against crafted images. **11/11 cases pass**, covering:

- match after zero-`VirtualAddress` and zero-`VirtualSize` entries;
- first duplicate match;
- argument-5 contribution to name bit 25;
- wrong name and prefix-only mismatch;
- skipped zero fields even when their names match;
- bad DOS/NT signatures and zero sections;
- wrong-key rejection;
- exact return/address/size values and unchanged parser-stage outputs on failure.

Machine results: `extract/ioctl_22e047_probe.json`. Complete containing-function disassembly: `extract/ioctl_22e047_full.asm`.

## Still unresolved

- Resolver target and semantics; same-epoch global state is required.
- Actual PE module and section name supplied by a natural caller.
- Whether and how the top-level protected IOCTL path exposes this native function.
- Any consumer in the kernel integrity scanner; no direct caller or scanner linkage was established by this probe.
