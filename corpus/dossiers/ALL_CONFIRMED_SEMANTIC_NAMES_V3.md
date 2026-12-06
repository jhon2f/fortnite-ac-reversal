# EAC — ALL confirmed cluster semantic names (v1 + v2 + v3 merged)

**104 unique CONFIRMED representatives.** Each has byte-level evidence + adversarial verifier reasoning.

---

## `0x407750` — MFC/ATL CStringT append-and-grow helper (int32 overflow-checked size math)

- **Source**: v1 / svc top-30 clusters
- **Members**: 27
- **Confidence**: medium

**What it does**: Each member is an MSVC-style string/buffer grow helper for CStringT or CAtlArray. The signature is `push rbp; mov; push rbx/rdi/rsi; sub esp,0x10; mov esi,[rbp+8]; mov ebx,[rcx+0x10]` (reads cur_size). Then `xor eax,0x7fffffff; cmp eax,esi; jb overflow` — the INT32_MAX overflow guard. The function proceeds to write `0x7fffffff` as the cap, adds the new size, and calls 0x44c6f4 (alloc) + 0x485720 (memcpy, verified classical rep/movs copy). int3 terminal matches `__CxxThrowException` unreachable paths.

**Byte evidence**: 0x407750: `xor eax,0x7fffffff; cmp eax,esi; jb 0x40788d` (INT_MAX overflow check); `mov dword[rbp-0x10],0x7fffffff`. Callees include 0x44c6f4 (heap) and 0x485720 (confirmed memcpy via rep/movs + 0x20/0x80 size thresholds). int3 terminal.

---

## `0x40a070` — MFC/ATL CStringT release/copy-on-write helper (refcount decrement + alloc+copy)

- **Source**: v1 / svc top-30 clusters
- **Members**: 27
- **Confidence**: medium

**What it does**: Each member reads `[rcx+0x14]` (ref count/length), compares against 0x10/0x1000 size thresholds, loads the backing buffer `[rcx]`, decrements a shared refcount via `[rdx-4]`, and uses `movups` to copy 16-byte aligned chunks. These are the MSVC inline-expanded CStringT `Reset()`/`CopyBeforeWrite()` templates. int3 pads terminate dead paths.

**Byte evidence**: 0x40a070: `mov eax,[rcx+0x14]; cmp eax,0x10; jb short; mov edx,[rcx]; lea ebx,[rax+1]; cmp ebx,0x1000`; later `mov edi,[rdx-4]; add edx,-4` (rewinds to CStringData header, 4-byte refcount). movups usage for the inline copy fast-path.

---

## `0x413f20` — MSVC _SEH3 __try/__except frame (ScopeTable + fs:[0]) wrapping small-object init

- **Source**: v1 / svc clusters 31-80
- **Members**: ?
- **Confidence**: high

**What it does**: Each function installs an MSVC _SEH3 structured-exception frame (ScopeTable pointer at [ebp-0x14], chains the fs:[0] handler), zero-initializes a small local aggregate with xorps/movups, calls 3-8 inner helpers inside the __try, then on cleanup restores the previous handler and falls into int3 after the GS cookie check. These are the C++ try/catch bodies around atomic operations elsewhere in the service.

**Byte evidence**: 0x413f20: push ebp; sub esp,0x58; mov [ebp-14h],0x414420 (ScopeTable); mov ecx,fs:[0]; mov [ebp-18h],ecx; mov fs:[0],eax -- canonical MSVC _SEH3 trio; xorps xmm0 + movups [ebp-38h],xmm0 zero-inits local; direct_targets include 0x495efa (__fail_fast with int 0x29).

---

## `0x421b20` — mid-level orchestrator (direct+indirect dispatch mix)

- **Source**: v1 / svc clusters 81-150
- **Members**: 4
- **Confidence**: medium

**What it does**: ~566 B, 178 insn, 7 direct + 12 indirect calls — mid-tier worker that fans into 7 named leafs (incl. 0x44c6f4=hot utility, 0x44d132=hot leaf, 0x44ccb7=cluster-144 helper, 0x4839ac, 0x483ea0) and 12 vtable slots: coordinates per-object init/validate step using mixed static calls + virtual dispatch.

**Byte evidence**: 0x421b20 calls 0x44c6f4 + 0x44d132 + 0x44ccb7 + 0x4225f0 + 0x4839ac + 0x483ea0 + 0x421e70; 19 total call sites in 178 insn (dense dispatcher).

---

## `0x43a9a0` — curl_easy_phase_timeout_formatter_x86

- **Source**: v3 / svc-top-uncovered-2 (I386)
- **Members**: ?
- **Confidence**: high

**What it does**: libcurl phase-timeout error formatter / dispatcher on a Curl_easy handle. Validates [esi+0x1108] == 0xC0DEDBAD (libcurl's easy-handle magic); on mismatch returns 2 (CURLE_FAILED_INIT). Otherwise it reads the current operation phase from [esi+0x24] (values 2..0xE map to NAMELOOKUP/CONNECT/APPCONNECT/PRETRANSFER/STARTTRANSFER/...), measures elapsed time vs the per-phase timeout stored at [esi+0xbc8], and on expiry formats one of two sprintf templates — 'Resolving timed out after %I64d milliseconds' (0x4bfe6c) for the DNS phase, 'Connection timed out after %I64d milliseconds' (0x4bfe3c) for the connect phase — through helper 0x447c70 (Curl_failf). The function is a few-dozen-insn dispatcher, not the 2-insn stub the deep-JSON header suggests.

**Byte evidence**: 0x43a9d6 cmp [esi+0x1108], 0xc0dedbad — the libcurl Curl_easy magic constant. Two format strings 'Resolving timed out after %I64d milliseconds' at 0x4bfe6c and 'Connection timed out after %I64d milliseconds' at 0x4bfe3c, both referenced inside the dispatch. switch arms test [esi+0x24] against 2,8,0xe,3,4 and feed the per-phase timeout from [esi+0xbc8] through a 64-bit divider at 0x454040 and Curl_failf at 0x447c70.

---

## `0x440da0` — Record deep-equality comparator -- 8 field compares dispatched to common sub-comparator 0x44a8c0

- **Source**: v1 / svc clusters 31-80
- **Members**: ?
- **Confidence**: high

**What it does**: Each cluster member compares two identically-laid-out structures slot-by-slot: a 4+4-byte header plus a 3-byte tag followed by up to eight sub-objects pushed as pointer pairs into the common comparator at 0x44a8c0. Any mismatch short-circuits to the failure epilogue (jne 0x440e7f) which returns 0. These are hash-record / certificate-field / telemetry-tuple equality checks.

**Byte evidence**: 0x440da0: compares [esi] vs [edi], [esi+4] vs [edi+4], then three byte compares at +0x28/+0x29/+0x2A, then 8 identical 'push [edi+N]; push [esi+N]; call 0x44a8c0; add esp,8; test eax,eax; jne fail'; terminal int3.

---

## `0x44dd6e` — SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73b)

- **Source**: v1 / svc top-30 clusters
- **Members**: 37
- **Confidence**: high

**What it does**: Each function in this cluster is an MSVC CRT-style routine wrapped in structured exception handling. The prologue is the diagnostic three-tuple `push imm8` (frame size for the scope record) + `mov eax, <funclet_table_rva>` + `call 0x46a73b` which is the shared __EH_prolog builder (confirmed: 0x46a73b sets up SEH frame via `push qword ptr fs:[rip]` and a movabs GS-cookie XOR). After the prolog the body performs several (direct_calls=9+) helper calls: typically heap allocator 0x44c6f4, context accessors 0x44dabb/0x44dafc, and sub-handlers. They terminate in `int3` pads after an unwound tail — i.e. SEH-wrapped processing frames. These are generated by one compiler template and specialise per callsite.

**Byte evidence**: 0x44dd6e: `push 8; mov eax,0x4ae91b; call 0x46a73b`. 0x46a73b prologue uses `push qword ptr fs:[rip]` and `movabs eax,[0xff50c533...]` (GS cookie seed) — canonical MSVC __EH_prolog. Direct_calls_out includes 0x46a73b,0x44c6f4,0x44dabb,0x44dafc. 14 callers, 9 direct outcalls, int3 terminal.

---

## `0x455ed9` — libcurl_curl_http_request_header_builder_x86

- **Source**: v3 / svc-top-uncovered-1 (I386)
- **Members**: 1
- **Size**: 3571 bytes
- **Confidence**: high

**What it does**: libcurl's `Curl_http()` — assembles the outbound HTTP request: detects multipart/form-data vs chunked transfer encoding, builds Host/Accept/Cookie/Range/Content-Range/Proxy-Connection headers, handles FTP-through-HTTP proxy URLs, computes resume offsets for partial uploads, and refuses chunked uploads against HTTP/1.0. Dispatches into helpers at 0x47e840 (header lookup), 0x45a6e0 (strcasecompare), 0x43ec10/0x43ee60/0x43f2a0/0x43f1e0 (upload stream seek/size), 0x457690 (Curl_compareheader) and 0x44afd0 (aprintf) to splice header lines.

**Byte evidence**: String refs include essentially every libcurl HTTP-send header literal in order: `Content-Type`, `multipart/form-data`, `Transfer-Encoding`, `chunked`, `Transfer-Encoding:`, `Chunky upload is not supported by HTTP 1.0`, `Host`, `Host:`, `http`, `;type=`, `;type=%c`, `Accept`, `Could not seek stream`, `File already completely uploaded`, `Could only read %I64d bytes from the input`, `Range`, `Content-Range`, `ftp://%s:%s@%s`, `Proxy-Connection`, `Cookie:`. Advances pointer by 0xD (strlen("Content-Type: ")) after locating header, strips SPs with `cmp byte ptr [esi],0x20 ; je skip ; inc esi` loop 

---

## `0x46df86` — SEH-wrapped object constructor (__EH_prolog + heap alloc + init)

- **Source**: v1 / svc top-30 clusters
- **Members**: 30
- **Confidence**: high

**What it does**: Same `push imm; mov eax,funclet_rva; call 0x46a7a4` SEH-prolog as cluster #1 but using the alternate EH prolog (0x46a7a4). After the prolog the body calls heap-allocator 0x44c6f4 to allocate a sub-object (`push 0x10; call 0x44c6f4`), null-checks it, stores the pointer into the local scope, then invokes a small ladder of initializer helpers. Each is an object-constructor template compiled by MSVC inside a try/except frame, so a throw during construction unwinds via the shared frame record.

**Byte evidence**: 0x46df86: `push 0x5c; mov eax,0x4aefb2; call 0x46a7a4; …; push 0x10; call 0x44c6f4; mov esi,eax`. 0x46a7a4 shares the EH-prolog signature with 0x46a73b. Direct_calls=8, terminal `ret`, int3 pad.

---

## `0x484356` — mode_dispatched_unrolled_byte_lex_compare_leaf_x86

- **Source**: v3 / svc-top-uncovered-1 (I386)
- **Members**: 1
- **Size**: 5066 bytes
- **Confidence**: high

**What it does**: Leaf (no CALL) byte-comparison routine dispatched by a 6-way mode selector. On entry it consumes `eax` as a mode code and uses MSVC's `sub eax, N / je` cascade to pick 1 of 6 variants of byte-stream comparison (equal / less / greater / case variants). Each variant then runs a massively unrolled 32-byte-at-a-time lexicographic byte-by-byte compare using the `movzx cx,[esi+i] ; movzx ax,[edx+i] ; sub cx,ax ; je next ; test cx,cx ; cmov{g,l} eax, (edi=-1 | ebx=+1) ; mov ecx,eax` idiom, bailing out on the first mismatch. Blocks smaller than 32 bytes go to a tail scalar loop at 0x48478A.

**Byte evidence**: Entry dispatcher 0x484356-0x48437F: `sub eax,0 ; je ; sub eax,1 ; je ; sub eax,1 ; je ; sub eax,1 ; je ; sub eax,1 ; je` (six cases). Unrolled compare template at 0x48439A-0x484405 repeated for offsets +0..+3 and then onward — `movzx` 258×, `cmovg` 128×, `je`/`jne` 167/128× in top mnemonics; 0 CALLs, callers_count=0 (invoked only indirectly). Uses `edi=-1`, `ebx=+1` as sign selectors with `cmovg`/`cmovl`.

---

## `0x48b203` — MSVC CRT formatted-I/O argument fetch / stream state reader

- **Source**: v1 / svc top-30 clusters
- **Members**: 34
- **Confidence**: medium

**What it does**: Each member reads the printf-style `_FormatCtx` passed in rcx: offset +0x10 is the arg pointer, bumped by 4 and dereferenced; +0x28, +0x2e, and +4 are the output buffer, flag word, and arg count. The function tests the fetched value, early-returns on NULL/zero, and then fans out to a single downstream helper (direct_calls=1). The `mov edi,edi` hotpatch prologue is MSVC's /hotpatch default. These are the per-conversion-specifier handlers of the runtime's stream engine (iteratively advancing the va_list pointer stored at ctx+0x10).

**Byte evidence**: 0x48b203: `mov edi,edi; push rbp; mov ebp,esp; push rcx x3` then `mov edx,[rdi+0x10]; lea eax,[rdx+4]; mov [rdi+0x10],eax; mov ebx,[rdx]` — va_list increment pattern. Downstream callee 0x48b999. `mov edi,edi` hotpatch is MSVC's `/hotpatch` prologue.

---

## `0x48e551` — msvc_dtoa_bignum_float_formatter_x86

- **Source**: v3 / svc-top-uncovered-1 (I386)
- **Members**: 1
- **Size**: 7248 bytes
- **Confidence**: high

**What it does**: Big-number double-to-decimal string formatter. Converts an IEEE-754 double into a decimal ASCII string using multi-precision base-10^9 arithmetic (classic MSVC/dtoa technique). Dispatches on a 'case tag' (sees byte [ecx+4]==0 to pick 0x19 vs 0x36 as a case count), initializes a 0x1D0-byte bignum workspace on the stack, then repeatedly performs `mul 0x3b9aca00` (=10^9) and propagates the carry across up to ~0x73 limbs. Uses three leaf helpers identified as memmove/memset/memcmp-style primitives (0x48d908, 0x485ca0, 0x485720).

**Byte evidence**: Stack carve `sub esp, 0xCF8`; __security_cookie xor at ebp-4 from 0x4d2340; dispatch byte at [ecx+4] picks between 0x19/0x36 (`cmovne eax,edx` with constants 0x19,0x36); core loop at 0x48e5fc-0x48e61f: `mov ebx, 0x3b9aca00 ; mov eax,[ebp+edi*4-0x1d0] ; mul ebx ; add eax,esi ; mov [...],eax ; adc edx,0 ; inc edi ; cmp edi,ecx ; jne ...` — textbook base-10^9 bignum multiply. Limb cap check `cmp eax,0x73 ; jae` for the 0x1D0/4=116-limb buffer. 0 strings, 0 IAT, 26 calls into three recurring internal helpers (memmove/memset/memcmp shape).

---

## `0x499cd9` — MSVC CRT stream wrapper: validate FILE*, set errno=EINVAL on failure, invoke inner op

- **Source**: v1 / svc top-30 clusters
- **Members**: 34
- **Confidence**: high

**What it does**: Each member is a thin lowio/stdio entry: hotpatch prologue, 0x20-byte local frame, test the FILE* argument at [rbp+8]; on NULL it writes `errno=0x16 (EINVAL)` into `*(dst+0x18)` and sets `*(dst+0x1c)=1` (the MSVC `_invalid_parameter_handler` flag), pushes 5 zeros and tail-calls `_invoke_watson`-style helper 0x496076, then returns -1. On the valid path it calls the inner stream op (also 0x496076 / 0x4a3180 etc.). These are the `fread`/`fwrite`/`fseek`/`ftell` validation shims generated by MSVC's `_INVALID_PARAMETER` macro.

**Byte evidence**: 0x499cd9: `cmp [rbp+8],0; jne; mov [rax+0x1c],1; mov [rax+0x18],0x16` (EINVAL) then `push rax x5; call 0x496076; or eax,0xffffffff; leave; ret`. Callee 0x4a3180 explicitly performs the same `mov [rax],0x16; call 0x495eea; or eax,-1` pattern — confirmed MSVC `_validate_stream`.

---

## `0x4aa768` — msvc_dtoa_bignum_shift_normalize_helper_x86

- **Source**: v3 / svc-top-uncovered-1 (I386)
- **Members**: 1
- **Size**: 3656 bytes
- **Confidence**: high

**What it does**: Sister bignum helper used alongside 0x48e551 for IEEE double ↔ decimal conversion. Performs multi-precision left-shift / normalization on the same 0x1D0-byte (~116-limb) stack bignum: uses `bsr eax, edi` to find the top bit of the current limb, computes a shift count, then slides limbs with the classic `shr edx, 0x1e ; shl eax, 2 ; or edx, eax` cross-limb 2-bit shift and writes the 0x435-aligned bit offset back. Shares the same three memmove/memset/memcmp helpers (0x48d908, 0x485ca0, 0x485720) as 0x48e551. Reserves overflow (bit index ≥ 0x73 limbs) by calling the memmove helper to spill the whole buffer.

**Byte evidence**: Normalization at 0x4aa791-0x4aa7AC: `bsr eax,edi ; je .+5 ; inc eax ; jmp ; mov eax,ecx ; sub esi,eax ; cmp esi,2 ; sbb esi,esi ; neg esi ; add esi,edx`. Overflow guard `cmp esi,0x73 ; jbe` matches 116-limb buffer. Bignum shift loop at 0x4aa7F9-0x4aa824: `cmp ebx,edx ; mov edx,[ebp+edi*4-0x1d4] ; shr edx,0x1e ; shl eax,2 ; or edx,eax ; dec ecx ; dec ebx ; mov [ebp+edi*4-0x1d0],edx`. Bit-position accumulator `mov ebx, 0x435` (=1077, near IEEE-754 double exponent bias+mantissa span) at 0x4aa82C. Calls 0x48d908 / 0x485ca0 / 0x485720 identically to 0x48e551.

---

## `0x4ae6e1` — msvc_fp_mxcsr_to_ntstatus_translator_x86

- **Source**: v3 / svc-top-uncovered-1 (I386)
- **Members**: 1
- **Size**: 5897 bytes
- **Confidence**: high

**What it does**: CRT floating-point exception translator (SSE/MXCSR → NTSTATUS). Given an incoming exception code (0xC00002B4 STATUS_FLOAT_MULTIPLE_FAULTS / 0xC00002B5 STATUS_FLOAT_MULTIPLE_TRAPS, checked when global flag at 0x4d4f64 ≥ 1), it reads MXCSR via `stmxcsr [ebp-4]`, inverts the mask bits with `xor eax, 0x3F` and prioritizes exception flags to return the canonical NT status: 0xC000008E (DIVIDE_BY_ZERO), 0xC0000091 (UNDERFLOW), 0xC0000093 (INEXACT_RESULT), 0xC000008F (OVERFLOW), and default 0xC0000090 (INVALID_OPERATION). The remaining ~5500 bytes of the cluster rep are a block of aligned C++-EH catch/unwind-funclet thunks (107 calls to __security_check_cookie at 0x44c771, int3-padded) that MSVC emits adjacent to it.

**Byte evidence**: At 0x4ae701 `stmxcsr [ebp-4]`; at 0x4ae708 `xor eax, 0x3f` (mask flip of MXCSR exception-mask bits 0–5); explicit NTSTATUS constants loaded into eax: `0xC000008E` (0x4ae716), `0xC0000091` (0x4ae72B), `0xC0000093` (0x4ae739), `0xC000008F` (0x4ae745), `0xC0000090` (0x4ae751). Pre-check at 0x4ae6f1-0x4ae6ff tests ecx against `0xC00002B4` and `0xC00002B5`. Trailing region matches MSVC C++-EH funclet thunk pattern (`mov edx,[esp+8]; lea eax,[edx+0xC]; mov ecx,[edx-X]; xor ecx,eax; call __security_check_cookie; mov eax,<handler>; jmp __CxxFrameHandler`-style) repeated ~100 times with int3 padding.

---

## `0x140002080` — driver early-boot init chain

- **Source**: v1 / driver clusters 61-120
- **Members**: 5
- **Confidence**: high

**What it does**: These are the plain-language init shims the driver executes before VMP hands control over: they test boolean flags, pop context off the stack, and tail-jmp into the next init step; the whole cluster forms a hand-written linear bring-up chain around the FltRegisterFilter site.

**Byte evidence**: VA range 0x140002080-0x140005060 is the driver's non-obfuscated early init region, 7 direct calls into neighbor init helpers (0x1400058e0, 0x1400055d0, 0x1400054a0), no fmix64 constants, pop/test prologue

---

## `0x140002aa0` — driver init helper w/ SSE ctx zero

- **Source**: v1 / driver clusters 61-120
- **Members**: 5
- **Confidence**: high

**What it does**: These helpers zero a block of adjacent 128-bit context slots with movups and then invoke the sibling early-init helpers to populate them; they are the 'allocate+clear+register' primitives for driver-global state structures that are consumed later by the registry callback and filter-manager handlers.

**Byte evidence**: movups x9 (zeroing/initialising 128-bit context slots), 5 direct calls into neighbor init helpers 0x140005550 / 0x140005440 / 0x140006100, no obfuscation constants

---

## `0x1400193c1` — Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 69
- **Confidence**: high

**What it does**: Each function in this cluster takes a key in rcx, derives an index and a payload through the MurmurHash3 fmix64 finalizer constant `0xff51afd7ed558ccd` plus additional pseudorandom 64-bit multipliers, then does a `lock cmpxchg dword ptr [rdx + rcx], esi` to atomically update one slot of a hash-table at a RIP-relative address (`rip+0x2ff831`). On failure it branches to a retry/rehash path. These are concurrent slot writers — 69 such adjacent helpers suggest a hash-index-sharded registry (one leaf-writer per slot class).

**Byte evidence**: 0x1400193ca `movabs rax, 0xff51afd7ed558ccd` (fmix64 constant); 0x1400193d7 `imul rdx,rax`; 0x1400193e9 `shr rdi,cl` + `xor rdi,rdx` (fmix shift-xor); 0x14001941c `lock cmpxchg dword ptr [rdx+rcx], esi` to a global table at rip+0x2ff831.

---

## `0x14003c5af` — Inline-obf arithmetic chain (large leaf)

- **Source**: v1 / driver clusters 21-60
- **Members**: 15
- **Confidence**: high

**What it does**: A 889-byte leaf of the pervasive inline-obf idiom: murmur3-fmix64 constant 0xff51afd7ed558ccd is multiplied against a seed, mixed with per-function unique 64-bit XOR keys (0x6f04d343c0829f53, etc.), and used to compute `[rip+T]-rax` pointer displacements. 238 ins dominated by imul/xor/shr, 2 indirect calls only. No IAT, no strings — it is pure VMP-obfuscated glue that resolves a small number of per-call pointers and dispatches to them.

**Byte evidence**: Hot consts include 0xff51afd7ed558ccd fmix and 4 unique 64-bit keys; mnemonic profile 75 mov / 29 xor / 24 imul matches canonical inline-obf arith chain

---

## `0x14006718f` — VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-tail)

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: high

**What it does**: Pair of inline-obf leaf helpers that take a parameter-tuple in registers, mix it through the EAC obfuscator's standard `movabs K;imul rSEED;shr rX,imm;xor rDST,rX` chain (seed = fmix64 constant 0xff51afd7ed558ccd), then perform exactly one indirect call via a scrambled function-pointer and return. They are protection trampolines - cover for a real call target decoded at runtime from the mixed value.

**Byte evidence**: size 206B, 55 ins; prl push/push/sub/mov/movabs/mov; top mnem shr+xor+imul+movabs; hot const 0xff51afd7ed558ccd (MurmurHash3 fmix64 multiplier) + 0x85819f0639bcd922/0xc06cb06deca7bda7; dc=0 ic=1 strs=0 iat=0; VAs {0x14006718f,0x140234410}

---

## `0x1400685c6` — VMP inline-obf helper w/ single indirect dispatch

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: high

**What it does**: Clone of #121 topology - inline fmix64 mixer that resolves a function pointer in a register, performs one `call rX`, then returns. Serves as an indirection shim so the real callee is never a plain import and only observable at runtime after the mix.

**Byte evidence**: 218B, 57 ins; prl push/sub/mov/mov/movabs/mov; mov:14 xor:7 imul:6 shr:4; consts {0xff51afd7ed558ccd,0x12225a1d9db265e1,0x7e568a7181aeaadb,0xead0544fb592866e}; dc=0 ic=1 strs=0 iat=0

---

## `0x1400819cf` — VMP register-spill + inline-obf no-call leaf (8x push/pop balanced)

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: medium

**What it does**: Large register-pressure leaves that spill all 8 non-volatile regs, run a straight-line obf arithmetic-with-lea pointer chain, and return. Shape fits a custom integer-field decoder or a per-record TLV field extractor baked out to leaf form by the obfuscator.

**Byte evidence**: 299B, 90 ins; prl push x6; mnem push:8 pop:8 (full NV-reg save); mov:18 lea:7 add:7 xor:6 imul:5; single hot const 0xff51afd7ed558ccd; dc=0 ic=0; term=ret

---

## `0x14009762e` — Pure inline-obf arithmetic leaf (no calls)

- **Source**: v1 / driver clusters 21-60
- **Members**: 13
- **Confidence**: high

**What it does**: A 1701-byte, 416-instruction obf chain that performs no calls at all: it mixes a seed through fmix and 4 unique 64-bit keys, repeatedly resolves `qword [rip+T]-rax` displacements, and returns a computed value. These are constant-folding/decoder helpers that produce resolved pointers or magic values consumed by callers — effectively per-site key-schedule generators.

**Byte evidence**: Zero direct/indirect calls; 157 mov / 49 xor / 35 imul / 20 movabs / 29 cmp / 13 shr with fmix constant

---

## `0x1400a1ffd` — Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad heavy)

- **Source**: v1 / driver clusters 121-200
- **Members**: 2
- **Confidence**: high

**What it does**: Orchestrator-level function: constructs ~18 distinct callees in registers via fmix64 mix+per-site keys and dispatches each as `call rX`, with large nop pads between fragments. Reads like a multi-step pipeline (e.g. per-stage telemetry build or integrity-probe chain) where each stage is address-encrypted.

**Byte evidence**: 2115B, 446 ins; prl push x6; mov:196 xor:41 nop:37 movabs:35 imul:31 call:18 ic=18 dc=0; term=jmp; strs=0 iat=0; obf consts including fmix64

---

## `0x14011d6a8` — eac_scan_handler_structured_writeback

- **Source**: v3 / driver-top-uncovered
- **Members**: 1
- **Size**: 10632 bytes
- **Confidence**: medium

**What it does**: Mid-tier handler reached through a dispatcher. Four register args (rcx=context, rdx=output-record pointer, r8=input, r9=sub-arg); it runs the fmix64 variant on r8 into rbp, immediately copies a status byte from [rcx+0x190] into [rdx+0xb8] (classic context->result-record field copy), then uses 'imul r9d,ebp,-0x2f' and 'xor r9b,0x63' to turn the hash into two small selector bytes stored at [rsp+0x5c] and [rsp+0x34]. The handler body (830 movs, 79 calls, 38 indirect) marshals a 0x5b8-byte local scratch buffer through 41 memset/memcpy/memcmp helper calls and 38 indirect sub-calls. Terminal=ret, i.e. it returns a structured result to its dispatcher.

**Byte evidence**: size 10632 B, 1934 insns; disasm shows push x8/sub rsp,0x5b8/'movabs r9,0xff51afd7ed558ccd' at +0x16; then 'imul r10,r9/shr r10,0x20/shr rcx,0x3c/shr r10,cl/xor rbp,r10/imul rbp,r9/xor rbp,r8' at +0x1b-0x3f (fmix variant); 'mov cl,[rax+0x190] / mov [rdx+0xb8],cl' at +0x42-0x4b shows byte-field copy from context to output record; 'imul r9d,ebp,-0x2f' and 'xor r9b,0x63' store two derived selector bytes at [rsp+0x5c]/[rsp+0x34]; 41 direct calls into memset/memcpy/memcmp helpers; 38 indirect '[rsp+...]' calls; terminal=ret; callers_count=0 (dispatcher-entered).

---

## `0x1401226b2` — Inline-obf mid-size fn with single r12-dispatched indirect call

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 51
- **Confidence**: high

**What it does**: Each ~256 B inline-obf body performs the usual MurmurHash3-style arithmetic chain to compute a single callee pointer loaded into r12 and `call r12`, then returns. Registers r12-containing-callee is the standard EAC inline-obf idiom for 'hash-resolved indirect call'. No imports and no strings — the resolved target is another in-module obfuscated routine.

**Byte evidence**: 0x1401226c5 `movabs ...,0xff51afd7ed558ccd`; 3 additional pseudorandom 64-bit constants at 0x140122738/0x140122746/0x140122756; indirect call site 0x140122785 `call r12`; top mnem 15 mov + 6 xor + 5 imul + 4 movabs.

---

## `0x140140bf5` — eac_scan_handler_global_state_offset

- **Source**: v3 / driver-top-uncovered
- **Members**: 1
- **Size**: 5342 bytes
- **Confidence**: medium

**What it does**: Mid-size scan handler. After the standard fmix64 variant on rcx into rax, it multiplies by a per-handler key (movabs rcx,0xebcab2f421780696; imul rcx,rax) and subtracts the result from a global pointer at 'rip+0x1d9e93' (an address inside the driver's .data/.rdata), producing a decrypted global-state pointer in rdx that is used throughout the body. 82 movabs constants + 59 imul + 49 call pattern matches the obfuscated-scan family. The 120 nops are compiler/obfuscator alignment fills - evidence this is a flattened branch of a larger scan graph. Terminal=ret; 42 indirect calls dispatch stepwise through local handler tables.

**Byte evidence**: disasm at +0x5e 'mov rdx,[rip+0x1d9e93] / sub rdx,rcx' - decrypted global pointer; movabs per-handler key 0xebcab2f421780696 at +0x50; fmix constant at +0x24; top_mnemonics {mov:438, nop:120, xor:85, movabs:82, imul:59, call:49}; 7 direct helper calls + 42 indirect; terminal=ret.

---

## `0x140173402` — SHA-256 round / message-schedule helper

- **Source**: v1 / driver clusters 61-120
- **Members**: 5
- **Confidence**: high

**What it does**: Each member performs a vectorised SHA-256-style message-schedule expansion: movdqa loads of the 16-word window, psrlq/shuf lane shifts for sigma0/sigma1, inline xor/imul/add mixing, and then calls into the intrinsic to copy the expanded block into the state struct; placement adjacent to the confirmed SHA-256 symbol makes attribution strong.

**Byte evidence**: Representative sits immediately before known anchor 0x1401737ce (SHA-256 instance A). movdqa x19 and psrlq x7 on 128-bit lanes, 4 direct calls to the byte-move intrinsics

---

## `0x1401894ed` — Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapper)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 53
- **Confidence**: medium

**What it does**: Each function pushes all 8 non-volatile GPRs (rbx/rsi/rdi/r12-r15/rbp), saves xmm6 on shadow space, writes zero to a single struct field (e.g. `mov qword ptr [rbp+0x1f8], 0`), restores xmm6, pops the 8 GPRs, and returns. No calls, no inline-obf, no constants. The 53 adjacent members presumably differ only in the struct offset being cleared — this is a family of auto-generated "zero one field" setter stubs, with heavy register preservation that suggests they were inlined during an outer obfuscation pass that disallowed scratch-register use.

**Byte evidence**: 0x1401894f2-0x1401894fd push rbp/r15/r14/r13/r12/rsi/rdi/rbx; 0x140189509 `movaps [rsp+0x50], xmm6`; 0x14018950e `mov qword ptr [rbp+0x1f8], 0`; 0x14018951a-0x14018952e symmetric restore; 0x14018952f `ret`. Deep JSON shows 0 calls, 0 constants, 25 insns.

---

## `0x1401d9c7d` — Disk/MBR/partition device-identity fingerprint serializer

- **Source**: v1 / driver clusters 21-60
- **Members**: 19
- **Confidence**: high

**What it does**: A 6394-byte obfuscated serializer that converts raw physical-disk descriptors (MBR signature, partition offset, LUN, SCSI GUID, IP/MAC) into deterministic ASCII fingerprints via a bank of _snwprintf-like calls. Each format string is prefixed `W:` (write-token for the TLV emitter), covering disk-signature forms such as `W:MBR:%08x`, `W:Part:%u`, `W:CD:%u`, `W:%016llx-%016llx`, `W::lun=%llx`, `W:%u.%u.%u.%u` (IPv4) and `W:%02x:...` (MAC/GUID). The siblings replicate the same shape for other transports (volume, network adapter, USB VID/PID, SMART strings).

**Byte evidence**: Rep 0x1401d9c7d has 8 literal format strings at 0x14031d1XX with the W: prefix; 1275 ins, 20 indirect calls (per-field sub-serializers), murmur3-fmix constant 0xff51afd7ed558ccd confirms inline-obf wrapper

---

## `0x1401ef684` — eac_virt_dispatcher_with_keyed_handlers

- **Source**: v3 / driver-top-uncovered
- **Members**: 1
- **Size**: 21002 bytes
- **Confidence**: high

**What it does**: Second top-tier dispatcher, structurally the sibling of 0x1402058f2 but keyed differently. Prologue stashes three 64-bit decryption keys (0x682382c05e2522c4, 0x147baaf09b4557b9, 0x833701a8477d056) into r14/rdi/r15 and a 48-bit mask 0xffffffffffff into r8 before running the same fmix64-variant hash (imul 0xff51afd7ed558ccd, variable-shift-by-top-nibble, xor-fold, xor with original) on rcx to produce an indexing hash in rbp. The 310 movabs constants are per-case decryption/compare keys applied after the hash; 142 calls split between the memset/memcpy/memcmp triad and 108 indirect '[rsp+N]/r10/rax' jump-table dispatches. Terminal 'mov' (tail into a successor via a materialised target) and 196 jmps implement CFG flattening across the handler body.

**Byte evidence**: size 21002 B, 3015 insns; prologue at +0x00 pushes 8 regs then 'sub rsp,0x858' and immediately loads 4 keys ('movabs r14,0x682382c05e2522c4', 'movabs rdi,0x147baaf09b4557b9', 'movabs r15,0x833701a8477d056', 'movabs r8,0xffffffffffff'); fmix64 constant 0xff51afd7ed558ccd at +0x3e with imul/shr/shr-cl/xor/imul/xor body at +0x48-0x6b; 310 movabs constants, 108 indirect calls, 34 direct calls all into the same 3 helpers (0x14027be40, 0x14027bf40, 0x14027c200); 196 jmps; callers_count=0.

---

## `0x1402058f2` — eac_virt_command_dispatcher_large

- **Source**: v3 / driver-top-uncovered
- **Members**: 1
- **Size**: 19905 bytes
- **Confidence**: high

**What it does**: Top-tier virtualized command/RPC handler. Receives a parameter blob on the stack (reads up to [rsp+0x5d8], an 8-arg window) and runs a bespoke fmix64 variant on the first qword (imul by 0xff51afd7ed558ccd, shr by top-4-bits-derived count, xor-fold, re-imul, xor with input) to derive a routing key into rbx. Then 'imul r13d, ebx, 0xcaeb2fc1; xor eax, 0xf3dfe0e4; cmp r14d, eax; ja ...' is a 32-bit selector bound-check against a decrypted ceiling, selecting one of ~121 sub-handlers invoked via 'call qword ptr [rsp+off]' where off indexes an on-stack jump-table materialised earlier. Direct-calls out are dominated by the memset/memcpy/memcmp triad (0x14027c200 / 0x14027bf40 / 0x14027be40 - 49 direct calls total) marshalling input and scratch buffers for each case arm. Terminal=call (tail-call in

**Byte evidence**: size 19905 B, 3079 insns, 121 indirect calls (all 'qword ptr [rsp+...]'), 49 direct calls to 0x14027c200/0x14027bf40/0x14027be40 (memset/memcpy/memcmp), 336 jmps (flattened CFG), 68 movabs constants starting with 0xff51afd7ed558ccd (MurmurHash3 fmix64 constant) at +0x026, then imul/shr-cl/xor fmix body at +0x030-0x04a, selector check 'imul r13d,ebx,0xcaeb2fc1; xor eax,0xf3dfe0e4; cmp r14d,eax; ja 0x140205986' at +0x05a-0x06c; terminal mnemonic 'call'; top_mnemonics mov:1439 / cmp:168 / je:157 (giant switch-like body); callers_count=0.

---

## `0x140220000` — Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 66
- **Confidence**: high

**What it does**: Each function is a ~2.7 KB inline-obfuscated body that performs 20+ indirect calls through rax/r8/r9/r10 after the usual `movabs K; imul rSEED; xor` arithmetic produces each target pointer. There are no direct calls — every callee is computed. These look like medium-complexity command/branch dispatchers where the switch table has been replaced by hash-recovered function pointers (common EAC anti-tamper obfuscation).

**Byte evidence**: 0x14022001e `movabs ...,0xff51afd7ed558ccd`; 24 indirect calls listed in deep JSON (`rax`/`r8`/`r9` targets); terminal `ret`; 86 movabs, 69 imul confirm heavy inline-obf.

---

## `0x140385000` — eac_obf_indirect_call_trampoline_block

- **Source**: v3 / driver-top-uncovered
- **Members**: 1
- **Size**: 31744 bytes
- **Confidence**: high

**What it does**: Highly-obfuscated 31 KB block of call-site trampolines used by EAC's control-flow-flattening obfuscator. Each node (1) loads a 64-bit constant with movabs into a scratch register (r9/r14/r12/rbx) that is actually a sign-extended 32-bit RVA delta (e.g. 0xfffffffff4f2db72, 0xfffffffff4c59b87 - 'negative' RVAs pointing back into .text), (2) pushes that value and uses 'xchg qword ptr [rsp+N], reg' to swap it into a stack slot, then (3) executes 'call qword ptr [rsp+N]' or 'jmp [rsp+N]' so the target never appears as a static call-target. Hand-crafted junk bytes (xlatb, in al 3, fistp, lock or dword ptr [rsp],0) desynchronize the disassembler between gadgets; cmov-pair selection ('cmove r9,r14') picks between two encrypted targets based on an opaque predicate. Reached only by rel32 jmp from ins

**Byte evidence**: disasm shows the pattern 'mov ecx,[rip-0x5093b]; lea rcx,[rip-0x2350b9]; xchg [rsp+0x18],rcx; call [rsp+0x18]' at +0x21-0x30, then 'movabs r9,0xfffffffff4f2db72 / movabs r14,0xfffffffff4f32df3 / cmove r9,r14 / jmp 0x140386b21' at +0x53-0x6d; 24 encrypted 64-bit constants (16 sign-extended RVA deltas 0xffffffffXXXXXXXX); top mnemonics {movabs:24, push:20, jmp:11, pop:9, xchg:4}; 4 indirect calls all via 'qword ptr [rsp+N]'; terminal=jmp; 0 direct callers; 0 absolute references to 0x140385000 anywhere in the image.

---

## `0x14038d9e3` — VMP context WRMSR intrinsic helper

- **Source**: v1 / driver clusters 21-60
- **Members**: 15
- **Confidence**: high

**What it does**: An 11-instruction, 67-byte stub inside the VMP region (0x14038dXXX+): loads rbp=[r12+0x1a4] (next-handler), ecx/edx/eax from the virtual CPU context at [r12+0x198/0x19c/0x1a0], executes `wrmsr`, zeros the result slot, then `jmp rbp` back into the VM dispatcher. Each sibling is a drop-in copy for a different MSR dispatch slot. R12 is the VMP virtual-CPU context block.

**Byte evidence**: Disasm at 0x14038da03 shows literal `wrmsr` with ecx/edx/eax sourced from [r12+0x198/19c/1a0] and `jmp rbp` tail — classic VMP intrinsic shape

---

## `0x14038e2c1` — VMP handler — 128-bit XMM operand move

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 51
- **Confidence**: high

**What it does**: This cluster is the XMM/SSE variant of cluster #1: loads next-IP into rbp from VM state at r12+0x198, reads a 16-byte operand via `movups xmm1,[r12+0x160]`, writes it through the result pointer at [r12+0xf0], updates VM bookkeeping fields, and `jmp rbp`. These 51 handlers are the VMP's 128-bit SIMD move handlers.

**Byte evidence**: 0x14038e2d1 `movups xmm1,[r12+0x160]`; 0x14038e2da `movups [rax], xmm1`; 0x14038e2f0 `jmp rbp`; tail call to 0x14038d063 (known VMP primary context prologue) at 0x14038e31a.

---

## `0x14038f750` — VMP handler body — pop operand, write result, jmp next-handler (rbp)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 3374
- **Confidence**: high

**What it does**: Each function in this cluster is one leaf VMP bytecode handler inside the virtualized region (0x14038d063 primary context). The body loads the next virtual-IP into rbp from the VM state at r12+0x1a0, reads the current operand slot at r12+0x190 (writing a scalar through the pointer there), zeros/updates the vector result slot at r12+0x198, and ends with `jmp rbp` to transfer to the next handler. With 3374 members (60.23% of the whole driver) this is the dominant VMP handler template; many are reached via the tail `call 0x14038d063` sequence visible at the end of each stub. No calls, no imports, no strings, no constants — pure VM state shuffling.

**Byte evidence**: At 0x14038f750: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x190]; mov rbx,[r12+0x198]; mov [rax],rbx; xor rbx,rbx; mov [r12+0x198],rbx; mov [r12+0x190],rax; jmp rbp`. Tail at 0x14038f7b4 `call 0x14038d063` matches the known VMP primary context prologue anchor.

---

## `0x1403914b5` — VMP handler with sub-dispatcher call pair (direct+indirect)

- **Source**: v1 / driver top-20 largest clusters
- **Members**: 618
- **Confidence**: high

**What it does**: These 618 handlers call two VMP machinery routines in sequence: a direct call to a sub-dispatcher inside the VMP region (e.g. 0x14038d3d8, 0x1403902ad), an indirect `call [rsp+8]` to the stack-stored next-handler, then jmp tail into the body of the virtualized function being emulated. The pattern is: realign stack with `mov rsp,r12; lea rsp,[rsp±0x1c0]`, store a handler index at [rsp+0x190] (values 0/1/2), re-enter the VMP dispatcher, finally tail-jmp into non-VMP code (e.g. 0x141053173). This is the invocation frame used when a VM instruction requires dispatching through more than one lower-level VMP primitive.

**Byte evidence**: 0x1403914b8 `call 0x14038d3d8`, 0x1403914c5 `call [rsp+8]`, 0x1403914dd `call 0x1403902ad`, then at 0x1403914ea `jmp 0x141053173`. Three code paths write 0/1/2 to [rsp+0x190] (handler selector).

---

## `0x14039a9df` — VMP context CRx-read intrinsic helper

- **Source**: v1 / driver clusters 21-60
- **Members**: 15
- **Confidence**: high

**What it does**: A 52-byte, 9-instruction sibling family of cluster 26 that performs `mov rax, cr4` (or cr0/cr3 in siblings) inside the VMP VCPU, saves the result into the virtual context at [r12+0x1a0], zeros the error slot [r12+0x1a8], and `jmp rbp`. Companion fault-leg `mov rbx,1; jmp` sets the carry/error indicator. Each cluster member provides one CRx access for a different virtual instruction slot.

**Byte evidence**: Disasm at 0x14039a9e7 shows literal `mov rax, cr4` then writeback to R12+0x198/0x1a0 and `jmp rbp`, identical shape to the wrmsr helper of cluster 26

---

## `0x18000b510` — inline-obf indirect-dispatch leaf (push/pop frame)

- **Source**: v1 / adll clusters 31-80
- **Members**: 4
- **Confidence**: high

**What it does**: Each member saves 8 GPRs, deobfuscates its RCX/RDX with the standard inline-obf chain, then pop-restores and routes through 1-2 indirect calls. These are the 'small dispatcher' siblings of cluster #31 — slightly simpler argument shape (fewer imul chains) but identical dispatch behaviour. Callers = 2 shows they are shared helpers.

**Byte evidence**: size 327 B / 85 instr; 11 movabs + 8 imul + 8 xor + 12 pop with hot seed 0x94d049bb133111eb; 0 direct, 1-2 indirect calls.

---

## `0x18000bcfa` — SHA-1 block compression with CPUID feature probe (inline-obf header)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Scalar fallback implementation of SHA-1 block compression. The prologue mixes its SHA state pointer/length argument through the standard inline-obf mixer, then issues cpuid (likely to decide between SSE/AVX accelerated paths and this scalar body). The main body is a fully-unrolled 80-round SHA-1 compression operating on 16 big-endian 32-bit input words (16 bswap ops confirm one load per message word) and the 5-word state (a,b,c,d,e) using rol-based mixing + ADD-based round aggregation. No direct or indirect calls, no callers: dispatched via function pointer from a crypto vtable.

**Byte evidence**: 0x18000bd13 movabs r9,0xedda79941a18f147 (mixer); 0x18000bd6d xchg rbx,r10; 0x18000bd70 cpuid; 0x18000bd72 xchg rbx,r10 (CPU feature probe). Body at 0x18000beef+ shows rol r8d,cl; xor r9d,esi; and r9d,edi; xor r9d,esi (optimized SHA-1 Ch function = (X AND Y) XOR ((NOT X) AND Z) rewritten as ((Y XOR Z) AND X) XOR Z). bswap ecx at 0x18000bf12 loads big-endian 32-bit message words. Mnemonic profile matches fully unrolled SHA-1 (224 rol, 329 xor, 323 add, 16 bswap, 1771 total insns).

---

## `0x18000d322` — SHA-1 hardware-accelerated compression (SHA-NI)

- **Source**: v2 / bdll 201-280
- **Members**: ?
- **Confidence**: high

**What it does**: Single-block SHA-1 compression using the Intel SHA-NI extension instructions (sha1rnds4, sha1nexte, sha1msg1, sha1msg2). Loads 16-word state with movdqu/movaps, runs 20 sha1rnds4 rounds and 20 sha1nexte updates. Already confirmed in prior workflow pass.

**Byte evidence**: Prologue 'sub rsp;movaps xmm,xmm;...'; mnemonic histogram sha1rnds4=20, sha1nexte=20, sha1msg1=16, sha1msg2=16, xorps=15 - exact SHA-1 round shape.

---

## `0x180011f44` — Single-round inline-obf mixer -> one indirect call (hashed trampoline)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 26
- **Confidence**: high

**What it does**: 203-byte leaf function implementing one round of the shared xorshift-multiply mixer: multiplies its 3rd arg r8 by 0x94d049bb133111eb, extracts a variable 4-bit rotation (shr rcx,0x3c), XORs the high half with the product, then uses the resulting 64-bit value as a pointer/key for a single indirect call. Six additional baked salts (0xb835fb347c4cf383, 0x8d98883c08b9e43b etc.) are mixed in to differentiate this call-site hash from its siblings.

**Byte evidence**: 0x180011f4c movabs r11,0x94d049bb133111eb; 0x180011f59 imul rsi,r11; 0x180011f67 shr rcx,0x3c; shr r10,cl; one indirect call in deep-JSON

---

## `0x18001e4ca` — Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 87
- **Confidence**: high

**What it does**: Medium-sized hash-resolved API wrapper. Resolves 2 API pointers via the same Murmur-mixing `imul 0x94d049bb133111eb` + `sub rip-table, hash` pattern, then invokes them. The direct call to 0x180291f30 is the MSVC CRT small-memcpy jump table, and the second direct target 0x18022df70 is a 5-byte thunk to 0x1800d983a (another inline-obf wrapper). Typical usage: resolve API A, call it, memcpy result into a buffer, resolve API B, call it. 1514 bytes, 372 instructions, 2 direct + 2 indirect calls.

**Byte evidence**: Rep 0x18001e4ca prologue 8-pushes + `sub rsp,0x78`. Hash seed 0x94d049bb133111eb at 0x18001e4eb; indirect `call r8` at 0x18001e677 and `call r10` at 0x18001e855; direct `call 0x18022df70` (thunk) at 0x18001e72f; direct `call 0x180291f30` (memcpy JT) at 0x18001ea18. 5 recurring constants per rep (seed + 4 unique per-site mix constants).

---

## `0x18001ead4` — LoadLibraryW module-loader wrapper variant-B (smaller)

- **Source**: v1 / adll top-30 clusters
- **Members**: 19
- **Confidence**: high

**What it does**: A smaller (208 insn) sibling of Cluster #3: 19 functions that resolve a single encoded module name and call LoadLibraryW once, with lighter post-processing (2 direct + 2 indirect). These are the inlined one-shot loader stubs used at specific call-sites where only one dependent dll is required.

**Byte evidence**: Identical shape to #3 but shorter: 0x18001ead4 holds SEED at 0x18001eb1d after two ciphertext constants 0xecd984e27131f865, 0xdf63ff3356a6705a; single IAT entry `KERNEL32.dll!LoadLibraryW`; 975 B vs. 1035 B; 208 vs. 225 insns.

---

## `0x18002046b` — LoadLibraryW dynamic-import wrapper

- **Source**: v1 / adll clusters 31-80
- **Members**: 4
- **Confidence**: high

**What it does**: Each member deobfuscates a wide-string DLL name (standard imul*K / shr / xor chain against the 0x94d049bb133111eb seed), invokes KERNEL32!LoadLibraryW on the recovered string, then tail-calls into a resolver that hashes the exported symbol table to locate a target function pointer. This is adll's on-demand module-loading primitive — the usermode half of the manual-map/syscall-resolver pipeline alongside 0x18009bcae (known manual-mapper).

**Byte evidence**: size 993 B; IAT ref KERNEL32!LoadLibraryW; 27 imul + 27 movabs with seed 0x94d049bb133111eb; 2 direct + 2 indirect calls; terminates with jmp.

---

## `0x180022c8e` — inline-obf hash-dispatched helper (mid-size, no IAT)

- **Source**: v1 / adll top-30 clusters
- **Members**: 28
- **Confidence**: high

**What it does**: Each of the 28 functions is a mid-sized obfuscated worker that takes an encrypted pointer/handle in RDX, decrypts it via the universal SEED chain (movabs rax,0x94d049bb133111eb; imul rdx,rax; shr/xor/imul/xor rdx), then walks an object at RDI (sees [rdi+0x130], [rdi+0x138] on entry) and makes 17 indirect calls through decoded function slots. They have zero IAT imports because the real targets are resolved at runtime out of the global VM function-table (hash dispatched).

**Byte evidence**: 0x180022c8e prologue push r15..push rbx; sub rsp,0x88; movabs rax,0x94d049bb133111eb @0x180022ca7; imul rdx,rax; shr r12,0x20; mov rcx,rdx; shr rcx,0x3c; shr r12,cl; xor r12,rdx; imul r12,rax; xor r12,rsi (classic MBA decrypt), then mov r14,[rdi+0x138]; imul eax,r12d,0x74f1b68; xor eax,[rdi+0x130]; cmp eax,0xb4851a6e (encoded vtable tag check). 19 direct-call, 17 indirect-call shape confirms hash-dispatch worker.

---

## `0x1800263e2` — Two-call inline-obf trampoline (hash-tagged pair dispatcher)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 26
- **Confidence**: high

**What it does**: 431-byte mixer that consumes four args plus an extra from [rsp+0xA8], runs several rounds of the 0x94d049bb133111eb xorshift-multiply mixer, and then performs two indirect calls - typical shape of an obfuscated callback-pair invoker (e.g. cbPre(ctx); cbPost(ctx)). The 11 movabs instructions carry per-site salts (0x73cd3661203a971d, 0x982496f66e79a618, 0xce9f604ac09e502f, 0x246b17a86acdb3bc).

**Byte evidence**: 0x180026406 movabs rax,0x94d049bb133111eb; 0x180026413 imul rbp,rax; 0x18002641a shr rdx,0x20; 0x180026421 shr rcx,0x3c; 2 indirect calls

---

## `0x1800403d0` — LoadLibraryW module-loader wrapper (inline-obf)

- **Source**: v1 / adll top-30 clusters
- **Members**: 24
- **Confidence**: high

**What it does**: 24 variants of an obfuscated dynamic-library loader stub. Each takes an encrypted DWORD/pointer, decodes it via SEED, synthesizes a wide module-name string on the stack (the `movabs r13,...; movabs r9,...` pair at the top holds two UTF-16 ciphertext chunks that are XOR-folded with r12 after SEED-decrypt), then invokes KERNEL32!LoadLibraryW once and returns the HMODULE. The 2 direct + 2 indirect calls are: the IAT LoadLibraryW thunk + a free-the-decoded-string helper, plus two guarded indirect dispatches on success.

**Byte evidence**: 0x1800403d0 first six insns match the inline-obf shape; at 0x1800403e6 and 0x1800403f0 two large literals (0xe9590660ecd83a4c, 0x4639cd9c54dc6ac3) are loaded before the SEED imul chain — these are the XOR-encrypted module-name ciphertexts. IAT ref is exactly `KERNEL32.dll!LoadLibraryW`, direct_calls=2 indirect_calls=2.

---

## `0x1800449a4` — inline-obf indirect-fan-out helper (callback batch invoker)

- **Source**: v1 / adll top-30 clusters
- **Members**: 19
- **Confidence**: high

**What it does**: 19 medium functions (~300 insn) with 0 direct calls and 15 indirect calls — they dereference a decrypted table pointer (SEED-decoded input), then issue a batch of indirect `call` through resolved slots. The `neg` mnemonic (9×) is the signature of the chain `mov rax,[rip+T]; neg rax; call [rax+K]` that walks negative-offset slots relative to a decrypted anchor — Epic's standard runtime-function-table invocation pattern.

**Byte evidence**: 0x1800449a4 constants 0xd02a611dd64838ae and 0x820a9d764fd42eae loaded at 0x1800449bf/0x1800449c9 then imul'd with SEED at 0x1800449f3; top mnemonics show neg=9 and 15 indirect calls with 0 direct — matches the `imul; neg; call [rax+off]` runtime-fn-table dispatch idiom.

---

## `0x1800515c3` — pure inline-obf computation / table initializer (zero calls)

- **Source**: v1 / adll top-30 clusters
- **Members**: 14
- **Confidence**: high

**What it does**: 14 leaf functions with 0 direct AND 0 indirect calls, 200-700 instructions dominated by mov/xor/imul/sub/shl/shr. They are pure MBA transforms that consume an input, run it through 20+ chained `movabs K; imul SEED; xor; shl; shr` rounds, and write to a global table. Note 11 members are in the adjacent 0x1800a9*** region — this looks like a bank of per-algorithm constant generators (e.g. per-tenant handshake-key schedule) loaded into RW tables during init.

**Byte evidence**: 0x1800515c3 has direct_calls_count=0 indirect_calls_count=0, 683 insns, top mnemonics mov/xor/imul/movabs/sub/shl/shr — a pure arithmetic body. Confirmed by disasm: five movabs ciphertext constants back-to-back at 0x1800515d9-0x180051601 then SEED, then one big MBA chain writing through [rip+0xac17e] at 0x18005163b. 11 of 14 members cluster in 0x1800a8e95-0x1800aa095 range → table-generator bank.

---

## `0x18006ece6` — Multi-callback inline-obf state machine (8 hashed callbacks)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 22
- **Confidence**: high

**What it does**: 1955-byte, 415-instruction body heavy on imul/xor/neg/sub that runs the xorshift-multiply mixer with input multipliers 0xba8ee149eca6fcad, 0xf71ef7c3038a0afa, 0x9971d2475b44e22f, 0x74cba44572b10e68 and produces 8 hashed pointer targets invoked via indirect calls. The neg bursts imply branch-free sign-tagging of pointers (XOR-mask then subtract) used to hide the real function addresses until the moment of the call.

**Byte evidence**: 0x18006ecfe movabs rdx,0x94d049bb133111eb; top_mnemonics mov:103 imul:49 xor:42 neg:15; 8 indirect calls in deep-JSON

---

## `0x180073be0` — Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 77
- **Confidence**: high

**What it does**: Hash-resolved API wrapper with a heavier arithmetic component: 17 `neg` and 42 `imul` instructions suggest each call site also obfuscates its arguments or return value through a 2-complement/negation layer in addition to the standard hash mix. Resolves and indirect-calls 9 APIs. No direct calls (no shared CRT helpers). 1768 bytes, 375 instructions.

**Byte evidence**: Rep 0x180073be0 top mnemonics mov=90 movabs=45 imul=42 xor=34 neg=17. Hash seed 0x94d049bb133111eb at 0x180073bf6. 9 indirect calls through r8/r10/rax. Direct_calls=0 - this cluster does not use the shared memcpy/memset intrinsic bridges.

---

## `0x180074b3a` — tail-call policy/handler dispatcher (jmp-terminal)

- **Source**: v1 / adll top-30 clusters
- **Members**: 14
- **Confidence**: high

**What it does**: 14 very-large (~940 insn, ~4.7 kB) obfuscated orchestrators that end in `jmp` rather than `ret` — they are terminal dispatchers that tail-call into a resolved handler. 8 direct + 34 indirect calls each; the body is a decision tree that selects one of many runtime-registered handlers and transfers execution to it without allocating a new frame.

**Byte evidence**: 0x180074b3a terminal=jmp, direct_calls=8 indirect_calls=34, size 4704 B; starts with SEED chain at 0x180074b7a, followed by three ciphertext constants (0xa8fcccbde01398a9, 0x3385c8aad5beb924, 0x801de2978ab13de4) consumed by the usual imul/xor pattern.

---

## `0x18007e860` — ErrRpt (error-report) registry state-machine init

- **Source**: v1 / adll clusters 31-80
- **Members**: 4
- **Confidence**: high

**What it does**: The representative is the EAC-EOS 'last-init' error-reporting orchestrator. It stamps `GetSystemTimeAsFileTime` into `ErrRpt_LastInitTime`, writes the ProductId / SandboxId / DeploymentId that the host supplied into the WOW6432Node registry hive, and advances the `ErrRpt_ServiceState` DWORD through an enormous 3186-instr state machine (77 direct calls, 122 indirect) that also serialises diagnostic info strings. The three sibling VAs replay the same pattern for alternate boot paths (service-mode / usermode / fallback).

**Byte evidence**: size 63,331 B / 3186 instr; IAT ref KERNEL32!GetSystemTimeAsFileTime; string refs include `Software\Wow6432Node\EasyAntiCheat_EOS`, `ErrRpt_ServiceState`, `ErrRpt_LastInitTime`, `ErrRpt_LastInitInfo1/2`, `ErrRpt_LastInitProductId`, `ErrRpt_LastInitSandboxId`, `ErrRpt_LastInitDeploymentId`.

---

## `0x180084320` — inline-obf leaf (pure compute, no calls)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Pure inline-obf leaf functions: receive one or two 64-bit inputs, run them through 3 rounds of the EAC obfuscation mixer (imul by 0x94d049bb..., shr-shift-xor, imul again, xor by a per-site mask), and return a 64-bit opaque token. Likely integrity cookies, PE-section fingerprints, or anti-tamper magic constants used as function-identity tags.

**Byte evidence**: Hot constants 0x94d049bb133111eb + 0x426e076a7fc0755f + 0x4cbc1ac7f53998a0 (three XOR masks per mixer step). 65 insns, zero direct/indirect calls, mnemonic (movabs 9, imul 7, xor 10) is textbook three-round inline-obf hash.

---

## `0x18008f1b6` — launcher-preinit-orchestrator-arm64-win10-22H2

- **Source**: v2 / adll 161-240
- **Members**: ?
- **Confidence**: high

**What it does**: Huge VMP-wrapped launcher pre-flight: loads kernel32/user32/gdi32 via LoadLibraryW, sets temp-path env var, detects ARM64 CPU (writes 'ARM64 CPU is not supported.' with key 'launcher_error.error_unsupported_arm64'), reads RtlGetVersion-equivalent and enforces Windows 10 22H2 minimum (key 'launcher_error.error_win10_22h2_required'), and calls six KERNEL32 IATs (GetModuleHandleW, GetTempPathW, LoadLibraryW, SetEnvironmentVariableW, CreateEventW, GetLastError).

**Byte evidence**: String refs at 0x18008f7fb and 0x18008fa5b to error_unsupported_arm64 / error_win10_22h2_required; six KERNEL32 IATs listed; 3115 insns; prologue push x4; 'A:%i.%i.%i' version formatter.

---

## `0x180097740` — eac-service-controller-sc-manager-driver

- **Source**: v2 / adll 161-240
- **Members**: ?
- **Confidence**: high

**What it does**: Service-manager driver: OpenSCManagerW, OpenServiceW, QueryServiceConfigW/QueryServiceStatus, StartServiceW, WaitForSingleObject, GetExitCodeProcess; surfaces 'An incompatible Easy Anti-Cheat service is already running', 'Easy Anti-Cheat cannot run under Windows Safe Mode', 'Cannot create service {0}', and 'Easy Anti-Cheat is not installed.' with i18n keys launcher_error.error_incompatible_service/error_safe_mode/setup_error.error_service_ex/setup_error.error_not_installed.

**Byte evidence**: 10 ADVAPI32/KERNEL32 service IATs; 8 distinct service-related error strings; 3120 insns; VMP-handler 0x94d049bb133111eb present.

---

## `0x18009bb6e` — service-ipc-bridge-filemap-event

- **Source**: v2 / adll 161-240
- **Members**: ?
- **Confidence**: high

**What it does**: IPC bridge to the EAC service: OpenFileMappingW/MapViewOfFile for shared command buffer, OpenEventW/SetEvent/WaitForSingleObject for handshake, CloseHandle on teardown; surfaces generic 'Unexpected error. {0}' with code suffix '(Code: {0})' under key launcher_error.error_generic_ex.

**Byte evidence**: 7 KERNEL32 IATs (MapViewOfFile, OpenFileMappingW, OpenEventW, SetEvent, WaitForSingleObject, CloseHandle, GetLastError); repeated error_generic_ex refs with '(Code: {0})'; 3107 insns.

---

## `0x1800a25a2` — Mega-orchestrator / module-manager (13 KB, 29 direct + 56 indirect calls)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 18
- **Confidence**: high

**What it does**: The second-largest function in the DLL at 13322 bytes / 2457 insns, with a 0x7F8 stack frame that saves XMM6. It materialises six baked keys (0xf5e45916a7daa0dc, 0xf244f3edfddd0441, 0xf0fca9280e57569e, 0xc431ecb869967587, 0x78ab53e3f1490ae4, 0x4bce23d5919ddb33) plus the shared 0x94d049bb133111eb multiplier, then performs 29 direct and 56 indirect calls - this is the top-level state machine that drives an entire subsystem (likely module init / probe orchestration).

**Byte evidence**: 0x1800a25ad sub rsp,0x7F8; 0x1800a25b5 movaps [rsp+0x7E0],xmm6; 0x1800a260c movabs rax,0x94d049bb133111eb; 85 total calls

---

## `0x1800a6a9b` — vmp-leaf-handler-small-mba-128B

- **Source**: v2 / adll 161-240
- **Members**: ?
- **Confidence**: high

**What it does**: Small VMP virtual-machine opcode handler leaf (~34 insns, 138 B): mixed-boolean-arithmetic sequence composed of imul/movabs/shr/xor over 2 scratch regs, terminates with jmp into dispatcher. Representative of the 'short VMP handler' micro-family parameterised by distinct per-handler 64-bit constants.

**Byte evidence**: Shared VMP key 0x94d049bb133111eb plus three handler-local constants; indirect/direct calls = 0; terminal jmp; prologue push/push/shl/or.

---

## `0x1800a6f3a` — vmp-leaf-handler-small-mba-133B

- **Source**: v2 / adll 161-240
- **Members**: ?
- **Confidence**: high

**What it does**: Near-sibling of #164: 33-instruction VMP handler with the same shape (movabs/imul/xor/shr), different handler-local keys (0x1b7368560f0be966, 0xac02f1c586fb0345, 0xd549a92c5cfc1726). Dispatcher reaches it via indirect jmp with zero direct callers.

**Byte evidence**: Same VMP constant 0x94d049bb133111eb; prologue push/push/mov/mov; terminal jmp; no IAT, no calls.

---

## `0x1800a73ce` — vmp-leaf-handler-mba-137B-pop3

- **Source**: v2 / adll 161-240
- **Members**: ?
- **Confidence**: high

**What it does**: Variant VMP handler with 3-push/3-pop register save pattern, 36 insns; same MBA-style body (imul/movabs/xor) with distinct keys 0x77829e127fa85af3/0xc41d54651b0ab792/0xc522bbbd014b3887.

**Byte evidence**: VMP key 0x94d049bb133111eb; prologue push/push/push/mov; terminal jmp; 0 calls.

---

## `0x1800ab6f8` — adll_tagged_value_equals_obfuscated

- **Source**: v3 / adll-top-uncovered
- **Members**: 1
- **Size**: 1675 bytes
- **Confidence**: medium

**What it does**: Tagged/variant equality operator inside the EAC VM-obfuscation shell. After the canonical key-derivation prelude from rdx, reads the type tag from [rcx+0xc] and dispatches on three ranges: tag in {9,10} (lea r8d,[rcx-9]; cmp r8d,2; jb) and tag==1 are primitive fast paths that cmp qword [rax],rdi; sete dil and return bool; tag==0x15 falls into the long body that decrypts and compares per-tag payloads via the inline-encrypted constant stream; all other tags tail-return 0.

**Byte evidence**: deep: size=1675 insns=392 top mnemonics mov=91, movabs=52, xor=51, imul=38, cmp=32; constants[0]=0x94d049bb133111eb at 0x1800ab711 plus 29 further XOR masks (notable 0x1fffffffff 33-bit mask at 0x1800ab7c0, 0x3b1740828ccd626 at 0x1800ab7db). Only 4 direct calls (0x1800e88a0 memset, 0x1800c9920 sub-comparator, 0x1800e87c0). Disasm: mov ecx,[rax+0xc]; lea r8d,[rcx-9]; cmp r8d,2; jb primitive_path; cmp ecx,1; je primitive_path; cmp ecx,0x15; jne reject then cmp qword [rax],rdi; sete dil.

---

## `0x1800ade19` — inline-obf medium orchestrator (jmp tail-call)

- **Source**: v1 / adll clusters 31-80
- **Members**: 5
- **Confidence**: high

**What it does**: Medium-size inline-obf dispatch nodes: each deobfuscates several arguments with the 0x94d049bb133111eb seed, performs a sequence of `cmp/jne` state checks (the 24 `jne` + 25 `cmp`), then tail-calls (jmp) one of a handful of worker routines resolved indirectly through an obfuscated vtable/jumptable. They are the second tier of the VMP-hidden control graph.

**Byte evidence**: 0x1800ade19 size 1840 B / 412 instr; 43 imul + 39 movabs + 24 jne against hot 0x94d049bb133111eb; 2 direct + 9 indirect calls; terminates in jmp (tail-call).

---

## `0x1800b14e0` — inline-obf pointer-arithmetic leaf (indirect-dispatch)

- **Source**: v1 / adll clusters 31-80
- **Members**: 5
- **Confidence**: high

**What it does**: Each function in the cluster is a short VMP/inline-obf wrapper that deobfuscates its RCX/RDX arguments with the 0x94d049bb133111eb multiplicative seed, resolves a target address stored in an obfuscated stack slot, then issues one or two `call qword ptr [...]` indirect dispatches to a hash-resolved callee. The 8-GPR save + small frame means these are mid-tree leaves in the obfuscated callgraph rather than end-leaves.

**Byte evidence**: Hot const 0x94d049bb133111eb at prologue; 8x push GPR save; 7 imul / 6 movabs / 6 shr / 6 xor; 0 direct, 1-2 indirect calls; ret-terminated. Pattern matches EAC's inline-obf chain `movabs K; imul rSEED; shr rDST,0x20; xor rDST,r...`.

---

## `0x1800c4b00` — adll_build_http_request_obfuscated

- **Source**: v3 / adll-top-uncovered
- **Members**: 1
- **Size**: 2813 bytes
- **Confidence**: high

**What it does**: VM-obfuscated builder for an outbound HTTP request descriptor. Derives a per-call mixing key from argument r8 using the EAC canonical hash (movabs 0x94d049bb133111eb; imul; shr 0x20; shr cl; xor; imul; xor rsi,r8), zero-fills a 0x108-byte on-stack request struct via memset helper 0x1800e88a0, runs init-helper 0x1800e87c0 on r9, then decrypts dozens of 64-bit string/constant fields (XOR of a key-multiplied constant against an obfuscated literal) into that struct - including the plaintext method token 'A:GET ' referenced from 0x1800ff6b4. memcpy helper 0x1800e8c60 splices decoded header/URL fragments into the buffer.

**Byte evidence**: deep: size=2813 insns=590 string_refs=[['0x1800c507a','0x1800ff6b4','A:GET ']]; constants include VM key 0x94d049bb133111eb at 0x1800c4b23 plus 25+ other movabs XOR masks; direct_calls hit memset 0x1800e88a0 and memcpy 0x1800e8c60 multiple times plus 0x1800e87c0 at +0x84. Disasm: movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rsi,0x20; shr rsi,cl; xor rsi,rdx; imul rsi,rax; xor rsi,r8 then lea r12,[rsp+0x108]; mov rcx,r12; xor edx,edx; call 0x1800e88a0 (buffer zero) followed by call 0x1800e87c0 and XOR-decoded movabs streams.

---

## `0x1800c8fa0` — SSE unrolled 16-byte block mover/copier

- **Source**: v2 / adll 81-160
- **Members**: ?
- **Confidence**: high

**What it does**: 164 instructions dominated by 30 movdqu + 8 movdqa with 18 ret paths and zero calls; copies/initializes 16-byte aligned blocks via SIMD, likely an inlined SSE memcpy / zero-fill primitive for small-to-medium buffers.

**Byte evidence**: movdqu x30, movdqa x8, ret x18, no calls, prologue mov->lea->cmp->ja (size branch).

---

## `0x1800cca80` — adll_dispatch_message_variant_A

- **Source**: v3 / adll-top-uncovered
- **Members**: 1
- **Size**: 1991 bytes
- **Confidence**: high

**What it does**: Range-checking message/block parser dispatched by variant index in ecx. Bounds-checks the discriminant (cmp ecx,1; jg fallthrough), loads a callback pointer from a .data jump table via lea rdx,[rip+0x2103bd7]; mov r8,[rdx+r8*8] and tail-calls leaf dispatcher 0x1800cc300. Then performs an in-range test (lea rax,[r10+r9]; cmp rbx,rax; ja; cmp r10,rsi; ja; sete r15b) to flag whether sub-range [r10,r10+r9) sits inside [rbx,rsi), writes two pointers (r10,r14) into the output at [r12], and continues decoding variant payloads (0xD/0xA sentinel-length checks).

**Byte evidence**: deep: size=1991 insns=507 callers=1; direct_calls include 0x1800cc300 (jump-table leaf), 0x1800cc900 x2 (variant handlers), 0x1800dfa40 x4 (emitter), 0x1800e1740, 0x1800cad00/0x1800cad20 pair-writer. Top mnemonics mov/cmp/lea/movzx/jne - no VM constants, so this is above the obfuscation shell. Disasm verifies [rip+0x2103bd7] table at RVA 0x21d0691 (.data) indexed by r8=movsxd ecx, ja/sete inclusion check, and two-slot store mov [r12],r10; mov [r12+8],r14.

---

## `0x1800d4ba4` — SHA-256 hardware-accelerated round function (SHA-NI)

- **Source**: v2 / bdll 201-280
- **Members**: ?
- **Confidence**: high

**What it does**: Runs the 64-round SHA-256 compression using sha256rnds2+paddd. Confirmed in prior pass; cluster is isolated by its 32 sha256rnds2 + 21 pshufd + 45 movdqa signature.

**Byte evidence**: Mnemonics include sha256rnds2=32 (two rounds each x 32 = 64 rounds).

---

## `0x1800da1c0` — adll_dispatch_message_variant_B

- **Source**: v3 / adll-top-uncovered
- **Members**: 1
- **Size**: 1746 bytes
- **Confidence**: high

**What it does**: Sibling of 0x1800cca80 - same jump-table parser for a second message family. Reads a callback pointer from a different .data table (lea rdx,[rip+0x20f649a]) via [rdx+r8*8], calls leaf dispatcher 0x1800cc300, performs the inclusion test on [r10,r10+r12) vs [rbx,rdi), stores the 1-bit result at [rbp+0x47], then branches into per-variant decoders (0x1800e3940, 0x1800d5240 x2, 0x1800e1740-family). Uses 0xA minimum-bytes gate (cmp rax,0xa; jl exit) and probes nullable field [rbp+0x6f] before continuing.

**Byte evidence**: deep: size=1746 insns=454 callers=1; direct_calls: 0x1800cc300, 0x1800cc900 x2, 0x1800dfa40, 0x1800e3940, 0x1800e8c60 x2 (memcpy), 0x1800d5240 x2, 0x1800cad00/0x1800cad20. Zero VM constants. Disasm confirms cmp ecx,1; jg; mov r12,[rbp+0x67]; lea rdx,[rip+0x20f649a]; movsxd r8,ecx; mov r8,[rdx+r8*8]; call 0x1800cc300 then mov sil,1 / xor sil,sil and mov byte ptr [rbp+0x47],sil.

---

## `0x1800e2300` — identity-key parser / prefix classifier

- **Source**: v2 / adll 81-160
- **Members**: ?
- **Confidence**: high

**What it does**: 4567 B, 1101 ins, 16 direct calls, references string 'A: identity'; initial code computes rdx-rcx and compares with 3, i.e. inspects a 3-byte prefix/header, then fans out to parsing handlers. Consistent with an identity-string/key tokenizer.

**Byte evidence**: String 'A: identity' at 0x1800e23d3; disasm shows sub rax,rcx; cmp rax,3; 16 direct calls; 3 callers.

---

## `0x1800e5b00` — adll_reader_decode_varint_stream

- **Source**: v3 / adll-top-uncovered
- **Members**: 1
- **Size**: 1240 bytes
- **Confidence**: medium

**What it does**: Streaming bitstream / varint decoder on a reader context in rcx. Loads pos ([rcx+0x18]->r15), end ([rcx+0x20]->r8), limit ([rcx+0x10]->r12), base ([rcx+8]->rbx), buffer ([rcx]->r9), plus 32-bit state counters at [rcx+0x28..0x48] mirrored to the stack. Core loop requires end-pos>=0xA (sub rax,r15; cmp rax,0xa; jge decode_fast), then builds output words via repeated movzx/shr/or/add byte merges - classic varint / 7-bit-group or UTF-8-style multi-byte decode. Writes decoded tokens via pair-writers 0x1800cad00/0x1800cad20 and memcpy 0x1800e8c60.

**Byte evidence**: deep: size=1240 insns=326 callers=1 top mnemonics mov=112, movzx=30, sub=26, shr=20, add=17, or=16, cmp=15; direct_calls=[0x1800e8c60 x2, 0x1800cad00, 0x1800cad20]. Zero VM constants, zero string refs. Disasm confirms reader-field loads at [rcx+0]..[rcx+0x48], cmp r8,r15; jb bail end-check, and sub rax,r15; cmp rax,0xa; jge 10-byte prefetch window typical of LEB128-style decoders.

---

## `0x1800f4d14` — Localization .cfg file loader / parser (EasyAntiCheat\Localization\*.cfg)

- **Source**: v2 / bdll 201-280
- **Members**: ?
- **Confidence**: high

**What it does**: 21,850-byte orchestrator that enumerates '%Localization%\\*.cfg' files, chooses the 'en_us' default, opens each, and parses an INI/brace-structured format (error strings 'Expected ''{'' at position %i' and 'File not found'). Returns parsed token map to the caller.

**Byte evidence**: String refs to L'EasyAntiCheat\\Localization\\', L'*.cfg', 'en_us', L'No localization directory specified', L'File not found ', L'Expected ''{'' at position %i'; 47 direct + 96 indirect calls; orchestrator-shape histogram.

---

## `0x1801090e0` — EOS-protocol message framer / size-and-integrity validator

- **Source**: v2 / bdll 201-280
- **Members**: ?
- **Confidence**: high

**What it does**: 10,660-byte message dispatcher that validates inbound protocol frames, emitting telemetry tokens 'MessageTooSmallA/B/C', 'MessageTooLarge', 'MMCorruptedData', 'CorruptedData' on specific size/structure failures. Routes well-formed messages to one of 62 indirect handlers (an opcode-specific jumptable).

**Byte evidence**: String refs are precisely a size/integrity error label set; 62 indirect calls characteristic of opcode-dispatch table; 27 direct calls to shared decode helpers.

---

## `0x180110e48` — inline-obf single-callee wrapper with mixed branch

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Inline-obf wrappers that mix one input, compare the mixed value against a hard-coded obfuscated magic, and route to one of two sibling handlers (1 direct + 2 indirect). Serves as a 2-way obfuscated selector (if-obfuscated-input-matches-tag then primary else fallback).

**Byte evidence**: Hot const 0x94d049bb133111eb + 0xc9b8fed98c0eef99 + 0xbe3fc6e1fbf7a205. 111 insn, 40 mov + 9 movabs + 7 imul + 6 cmp + 4 je — inline-obf header followed by a single decision branch.

---

## `0x180126771` — Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 26
- **Confidence**: high

**What it does**: Multi-round xorshift-multiply mixer that folds 6-8 baked-in 64-bit salts (0x64ee5ebc386dc5be, 0x32e08d05195030e1, 0x1622e0098087ae7d, 0x83a68746f423ce1 at 0x18012678d-0x1801267b5) with the caller-supplied r8/r9 using the shared multiplier 0x94d049bb133111eb. The 1822-byte body ends with 12 indirect calls, meaning the mixer output is used to index a hashed function-pointer table or to tag the pointer before an indirect call. The sole literal string referenced is W:\?\ at 0x180126b7d, the Win32 DOS-namespace prefix used with NtOpenFile/NtCreateFile, so this cluster is the hashed path-resolution dispatcher for raw volume access.

**Byte evidence**: 0x18012677d sub rsp,0xA8; 0x18012678d movabs r10,0x64ee5ebc386dc5be; 0x1801267bc movabs rax,0x94d049bb133111eb; string xref at 0x180126b7d -> 0x1803048ea W:\\?\\

---

## `0x180126f55` — bdll_obf_vtable_or_service_struct_builder

- **Source**: v3 / bdll-top-uncovered
- **Members**: 1
- **Size**: 8008 bytes
- **Confidence**: medium

**What it does**: 8 KB obfuscated interface/vtable constructor. After the canonical mixer (seed in rax), the prologue stores a dense stream of descrambled function pointers at consecutive stack-struct fields (e.g. [rbp+0x1e0], [rbp+0x1e8], [rbp+0x330], [rbp+0x1f0], [rbp+0x1f8], ...) using the `imul rcx,seed,<const>; mov rdx,[rip+<global>]; sub rdx,rcx; mov [rbp+field],rdx` idiom. Each slot pulls from a different global pointer (an encrypted function-pointer table living in .rdata/.data) and installs a descrambled callable into the struct. 61 indirect calls, only 8 direct (memcpy/memset). Pattern matches building a vtable / service-interface struct that the rest of the function then consumes.

**Byte evidence**: size=8008, insns=1554, indirect_calls=61, direct_calls=8 (5 memcpy, 2 memset, 1 strlen 0x180292970), 120 movabs constants, terminal=jmp. Prologue at 0x180126fa8-0x180127043 shows at least 6 consecutive descrambled pointers written into [rbp+0x1e0..0x1f8] and [rbp+0x330]; each uses a different mix constant and loads from a different `[rip+X]` encrypted table slot. 0x578-byte stack frame holds the interface struct.

---

## `0x18013206c` — bdll_obf_validated_indirect_dispatch_runner

- **Source**: v3 / bdll-top-uncovered
- **Members**: 1
- **Size**: 9645 bytes
- **Confidence**: medium

**What it does**: 9.6 KB obfuscated runner that first performs an indirect-dispatch validation call then branches to one of many descrambled handlers. After the canonical mixer (seed in r13), it computes a destination with `imul r15,r13; mov rax,[rip+0x1c8991]; sub rax,r15; call rax`, stores a scrambled magic (`imul ecx,r13d,0xf6cf5599; xor ecx,0x7115ff24`) as a status/correlation id, and if eax==0 falls through the main body (140 jmps, 100 indirect calls, terminal jmp). Only one direct callee: memset 0x1802925d0 (17x). Pattern (one up-front descrambled call that gates a dense indirect-call cloud) matches a validated/authenticated dispatch runner.

**Byte evidence**: size=9645, insn_count=1811, jmp_count=140, indirect_calls=100 (highest in this batch), direct_calls=17 all to memset 0x1802925d0, 149 movabs constants, terminal=jmp. Prologue mixer at 0x18013209f; validator pattern at 0x180132134: `imul r15,r13; mov rax,qword ptr [rip+0x1c8991]; sub rax,r15; mov rdx,rbp; call rax; ...; test eax,eax; je success; mov edi,ecx; jmp fail`. Status constant from scrambled 32-bit imul/xor pair.

---

## `0x180135891` — bdll_obf_multi_buffer_zero_and_fill_pipeline

- **Source**: v3 / bdll-top-uncovered
- **Members**: 1
- **Size**: 6085 bytes
- **Confidence**: medium

**What it does**: 6 KB obfuscated pipeline that zero-initialises several parallel output buffers with the same size (rbx), tags each with the same 32-bit scrambled correlation id (r12d = `imul ebp,0xfb17a2db xor 0x93e8c826`), then runs a 71-indirect-call body that populates them. Prologue issues four `call 0x1802925d0` memsets to [rsp+0x128-8], [rsp+0x60], [rsp+0x98], [rsp+0x108] with identical size rbx and edx=0, each preceded by storing r12d at offset -8 (a size/magic header). Matches a result-aggregation pipeline that writes into multiple small typed buffers.

**Byte evidence**: size=6085, insns=1194, indirect_calls=71, direct_calls=7 all to memset 0x1802925d0, 94 movabs constants, terminal=jmp. Observed sequence 0x180135903-0x18013597b: four `mov dword ptr [rcx-8], r12d; xor edx,edx; mov r8,rbx; call 0x1802925d0` blocks with four distinct rcx = [rsp+0x128]/[rsp+0x68]/[rsp+0xa0]/[rsp+0x110]; r12d is derived once from seed via `imul r12d,ebp,0xfb17a2db; xor r12d,0x93e8c826` and reused.

---

## `0x180137c3f` — bdll_obf_pipeline_with_validator_front

- **Source**: v3 / bdll-top-uncovered
- **Members**: 1
- **Size**: 5542 bytes
- **Confidence**: medium

**What it does**: 5.5 KB obfuscated sibling of 0x180135891: same descrambled-pointer/scrambled-magic shape, but the body is gated by a validator call before entering the main loop. Prologue mixes the seed into r14 from r13 (second arg), stores a scrambled correlation id r12d = `imul r14d,0x90e88956 xor 0x62526a1` into a descriptor header, then performs `imul r15,r14; mov rax,[rip+0x1c2fc4]; sub rax,r15; call rax; test eax,eax; je error` before continuing. 60 indirect calls, 13 memsets, 94 jmps.

**Byte evidence**: size=5542, insns=1128, indirect_calls=60, direct_calls=13 all to memset 0x1802925d0, 67 movabs constants, terminal=jmp. Prologue validator at 0x180137d11: `imul r15,r14; mov rax,qword ptr [rip+0x1c2fc4]; sub rax,r15; call rax; test eax,eax; je 0x180137e04`. Descriptor packing at 0x180137cc5: `mov dword ptr [r8],r12d; ... mov qword ptr [r8+8],rdx; mov qword ptr [r8+0x10],rbp`.

---

## `0x18013a602` — inline-obf leaf with 2 indirect calls

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Each is an inline-obfuscated mid-sized routine (~130 insns, 541B) that mixes a 64-bit input argument through the 0x94d049bb constant, derives a shift count from the mix, and uses the mixed value to compute offsets/selectors into a parameter block before invoking 1-2 indirect callees. The pop/xor ratio (16 pop, 11 xor) is a signature of full 8-register save+restore wrapping obfuscated logic.

**Byte evidence**: 0x18013a625 movabs rax,0x94d049bb133111eb; imul r10,rax; shr r11,0x20; shr r11,cl; xor r11,r10; imul r11,rax; xor r11,rsi (standard mixer). Followed by imul ecx,r11d,-0x5c (constant-folded obf step).

---

## `0x18013d760` — XMM-save thunk around single indirect call (context table dispatch)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Each thunk establishes a C++-style stack frame (8 GPR pushes + XMM6 save + 0x48-byte home area), loads one XOR-encoded parameter (slot-pair at ctx+0x148 XOR ctx+0x1f8), loads a function pointer from ctx+0x130, and calls through it once with masked arguments. These are per-virtual-method adapter stubs for EAC's XOR-protected vtable (ptr XORed against a sibling slot).

**Byte evidence**: 0x18013d77c movaps [rsp+0x30], xmm6; 0x18013d781 mov rdx,[rbp+0x148]; 0x18013d788 xor rdx,[rbp+0x1f8] (XOR-masked function pointer); 0x18013d79a mov rax,[rbp+0x130]; 0x18013d7a8 call rax (indirect). 8 push + 8 pop of all non-volatile GPRs.

---

## `0x180161a10` — Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 76
- **Confidence**: high

**What it does**: Medium-large hash-resolved API orchestrator that assembles argument blocks on the stack (20 `lea` instructions = many pointer-into-locals addresses) and invokes 22 resolved APIs. Zero direct calls = uses only hash-resolved indirect dispatch, no CRT intrinsic bridges. Several members live adjacent in VA (0x18015xxxx cluster) suggesting a single compilation unit of related API-dispatch orchestrators. 2364 bytes, 475 instructions.

**Byte evidence**: Rep 0x180161a10 8-push prologue + large stack frame. Top mnemonics mov=106 movabs=84 xor=64 imul=54 lea=20 call=22. Hot constants include 0xe83eba3f6adcff0c, 0xd8bbc13ec6a340e1, 0xc0071ef79d7038fc, 0xbdc933238fb0b148 (per-site mix constants, not the universal seed - the universal seed is also used per inline-obf pattern). Member VAs 0x180152xxx-0x18016bxxx cluster tightly.

---

## `0x18017cb02` — bdll_obf_toplevel_request_orchestrator_large

- **Source**: v3 / bdll-top-uncovered
- **Members**: 1
- **Size**: 16819 bytes
- **Confidence**: medium

**What it does**: Largest obfuscated top-level request/pipeline handler in bdll (16.8 KB, 3307 insns). Prologue derives a per-call seed from rcx via the canonical EAC mixer (imul rcx, 0x94d049bb133111eb; shr/rot; xor rcx; imul; xor rdi), then runs a very long linear-with-forward-jumps body (298 jmps, 44 indirect calls through RIP-relative function-pointer slots descrambled with `sub <ptr>, imul(seed, const)`) interleaved with 10 memcpy calls to 0x180291f30 and 7 memset calls to 0x1802925d0. Builds/initialises multiple on-stack structures in a 0x538-byte frame (saves xmm6..xmm12), copies caller params into locals at [rsp+0x238]/[rsp+0xa8]/[rsp+0x70], and then dispatches through the scrambled call table while mutating result buffers. Shape matches a request/pipeline orchestrator that fans out to many sub-stag

**Byte evidence**: size=16819, insn_count=3307, jmp_count=298, indirect_calls=44 (all through descrambled RIP slots), direct_calls=17 split between memcpy 0x180291f30 (10x) and memset 0x1802925d0 (7x), 138 obfuscation movabs constants, 0 strings, 0 IAT refs. Classic mixer at 0x18017cb67: `movabs rax, 0x94d049bb133111eb; imul rdx,rax; shr rdi,0x20; mov cl,...; shr rdi,cl; xor rdi,rdx; imul rdi,rax; xor rdi,r8`. Stack frame 0x538 and xmm6..xmm12 preservation confirms a large multi-stage pipeline body.

---

## `0x180197ab6` — Inline-obf hashed-vtable dispatcher (24-slot)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 19
- **Confidence**: high

**What it does**: 2249-byte routine whose first act is to materialise three large 64-bit keys (0xe874dc8897b2ab23 at +0x16, 0x6c26ae14814e8fc3 at +0x20, 0x94d049bb133111eb at +0x2A) and fan them through 53 imul/43 xor ops to reconstruct a 24-entry vtable in registers/stack; it then issues 24 indirect calls and tail-jumps out. Characteristic of EAC's object-oriented module layer where virtual-call targets are stored as salted hashes.

**Byte evidence**: 0x180197acc movabs r15,0xe874dc8897b2ab23; 0x180197ae0 movabs rax,0x94d049bb133111eb; 24 indirect + 0 direct calls; terminal jmp

---

## `0x1801abb68` — inline-obf orchestrator (5 direct + 6 indirect calls)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Mid-sized inline-obf multi-step routines: run many rounds of the mixer on 2-3 inputs (builder state + request), do 5 direct calls to sibling helpers, and 6 indirect virtual calls through the resulting index. These are composite request-dispatch nodes in the EAC obfuscated control flow, equivalent to switch-cases that select one of 6 cold paths based on mixed input keys.

**Byte evidence**: Hot constants 0xa1ffb29dc2121253 + 0x94d049bb133111eb + 0x693f59b773ab2bee. 281 insns, 72 mov + 56 xor + 43 imul + 35 movabs (dense multi-round mixer).

---

## `0x1801bfc50` — XOR-cookie-authenticated callback thunk (2 direct calls)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Thunks that unseal an XOR-protected cookie or capability stored at ctx+0x920 (XOR constant 0x2e4bef43d1101fb7 or sibling), decompose it into (index AND 0x1ff | shr 9), and invoke one of 2 fixed target functions (one being 0x180185f38, a resolver). Used to look up one of 512 per-handle objects after authenticating the handle.

**Byte evidence**: 0x1801bfcaa movabs rcx,0x2e4bef43d1101fb7; xor rcx,[rbp+0x920] (XOR-masked cookie read); 0x1801bfcc9 call 0x180185f38 (direct). movaps xmm6/7, movdqa saves. 8 push/pop + 4 xmm saves.

---

## `0x1801f2ce9` — 0x58-byte object constructor (zero-init + allocator call)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Thin wrapper that allocates a fixed-size structure (0x58 bytes), zero-initialises it with five xmm0 stores plus a final qword store, and returns the pointer in RAX. Classic C++ object factory pattern; the allocator at 0x180229dcb is b.dll's internal arena/pool allocator (cmd=1).

**Byte evidence**: At 0x1801f2ced: mov ecx,1; mov edx,0x58; call 0x180229dcb (allocator); test rax,rax; je skip; xorps xmm0,xmm0; movups [rax+0x40], [rax+0x30], [rax+0x20], [rax+0x10], [rax] = 5x16-byte zero; mov qword[rax+0x50],0 — zeroes the entire 0x58-byte struct.

---

## `0x18021569e` — inline-obf 8-reg-save dispatcher (no direct calls, 14 indirect)

- **Source**: v1 / bdll clusters 61-120
- **Members**: 6
- **Confidence**: high

**What it does**: Each function pushes all 8 non-volatile regs, allocates a large frame (0xe8..0xf8), runs the inline-obf mixer on the first argument to derive a selector key, reads TEB (gs:[0x30]) once, then dispatches through 10-14 indirect function pointers loaded from the caller-supplied context block. Classic obfuscated virtual-dispatch trampoline that resolves callees at runtime from a per-object vtable.

**Byte evidence**: 0x1802156b4 movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rsi,0x20; shr rsi,cl; xor rsi,rdx; imul rsi,rax (canonical inline-obf mixer). gs:[0x30] TEB access at 0x1802156ea. 14 indirect calls through rax/r8/r9/qword[rsp+...].

---

## `0x180219721` — Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp)

- **Source**: v1 / bdll clusters 21-60
- **Members**: 20
- **Confidence**: high

**What it does**: 2983-byte, 590-instruction routine that first unmasks 15-20 hashed callback pointers via the shared 0x94d049bb133111eb mixer (movabs x86), stashes them on the 0x4F8-byte stack frame, then fans out to 29 indirect call sites and one direct call before tail-jumping. Typical of a per-tick or per-event handler coordinator where each callback represents a step in a telemetry or anti-cheat probe sequence.

**Byte evidence**: 0x18021972d sub rsp,0x4F8; 0x18021973a movabs rax,0x94d049bb133111eb; 29 indirect + 1 direct call

---

## `0x18021e49c` — Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 99
- **Confidence**: high

**What it does**: Each function is a large inline-obfuscated import stub that resolves and invokes ~30-40 API pointers in sequence via the recurring Murmur-style finalizer multiplier 0x94d049bb133111eb. For every call site it (1) computes a mixed hash `h = (x*K) ^ ((x*K) >> variable); h *= K; h ^= input`, (2) loads a RIP-relative table entry `mov rax, [rip+T]` and recovers the real pointer via `sub rax, h`, (3) `call rax`/`r8`/`r10` with assembled argument stack. Two direct calls into 0x1802925d0 (MSVC CRT memset jump-table) and 0x180291f30 (MSVC CRT memcpy jump-table) do bulk buffer init/copy. 5138 bytes, 1022 instructions, 40 indirect calls - a fat orchestrator sequencing many syscalls.

**Byte evidence**: Rep 0x18021e49c prologue `push r15/r14/r13/r12/rsi/rdi/rbp/rbx; sub rsp,0x208; movabs rax,0x94d049bb133111eb; imul rdx,rax; shr rdx,0x20; shr rdx,cl; xor rsi,rdx; imul rsi,rax; xor rsi,rdi`. Multiple constants of form `movabs rax, K; imul rax, rsi; movabs rdx, K2; xor rdx, rax`. First indirect `mov rax,[rip+0xe09e1]; sub rax,r8; call rax` at 0x18021e528-0x18021e54a. Direct calls to 0x1802925d0 and 0x180291f30. 40 indirect calls through r8/r10/rax = resolved function pointers.

---

## `0x18022d2d0` — x86 single-instruction emulator stubs for cmpxchg16b / string-op / port-IO family

- **Source**: v2 / bdll 381-480
- **Members**: 16
- **Confidence**: high

**What it does**: Clusters 381-396 are sixteen tiny wrappers that each execute exactly one x86 instruction — cmpxchg16b, LOCK cmpxchg16b, insb/insw/insd, outsb/outsw/outsd, scasb/w/d/q, stosb/w/d/q — on operands loaded from a caller-supplied register-state block (r8) and an effective-address pointer (r9), writing results back. Collectively they form an x86 opcode dispatch table, exactly the shape of a safe-single-step / instruction-simulation surface used by EAC's integrity engine to replay or trap suspect instructions.

**Byte evidence**: Disasm at 0x18022d2d0: push rbx; mov rax,[r8]; mov rcx,[r8+8]; mov rdx,[r8+0x10]; mov rbx,[r8+0x18]; cmpxchg16b xmmword ptr [r9]; mov [r8],rax; mov [r8+8],rcx; mov [r8+0x10],rdx; mov [r8+0x18],rbx; pop rbx; ret. 0x18022d580 has identical shape around insb, 0x18022d830 around outsb, 0x18022da40 around scasb, 0x18022db20 around stosb. All sit contiguously at 0x18022d2d0..0x18022db71 with 0 callers in-module, consistent with a function-pointer table.

---

## `0x18022ddc0` — cld + indirect-call + jmp rax ABI-safety trampoline

- **Source**: v2 / bdll 381-480
- **Members**: 1
- **Confidence**: high

**What it does**: Cluster 397: 8-byte three-insn thunk that clears DF (as required by the Windows x64 ABI before calling foreign code), invokes a resolver/dispatcher (0x180228ff5), then tail-jumps through RAX to whatever target the resolver returned. Classic lazy-resolve / per-thunk redirector used throughout VM-heavy binaries.

**Byte evidence**: 0x18022ddc0: cld; call 0x180228ff5; jmp rax. Only 8 bytes, 0 callers in-module (installed by table), direct=1 indirect=0, terminal jmp.

---

## `0x18022de30` — full-GPR + XMM CPU-context snapshot builder

- **Source**: v2 / bdll 381-480
- **Members**: 1
- **Confidence**: high

**What it does**: Cluster 398: reserves a 0xB8-byte frame, then writes every integer register (rax, rcx, rdx, rbp, r8, r9, r10, r11, rsi, rdi, rbx) and multiple XMM registers (xmm0..xmm2+) into fixed stack slots — the classic layout of a CONTEXT-style capture or an exception/VEH filter state dump. Called with one direct subcall, used as the "capture current CPU" prolog for a diagnostic/anti-debug routine.

**Byte evidence**: Disasm at 0x18022de30: sub rsp,0xb8; mov [rsp],rax; mov [rsp+8],rcx; mov [rsp+0x10],rdx; mov [rsp+0x18],rbp; mov [rsp+0x20],r8; mov [rsp+0x28],r9; mov [rsp+0x30],r10; mov [rsp+0x38],r11; mov [rsp+0x40],rsi; mov [rsp+0x48],rdi; mov [rsp+0x50],rbx; movups [rsp+0x58],xmm0; movups [rsp+0x68],xmm1; movups [rsp+0x78],xmm2. Mnemonics overwhelmingly mov (27) and movups (12).

---

## `0x180239437` — MSVC shared epilogue tail (restore RBX/RBP/RDI, pop NV, ret)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Pure epilogue-only function recovered by the extractor as a separate entity because another function jumps directly to it as a shared tail. Restores spilled RBX/RBP/RDI from the stack, deallocates the frame, pops three nonvolatile GPRs (r15/r14/r12) and returns. Common MSVC code-folding for Brotli/large-stack helpers.

**Byte evidence**: Exact sequence at 0x180239437: mov rbx,[rsp+0x58]; mov rbp,[rsp+0x60]; mov rdi,[rsp+0x68]; add rsp,0x30; pop r15; pop r14; pop r12; ret — followed immediately by int3 padding.

---

## `0x18023c082` — MSVC shared epilogue tail (4-mov + 3-pop + ret)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Shared MSVC epilogue referenced via `jmp` from multiple hot-path returns inside the compressor engine; restores four nonvolatile GPRs from spill slots, pops three register-save pushes, returns. Pure code-folding artefact.

**Byte evidence**: 9 instructions: 4 mov (reloads RBX, RBP, RSI, RDI from saved slots), add rsp, pop r14, pop r13, pop r12, ret; followed by int3 padding.

---

## `0x18023f0b3` — xxHash64 scalar single-shot digest (short-input path)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: Standalone function containing the complete xxHash64 32-byte-per-iteration round schedule using all five primes. Already CONFIRMED in prior pass; re-stated here for continuity because clusters 532/534/536/537/538/539/540 are co-located xxHash helpers sharing the same prime set.

**Byte evidence**: Constants 0x9E3779B185EBCA87 (PRIME64_1), 0xC2B2AE3D27D4EB4F (PRIME64_2), 0x165667B19E3779F9 (PRIME64_3 via 541/539), 0x85EBCA77C2B2AE63 (PRIME64_4), 0x27D4EB2F165667C5 (PRIME64_5); imul=20, rol=12 — the textbook xxh64 round shape.

---

## `0x18023f2e0` — xxHash64 four-lane 32-byte stripe round (bulk-block path)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: 343-byte / 84-insn routine that loads PRIME64_1 and PRIME64_2 up-front, calls memcpy(0x180291f30) to copy a 32-byte stripe into a local buffer, then performs the four-accumulator xxh64 stripe round (imul x16, rol x8, add x12). Entry path used when the caller has a full 32-byte block; terminal jae closes the bulk loop.

**Byte evidence**: Constants at 0x18023f2e5 = 0xC2B2AE3D27D4EB4F (PRIME2), 0x18023f2f4 = 0x9E3779B185EBCA87 (PRIME1); direct_call to 0x180291f30 (confirmed memcpy wrapper from prior pass); top mnemonics imul=16, rol=8, add=12 — matches xxh64 round_small(v, in)=rol(v + in*PRIME2, 31)*PRIME1.

---

## `0x18023f49b` — xxHash64 avalanche/finalization (mergeAccumulator + tail-merge)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: 170-byte routine with no outbound calls that materializes PRIME1, PRIME3, PRIME4 via movabs, then runs imul x11 / rol x8 / xor x4 — the exact shape of xxh64's merge_round and avalanche (h ^= v*PRIME2 rotated; h = h*PRIME1 + PRIME4; final h ^= h >> 33; h *= PRIME2; ...). Terminal jmp to a successor hints at tail-call chain into the length-tail handler.

**Byte evidence**: Constants 0x18023f4e0=0x9E3779B185EBCA87 (PRIME1), 0x18023f4ed=0x7A1435883D4D519D (an xxh3 secret-slice constant, also appears in 531), 0x18023f50a=0x85EBCA77C2B2AE63 (PRIME4); mnemonic profile imul=11 rol=8 xor=4 add=3 matches avalanche.

---

## `0x18023fbd2` — AVX-VPMULLQ SIMD |a*c - b*d| accumulator (cross-product L1)

- **Source**: v2 / bdll 481-580
- **Members**: 1
- **Confidence**: high

**What it does**: Hot inner loop streaming 16-byte strides through two input vectors. Each iteration does pmovzxdq to load 32->64-bit, vpmullq xmm,xmm6 and vpmullq xmm,xmm5, psubq to form a*c - b*d, vpabsq to take absolute value, then paddq into two running accumulators xmm4/xmm7. After the loop combines them and horizontally reduces via psrldq/paddq into rdi. Classic 'vectorized signed L1 cross-product norm', likely a geometric/image fingerprint or dHash-style perceptual hash step.

**Byte evidence**: At 0x18023fc00..0x18023fc58 observed: pmovzxdq xmm1,[...]; vpmullq xmm3,xmm1,xmm6; pmovzxdq+vpmullq xmm2,xmm1,xmm5; psubq xmm3,xmm2; vpabsq xmm0,xmm3; paddq xmm7,xmm0; vpmullq xmm3,xmm1,xmm6; vpmullq xmm2,xmm1,xmm5; psubq; vpabsq; paddq xmm4,xmm0; cmp r10,rdx; jb loop. Final horizontal reduce via psrldq 8 + paddq + movq rdi,xmm4.

---

## `0x180241663` — MSVC shared epilogue tail (add+6 pop+ret)

- **Source**: v1 / bdll clusters 121-200
- **Members**: 3
- **Confidence**: high

**What it does**: Another shared return-path tail folded out of large functions. Deallocates 0x18 of locals, pops six nonvolatile registers, returns. Three sibling copies with identical structure but minor stack size differences.

**Byte evidence**: Exact bytes at 0x180241663: add rsp,0x18; pop r15; pop r14; pop r13; pop r12; pop rdi; pop rbx; ret — 15-byte thunk, followed by int3 padding.

---

## `0x180390a33` — VMP continuation-pop tail trampoline (3-case)

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 531
- **Confidence**: high

**What it does**: Each of the 531 functions is a tiny 72-byte VMP-generated tail trampoline that advances a continuation-list stored in the VM context pointed to by r12. It loads the current target into rbp from [r12+0x1a0], dereferences the list head at [r12+0x198] one step, writes the next-node pointer back into both the head and current-target slots, stamps an exit-kind code (0, 1, or 2) into [r12+0x1a8], and tail-jumps via `jmp rbp` to the popped target. The three alternate entry points (mov rbx,1 / mov rbx,2 / fallthrough rbx=0) distinguish which exit-kind the dispatcher was reached through. There are no calls, no imports, no constants - just r12-relative stack-less dispatch.

**Byte evidence**: Rep 0x180390a33: `mov rbp,[r12+0x1a0]; mov rax,[r12+0x198]; mov rax,[rax]; mov [r12+0x198],rax; xor rbx,rbx; mov [r12+0x1a8],rbx; mov [r12+0x1a0],rax; jmp rbp` followed by `mov rbx,1; jmp 0x180390a51` and `mov rbx,2; jmp 0x180390a51`. terminal=jmp, 0 calls, 0 imports, 0 constants, size=72B. Occupies 18.35% of all bdll functions - consistent with 'top 3 VMP exit signature classes = 82% of all exits' known fact.

---

## `0x18039221f` — VMP handler shell wrapping an inline-obf work fn + 3-case tag exit

- **Source**: v1 / bdll top-20 largest clusters
- **Members**: 119
- **Confidence**: high

**What it does**: Each function is a VMP-generated handler shell that (a) re-anchors rsp from r12 (`mov rsp, r12`), (b) calls the common VMP register-restore epilogue at 0x180390039, (c) calls an inner inline-obf hash-resolved work function (unique per shell - e.g. 0x18012f144), (d) calls the common VMP register-save prologue at 0x1803920f4, (e) stamps a per-handler 64-bit magic tag (e.g. 0x75fdc677cb3c44d5) into [r12] and tail-jmps to the shared VMP context-update trampoline 0x180c17e70. Three alternate entry points write a 0/1/2 sub-tag into [rsp+0x198] before falling into the common tail. This is exactly the pattern observed in C12's callers (e.g. 0x1803ab01d calls 0x180390039 -> 0x18001dc50 -> 0x1803920f4 then stamps 0x4fc2d725ea8cf968). The 119 members are the shells that wrap 119 distinct inner work f

**Byte evidence**: Rep 0x18039221f: `mov rsp,r12; call 0x180390039; call 0x18012f144; call 0x1803920f4; movabs rax,0x75fdc677cb3c44d5; mov [r12],rax; and rsp,-0x10; sub rsp,8; jmp 0x180c17e70`. 0x180390039 = VMP bulk xmm/gpr reload; 0x1803920f4 = VMP save + pushfq; 0x180c17e70 begins with `mov rax,[r12]; movabs rcx,0x47442de83500680c; add rcx,rax; mov [r12],rcx` (VM context mutation using additive magic). Direct-calls=3, terminal=jmp.

---

