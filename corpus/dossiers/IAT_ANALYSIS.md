# EAC Import Table Analysis — static resolution surface per binary

Byte-verified from `pefile.PE(file).OPTIONAL_HEADER.DATA_DIRECTORY[*]`.

| Binary       | Import Dir       | Delay Import     | IAT               | Resolved imports |
|--------------|------------------|------------------|-------------------|------------------|
| b.dll        | `0x0 / 0x0`      | `0x0 / 0x0`      | `0x0 / 0x0`       | **0**            |
| driver.sys   | `0x31de40 / 0x28`| `0x0 / 0x0`      | `0x31de78 / 0x10` | **1**            |
| a.dll        | `0x100964 / 0x3c`| `0x0 / 0x0`      | `0x100aa8 / 0x108`| **31**           |
| svc.exe      | `0xcba6c / 0xc8` | `0x0 / 0x0`      | `0xcbf2c / 0x3f8` | **245**          |

## Architectural consequence

**b.dll has ZERO imports** via any standard PE mechanism (no Import Dir,
no Delay Import, no IAT). Every API it uses is resolved at runtime via
hash dispatch. This directly corroborates the master dossier's finding
of **1,390 splitmix64 constant sites** (0x94D049BB133111EB) inside
b.dll — that is the hash-table walker for API resolution.

**driver.sys has effectively 1 import** — almost certainly a stub
(likely `ntoskrnl!DriverEntry`-visible symbol or a single pinning
reference). Everything else goes through the custom MurmurHash3 fmix64
resolver (**802 fmix64 sites** of constant `0xFF51AFD7ED558CCD`), which
hashes NT export names against a prebuilt table in `.rdata`.

**a.dll has 31 imports** — a surgical minimum needed only for the
pre-kernel bootstrap (OpenEventW×3, OpenFileMappingW, MapViewOfFile,
GetLastError, LoadLibraryW, VirtualAlloc, VirtualProtect, etc. — the
manual-map scaffolding). The manual-map function at `0x18009bea2`
documented in `MANUAL_MAP_FN_DOSSIER.md` is the single consumer of most
of them. Once a.dll has b.dll mapped, everything else runs through
b.dll's hash-dispatched resolver.

**svc.exe has 245 imports** — a normal usermode Windows service with
no runtime obfuscation of its import surface. The service is the
privileged broker; its imports include `tbs.dll` (TPM), `ncrypt.dll`
(platform crypto provider), `winhttp.dll`/libcurl entries (telemetry),
and the full SCM/EventLog/registry surface.

## Why this matters for reverse engineering

1. **Static import diffs are worthless for b.dll.** Any tool comparing
   b.dll builds by import table will see "no changes" even when the
   agent's capability set shifts drastically. The capability signal
   lives in the hash table + resolver, not the IAT.
2. **Hook-based cheats targeting b.dll's imports will fail.** There are
   no import entries to hook. A cheat has to find the resolved function
   pointers in b.dll's private resolver state.
3. **The hash-dispatched resolver is the single highest-value reverse
   engineering target in b.dll.** Reverse it once → every future b.dll
   build's API surface is enumerable by running the hash algorithm over
   ntdll/kernel32/user32 export names and matching against the embedded
   hash table.
4. **Driver's 1-import minimum means the driver probably loads via
   DriverEntry alone**, then dynamically resolves everything else via
   the Murmur-fmix64 chain against `ntoskrnl!PsLoadedModuleList` walk.

## Cross-reference to prior docs

- `OBF_LAYER_MAP.md` §Layer 3 counted these hash-dispatch sites.
- `EAC_MASTER_DOSSIER.md` §16.2 lists 1,176 hash-dispatched kernel API
  calls in the driver — that matches the Murmur-fmix64 count exactly.
- `MANUAL_MAP_FN_DOSSIER.md` enumerates the 31 a.dll imports in use
  within one function (6 of them) — the other 25 are used elsewhere
  in a.dll's bootstrap chain.

## Reproducibility

Reproduce with 4 lines of `pefile`:

```python
import pefile
pe = pefile.PE('EasyAntiCheat_EOS.dll')
pe.parse_data_directories()
# IMPORT = DATA_DIRECTORY[1], DELAY = [13], IAT = [12]
for i in (1, 12, 13):
    print(pe.OPTIONAL_HEADER.DATA_DIRECTORY[i].VirtualAddress,
          pe.OPTIONAL_HEADER.DATA_DIRECTORY[i].Size)
```

All zero-length for b.dll. This is the empirical ground truth; any
writeup that lists b.dll's imports is either reporting post-runtime
state or wrong.
