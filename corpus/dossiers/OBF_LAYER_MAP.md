# EAC-EOS Obfuscation Layer Map — byte-verified counts

> **AUDIT NOTE (2026-12-03):** The inline-obf counts in the "Combined footprint" table below are FIRST-REVISION values, superseded by `CORRECTIONS.md` Correction 6 (both REX.B variants counted): **a.dll 4,278 / b.dll 12,128 / driver 6,909 = 23,315** (not 1,956/4,844/2,915 ≈ 19,400). The "31 entries / 24-handler lift" framing is superseded by Correction 1. `obf_layer_scan.py` referenced below is missing at audit. See `_AUDIT_REPORT.md`.

**Sample set** (files on disk at `C:\Users\user\Downloads\eac\`):

| Binary         | File                               | Size    | Role                                   |
|----------------|------------------------------------|---------|----------------------------------------|
| **driver.sys** | `EasyAntiCheat_EOS.sys`            | 46 MB   | kernel driver (LLD-linked PE+)         |
| **a.dll**      | `EasyAntiCheat.packed (1).dll`     | 36 MB   | launcher / manual-map parent           |
| **b.dll**      | `EasyAntiCheat_EOS.dll`            | 24 MB   | agent (lives in the mapped region)     |
| **svc.exe**    | `EasyAntiCheat_EOS.exe`            |  1 MB   | service (not virtualized to same level)|

All counts below are **direct regex matches against the on-disk raw bytes**,
not community estimates. Scripts: `extract/stage14_*.py`, `extract/*_scan.py`.

---

## Layer 1 — VMProtect 3.x handler soup (exit trampolines)

Pattern matched (16 raw bytes, the handler-exit footprint):

```
48 8D A4 24 40 FE FF FF     lea rsp, [rsp - 0x1C0]
E8 ?? ?? ?? ??              call  <next_handler_body>
48 83 E4 F0                 and rsp, -16
48 83 EC 08                 sub rsp, 8
E9 ?? ?? ?? ??              jmp   <dispatcher>
```

| Binary     | Exit trampolines |
|------------|------------------|
| a.dll      |    **41**        |
| b.dll      |  **1,093**       |
| driver.sys |  **2,865**       |

Driver is the most virtualized by ~26×. a.dll is almost unvirtualized — it is
the loader stub; the real protected code lives in b.dll + driver.

---

## Layer 2 — Inline pointer-arithmetic obfuscation

Pattern: `movabs rax, imm64` immediately followed by `imul rax, r?` (both
non-REX.B `48 0F AF Cx` AND REX.B `49 0F AF Cx` variants — the first scan
missed seeds in r8-r15). Each instance is a native-code computation of:

```
movabs rax, <const64>
imul   rax, <seed>              ; seed = per-function key (any GPR)
mov    r?,  qword ptr [rip+off] ; base pointer loaded from a hidden table
sub    r?,  rax                 ; r? = base - (const64 * seed) = real ptr
...
call   r?   / mov rcx, r? / etc
```

This is used for **strings, import pointers, and function addresses** — any
constant the attacker shouldn't be able to grep for.

Full catalog (stage15_obf_catalog.py, both REX variants counted):

| Binary     | Total obf sites | With base-table ptr | Dominant seed registers |
|------------|-----------------|---------------------|-------------------------|
| a.dll      |  **4,278**      |    1,562            | rbp 732, r15 780, r12 498 |
| b.dll      | **12,128**      |    4,539            | r14 1893, r12 1839, rbx 1796 |
| driver.sys |  **6,909**      |    2,745            | r13 981, r15 933, r12 826 |
| **total**  | **23,315**      |    **8,846**        | — |

Seed-register distribution is spread across all 15 GPRs — no single function
has a "hot" seed. Per-function inference required.

Deobfuscation is tractable statically **per-function** once the seed value
is known: the base `[rip+off]` and `const64` are both in the instruction
stream. See `extract/stage15_obf_catalog.py` for the full enumerator and
`extract/obf_catalog/*_obf_sites.json` for raw output.

---

## Layer 3 — Hash-dispatched API resolution

Driver uses MurmurHash3's `fmix64` first multiplier `0xFF51AFD7ED558CCD` to
hash API names, matched against a precomputed table. Count of literal
`movabs rax, 0xFF51AFD7ED558CCD` sites:

| Binary     | fmix64 sites | splitmix64 sites (0x94D049BB133111EB) |
|------------|--------------|---------------------------------------|
| a.dll      |      —       |    **439**                            |
| b.dll      |      —       |  **1,390**                            |
| driver.sys |  **802**     |      —                                |

Driver = MurmurHash3. User-mode = splitmix64. Different hash families per
protection domain. Custom seed `0x08266e79a7b37da5` observed in driver chain.

---

## Layer 4 — Rolling-key XOR on VIP operands

Nine per-handler XOR keys recovered by VMPLift across the three binaries.
Dispatcher formula confirmed:

```
next_handler = ctx[0xC0] + new_VIP + per_handler_KEY3
```

Where `ctx[0xC0]` is the VM-context base pointer (in R12). VIP operand bytes
are XORed with the handler's `KEY3` before being added to the base.

Documented keys live in `VMPROTECT_DEVIRT_COMPLETE.md`; summary count = 9
distinct 8-byte keys across 31 virtualized entries lifted.

---

## Layer 5 — SHA-NI hardware crypto

Count of `sha256rnds2` (`0F 38 CB`) literal byte sequences in each binary:

| Binary     | sha256rnds2 sites |
|------------|-------------------|
| a.dll      |     **7**         |
| b.dll      |    **33**         |
| driver.sys |    **64**         |

Driver has the heaviest SHA-256 presence. Pairs with observed `sha1msg1`,
`sha1msg2`, `sha1nexte`, `sha256msg1`, `sha256msg2` — full SHA-NI instruction
set. Likely used for:

1. Integrity hashing of the mapped b.dll region (driver side).
2. Signature verification against the Anti-Cheat Integrity CA11 chain.
3. Runtime image attestation sent to EOS backend.

---

## Combined footprint

```
                   VMP        inline-obf   hash-dispatch   SHA-NI
                   exits      pointers     constants       rnds2
driver.sys         2,865      6,909        802 fmix        64
b.dll              1,093     12,128        1,390 splitmix  33
a.dll                 41      4,278          439 splitmix   7
```

**Total inline-obf sites across the 3 PEs = 23,315** (corrected per `CORRECTIONS.md` §6, both REX.B variants; first-revision figure was ~19,400), which is the
floor on how much static deobfuscation work the sample demands. Each VMP
handler exit is one semantic op (per the 24-handler lift of `0x140004ef0`);
each inline-obf site is one pointer resolution.

---

## Status

- Layer 1 — **lifted 24/N handlers for 1 driver entry via VMPLift**, LLVM IR
  produced (`entry_140004ef0.ll`, 999 lines). Scaling to all 31 entries
  pending (max-handlers cap + alternative VIP seedings).
- Layer 2 — **solver written in principle** (const64 and base are literal in
  the stream), needs per-function seed inference pass.
- Layer 3 — **802 driver sites pinpointed** (Murmur), name→hash table not yet
  recovered; needs b.dll runtime context to populate.
- Layer 4 — **9/∞ keys recovered**. More appear per entry; mass-trace feeds
  the VMPLift pass.
- Layer 5 — **crypto instruction sites catalogued**, upstream callers
  identified but concrete message→digest flow needs dynamic trace.

All counts above are reproducible: re-run the obfuscation layer analysis
block in `stage14_decrypt_hunt.py`'s companion `obf_layer_scan.py` pass.
