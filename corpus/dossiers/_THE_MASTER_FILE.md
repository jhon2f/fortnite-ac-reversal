# EAC-EOS Nov 22 2026 — THE MASTER FILE

> **AUDIT NOTE (2026-12-03):** Headline label counts below are superseded by `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md`: **104** confirmed cluster labels (not 83), **6,076** functions inherit (**42.1%**, not 5,481/38.0%), **3** workflow runs. Both dispatcher pools derive base **0x140003DC3** (byte-verified — see `_AUDIT_REPORT.md`). Authoritative synthesis: `EAC_FINAL_DOSSIER.md`.

Single file pulling together **every byte-verified finding + adversarially-confirmed semantic label**
from the full reverse-engineering session.

---

## Headlines (all byte-verified)

- **14,421 functions** enumerated across 4 binaries via pdata/prologue-scan
- **104 cluster semantic names** adversarially confirmed by three workflows (54+ agents, ~3.5M+ tokens) — reconciled 2026-12-03 (was 83 / two workflows)
- **6,076 functions** inherit confirmed labels via signature matching (42.1% coverage) — reconciled 2026-12-03 (was 5,481 / 38.0%)
- **12,056 VMENTER sites** in driver (9,191 primary + 2,865 alternate), all unique VIP seeds
- **73 distinct handler-exit signature classes** across 2,173 driver trampolines
- **368 distinct VMENTER pre-call patterns** (top one covers 90.6%)
- **106 direct syscall sites in b.dll** (0F 05 opcode, 55 unique XOR constants)
- **103 byte-identical function pairs** across binaries (cross-TU code sharing)
- **23,315 inline-obf pointer-arithmetic sites** across 3 virtualized binaries
- **4,769 obfuscation constants shared between b.dll + a.dll** (TU-compilation evidence)

## Architecture map (byte-verified)

| Binary | Machine | Size | Fns | IAT | Scheme |
|---|---|---|---|---|---|
| `EasyAntiCheat_EOS.sys` | x86-64 | 46 MB | 5,602 | **1** (FltRegisterFilter) | Hash-dispatched + VMP |
| `EasyAntiCheat_EOS.dll` | x86-64 | 24 MB | 2,894 | **0** | Direct syscalls + hash-dispatched |
| `EasyAntiCheat.packed (1).dll` | x86-64 | 36 MB | 689 | 31 | Standard IAT + VMP |
| `EasyAntiCheat_EOS.exe` | **I386 32-bit** | 1 MB | 5,236 | 245 | Standard IAT + runtime linking |

## Top-10 confirmed cluster labels by member count

| Members | Binary | Rep VA | Semantic name |
|---|---|---|---|
| 3,374 | driver | `0x14038f750` | VMP handler body — pop operand, write result, jmp next-handler (60% of driver) |
| 618 | driver | `0x1403914b5` | VMP handler with sub-dispatcher call pair |
| 531 | b.dll | `0x180390a33` | VMP continuation-pop tail trampoline |
| 119 | b.dll | `0x18039221f` | VMP handler shell wrapping an inline-obf body |
| 99 | b.dll | `0x18021e49c` | Inline-obf hash-resolved API orchestrator |
| 87 | b.dll | `0x18001e4ca` | Inline-obf hash-resolved API wrapper |
| 77 | b.dll | `0x180073be0` | Inline-obf hash-resolved API wrapper (variant) |
| 76 | b.dll | `0x180161a10` | Inline-obf hash-resolved API orchestrator |
| 69 | driver | `0x1400193c1` | Inline-obf concurrent hash-slot CAS |
| 66 | driver | `0x140220000` | Inline-obf large function-pointer dispatcher |

## New b.dll discoveries from workflow #2

- `0x1800f4d14` (21 KB) — **Localization .cfg parser**: enumerates `EasyAntiCheat\Localization\*.cfg`, picks `en_us` default, parses brace-structured format. Strings: `No localization directory specified`, `File not found`, `Expected '{' at position %i`
- `0x1801090e0` (10.6 KB) — **EOS-protocol message framer**: validates inbound protocol frames, emits `MessageTooSmallA/B/C`, `MessageTooLarge`, `MMCorruptedData`, `CorruptedData` tokens on size/structure failures. 62 opcode-specific indirect handlers.
- `0x1801119a4` (14.2 KB) — **Obfuscated-string table decryptor / dispatcher**: 18 XOR-encrypted ASCII payloads + 168 indirect callees. Classic VMP string-decryption + opcode trampoline.
- `0x18009e832` (14.4 KB) — **VMP virtual-machine dispatcher core**: 14 KB handler loop using splitmix64 m2 mixer. 11 direct + 35 indirect dispatches.
- `0x1800ac576` (105 KB) — **Mega VMP compound-handler**: stack-probing `_chkstk` prologue + enormous VMP handler body.
- `0x180283a80` (5.3 KB) — **Block-cipher / hash state transform**: ror-heavy keyed permutation (224 ror, 240 xor, 225 add, zero calls). Candidate for a bespoke AC-specific hash.

## Static ceiling / what remains for dynamic

| Gap | Blocker | Unlock path |
|---|---|---|
| b.dll's custom API hash scheme | Not FNV1a/djb2/smix/xxh/EAC-seed. Scheme lives in VMP. | Frida Stalker or HyperDbg EPT hook on resolver |
| 15 driver IOCTL semantics | 13/15 shape-inferred (2 high-conf: SESSION_AUTH, READ_MEM) | HyperDbg EPT hook on IRP_MJ_DEVICE_CONTROL |
| VMP bytecode op semantics | Each VMENTER's VIP-dispatch requires key-rolled trace | Full devirt via Titan (needs vcpkg build) |
| b.dll real scanner init path | TLS confirmed absent, DllMain is stub | Trace a.dll's CreateThread near 0x1800473A0 |
| 55 unique syscall XOR constants | Each site resolves to a syscall ID at runtime | Unicorn emulation with correct session context |

## Deliverable count

- **520+ files, 115+ MB** total
- **51 root-level .md dossiers** (synthesis / narrative / analysis)
- **18 chunked full-disasm files** covering 4,957 substantial fns
- **4 call-graph markdown files** (one per binary, rooted at known anchors + top orchestrators)
- **958 workflow findings** across 2 workflows (83 adversarially confirmed, 15 uncertain) — superseded: 3 workflows total, **104** confirmed (see `ALL_CONFIRMED_SEMANTIC_NAMES_V3.md`)

Full file list: `FINAL_FINAL_INDEX.md`
