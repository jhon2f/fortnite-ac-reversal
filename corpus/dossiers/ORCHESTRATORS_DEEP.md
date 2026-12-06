# EAC — deep analysis of top orchestrator functions

The functions in each binary that make the most direct calls — these are
the "driver programs" that orchestrate the rest of the binary. Documented
with IAT usage, sub-function call frequencies, and inferred roles.

---

## §1 a.dll `sub_18008F1B6` — pre-flight / session orchestrator

- **Size**: 30,718 bytes (0x77FE bytes)
- **Instructions**: 5,817
- **Direct calls**: 425 (to other functions in a.dll)
- **IAT calls**: 7 distinct imports

### IAT imports used

| Import                                   | Call count |
|------------------------------------------|------------|
| `KERNEL32!LoadLibraryW`                   | 1          |
| `KERNEL32!GetModuleHandleW`               | 1          |
| `KERNEL32!SetEnvironmentVariableW`        | 1          |
| `KERNEL32!GetTempPathW`                   | 1          |
| `KERNEL32!CreateEventW`                   | 1          |
| `KERNEL32!GetLastError`                   | 1          |
| `KERNEL32!DeleteFileW`                    | 1          |

### Hot sub-functions called

| Target VA       | Call count | Likely role                          |
|-----------------|-----------:|--------------------------------------|
| `0x1800c8129`   | **116x**   | small helper (probably logger / error setter) |
| `0x18000ff68`   | 42x        | sub-routine (probably validator)     |
| `0x18000b510`   | 37x        | sub-routine                          |
| `0x18001a8b6`   | 31x        | sub-routine                          |
| `0x18007e72c`   | 24x        | sub-routine                          |
| `0x18002e4e2`   | 12x        | sub-routine                          |
| `0x1800970ba`   | 10x        | sub-routine                          |
| `0x18007e5a8`   | 8x         | sub-routine                          |

### Role inference

The IAT fingerprint — `LoadLibraryW + GetModuleHandleW + GetTempPathW +
CreateEventW + DeleteFileW + SetEnvironmentVariableW` — matches the
launcher pre-flight pipeline (per the Nov-20-2026 error enum in prior
dossiers):

- `GetTempPathW` + `DeleteFileW` → `error_disk_space`, scratch-file cleanup
- `CreateEventW` → one of the three signaling events (`Driver`, `Game`, `Module`)
- `SetEnvironmentVariableW` → `error_set_environment_variables` path
- `LoadLibraryW` + `GetModuleHandleW` → `error_failed_to_execute`,
  module-presence validation

With 425 direct sub-calls and 116x hot-helper usage, this is a
**high-level orchestrator** — one of the top candidates for the pre-flight
pipeline body (potentially the function reached from export `d` itself or
its first-level caller).

**Confidence**: medium. Needs call-graph trace from export `d` RVA
`0x2DDB2` upward to confirm the parent relationship.

Full disasm (first 500 of 5817 instructions): `extract/fn_dossier/adll_18008f1b6_full.asm`

---

## §2 b.dll `sub_1800F4D14` — largest orchestrator

- **Size**: 21,850 bytes
- **Direct calls**: 47
- **IAT refs**: 0 (b.dll has zero IAT — uses direct syscalls + hash-dispatched resolution)

### Hot sub-functions called

Will be populated once per-orchestrator analysis extends across binaries.

Full dossier entries live in `extract/fn_dossier/hotspots/bdll_hotspots.md`.

---

## §3 driver `sub_1402058F2` — largest orchestrator

- **Size**: 19,905 bytes
- **Direct calls**: 49
- **IAT refs**: 0 (driver uses only `FLTMGR!FltRegisterFilter`)

The 19 KB size + 49 direct call sites + 0 IAT refs makes this a
candidate for the top-level driver dispatch tree (probably the callback-
driven event correlator that feeds into the TLV telemetry serializer at
`0x140004ef0`).

Full table: `extract/fn_dossier/hotspots/driver_hotspots.md`

---

## §4 svc `sub_4AE6E1` — largest orchestrator

- **Size**: 5,897 bytes
- **Direct calls**: 154

Full table: `extract/fn_dossier/hotspots/svc_hotspots.md`

---

## §5 Cross-binary hot-callee comparison

Most-called functions across binaries (callees that EVERYONE calls):

| Binary | Top VA          | Called | Likely identity                                |
|--------|-----------------|-------:|------------------------------------------------|
| driver | `0x14027bf40`   | 1300x  | MSVC `__memmove_small` intrinsic (confirmed)   |
| driver | `0x14027c200`   | 875x   | (unlabeled — small wrapper, probably another MSVC helper) |
| driver | `0x14027bdd0`   | 76x    | `__security_check_cookie` (confirmed)          |
| bdll   | `0x1802925d0`   | 1674x  | Likely MSVC CRT intrinsic (904B, 176 insns)    |
| bdll   | `0x180291f30`   | 1345x  | MSVC CRT small memcpy jump table (confirmed)   |
| adll   | `0x1800e88a0`   | 959x   | Likely MSVC CRT intrinsic                      |
| adll   | `0x1800e8c60`   | 503x   | Likely MSVC CRT intrinsic                      |
| svc    | `0x44c724`      | 490x   | Small helper (37 insns)                        |
| svc    | `0x44c771`      | 455x   | Very small (14B, 4 insns) — probably stack-check or trivial getter |

**Pattern**: driver/bdll/adll all have a 1000+x-called CRT helper that's
probably an intrinsic (memcpy variant). The orchestrator functions call
them hundreds of times = heavy data copying + stack guard overhead.

---

## §6 Reproducibility

```bash
cd C:\Users\user\Downloads\eac\extract
# Rerun the hotspot analysis
python -c "
from stage19_full_dossier import *
# ...
"
# Or just read the pre-generated:
cat extract/fn_dossier/hotspots/{driver,bdll,adll,svc}_hotspots.md
```

Each hotspot table was built from the `extract/fn_dossier/{label}_deep.json`
file by counting inbound direct-call xrefs per target address.
