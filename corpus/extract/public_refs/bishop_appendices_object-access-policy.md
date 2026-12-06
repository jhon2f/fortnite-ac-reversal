# Captured-build EAC OB process/thread handle-policy semantics

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Closure statement

I closed the process and thread pre/post handle-policy paths for the exact captured loaded image, including the protected veneers at RVAs `0xeab72`, `0x7eb1a`, and `0xeb13b`, their exact caller ABIs, DesiredAccess flow, reachable native/internal calls, post gates, state layouts, and bounded cleanup paths. The recovered access transforms are both identity: this captured build does not remove any access bit in these helpers. The process mask `0x000e0eba` selects extra bookkeeping only.

I also corrected a prior attribution: normal `0xeb13b` does not call `0x1cd5a8`, `0xeb35f`, or `0xe0314`. Its protected root writes zero to a local, later reads the same address through a relocated-frame alias, and takes the short return after the single `0x1b092b` lookup. The exact differential witness and both byte regions are frozen in this package.

Evidence labels are strict: `observed_exact` is resident bytes/PE metadata/export equality; `derived_exact` is deterministic control/data flow over those bytes; `synthetic_witness` is a controlled decoded-instruction path, not live state; `unknown` is an explicit capture boundary.

## Phase-3/Phase-4 claim reconciliation

I hash- and schema-bound the earlier Phase-3 OB ledger and both Phase-4 closure ledgers before comparing their claims with this byte-closed lift. The following prior claims remain confirmed:

- Phase 3 ABI offsets, exact PsProcessType/PsThreadType discrimination, current-vs-duplicate process selection, OriginalDesiredAccess non-read, CallContext non-write, and zero pre-callback result are confirmed.
- Phase 3 exact veneers 0xea9b9->0x43fd46 and 0xebd81->0x41c5e7 are confirmed.
- Phase 4 correctly retained U4-OB-HELPERS as unresolved rather than assigning access-bit semantics.

The following claims are explicitly superseded rather than silently inherited:

- Phase 3 attributed the process DesiredAccess write to 0x7eb1a EAX; exact distinct-marker interpretation proves 0xeab72 EAX is written and the 0x7eb1a return is ignored.
- Phase 3 described the post status gate as nonzero failure; exact branch recovery proves NT_SUCCESS(ReturnStatus), so positive nonzero statuses continue.
- Phase 3 placed PID/context work on the ordinary post success path; exact equality recovery shows it is behind helper_eax != GrantedAccess and is therefore infeasible with the captured identity helpers.
- The earlier working model attributed 0x1cd5a8 and 0xeb35f to normal 0xeb13b; exact self-zero alias recovery disproves that attribution.

The Phase-3 source is frozen as `f52661cdad041dd5cc51e49d08c968dc02c8a9e368e05009adb340a365e88122`; Phase-4 unresolved and coverage sources are `12311aa204990a402ca1abeb057fe3eaba20534926c24f16f2fc2870d6de75b3` and `aea512f7b985837aeed27b5a1a74b43dab794a57a536238bab7eb995ee538070`. Phase-4 item `U4-OB-HELPERS` is closed for this captured image. Runtime-populated out-of-image vectors and lists remain bounded unknowns, not helper-semantic gaps.

## Image and acquisition boundary

- Loaded image: `<private-capture-01>/kernel-survey-live/kernel-images/KVA-0003-EasyAntiCheat_EOS.sys-2ae7000.loaded.bin`
- Base / Size: `KVA-0001` / `0x2ae7000`
- SHA-256: `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`
- All work is host-side over the already captured memflow image. No captured driver instruction is executed. No guest write, hook, injection, request generation, or instrumentation occurs.

## Callback ABI and exact outer behavior

The pre callback consumes `POB_PRE_OPERATION_INFORMATION*` in RDX. The recovered offsets are Operation `+0x00`, KernelHandle flag `+0x04 bit 0`, Object `+0x08`, ObjectType `+0x10`, CallContext `+0x18`, Parameters `+0x20`, DesiredAccess `Parameters+0x00`, OriginalDesiredAccess `Parameters+0x04`, and duplicate TargetProcess `Parameters+0x10`.

For handle create (`Operation == 1`) it selects `IoGetCurrentProcess/PsGetCurrentProcess`; for duplicate it selects `DuplicateHandleInformation.TargetProcess`. It compares ObjectType by exact equality with captured `*PsProcessType` and `*PsThreadType`. Other types are untouched. OriginalDesiredAccess is not read, CallContext is not written, and the callback returns `OB_PREOP_SUCCESS (0)`.

For a process object, the pre callback calls `0xeab72`, writes EAX to DesiredAccess, then calls `0x7eb1a`; the follow-up return is ignored. For a thread object it writes the EAX result of `0xeb13b`. The differential markers prove the process write comes from the first helper rather than the follow-up.

## Process primary helper: 0xeab72 -> 0x370ff0

Exact pre ABI: RCX=`0x62266c40473f9301` (post uses `0x09b4e5d2d9bc1d01`); only DL of RDX is semantically initialized to KernelHandle; R8=`0xa204`; R9=Object; caller stack `+0x20` supplies the access DWORD; `+0x28` is `0x680fa1b8f7ac`; `+0x30` is the selected/current process. The return EAX is always the original access DWORD.

The helper always calls `0xeb35f(key=0xbff887bea9c789e6, &local_context, Object)` and releases a non-null local context through `0xe0314`. When `(access & 0x000e0eba) != 0`, it additionally obtains `PsGetProcessId(Object)`, acquires the fast/guarded mutex at EAC VA `KVA-0071`, performs association payload lookup `0x1b18bf`, object query `0x86953`, association insert/update `0x1b11e6`, and releases the mutex. None of those outcomes is used as the access result.

The exact side-effect mask contains these bits:

- `0x00000002 PROCESS_CREATE_THREAD`
- `0x00000008 PROCESS_VM_OPERATION`
- `0x00000010 PROCESS_VM_READ`
- `0x00000020 PROCESS_VM_WRITE`
- `0x00000080 PROCESS_CREATE_PROCESS`
- `0x00000200 PROCESS_SET_INFORMATION`
- `0x00000400 PROCESS_QUERY_INFORMATION`
- `0x00000800 PROCESS_SUSPEND_RESUME`
- `0x00020000 READ_CONTROL`
- `0x00040000 WRITE_DAC`
- `0x00080000 WRITE_OWNER`

The 32-entry single-bit matrix in `vm-evidence.json` confirms the same mask, while both interpreted helper witnesses (`0x1000` short and `0x2` extended) return their inputs unchanged.

## Process association follow-up: 0x7eb1a -> 0x3d4178

Exact ABI: RCX is opaque caller state, RDX is selected/current process, R8D is Original DesiredAccess, R9D is effective access returned by `0xeab72`, and caller stack `+0x28` supplies Object. The helper first calls `PsGetProcessId(Object)` and `0xdfce7(key=0xa104faae6e064963, PID)`. A NULL context returns immediately.

For a non-null context it reads the byte at `context+0x4b4` and association-state pointer at `context+0xd8`. When `+0x4b4` is zero it also queries `PsGetProcessId(selected process)` before forming the runtime key. It calls `0x1b1cb0(key_high, key_low, selected process, state)`. A membership hit skips audit/insert. A miss calls `0x7d871(effective, selected process, opaque key, original, context)` and then `0x1b11e6(0, state, selected process, 0, opaque seed)`. Because that insertion has zero payload, native `0x1b11e6` accepts it only when `state+0x39 != 0`. Every non-null context is released with `0xe0314`. The pre callback ignores this helper's scalar return.

The key combine in native `0x1b1cb0` is exactly `((RCX << 42) | RDX) mod 2^64`, but the two components depend on runtime context/vector state. No fixed production key is claimed; concrete values in `vm-evidence.json` are labeled synthetic.

## Thread primary helper: 0xeb13b -> 0x42cf3b

Exact ABI: RCX=Object, RDX=selected/current process, R8=`0x73e4da5e6bf6ad6f`, only R9B is semantically initialized to KernelHandle, and caller stack `+0x20` supplies the access DWORD. It calls `0x1b092b(key=0x617b3c3eb515eb29, selected/current process)`, whose captured initialized cache resolves to resident DWORD `0x220`; it reads `*(Object+0x220)` as owner process and compares that owner with the selected process.

The protected root had previously been over-attributed. At RVA `0x2083b67` it writes zero to `[saved_original_rsp-0x68]`; after the call/context relocation, RVA `0x1960997` reads the same address as `[relocated_saved_rsp+0x30]`. The zero test forces the short epilogue. Across exact caller-state seeds, the complete normal call sequence is save-context, `0x1b092b`, restore-context. EAX is the original access DWORD.

## Post callback and unreachable normal event tail

The post callback consumes Operation `+0x00`, KernelHandle `+0x04`, Object `+0x08`, ObjectType `+0x10`, CallContext `+0x18`, ReturnStatus `+0x20`, Parameters `+0x28`, and GrantedAccess at `Parameters+0x00`. It returns VOID and never writes the OB information structure.

It calls current-process lookup before its gates. Only handle create (`Operation == 1`) proceeds; duplicate exits. Its status condition is `NT_SUCCESS(ReturnStatus)`—the sign bit must be clear—not equality with zero. Therefore positive informational/success statuses proceed and `0x80000000`/`0xc0000001` exit.

On process/thread create success it invokes the corresponding identity helper and compares helper EAX with original GrantedAccess. The later event tail is selected only on inequality. Because both recovered helpers return GrantedAccess unchanged, that tail is infeasible on this build's normal path.

The byte-present counterfactual delta tail is nevertheless closed: process obtains Object PID, calls `0xdfce7`, queries current thread ID when a context exists, invokes `0x1da3b4(0, context, 0x10, opaque)`, and releases through `0xe0314`; thread obtains owner via `Object+0x220`, obtains owner PID, then performs the same lookup/emit/release without querying current thread ID. `0x1da3b4 -> 0x402ef0` calls `0x1db657 -> 0x3c3436`; the inner path zeros a 0x100-byte record with `memset`, reads `context+0x324`, calls native emitter `0x1ef982`, and releases an additional context reference.

## Nested association/audit tail

The membership-miss tail `0x7d871 -> 0x3db76e` calls native `0x1f9c9d`, protected `0x130ed5 -> 0x3a6f7d`, native `0x130bde`, four generic resolver operations, protected `0x8a738 -> 0x44163c`, and acquire/release of the mutex at `context+0x418`. The process-facts helper calls captured exports `PsGetProcessWow64Process` and `PsGetProcessId`; the token helper calls `PsReferencePrimaryToken`. All three protected wrappers return zero on the controlled exact call-state witness, and their scalar returns are not access decisions.

The token acquisition is exact. Its matching dereference/terminal owner crosses resolver-dependent native record handling at `0x130bde`; the unavailable target vectors prevent naming that release without inventing evidence.

## Native structure layouts and lifetimes

- Context lookup `0xdfce7`: object/PID key `+0x3a8`, encoded reference `+0x668`, retired flag `+0x66c`, LIST_ENTRY `+0x670/+0x678`; success requires matching identity and `+0x66c == 0`, then takes an encoded reference.
- Context release `0xe0314`: live path performs encoded subtract at `+0x668`; retired final-reference path validates/unlinks `+0x670/+0x678`, releases nested `+0x58/+0x370/+0x4d0` state, clears with `memset`, and reaches tail cleanup.
- Association table `0x1b1cb0/0x1b11e6/0x1b18bf`: mode `+0x38`, insertion policy `+0x39`, mask `+0x3c`, buckets `+0x40`, count `+0x48`; node next `+0x00`, key `+0x08`.
- `0x1b11e6` optionally copies payload with captured resident `memmove` at `0x259000`; clear paths use `memset` at `0x2592c0`. The task-supplied resident primitive identity `0x258f00=memcmp` is retained as authority, though no recovered normal target path consumes it.
- Every non-null follow-up context reaches `0xe0314`. Post delta-tail context references are absent on the exact identity-result path; the counterfactual nested emitter takes and releases its extra reference.

## Captured external export equality

| Address | Captured aliases | Module SHA-256 |
|---|---|---|
| `KVA-0072` | IoGetCurrentProcess, PsGetCurrentProcess | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0073` | PsGetProcessId | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0074` | PsGetCurrentThreadId | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0075` | PsGetProcessWow64Process | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0076` | PsReferencePrimaryToken | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0077` | ExAcquireFastMutex, KeAcquireGuardedMutex | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0078` | ExReleaseFastMutex, KeReleaseGuardedMutex | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0079` | PsProcessType | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |
| `KVA-0080` | PsThreadType | `a0c6136387783d0ee217dc69df4301c7a45e87efcbda2fa7937224fc1df61c27` |

## Exact PDATA extents

| Helper | Begin | End exclusive |
|---|---:|---:|
| context_lookup | `0xdfce7` | `0xdff43` |
| context_release | `0xe0314` | `0xe0c53` |
| thread_offset_cache | `0x1b092b` | `0x1b0ac6` |
| association_insert | `0x1b11e6` | `0x1b15ec` |
| association_payload_lookup | `0x1b18bf` | `0x1b1b92` |
| association_membership | `0x1b1cb0` | `0x1b1f61` |
| object_query | `0x86953` | `0x86a67` |
| object_context_lookup | `0xeb35f` | `0xeb545` |
| object_membership | `0x1cd5a8` | `0x1cd7dd` |
| native_130bde | `0x130bde` | `0x130e29` |
| process_audit | `0x1f9c9d` | `0x1f9e5d` |
| post_emitter | `0x1ef982` | `0x1f0165` |

The protected roots/veneers have no containing RUNTIME_FUNCTION entry in the captured exception directory. Native helper extents above are exact PDATA equality matches.

## Exact frozen byte regions

| Region | RVA range | Bytes | SHA-256 |
|---|---|---:|---|
| pre_veneer | `0xea9b9..0xea9be` | 5 | `e79cb792f399f2a6b30f22cea894f36c39c2b1b2f58848e0d1a0c18a35effa9c` |
| post_veneer | `0xebd81..0xebd86` | 5 | `562ae67b1aa854dd19a3fc2a23582c299df7ad5bd4a94651d44e81b4ee577baa` |
| process_primary_veneer | `0xeab72..0xeab77` | 5 | `53e09bd5c8988da5990a484227dcc1a78a833054c24038bb9e67b26e538723af` |
| process_followup_veneer | `0x7eb1a..0x7eb1f` | 5 | `7c128609d1d9d9a61baadb5971d61b0af38c3952c2aa9286127407670967d6ea` |
| thread_veneer | `0xeb13b..0xeb140` | 5 | `19cef3205aaf1fc5c71428a4d41e4fe4ab7fee9dec982969baa1fea43b49de06` |
| nested_audit_veneer | `0x7d871..0x7d876` | 5 | `bb152a710b472e8d4fd02fdb065ae10ebd78ce6f26f699f17a157b91f72424a4` |
| post_emit_veneer | `0x1da3b4..0x1da3b9` | 5 | `21091407b34e878b27a70dfd21adea5558bb73cb0a61d10a5e13bd5e485a99a7` |
| post_emit_inner_veneer | `0x1db657..0x1db65c` | 5 | `9729a6b7f224732c01c7172d3cf78e0e0d7565cd1e42722d440809929ec67a6c` |
| process_facts_veneer | `0x130ed5..0x130eda` | 5 | `0ac25d29688689509f07d4e9b7261f231c518e26c0e801cc1c9527fb42579fd6` |
| primary_token_veneer | `0x8a738..0x8a73d` | 5 | `85adeddf8502ce86e495626ded0d965f1e08f034ee9a695f0840947ee051148b` |
| sensitive_predicate | `0x283eb23..0x283eb33` | 16 | `fb295f74b7785df6bfe80d16fd6cd4061a715c161f65130316bef4a30309064f` |
| process_return_load | `0x166472b..0x1664775` | 74 | `eb6b60ff0e08216aa96ab537df8a391969812028f22192fa8ef9fc5f8d422c9c` |
| thread_owner_extract | `0x11d175..0x11d1b5` | 64 | `28ee7d319615016bd27a464324d8af7cfc590118462b7975b053e392d22fbd80` |
| thread_self_zero_store | `0x2083b60..0x2083b76` | 22 | `18170346b73f59473b2598b96084be1ed3437ca744f3bd6f50f79e589a5d0ccd` |
| thread_self_zero_read_gate | `0x1960997..0x19609f9` | 98 | `000ba23d9577a0307bd81ce90a77271fc69dd9910440b2929221345b3ef49427` |
| followup_context_flag | `0x24539c3..0x2453a65` | 162 | `329c9661e567123da31a0b7a6dd1ac8f692bfc01322c7b0ceab44f803c562ce4` |
| followup_state_direct | `0x2035e17..0x2035e82` | 107 | `9e7064cadff55bf15a2145173e665b70cc58f74161d1dc903197efcb985ba8e4` |
| followup_state_vector | `0x1fd1d35..0x1fd1da0` | 107 | `88a0bac0da1b39a60af454011fcbb0109e70775f71cd0ce29a4a2d421254b5ae` |
| context_lookup | `0xdfce7..0xdff43` | 604 | `183ea55c8db7da195498da508b8f67f03725f582524bbdf3945b5842ccb137fe` |
| context_release | `0xe0314..0xe0c53` | 2367 | `45f61428d139b9d616e30ba6c684e40915c113977633c1c689e6dfadada190d1` |
| thread_offset_cache | `0x1b092b..0x1b0ac6` | 411 | `cec6676382fc310265e698b6586014d48e0e3f4737297ce724be334799e48660` |
| association_insert | `0x1b11e6..0x1b15ec` | 1030 | `c9d80f7796d3377e3941cf6d8495f5d49cbea77571001cac29200f8f2e10ae2a` |
| association_membership | `0x1b1cb0..0x1b1f61` | 689 | `6ed918b321276663f60ad30722fd8e35f0b1a4d79f0239ab0336070045f02eb5` |
| process_audit_native | `0x1f9c9d..0x1f9e5d` | 448 | `90ee27c967809916cdcfbd651e085ba0fff537ffee0d07a49cfdbce94868dda3` |
| post_emit_native | `0x1ef982..0x1f0165` | 2019 | `7d7e15e3416233ee6548bcb2870954559baf727741239a53d02679a119a80a3e` |
| object_query | `0x86953..0x86a67` | 276 | `d0efbc87da5f3280b89f8ceffdd9442479b1d715c422b3d6bf25ae4ec8cb475a` |
| object_context_lookup | `0xeb35f..0xeb545` | 486 | `5359b67b4aec4d4c5b484f93f16c56d24b2bc397431da4dd8222ba3ee8e01fd0` |
| association_payload_lookup | `0x1b18bf..0x1b1b92` | 723 | `88e82ad6a73eeb52742a26b5b5e65f8e179c30a3b5fcf7cf8cca3c2942370111` |
| object_membership | `0x1cd5a8..0x1cd7dd` | 565 | `b599eeb00b30c63eb2b3c3d2967edbef8ed2febb8837cc4a3e51fbf7f15a6624` |
| native_130bde | `0x130bde..0x130e29` | 587 | `aef784a281ea4ea53659b0e1db1988993515f92574ce2ada370a7a6e49de72c3` |
| post_status_gate | `0x16b15cf..0x16b1678` | 169 | `d52e5f3f62b0e569e2870d5dfa638536ae0a0e67cc0bcba205f2402e3eced370` |
| post_operation_gate | `0x23a4069..0x23a4130` | 199 | `42291f0cf92d16adfb82befe7b59ddc0f8210e319532ff00c68737959fd16b69` |
| post_delta_gate | `0x1cda01..0x1cda93` | 146 | `d17e96b14fba6b4c7319713b05dc98f5de06a443f99f4d7e479e2444c1246cc2` |

Every slice is reproduced under `exact-regions/`, and `disassembly.txt` uses binary RVA mapping against the loaded image rather than PE raw-file offsets.

## Explicit remaining-work ledger

| ID | Exact known boundary | Still unknown | Evidence needed to close |
|---|---|---|---|
| `protected_resolver_vectors_outside_image` | VM anchor is image_base-0x7610; referenced slots anchor+0x314ad0/+0x314ad8 and +0x314d90/+0x314d98 resolve to RVAs 0x30d4c0/0x30d4c8 and 0x30d780/0x30d788, all beyond SizeOfImage 0x2ae7000 | the native identities behind several eab72, 7eb1a, 7d871, and post-emitter calls cannot be mapped from this exact image | Passive memflow capture of the named runtime page/object while preserving this exact module identity |
| `primary_token_reference_lifetime` | RVA 0x8a738 calls PsReferencePrimaryToken and carries the result into caller-local protected state; subsequent record handling crosses resolver-dependent native RVA 0x130bde | the exact matching dereference target and terminal owner cannot be named from resident in-image bytes | Passive memflow capture of the named runtime page/object while preserving this exact module identity |
| `runtime_context_population` | the global list head at RVA 0x302b78 contains a captured kernel-pool pointer; pool/list nodes are not bytes inside the exact EAC image | which PIDs had live contexts and which association buckets were populated at capture time is unknown | Passive memflow capture of the named runtime page/object while preserving this exact module identity |
| `association_runtime_key_material` | RVA 0x7eb1a uses context state and, on one branch, VM vector slots at RVAs 0x30d780/0x30d788 to form the two components passed to RVA 0x1b1cb0 | the native key-combine/hash formulas are exact, but no fixed production call key is claimed; 0xedf7464efaa5fad3 is retained only as a deterministic synthetic witness | Passive memflow capture of the named runtime page/object while preserving this exact module identity |
| `post_event_final_sink` | RVA 0x1ef982 is byte-closed through its PDATA extent, but its allocator/lock/sink calls are table-resolved from unavailable runtime operands | the final consumer and durable destination of event selector 0x10 are unknown | Passive memflow capture of the named runtime page/object while preserving this exact module identity |
| `no_live_branch_observation` | all semantics are offline lifts and differential concrete interpretation of captured bytes | branch frequency and live EAC state values are not claimed | Passive memflow capture of the named runtime page/object while preserving this exact module identity |

Those are capture boundaries, not behavioral gaps hidden behind a probable label. The resolver slots at effective RVAs `0x30d4c0/0x30d4c8/0x30d780/0x30d788`, list heads/nodes outside SizeOfImage, live association contents, final emitter sink, and primary-token terminal owner cannot be recovered from bytes that are absent from this image. Branch frequency is likewise not inferred from offline witnesses.

## Reproduction and verification

The frozen VM evidence schema is `eac-ob-vm-differential-evidence-v1`. Its pre attribution, short/extended process paths, corrected thread short path, context-null/hit/miss process follow-up paths, nested audit children, all 32 mask bits, NTSTATUS boundary, duplicate exit, exact identity exits, and forced delta-only tails are regression checked.

The 14-test suite passes, and `COVERAGE.json` records 89.8% weighted line coverage across the three package core modules, above the 80.0% threshold. The measurement command is frozen in that file and uses only Python's standard-library tracer.

Run `python analysis/ob-access-policy-semantics/validate.py` to recompute the semantic analysis, VM evidence, exact byte slices, export mappings, and package manifest. Run `python analysis/ob-access-policy-semantics/verify_manifest.py` for the immutable inventory/digest check only.
