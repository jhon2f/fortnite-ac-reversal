# adll post-b() BSS pointer table

Evidence: `tools/dumps/adll_bss_after_b.bin` and the fully mapped
`traces/adll_loaded_v2.image.bin` capture. Runtime base is `0x7FFD94A80000`; pointers are reported as image-relative RVAs to remain
ASLR-independent.

## Root pointers

| BSS offset | Target RVA | Section | Nested module pointers |
|---:|---:|---|---:|
| `0x0` | `0x21D3160` | `.data` | 0 |
| `0x2388` | `0xF78E0` | `.rdata` | 7 |
| `0x23F0` | `0xF7910` | `.rdata` | 5 |
| `0x2490` | `0x21D3108` | `.data` | 0 |
| `0x2760` | `0xF41B0` | `.rdata` | 5 |
| `0x2838` | `0x21D3D60` | `.data` | 0 |
| `0x30D8` | `0xF4900` | `.rdata` | 2 |

Seven roots resolve to four `.rdata` tables and three zero `.data`
objects. Following the `.rdata` entries yields 16 unique executable
targets. The zero `.data` objects have no pointers in the captured 64-byte
window. This is a pointer graph, not a claim that every target is a vtable
or that any one consumes the primary blob.

## Executable targets

| VA | Function size | Existing inferred label | Direct calls | IAT refs |
|---:|---:|---|---:|---:|
| `0x180003968` | 188 | `obf-arithmetic` | 0 | 0 |
| `0x180003A24` | 75 | `unknown` | 2 | 0 |
| `0x180003A70` | 171 | `obf-arithmetic` | 0 | 0 |
| `0x180003B1C` | 2374 | `obf-arithmetic` | 2 | 0 |
| `0x18001DD0A` | 430 | `obf-arithmetic` | 1 | 0 |
| `0x18001DEB8` | 333 | `unknown` | 2 | 0 |
| `0x180046F88` | ? | `?` | ? | 0 |
| `0x180047004` | ? | `?` | ? | 0 |
| `0x18008E808` | 111 | `obf-arithmetic` | 0 | 0 |
| `0x18008E878` | 205 | `obf-arithmetic` | 0 | 0 |
| `0x18008E946` | 63 | `unknown` | 1 | 0 |
| `0x18008E986` | 746 | `obf-arithmetic` | 0 | 3 |
| `0x18008F0EC` | 201 | `obf-arithmetic` | 0 | 0 |
| `0x18008F1B6` | 30718 | `hash-or-crypto` | 50 | 6 |
| `0x1800969B4` | 199 | `obf-arithmetic` | 0 | 0 |
| `0x180096A7C` | 1597 | `obf-arithmetic` | 8 | 0 |

Deep metadata is normalized case-insensitively and included in the JSON.
`0x18008E986` references CloseHandle/SetEvent/UnmapViewOfFile, supporting
a cleanup role. `0x18008F1B6` references preflight/environment strings and
LoadLibrary/GetModuleHandleW. Neither role establishes primary-blob access.
Examined direct-call targets are internal helpers rather than import thunks.

The large target `0x18008F1B6` has numerous preflight/error-string
references in `ADLL_ALL_UNIQUE_STRINGS.md`; that supports a preflight
role, not blob-consumer attribution. The other labels come from the
existing `adll_functions.json` heuristic and are not promoted to proof.

No direct primary-blob read is established by this pointer graph. The
natural consumer remains unresolved; these 16 targets are candidates for
input-driven replay, not a completed cipher map.

Reproduce: `python extract/analyze_adll_bss_table.py`.
