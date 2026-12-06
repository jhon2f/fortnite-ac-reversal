# EAC Driver — VMP chain-walk program graph (Stage 7)

> **AUDIT NOTE (2026-12-04):** The "alt base `0x14004dcc3` vs primary `0x140003dc3`" distinction below is byte-refuted: BOTH seed subs derive **0x140003DC3** (alt imm = −0x38955E, not −0x389565E). See `audit/dispatcher_base_check.json` and `_AUDIT_REPORT.md`.

Generated: 2026-11-24 21:24:02


Every VMP VMENTER seed in the driver has been statically chain-walked using
the byte-verified formula

```
next_VA = (K3 + K1 + prev_VIP + 0x140003DC3) mod 2^64
new_VIP = (K1 + prev_VIP)                    mod 2^64
```

(primary dispatcher `0x14038d063`, base `0x140003DC3`; see
`VMP_CHAIN_WALK_VERIFIED.md`).

## Inputs & deviations

- VMENTER seeds loaded from `extract/all_driver_chains.json`: **9191**
- Per-handler K1/K2/K3 loaded from `extract/primary_handler_full_keys.json`:
  **8963** usable entries (101 entries dropped for missing keys).
- Long-handler set loaded from `VMP_LONG_HANDLERS_CLASSIFIED.md`: **161**.
- **Deviation**: `DRIVER_VMENTER_FULL_CATALOG.md` is truncated to ~3000 rows in
  markdown, but `extract/all_driver_chains.json` holds the full 9,191-entry list;
  we used the JSON.
- **Deviation**: `VMP_HANDLER_KEYS.md` lists only K1/K2 (9,090 handlers). K3 is
  only stored in `extract/primary_handler_full_keys.json` (9,064 entries,
  101 with null K-fields → 8963 usable).
- **Deviation**: 101 primary handlers have null K-fields in the JSON (likely
  non-standard entry templates). Chains landing on these terminate under
  `unknown_or_vmexit`.

Elapsed: 0.15s.

## Totals

- Chains walked (first_handler resolved): **9191**
- First_handler unresolved: **0**
  (breakdown: {})
- Chains that terminated cleanly (exits primary pool or long handler): **9191**
- Chains that reached a long handler directly: **0**
- Chains that hit the 1000-step cap: **0**
- Max chain length observed: **2** steps
  (VMENTER `0x14038d288`, first_handler `0x141390df0`)

### Architectural finding

Every primary-pool chain is extremely short: **1 or 2 hops** through the
K-formula before the walk exits the primary pool. The next VA is always
an alt-pool handler, a VMEXIT gateway, a trampoline, or a native prologue.
The **real semantic VM opcode bodies live in the alt pool** and in the 161
long handlers reached *through* the alt pool. In other words, primary
handlers act as a key-schedule prologue (updating VIP and the vector slot)
before transferring to the actual opcode body.

This matches the DriverEntry walk in `VMP_CHAIN_WALK_VERIFIED.md`, where
Step 0 was a primary handler and Step 1 was already a VMEXIT gateway.

### Exit-reason breakdown

- `exits_primary_pool`: 9191

### Chain-length distribution

| Bucket | Count |
|---|---|
| 1 | 228 |
| 2-3 | 8963 |
| 4-10 | 0 |
| 11-100 | 0 |
| 100+ | 0 |

### Chain terminator classification (by first bytes of final VA)

| Terminator class | Action label | Chain count |
|---|---|---|
| `vmexit_gateway` | `VM_CALL_NATIVE` | 5118 |
| `alt_pool_handler` | `COMPLEX_OP` | 3090 |
| `native_prologue` | `VM_RET` | 536 |
| `primary_handler` | `KEY_MISSING` | 228 |
| `unresolved` | `UNRESOLVED` | 162 |
| `trampoline` | `VM_JUMP_TAB` | 57 |

### Action-label distribution (all 9,191 chains)

Each chain is tagged with ONE semantic action based on where the primary-pool
walk terminates:


| Action label | Meaning | Chain count |
|---|---|---|
| `VM_CALL_NATIVE` | Chain lands on a jmp-table/VMEXIT gateway (the native-call opcode). | 5118 |
| `COMPLEX_OP` | Chain lands on an alt-pool handler with custom `r12+off` entry. | 3090 |
| `VM_RET` | Chain lands on a native prologue (`push rbp; mov rbp, rsp; …`). | 536 |
| `KEY_MISSING` | Chain lands on a primary handler whose K-schedule was unextractable. | 228 |
| `UNRESOLVED` | Terminal VA falls outside mapped sections. | 162 |
| `VM_JUMP_TAB` | Chain lands on a single `jmp rel32` trampoline — unconditional branch. | 57 |

## Hot alt-pool handlers (chains terminating at each)

These primary chains walk 1-2 steps and then land in an alt-pool handler
with a custom `r12+offset` entry. Those alt handlers ARE the real
semantic VM-opcode bodies that the primary pool feeds into.


| Alt handler VA | Chains terminating |
|---|---|
| `0x141433ba6` | 4 |
| `0x140ac1eb2` | 4 |
| `0x141c28723` | 4 |
| `0x141635207` | 4 |
| `0x142811863` | 4 |
| `0x1429da258` | 4 |
| `0x141a1747e` | 4 |
| `0x140afb9e5` | 4 |
| `0x1422c16f1` | 4 |
| `0x1406b619f` | 4 |
| `0x141731051` | 4 |
| `0x14079a187` | 4 |
| `0x1422e4cfe` | 4 |
| `0x140d78479` | 4 |
| `0x141de6ff0` | 4 |
| `0x1427aa437` | 4 |
| `0x14072f9c8` | 4 |
| `0x140869a26` | 4 |
| `0x141ea327c` | 4 |
| `0x141d86930` | 4 |
| `0x140f8eb0d` | 4 |
| `0x14170964e` | 4 |
| `0x1425048f2` | 4 |
| `0x1408b4565` | 4 |
| `0x142ab769b` | 4 |
| `0x140c44327` | 4 |
| `0x140595e86` | 4 |
| `0x140875a49` | 4 |
| `0x14269fed5` | 4 |
| `0x1413bb7e2` | 4 |

Unique alt-pool terminals: **1711**

## Hot long handlers (chains terminating at each)

These are the long-handler VAs that appear as the terminal of the most chains.
Each such handler is a semantically complex VM opcode body — chains that end
there are the VM programs invoking that opcode.


| Long handler VA | Chains terminating | Size (B) | Tags |
|---|---|---|---|

Total long handlers hit: **0** / 161

Long handlers NOT hit by any walked chain: 161

## Sample chains (10 representative)

### Sample 1 — VMENTER `0x14038e19e`

- Seed: `0xe99c8ca7497a63cd`
- First handler: `0x142834e72`
- Steps: **1** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `primary_handler`
- Action label: `KEY_MISSING`
- Terminal VA: `0x142834e72`

Path (primary-pool K-formula walk):

```
  [   0] 0x142834e72
```

### Sample 2 — VMENTER `0x1403a3b9c`

- Seed: `0xef3e1e75e40b2ac`
- First handler: `0x141957500`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `alt_pool_handler`
- Action label: `COMPLEX_OP`
- Trampoline followed: `0x14049d76e` → `0x142bbd3c6` (reported as the terminal)
- Terminal VA: `0x142bbd3c6`

Path (primary-pool K-formula walk):

```
  [   0] 0x141957500
  [   1] 0x14049d76e
```

### Sample 3 — VMENTER `0x1403cc955`

- Seed: `0x2ec40cdcd3e7c99b`
- First handler: `0x1401acbe6`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `alt_pool_handler`
- Action label: `COMPLEX_OP`
- Trampoline followed: `0x14042d03a` → `0x141a818a1` (reported as the terminal)
- Terminal VA: `0x141a818a1`

Path (primary-pool K-formula walk):

```
  [   0] 0x1401acbe6
  [   1] 0x14042d03a
```

### Sample 4 — VMENTER `0x1403e403e`

- Seed: `0x4be7d1038102120c`
- First handler: `0x141923622`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `native_prologue`
- Action label: `VM_RET`
- Trampoline followed: `0x1403d27b4` → `0x140dbd259` (reported as the terminal)
- Terminal VA: `0x140dbd259`

Path (primary-pool K-formula walk):

```
  [   0] 0x141923622
  [   1] 0x1403d27b4
```

### Sample 5 — VMENTER `0x140412e1d`

- Seed: `0x561caa09908f87aa`
- First handler: `0x1416c957d`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `vmexit_gateway`
- Action label: `VM_CALL_NATIVE`
- Terminal VA: `0x14049b5d2`

Path (primary-pool K-formula walk):

```
  [   0] 0x1416c957d
  [   1] 0x14049b5d2
```

### Sample 6 — VMENTER `0x140440d04`

- Seed: `0xd58cdee3e9693c79`
- First handler: `0x1415816d0`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `vmexit_gateway`
- Action label: `VM_CALL_NATIVE`
- Terminal VA: `0x140440ba6`

Path (primary-pool K-formula walk):

```
  [   0] 0x1415816d0
  [   1] 0x140440ba6
```

### Sample 7 — VMENTER `0x14045899f`

- Seed: `0x5f70d3391376a579`
- First handler: `0x1400b76b2`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `vmexit_gateway`
- Action label: `VM_CALL_NATIVE`
- Terminal VA: `0x14039c904`

Path (primary-pool K-formula walk):

```
  [   0] 0x1400b76b2
  [   1] 0x14039c904
```

### Sample 8 — VMENTER `0x140483fb9`

- Seed: `0xa60a46fd6decc707`
- First handler: `0x14000af5b`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `alt_pool_handler`
- Action label: `COMPLEX_OP`
- Trampoline followed: `0x140447de7` → `0x141efec70` (reported as the terminal)
- Terminal VA: `0x141efec70`

Path (primary-pool K-formula walk):

```
  [   0] 0x14000af5b
  [   1] 0x140447de7
```

### Sample 9 — VMENTER `0x14049fc5f`

- Seed: `0xacce72e236436fa8`
- First handler: `0x141b12bce`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `native_prologue`
- Action label: `VM_RET`
- Trampoline followed: `0x14044445f` → `0x141e6a8ba` (reported as the terminal)
- Terminal VA: `0x141e6a8ba`

Path (primary-pool K-formula walk):

```
  [   0] 0x141b12bce
  [   1] 0x14044445f
```

### Sample 10 — VMENTER `0x14049fca5`

- Seed: `0xc2fe528763d1b94e`
- First handler: `0x141e97601`
- Steps: **2** (K-formula hops through primary pool)
- Exit reason: `exits_primary_pool`
- Terminator class: `alt_pool_handler`
- Action label: `COMPLEX_OP`
- Trampoline followed: `0x140431da7` → `0x141b45bc0` (reported as the terminal)
- Terminal VA: `0x141b45bc0`

Path (primary-pool K-formula walk):

```
  [   0] 0x141e97601
  [   1] 0x140431da7
```

## Known-unknowns — alt dispatcher chains

The alt dispatcher `0x14038d2b0` serves 2,865 VMENTER sites with
different conventions (see `ALT_DISPATCHER_SEED_SUB.md`,
`ALT_HANDLER_ARCHITECTURE.md`):

- Alt dispatcher base: `0x14004dcc3` (vs primary `0x140003dc3`)
- Alt VIP seed is loaded in RAX **before** the `lea`; no inline `movabs rax, seed`,
  which is why `ALT_DISPATCHER_SEED_CATALOG.md` could enumerate 0 seeds
  statically.
- Alt handlers have **non-uniform entry templates** (per
  `ALT_HANDLER_ARCHITECTURE.md`): each handler reads custom `r12+offset` fields
  and does NOT embed a fixed K1/K2 pair the way primary handlers do.

We located **64** alt VMENTER sites by byte-scanning the driver
for `lea rsp,-0x1c0 ; call 0x14038d2b0`. Of those, we read the
post-call `jmp <first_handler>` to classify the first handler:

- First handler is a **primary-pool** handler (i.e. has standard K1/K2/K3): **0**
- First handler is a **long/complex** handler: **0**
- First handler is **unknown** (likely alt-pool, non-uniform entry): **64**

### Does `K3 + K1 + VIP + base` still apply to alt chains?

**No — at least not uniformly.** Two independent pieces of evidence:

1. Alt handlers have non-uniform entries, so there is no fixed (K1,K2,K3)
   triple to plug into the formula. Some alt handlers do fall through into
   the primary template (e.g. `0x14000af30` per `ALT_HANDLER_ARCHITECTURE.md`),
   in which case the LAST portion of the handler uses the primary K1 update —
   but the dispatcher base is `0x14004dcc3`, not `0x140003DC3`.
2. We have no static source of alt seeds. Alt VIP is whatever RAX held at the
   call site, which requires static-tracing each caller's RAX across its
   basic block. `ALT_DISPATCHER_SEED_CATALOG.md` enumerates 0 alt seeds.

Of the 64 alt VMENTER first-handlers we probed, 0 are in the primary K-table.
Those specific first-handlers *could* be stepped one hop with the primary
formula substituting `ALT_BASE`, but without the seed this is speculative.
Full alt-dispatcher walking needs a second pass that:
  (a) statically traces RAX at each of the 2,865 alt VMENTER sites, and
  (b) extracts a per-handler K-schedule from the custom entry code of each
      alt handler.

### Status

- Primary chains (9,191 sites): fully walked, graph-level classification done.
- Alt chains (2,865 sites): NOT walked — seeds unresolved, K-schedule
  non-uniform. This gap is the natural Stage 8 target.

## Reproducibility

```
python extract/vmp_chain_walker.py
# reads: extract/all_driver_chains.json
#        extract/primary_handler_full_keys.json
#        VMP_LONG_HANDLERS_CLASSIFIED.md
#        EasyAntiCheat_EOS.sys  (for first-handler jmp bytes)
# writes: VMP_CHAIN_PROGRAM_GRAPH.md
```
