# Captured-build minifilter name/access policy at RVA 0x82dd2

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Closure statement

The 2,335-byte native policy body, all constant-key direct and split dispatches it reaches, its 41-record extension table, the native callback bodies, the Startup fallback, and the deny-snapshot helper are closed against the exact loaded image. Protected callback stubs are resolved to their exact delegate RVAs; their VM-mediated inner predicates remain explicitly unknown.

Evidence labels in this report follow `analysis.json`: exact resident bytes and arithmetic, derived-exact semantic reconstruction, inference, and unknown.

## Image identity

- Loaded image SHA-256: `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`
- Base: `KVA-0001`
- Size: `0x2ae7000`
- Entry: `0x82dd2..0x836f1`
- Entry seed / mix: `0x60460f80c282d33e` / `0xf1a6651f73d0aea8`
- Shared split key: `0xf409cdb9edccab83`
- Acquisition boundary: the already captured memflow loaded image only; this package performs no guest writes, hooks, injection, instrumentation, or request generation.

## Exact decision body

1. A valid caller supplies `(seed, desired_access, FLT_FILE_NAME_INFORMATION*, Thread*)`. The body resolves `IoGetFileObjectGenericMapping` and `RtlMapGenericMask`, then normalizes desired access in place.
2. It initializes the extension digest to resident SHA1(empty), `da39a3ee5e6b4b0d3255bfef95601890afd80709`. When `NamesParsed & 0x2`, `Extension.Buffer != NULL`, and `Extension.Length != 0`, it hashes the exact UTF-16LE extension bytes case-sensitively.
3. It linearly compares the 20-byte digest against 41 records at RVA `0x2fd460`, stride `0x90`.
4. On a match it enters a critical region, exclusively acquires the push lock at record `+0x20`, increments `+0x28` when mapped access intersects `0x89` (`FILE_READ_DATA/LIST_DIRECTORY | FILE_READ_EA | FILE_READ_ATTRIBUTES`), increments `+0x2c` when access intersects `0x10116` (`FILE_WRITE_DATA/ADD_FILE | FILE_APPEND_DATA/ADD_SUBDIRECTORY | FILE_WRITE_EA | FILE_WRITE_ATTRIBUTES | DELETE`), invokes the callback at `+0x18`, releases the lock, and leaves the critical region.
5. Callback result `1` invokes RVA `0x836f1` for the deny snapshot and returns `1`; every other callback result returns `2`.
6. If no record matches and mutation access is present, it applies the decoded Startup parent-component predicate described below; a match returns `1`, otherwise `2`.

The valid-input return contract is exact in the outer consumer: `1` is the deny decision and `2` is the no-deny decision. The `NameInfo == NULL` epilogue path restores an uninitialized `r13d`, so no stable value is assigned to that invalid-caller path.

## Main dispatch closure

| Call RVA | Role | Mechanism | Resolved target | Export alias |
|---:|---|---|---|---|
| `0x82eb8` | resolve_generic_mapping | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x82ef7` | generic_mapping | split_pointer_dispatch | `KVA-0081` | IoGetFileObjectGenericMapping |
| `0x82f4b` | resolve_map_generic_access | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x82f90` | map_generic_access | split_pointer_dispatch | `KVA-0082` | RtlMapGenericMask |
| `0x830c4` | sha1_extension_update | direct_keyed_dispatch | `0xaa94` | internal EAC RVA |
| `0x83108` | sha1_extension_final | direct_keyed_dispatch | `0xacb8` | internal EAC RVA |
| `0x83217` | resolve_critical_region_enter | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83256` | critical_region_enter | split_pointer_dispatch | `KVA-0083` | KeEnterCriticalRegion |
| `0x832a1` | resolve_push_lock_acquire | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x832e5` | push_lock_acquire | split_pointer_dispatch | `KVA-0084` | ExAcquirePushLockExclusiveEx |
| `0x8337b` | resolve_push_lock_release | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x833bf` | push_lock_release | split_pointer_dispatch | `KVA-0085` | ExReleasePushLockExclusiveEx |
| `0x83407` | resolve_critical_region_leave | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83446` | critical_region_leave | split_pointer_dispatch | `KVA-0086` | KeLeaveCriticalRegion |
| `0x834a6` | deny_snapshot | direct_keyed_dispatch | `0x836f1` | internal EAC RVA |
| `0x836ac` | parent_component_match | direct_keyed_dispatch | `0x81fd8` | internal EAC RVA |

Every external target above maps by exact VA equality to exports in captured `ntoskrnl.exe` (SHA-256 `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27`). Each split row in `analysis.json` also preserves both pointer-table RVAs, both resolved source RVAs and qwords, the intermediate split pointer, low component, high component, shift, and modulus.

The fixed relative calls are also closed: main-body `0x82fe6/0x8304b → memmove`, `0x83075/0x83547/0x836b9 → memset`, and `0x83197 → memcmp`; helper `0x83919/0x83c10 → memset` and `0x8395f/0x83cba → memmove`. Their resident targets are exactly `0x259000`, `0x2592c0`, and `0x258f00` respectively.

The exact `FLT_FILE_NAME_INFORMATION` offsets consumed are `NamesParsed +0x02`; `Name.Length/+0x08`, `Name.MaximumLength/+0x0a`, `Name.Buffer/+0x10`; `Extension.Length/+0x38`, `Extension.Buffer/+0x40`; and `ParentDir.Length/+0x68`, `ParentDir.Buffer/+0x70`.

## Extension transformation and table

The state source at RVA `0x2eac2c` is `0123456789abcdeffedcba9876543210f0e1d2c3` and the default digest source at `0x2bcaa8` is SHA1(empty). RVA `0xaa94` performs extension streaming, RVA `0xacb8` finalizes, RVA `0xb068` is the stream-update implementation, and RVA `0xb276` is the compression implementation. Every listed preimage below was independently re-hashed with SHA1 over UTF-16LE and compared to the exact resident record bytes.

| # | Extension | SHA1(UTF-16LE) | Callback | Delegate | Recovered policy |
|---:|---|---|---:|---:|---|
| 0 | `bmp` | `334952f55dbd0d53ed7447432dfeb0d893bd7ccf` | `0x808ff` | — | return_1_iff_mapped_access_and_0x10116_nonzero_else_2 |
| 1 | `png` | `3833f7aec492e9b13522cc39bb90e8300610029f` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 2 | `zip` | `a25dd75eb593db9a5c39874652119c6a8238cd0c` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 3 | `7z` | `480882a527c376248599f1e500a62504db0d8c43` | `0x809b2` | — | always_return_1 |
| 4 | `pptx` | `6ea4d39bcaf8e6e41cb9f13c1818596e42bb5e27` | `0x809b2` | — | always_return_1 |
| 5 | `dll` | `8a0645b622b164aaf1b9d341b003cec9e92fdd62` | `0x808ff` | — | return_1_iff_mapped_access_and_0x10116_nonzero_else_2 |
| 6 | `exe` | `15662e0898110cff8ff92a40c5368a224e812257` | `0x808ff` | — | return_1_iff_mapped_access_and_0x10116_nonzero_else_2 |
| 7 | `lnk` | `01b222c8830028bbb46acab7636b2664bd35fd86` | `0x808ff` | — | return_1_iff_mapped_access_and_0x10116_nonzero_else_2 |
| 8 | `doc` | `41483e6d16ff9cd7ea5b93894b4883de8e7b6992` | `0x809b2` | — | always_return_1 |
| 9 | `docx` | `a974384368e2bb947f521878a23eea025830c8e3` | `0x809b2` | — | always_return_1 |
| 10 | `jpg` | `88f1bd8c260cf805c45ea4264672a6afb579de27` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 11 | `jpeg` | `3b5b4700dffce53ffb81288d310d59921a9f8493` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 12 | `mpg` | `03f217faeaa5934f3ce92b131bd13fe7ce5807b5` | `0x809b2` | — | always_return_1 |
| 13 | `mp4` | `1251f172c24132659f7f27dc664e5ae8768612b4` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 14 | `avi` | `73ffe9e26f28f551a50e9747bc98643265e03579` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 15 | `ppt` | `fb74b0a1dae6c4d7ed31946868fbaefc080c82ce` | `0x809b2` | — | always_return_1 |
| 16 | `xlsx` | `ac4b72972379e1ad3ddd14ff211e0c28799e35fe` | `0x809b2` | — | always_return_1 |
| 17 | `xls` | `d7d353d56aca04859b161663908264ae3698f535` | `0x809b2` | — | always_return_1 |
| 18 | `gz` | `cf395f79984fd9863c27b5b3c5defe2992a1e7fb` | `0x224c7e` | `0x3b854b` | protected_delegate_inner_semantics_unknown |
| 19 | `db` | `dbf7ccc25db4f8fed1e6f9b6a5794ba0b471b246` | `0x224cb5` | `0x3da1d9` | protected_delegate_inner_semantics_unknown |
| 20 | `py` | `1d33844af39d5f0f058b2cfe706da0f328d1fc95` | `0x809b2` | — | always_return_1 |
| 21 | `pyc` | `bf63abd418a9a4496a412bdc93e3c0eb8fb6afae` | `0x809b2` | — | always_return_1 |
| 22 | `c` | `5b9fe05484b470b354696b4f06c3b12f71b5bb4a` | `0x809b2` | — | always_return_1 |
| 23 | `cpp` | `2319b21f03d7ee8719f9ace8f9439e496f16bde1` | `0x809b2` | — | always_return_1 |
| 24 | `h` | `0cd979583b209ce71603efc4a398e6a9efa8d872` | `0x809b2` | — | always_return_1 |
| 25 | `hpp` | `ca1f2a45c825183954323d49417847237946e1c6` | `0x809b2` | — | always_return_1 |
| 26 | `js` | `7928d7c5809550dde86880a4bd11a7d7f1dc7dc6` | `0x809b2` | — | always_return_1 |
| 27 | `html` | `d693b608c349882961b1c9f46f8bad4a28983ee4` | `0x809b2` | — | always_return_1 |
| 28 | `htm` | `649d5717434cc785baa4421598fb74c7b9fc017c` | `0x809b2` | — | always_return_1 |
| 29 | `bat` | `23ea3cd1a16916511f3e2f8dfd02451bc57b1f7d` | `0x809b2` | — | always_return_1 |
| 30 | `cmd` | `855fed6e03442fbb3af914ffbfa9da82813817a1` | `0x809b2` | — | always_return_1 |
| 31 | `txt` | `216233785c4f99f9cb70614b8fb4769281fa4344` | `0x224ced` | `0x38d0f0` | protected_delegate_inner_semantics_unknown |
| 32 | `hta` | `8ced6d10c38277b83cd72202ea3b495304a6a02f` | `0x809b2` | — | always_return_1 |
| 33 | `vbe` | `ee4e65a07be4a7aa3d920ffec9a565a2f3b622c1` | `0x809b2` | — | always_return_1 |
| 34 | `vbs` | `49539068331838b4de2e9588309ce8d1701d4b68` | `0x809b2` | — | always_return_1 |
| 35 | `wsf` | `b4338a55da29b0eea4a6026ecd1ef2b0fd8ff8f6` | `0x809b2` | — | always_return_1 |
| 36 | `wsc` | `12786907070f75648fd9cdf7146715f43adf3225` | `0x809b2` | — | always_return_1 |
| 37 | `wsh` | `bab78e0a7ee73b559e975bd49ea2889a8cfefb35` | `0x809b2` | — | always_return_1 |
| 38 | `scr` | `ce5231d5fdfc8804f35cba8cf13a681d368d5ac9` | `0x809b2` | — | always_return_1 |
| 39 | `msi` | `f46425d9f070fd4cc374a3b61285913d9f8a5057` | `0x809b2` | — | always_return_1 |
| 40 | `(empty)` | `da39a3ee5e6b4b0d3255bfef95601890afd80709` | `0x224d20` | `0x4034d8` | protected_delegate_inner_semantics_unknown |

The exact callback partition is:

- Native access-mask callback `0x808ff`: `bmp`, `dll`, `exe`, `lnk`. It returns `1` iff mapped access intersects `0x10116`; otherwise `2`.
- Native unconditional callback `0x809b2`: the 27 rows shown with `always_return_1`.
- Protected common stub `0x224c7e → 0x3b854b`: `png`, `zip`, `jpg`, `jpeg`, `mp4`, `avi`, `gz`.
- Protected dedicated stubs: `db: 0x224cb5 → 0x3da1d9`, `txt: 0x224ced → 0x38d0f0`, and empty/no extension: `0x224d20 → 0x4034d8`.

The `avi` membership is taken directly from record 14's callback pointer and is covered by a regression test.

## Record layout and mutations

| Offset | Size | Type | Meaning |
|---:|---:|---|---|
| `0x0` | 20 | bytes | SHA1(extension UTF-16LE) |
| `0x14` | 4 | padding | zero in capture |
| `0x18` | 8 | function pointer | policy callback |
| `0x20` | 8 | EX_PUSH_LOCK | per-record lock |
| `0x28` | 4 | u32 | mapped_access & 0x89 count |
| `0x2c` | 4 | u32 | mapped_access & 0x10116 count |
| `0x30` | 4 | u32 | callback-private mutable field |
| `0x34` | 4 | u32 | deny snapshot call count |
| `0x38` | 2 | u16 | retained Name.Length |
| `0x3a` | 2 | u16 | retained buffer capacity |
| `0x40` | 8 | wchar pointer | retained name buffer |
| `0x48` | 64 | qword[8] | RtlWalkFrameChain snapshot |
| `0x88` | 4 | u32 | derived process-context age in ms |
| `0x8c` | 4 | u32 | original desired access snapshot |

All 41 captured mutable record states are preserved per row in `analysis.json`. These are captured live values, not claimed initialization values. In particular, the protected common callback rows contain nonzero runtime counters; field `+0x30` is proven mutable but its private meaning is not recovered.

## Startup fallback

The body decodes the exact 94-byte source at `0x2bcabc` to `\Microsoft\Windows\Start Menu\Programs\Startup` plus a UTF-16 NUL. The transformation is 23 little-endian dwords XORed with a rolling state starting at `0x1257ed81`; each step applies `state = ROL32(state*0x41c64e6d + 0x3039, 28)`. The final two bytes are XORed with successive bytes of `0xa253639f`.

The fallback requires mapped access `& 0x10116`, `NamesParsed & 0x8`, a non-null ParentDir buffer, and nonzero ParentDir length. RVA `0xd1839` performs a bounded UTF-16 substring scan with `(candidate ^ needle) & 0xffdf == 0`, giving ASCII-letter case insensitivity for this literal. RVA `0x81fd8` additionally requires the following code unit to be NUL or backslash.

## Deny snapshot helper

RVA `0x836f1` increments record `+0x34`, acquires the same per-record push lock, and refreshes immediately when retained-path metadata is incomplete. Once a retained path exists, refresh is sampled only when PRNG result modulo 100 is zero.

A refresh clears 72 bytes at record `+0x48`, conditionally copies `Name.MaximumLength` bytes to the retained path buffer while storing `Name.Length`, resolves Thread→Process→PID, reads process-context `+0x218`, computes `(KeQueryTimeIncrement()*qword[KVA-0087]-timestamp)/10000`, records 8 frames with flags 1, copies 64 frame bytes to record `+0x48`, and stores original desired access at `+0x8c`. Lock release and critical-region exit occur on all local paths. The caller ignores the helper's return.

### Helper dispatch closure

| Call RVA | Role | Mechanism | Resolved target | Export alias |
|---:|---|---|---|---|
| `0x837aa` | resolve_critical_region_enter | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x837e9` | critical_region_enter | split_pointer_dispatch | `KVA-0083` | KeEnterCriticalRegion |
| `0x83830` | resolve_push_lock_acquire | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83874` | push_lock_acquire | split_pointer_dispatch | `KVA-0084` | ExAcquirePushLockExclusiveEx |
| `0x838d2` | snapshot_prng | direct_keyed_dispatch | `0x12efd2` | internal EAC RVA |
| `0x839b1` | resolve_thread_to_process | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x839f3` | thread_to_process | split_pointer_dispatch | `KVA-0088` | IoThreadToProcess, PsGetThreadProcess |
| `0x83a47` | resolve_process_id | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83a89` | process_id | split_pointer_dispatch | `KVA-0073` | PsGetProcessId |
| `0x83ac5` | process_context_lookup | direct_keyed_dispatch | `0xdfce7` | internal EAC RVA |
| `0x83b32` | resolve_time_increment | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83b71` | time_increment | split_pointer_dispatch | `KVA-0089` | KeQueryTimeIncrement |
| `0x83be5` | process_context_release | direct_keyed_dispatch | `0xe0314` | internal EAC RVA |
| `0x83c5a` | resolve_walk_frames | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83cac` | walk_frames | split_pointer_dispatch | `KVA-0090` | RtlWalkFrameChain |
| `0x83d08` | resolve_push_lock_release | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83d4c` | push_lock_release | split_pointer_dispatch | `KVA-0085` | ExReleasePushLockExclusiveEx |
| `0x83d94` | resolve_critical_region_leave | direct_keyed_resolver | `0x16a9a0` | internal EAC RVA |
| `0x83dd3` | critical_region_leave | split_pointer_dispatch | `KVA-0086` | KeLeaveCriticalRegion |

The nested PRNG at `0x12efd2` uses state RVA `0x305160`, seeds a zero state from RDTSC low32, reuses split key `0xf409cdb9edccab83`, and resolves `RtlRandomEx` exactly.

## Exact byte regions

| Region | RVA range | Bytes | SHA-256 |
|---|---|---:|---|
| name_policy | `0x82dd2..0x836f1` | 2335 | `b93f2299c9a69ff9654cfd1d173b31cf7ef150a4b348a79b39ea2532891d7b93` |
| deny_snapshot_helper | `0x836f1..0x83de7` | 1782 | `dff4dd9ea4ce254fe184b8d150b80c1e9fa7054cdc1cf14bb3f4a7b46b2bbbdc` |
| parent_component_matcher | `0x81fd8..0x82102` | 298 | `f99316b88010991d6a0bc4ab5bf6c5a5c804b1886e4f18d92e8c2b122b63399e` |
| masked_wide_substring_search | `0xd1839..0xd18e1` | 168 | `c4aeb4a57989fbde2f72ffef68461dc448a5579559859cf1c185bd7574cf5a09` |
| native_access_callback | `0x808ff..0x8090e` | 15 | `8b6d1a82914f15522599632650af7fc77312f72fb3406a76490e9f943996064e` |
| native_always_deny_callback | `0x809b2..0x809b8` | 6 | `2db31f4e09597946e56e859813bfdad7046d457c32332c3a882654d1e3ffdf67` |
| sha1_extension_update | `0xaa94..0xacb8` | 548 | `27e9a3429b5a77f5deb8de2ce63893778238554eaf0f1b5192385805b6b3700c` |
| sha1_extension_final | `0xacb8..0xb068` | 944 | `88acae1cdfdfa0e600f93712935f6675b0e8c6525da0b5dcc7dea433a62787c6` |
| sha1_stream_update | `0xb068..0xb275` | 525 | `5edb93f2ceb4c1a1c915b79af463afec1d56df45dcc40bd44c6a08d2f493cac1` |
| sha1_compression | `0xb276..0xc8b3` | 5693 | `717ff5577bac8345e9cd8568963ecf91e6edb331c8a1b35f44bb7cdab5f7eb49` |
| snapshot_prng | `0x12efd2..0x12f15d` | 395 | `f2f9d03107b9b63f0c097c73e0e4e04a16ac67310e54b4d240de871c0a251beb` |
| extension_records | `0x2fd460..0x2feb70` | 5904 | `5ced162e978d950bdc0a8fe6e051d3e9b9b857cdf20fc0603ff91db57b4343c7` |
| startup_component_encoded | `0x2bcabc..0x2bcb1a` | 94 | `0e80adf03c279ab71353c298db70df3ce0aea4ecd9a2b3c8746de14948b2a29a` |
| protected_callback_stub_common | `0x224c7e..0x224c83` | 5 | `f1328248834fad6e6b58c75fc731dacccbfe49c12cd218055bf881b18d582be6` |
| protected_callback_stub_db | `0x224cb5..0x224cba` | 5 | `748f31f5679dc844e2b3b4b354bdf122046b626ab7044f4865d92adba65e73a1` |
| protected_callback_stub_txt | `0x224ced..0x224cf2` | 5 | `58ec40831f43e1d14c8dd58cff4f8672e846b00759749c43fa68a77693c592c2` |
| protected_callback_stub_empty | `0x224d20..0x224d25` | 5 | `b705d9bef47addca9f7c2f559a798cb1e0002cd6af50a45844a77beb60e35cd2` |

The corresponding `.bin` slices are under `exact-regions/`; `disassembly.txt` is regenerated directly from the captured loaded image with binary RVA mapping (no PE raw-file offset translation).

## Explicit recovery boundaries

- **protected delegate bodies at RVAs 0x3b854b, 0x3da1d9, 0x38d0f0, 0x4034d8** — known: exact table membership and direct stub targets; unknown: inner return predicates and mutations after the VM/context-save bridge.
- **NameInfo == NULL branch at RVA 0x82e24** — known: branches to epilogue; unknown: stable return value because restored r13d is not initialized on that invalid-caller path.
- **record+0x30 callback-private u32** — known: exact offset and captured values; unknown: semantic purpose and protected-callback update rule.
- **process context lookup/release helpers** — known: exact targets, keys, PID input, context+0x218 read, and release call; unknown: full context object schema and lookup ownership internals.

These boundaries are not filled with behavioral guesses. Everything outside them in this report is backed by exact bytes, resolver arithmetic, export equality, or a deterministic derived-exact model checked against those bytes.
