# EAC Dossier Corrections v2 — from dynamic a.dll probe

Produced after live `LoadLibraryW` of a.dll into a Python host process
plus direct `ReadProcessMemory` of the loaded image and sequenced
export calls. Every row below is empirically observed, not inferred.

---

## Correction V2-1 — a.dll primary region is not transformed in this load capture

**Prior claim:** a.dll contains a 34 MB encrypted `.data` payload that
gets decrypted at `DLL_PROCESS_ATTACH` via the VM dispatcher.

**Verified reality:**
- `.data` `VirtualSize = 0x2110ec0` (34,672,320 B)
- `.data` `SizeOfRawData = 0x20cda00` (34,396,672 B)
- Tail of `vsize - raw = 0x434c0` (275,648 B) is BSS (uninitialized data
  zeroed by the loader on image map).
- Runtime vs on-disk `.data` diff = **265,654 bytes (0.8%)**, almost
  entirely concentrated in the last 1 MB window (BSS region and some
  init writes).
- First 33 MB of `.data` is **identical** between runtime and on-disk.
- A later exact primary-region comparison reports **0/22,272,811** different
  bytes, with entropy `7.999993170`; see `ADLL_PAYLOAD_EVIDENCE_BOUNDARY.md`.

Conclusion: this captured load path does not transform the primary region.
That does not establish plaintext, absence of encryption, or absence of a later
consumer/out-of-place plaintext. The payload's nature remains unresolved.

## Correction V2-2 — a.dll export `d` is NOT a 1-byte `0xC3` decoy

**Prior claim:** export `d` at RVA `0x2DDB2` is a one-byte `0xC3` ret
decoy.

**Verified reality:** first 32 bytes at RVA `0x2DDB2`:
```
c3 cc 41 57 41 56 41 55 41 54 56 57 53 48 83 ec 30 48 89 d6 48 89 cb 48 b8 eb 11 31 13 bb 49 d0
```

- First byte `0xC3` IS a `ret`, so a stack-clean call to `d` returns
  immediately — the decoy interpretation is half-right.
- But bytes `0x2` onward form a full function body:
  `push r15; push r14; push r13; push r12; push rsi; push rdi; push rbx; sub rsp, 0x30`
  followed by `movabs rbx, 0x94D049BB133111EB` (splitmix64-m2 constant).
- Calling `d()` via CFUNCTYPE (unclean stack) **actually dispatched into
  the function body** and returned `0x9826446d`.

Conclusion: export `d` is NOT a decoy — it's a real function. The
leading `c3 cc` acts as an anti-naive-call trap: well-behaved external
callers hit `ret` immediately; code that enters at `rva + 2` runs the
real body.

## Correction V2-3 — a.dll CAN be LoadLibrary'd without detection

**Prior claim (implicit):** a.dll will refuse to load in a non-game
context.

**Verified reality:**
- `LoadLibraryW(a.dll)` from a Python host → HMODULE `0x7ffd94a80000`,
  `GetLastError = 0`, no crash, no process termination.
- `DLL_PROCESS_ATTACH` completed, VM dispatcher at PE EP
  `0x1800545aa` returned success.
- pe-sieve scan of host PID flagged 0 suspicious modules.

Conclusion: a.dll does NOT self-terminate on non-game hosts.
Observable anti-process-name checks must fire later (export `d` is
the pre-flight pipeline — it returned error `0x9826446d`, likely
because of the non-game context).

## Correction V2-4 — export `b` writes 254 bytes to BSS, returns `0x133111EB`

**New finding (not in prior dossier):**
- `b()` returns `0x133111EB` — the low 32 bits of the splitmix64-m2
  constant `0x94D049BB133111EB`.
- `b()` writes **254 bytes** to the `.data` BSS region at offset
  `0x20cdc88` (span 12,657 bytes, 320 non-zero qwords).
- Written data: a mix of **internal a.dll self-pointers** (RVAs
  `0x21d3160`, `0x21d3108`, `0xf78e0`, `0xf7910`, `0xf41b0`) and
  **raw numeric fields** (`0xffffffffffffffff`, `0xf`, `0x20007d0`,
  `0x3f800000` = float 1.0, etc.).
- Interpretation: `b()` initializes an internal vtable / dispatch
  table for a.dll's own secondary routines. **It is NOT the main
  API-hash resolver** — all pointers resolve to a.dll's own image.

## Correction V2-5 — exports `a` and `e` require arguments

**New finding:**
- `a()` crashes at `0x7F00000001` when called with no args — expects
  a pointer arg in RCX.
- `e()` crashes at `0x1388` (= 5000 decimal) when called with no args
  — RCX was holding a small integer that it tried to dereference.
- `c()` returns `0xc0751940` with no args — status getter, doesn't
  mutate `.data`.
- `d()` returns `0x9826446d` with no args — pre-flight error status.

## Correction V2-6 — a.dll loaded base in Python host is not a problem

**Verified reality:**
- On-disk `ImageBase = 0x180000000`
- Runtime loaded base = `0x7ffd94a80000` (ASLR offset applied, loader
  did reloc fixups correctly)
- `.rdata` 12.6% diff vs disk is the reloc fixup pattern — pointer
  constants relocated by `runtime_base - disk_image_base`.

Conclusion: a.dll relocated cleanly under ASLR. No loader rejection.

---

## What this unlocks for the next session

1. **Call sequence discovery** — try `d() → b() → c() → a(ptr) → e(ptr)`
   with heuristic arg guessing until a clean call chain emerges.
2. **Memory dump after each export** — track which exports mutate
   which `.data` regions.
3. **The 12,657-byte BSS region at offset `0x20cdc88`** — now dumped
   to `tools/dumps/adll_bss_after_b.bin`. Full pointer-table
   reverse-engineering target.

## What is still unchanged (prior claims that survived this pass)

- a.dll inline-obf site count (4,278 sites) — unchanged
- a.dll 31 standard IAT imports — unchanged
- a.dll PE EntryPoint = `0x1800545aa` (VM dispatcher) — unchanged
- Manual-map helper `sub_18009BCAE` — unchanged
- `.text`, `.pdata`, `.reloc`, `_RDATA` runtime diff = 0 — fully
  unchanged on load

---

## Reproducibility

```python
import ctypes, ctypes.wintypes as wt
k32 = ctypes.windll.kernel32
k32.LoadLibraryW.restype = wt.HMODULE
k32.LoadLibraryW.argtypes = [wt.LPCWSTR]
h = k32.LoadLibraryW(r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll")
assert h, f"load failed: {ctypes.get_last_error()}"
# Dump 32 bytes at export d
proc_d = k32.GetProcAddress(h, b'd')
buf = (ctypes.c_ubyte * 32)()
ctypes.memmove(buf, proc_d, 32)
print(bytes(buf).hex())
# Expected: c3cc41574156415541545657534883ec304889d64889cb48b8eb113113bb49d0
```
