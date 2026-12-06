# EAC — call subgraphs rooted at confirmed clusters

For each of the 104 confirmed cluster representatives, BFS 3 levels of direct-call-out targets.

Shows the semantic neighborhood of each anchor.

---

## driver

24 confirmed roots in driver.

### `0x14038f750` — VMP handler body — pop operand, write result, jmp next-handl

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1403914b5` — VMP handler with sub-dispatcher call pair (direct+indirect)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1400193c1` — Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed 

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x140220000` — Inline-obf large function-pointer dispatcher (24 indirect ca

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1401894ed` — Non-volatile reg save/restore frame zeroing one struct field

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1401226b2` — Inline-obf mid-size fn with single r12-dispatched indirect c

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x14038e2c1` — VMP handler — 128-bit XMM operand move

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1401d9c7d` — Disk/MBR/partition device-identity fingerprint serializer

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x14003c5af` — Inline-obf arithmetic chain (large leaf)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x14038d9e3` — VMP context WRMSR intrinsic helper

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x14039a9df` — VMP context CRx-read intrinsic helper

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x14009762e` — Pure inline-obf arithmetic leaf (no calls)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x140002080` — driver early-boot init chain

- Reaches 9 fns in 3 levels: L0=1, L1=4, L2=4, L3=0

### `0x140002aa0` — driver init helper w/ SSE ctx zero

- Reaches 4 fns in 3 levels: L0=1, L1=2, L2=1, L3=0

### `0x140173402` — SHA-256 round / message-schedule helper

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x14006718f` — VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-ta

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1400685c6` — VMP inline-obf helper w/ single indirect dispatch

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1400819cf` — VMP register-spill + inline-obf no-call leaf (8x push/pop ba

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1400a1ffd` — Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad h

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x140385000` — eac_obf_indirect_call_trampoline_block

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

---

## bdll

41 confirmed roots in bdll.

### `0x180390a33` — VMP continuation-pop tail trampoline (3-case)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18039221f` — VMP handler shell wrapping an inline-obf work fn + 3-case ta

- Reaches 4 fns in 3 levels: L0=1, L1=1, L2=2, L3=0

### `0x18021e49c` — Inline-obf hash-resolved API orchestrator (XL, ~40 indirect 

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x18001e4ca` — Inline-obf hash-resolved API wrapper (M, 2 resolved calls + 

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x180073be0` — Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-hea

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x180161a10` — Inline-obf hash-resolved API orchestrator (L, 22 indirect, 2

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x180126771` — Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-nam

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x180011f44` — Single-round inline-obf mixer -> one indirect call (hashed t

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800263e2` — Two-call inline-obf trampoline (hash-tagged pair dispatcher)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18006ece6` — Multi-callback inline-obf state machine (8 hashed callbacks)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x180219721` — Large inline-obf fan-out dispatcher (~30 hashed callbacks, t

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x180197ab6` — Inline-obf hashed-vtable dispatcher (24-slot)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800a25a2` — Mega-orchestrator / module-manager (13 KB, 29 direct + 56 in

- Reaches 12 fns in 3 levels: L0=1, L1=3, L2=2, L3=6

### `0x18021569e` — inline-obf 8-reg-save dispatcher (no direct calls, 14 indire

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18013a602` — inline-obf leaf with 2 indirect calls

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18000bcfa` — SHA-1 block compression with CPUID feature probe (inline-obf

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x180084320` — inline-obf leaf (pure compute, no calls)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18013d760` — XMM-save thunk around single indirect call (context table di

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1801bfc50` — XOR-cookie-authenticated callback thunk (2 direct calls)

- Reaches 4 fns in 3 levels: L0=1, L1=2, L2=1, L3=0

### `0x1801abb68` — inline-obf orchestrator (5 direct + 6 indirect calls)

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

---

## adll

24 confirmed roots in adll.

### `0x180022c8e` — inline-obf hash-dispatched helper (mid-size, no IAT)

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x1800403d0` — LoadLibraryW module-loader wrapper (inline-obf)

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x1800449a4` — inline-obf indirect-fan-out helper (callback batch invoker)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18001ead4` — LoadLibraryW module-loader wrapper variant-B (smaller)

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x1800515c3` — pure inline-obf computation / table initializer (zero calls)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x180074b3a` — tail-call policy/handler dispatcher (jmp-terminal)

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x1800b14e0` — inline-obf pointer-arithmetic leaf (indirect-dispatch)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800ade19` — inline-obf medium orchestrator (jmp tail-call)

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x18000b510` — inline-obf indirect-dispatch leaf (push/pop frame)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x18007e860` — ErrRpt (error-report) registry state-machine init

- Reaches 4 fns in 3 levels: L0=1, L1=3, L2=0, L3=0

### `0x18002046b` — LoadLibraryW dynamic-import wrapper

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x1800c8fa0` — SSE unrolled 16-byte block mover/copier

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800e2300` — identity-key parser / prefix classifier

- Reaches 22 fns in 3 levels: L0=1, L1=3, L2=4, L3=14

### `0x18008f1b6` — launcher-preinit-orchestrator-arm64-win10-22H2

- Reaches 37 fns in 3 levels: L0=1, L1=24, L2=12, L3=0

### `0x180097740` — eac-service-controller-sc-manager-driver

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x18009bb6e` — service-ipc-bridge-filemap-event

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x1800a6a9b` — vmp-leaf-handler-small-mba-128B

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800a6f3a` — vmp-leaf-handler-small-mba-133B

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800a73ce` — vmp-leaf-handler-mba-137B-pop3

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x1800c4b00` — adll_build_http_request_obfuscated

- Reaches 4 fns in 3 levels: L0=1, L1=3, L2=0, L3=0

---

## svc

13 confirmed roots in svc.

### `0x44dd6e` — SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,f

- Reaches 20 fns in 3 levels: L0=1, L1=9, L2=9, L3=1

### `0x46df86` — SEH-wrapped object constructor (__EH_prolog + heap alloc + i

- Reaches 15 fns in 3 levels: L0=1, L1=8, L2=3, L3=3

### `0x407750` — MFC/ATL CStringT append-and-grow helper (int32 overflow-chec

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x40a070` — MFC/ATL CStringT release/copy-on-write helper (refcount decr

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x413f20` — MSVC _SEH3 __try/__except frame (ScopeTable + fs:[0]) wrappi

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x440da0` — Record deep-equality comparator -- 8 field compares dispatch

- Reaches 2 fns in 3 levels: L0=1, L1=1, L2=0, L3=0

### `0x421b20` — mid-level orchestrator (direct+indirect dispatch mix)

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x48e551` — msvc_dtoa_bignum_float_formatter_x86

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x4ae6e1` — msvc_fp_mxcsr_to_ntstatus_translator_x86

- Reaches 3 fns in 3 levels: L0=1, L1=2, L2=0, L3=0

### `0x484356` — mode_dispatched_unrolled_byte_lex_compare_leaf_x86

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

### `0x4aa768` — msvc_dtoa_bignum_shift_normalize_helper_x86

- Reaches 5 fns in 3 levels: L0=1, L1=4, L2=0, L3=0

### `0x455ed9` — libcurl_curl_http_request_header_builder_x86

- Reaches 31 fns in 3 levels: L0=1, L1=24, L2=6, L3=0

### `0x43a9a0` — curl_easy_phase_timeout_formatter_x86

- Reaches 1 fns in 3 levels: L0=1, L1=0, L2=0, L3=0

---

