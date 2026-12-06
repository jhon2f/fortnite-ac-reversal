# Stage 85 - Driver FLT Pre-Op DENY-Path Devirtualization Probe

**Target VA:** `0x1403f55b7` (unified FLT pre-op dispatcher for IRP_MJ_CREATE + IRP_MJ_SET_INFORMATION)

**PE sanity:**

- image_base   = `0x140000000`
- size_of_image = `0x2c57000`
- machine      = `0x8664` (AMD64)

---

## 1. Prior-art artifacts mentioning `0x1403f55b7`

Total files hit by literal `1403f55b7`: **19**

| file | size (bytes) |
|---|---:|
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md` | 1115743965 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_500.md` | 350541126 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_PER_INSN_SEMANTIC.md` | 70712316 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED.md` | 38003608 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_REG_DELTAS.md` | 23157220 |
| `C:\Users\user\Downloads\eac\DRIVER_ALL_CHAINS_MANUAL_INTERPRETATIONS.md` | 4732858 |
| `C:\Users\user\Downloads\eac\VMP_ALL_CHAIN_WALKTHROUGHS.md` | 3253658 |
| `C:\Users\user\Downloads\eac\extract\driver_chains_semantic.json` | 2191797 |
| `C:\Users\user\Downloads\eac\DEVIRT_SCALE_INDEX_driver.json` | 1231581 |
| `C:\Users\user\Downloads\eac\extract\all_driver_chains.json` | 1231417 |
| `C:\Users\user\Downloads\eac\devirt_chains\driver\DEVIRT_CHAIN_1403f55b7.md` | 284051 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_devirt_attempt.py` | 28257 |
| `C:\Users\user\Downloads\eac\DRIVER_FLT_PREOP_DISPATCHER.md` | 26276 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_preop_dispatcher.py` | 25480 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_deny_path_probe.py` | 18095 |
| `C:\Users\user\Downloads\eac\DRIVER_FLT_DEVIRT_ATTEMPT.md` | 10897 |
| `C:\Users\user\Downloads\eac\DRIVER_CLUSTER2_AND_HELPERS.md` | 8101 |
| `C:\Users\user\Downloads\eac\DRIVER_FLTREGFILTER_CALLBACKS.md` | 6676 |
| `C:\Users\user\Downloads\eac\extract\driver_flt_devirt_attempt.summary.json` | 297 |

## 2. Opaque VM hashes recovered from devirt output

**Primary artifact:** `C:\Users\user\Downloads\eac\devirt_chains\driver\DEVIRT_CHAIN_1403f55b7.md`

Raw `cmp`-site symbolic 64-bit immediates (after filtering out sign-extended stack-offsets): **9** sites across **9** unique values.

| cmp_va | mnemonic | ops | opaque 64-bit immediate |
|---|---|---|---|
| `0x1424adff0` | `cmp` | `r14, rax` | `0x35467284573dc008` |
| `0x1424ae003` | `cmp` | `r14, rdx` | `0x9e17b4914f047b20` |
| `0x1424ae013` | `cmp` | `r14, rdx` | `0x9e17b4914f047b1f` |
| `0x1424ae540` | `cmp` | `r14, rcx` | `0xa0921edeadbbbb8c` |
| `0x1424ae5a4` | `cmp` | `r8, rax` | `0x8d206f0bd2baf90` |
| `0x1424adff0` | `cmp` | `r14, rax` | `0x84cb3a66ec92e5d6` |
| `0x1424ae003` | `cmp` | `r14, rdx` | `0xed9c7c73e459a0ee` |
| `0x1424ae013` | `cmp` | `r14, rdx` | `0xed9c7c73e459a0ed` |
| `0x1424ae5a4` | `cmp` | `r8, rax` | `0x5856ced35280d55e` |

## 3. fmix64(IRP_MJ_*) table vs opaque hashes

Classic MurmurHash3 64-bit finalizer applied to each `IRP_MJ_*` constant 0x00..0x1b and compared against the opaque constants above.

| IRP_MJ | hex | fmix64 |
|---|---:|---:|
| `IRP_MJ_CREATE` | `0x00` | `0x0000000000000000` |
| `IRP_MJ_CREATE_NAMED_PIPE` | `0x01` | `0xb456bcfc34c2cb2c` |
| `IRP_MJ_CLOSE` | `0x02` | `0x3abf2a20650683e7` |
| `IRP_MJ_READ` | `0x03` | `0x0b5181c509f8d8ce` |
| `IRP_MJ_WRITE` | `0x04` | `0x47900468a8f01875` |
| `IRP_MJ_QUERY_INFORMATION` | `0x05` | `0xd66ad737d54c5575` |
| `IRP_MJ_SET_INFORMATION` | `0x06` | `0xe8b4b3b1c77c4573` |
| `IRP_MJ_QUERY_EA` | `0x07` | `0x740729cbe468d1dd` |
| `IRP_MJ_SET_EA` | `0x08` | `0x46abcca593a3c687` |
| `IRP_MJ_FLUSH_BUFFERS` | `0x09` | `0x91209a1ff7f4f1d5` |
| `IRP_MJ_QUERY_VOLUME_INFORMATION` | `0x0a` | `0x646172442548d30d` |
| `IRP_MJ_SET_VOLUME_INFORMATION` | `0x0b` | `0xefc6be81a1d572c4` |
| `IRP_MJ_DIRECTORY_CONTROL` | `0x0c` | `0x88f52b3844a8b035` |
| `IRP_MJ_FILE_SYSTEM_CONTROL` | `0x0d` | `0xe7be0c27d83d3145` |
| `IRP_MJ_DEVICE_CONTROL` | `0x0e` | `0xba2003bf0a4c771c` |
| `IRP_MJ_INTERNAL_DEVICE_CONTROL` | `0x0f` | `0xd992eebb18cee22d` |
| `IRP_MJ_SHUTDOWN` | `0x10` | `0x5f694972d3c68944` |
| `IRP_MJ_LOCK_CONTROL` | `0x11` | `0xeb269b691ff3fb36` |
| `IRP_MJ_CLEANUP` | `0x12` | `0xf452e46763661434` |
| `IRP_MJ_CREATE_MAILSLOT` | `0x13` | `0xfec2978bc98e5299` |
| `IRP_MJ_QUERY_SECURITY` | `0x14` | `0x9ad494af841c8ae6` |
| `IRP_MJ_SET_SECURITY` | `0x15` | `0x39e2c19bbb925273` |
| `IRP_MJ_POWER` | `0x16` | `0x971940d80d7ee737` |
| `IRP_MJ_SYSTEM_CONTROL` | `0x17` | `0xc77e76236bac4799` |
| `IRP_MJ_DEVICE_CHANGE` | `0x18` | `0xc9761a44f8913a87` |
| `IRP_MJ_QUERY_QUOTA` | `0x19` | `0x7d0048afab056add` |
| `IRP_MJ_SET_QUOTA` | `0x1a` | `0x8707dc23b1c9b4ee` |
| `IRP_MJ_PNP` | `0x1b` | `0x7ed3adb081e15aec` |

**Matches against opaque devirt hashes:** 0

- **No `fmix64(IRP_MJ_*)` value matches any opaque constant in this devirt output.**
  The VM hash on `[r12+0x198]` is therefore NOT a plain MurmurHash3 finalizer
  over the raw `IRP_MJ_*` byte - it is a composite VMP mixing function with
  per-VMENTER salt (seed `0x374acc68cabbc9c5`).

## 4. STATUS_ACCESS_DENIED (0xC0000022) literal scan

**Hits in devirt output:** 0

- No literal `0xC0000022` byte-string surfaces in the lifted pseudocode.
  If the DENY path writes it to `Data->IoStatus.Status`, the write is
  encoded via the VMP arithmetic domain (XOR/IMUL avalanche) and is
  not visible as a native immediate on this one symbolic path.

## 5. FLT_PREOP_COMPLETE / FLT_PREOP_DISALLOW_FASTIO emitter scan

Writes of the small literals `3` or `4` into any qword slot in the lifted pseudocode:

- **`FLT_PREOP_COMPLETE` (= 4) emitters:** 0
- **`FLT_PREOP_DISALLOW_FASTIO` (= 3) emitters:** 0

- No native `= 3`/`= 4` constant write to a qword slot found in this devirt output.

**`mov eax/rax, imm` sites with `imm in {0..5}`** (FLT_PREOP_* return-material):

- (none at the native layer - return values are synthesised via VM-slot writes).

## 6. Honest statement of recoverability

- **The DENY path is NOT directly recoverable from the existing single-path devirt output.**

  - Zero `fmix64(IRP_MJ_*)` constants match any opaque VM hash in the devirt;
    the `[r12+0x198]` discriminator is not a plain MurmurHash3 over the raw
    `IRP_MJ_*` byte. The seed `0x374acc68cabbc9c5` enters the mix.
  - Zero `STATUS_ACCESS_DENIED` (0xC0000022) literals surface in the lifted body.
  - Zero `= 4` (FLT_PREOP_COMPLETE) qword writes surface in the lifted body.
  - The only FLT_PREOP_* material at the native layer is `rax = 1` on the
    taken path (FLT_PREOP_SUCCESS_NO_CALLBACK), which is what Stage 73 saw.

  The DENY branch is **not** stabilised statically from a single symbolic
  execution: Triton took exactly one concrete path through the VMP, and every
  `cmp` outcome was fixed to a scalar - there was no path-split. Recovery of
  the DENY branch requires one of:

    a. per-condition path-split symbolic execution (fork on every `cmp r14, imm64`)
    b. dynamic tracing on a live kernel, intercepting FltMgr dispatch and feeding a
       `IRP_MJ_CREATE` with a blacklisted name against the registered volume
    c. a full VMP-instruction-level decoder keyed by `0x374acc68cabbc9c5`, so the
       VM selector-mix can be inverted for each `IRP_MJ_*` input symbolically

  Until one of those is applied, the DENY path remains blocked by VMP.

## Current controlled baseline update

`FLT_CONTROLLED_PREOP_BASELINE.md` adds WDK-verified structures and ABI-correct
CREATE/SET_INFORMATION inputs. Both complete the VM path and return
`FLT_PREOP_SUCCESS_WITH_CALLBACK` (0), with 8/8 captured-state Unicorn checks each.
This is new input-dependent baseline coverage, but it is **not** a deny path and
does not satisfy the blacklist/live-trace requirement above.
