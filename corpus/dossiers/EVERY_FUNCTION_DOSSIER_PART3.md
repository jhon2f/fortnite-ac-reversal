# EVERY_FUNCTION_DOSSIER_PART3.md

Synthesis of 4 slice bundles (5th bundle was truncated in the provided input). For each cluster: semantic name, verifier verdict, and a one-line summary of what it does. Items with no verify entry are flagged **uncertain**; no items were refuted in the supplied verifier output.

---

## Slice 1 — driver-top-uncovered (EasyAntiCheat_EOS.sys)

### Confirmed

- **`eac_obf_indirect_call_trampoline_block`** @ `0x140385000` — **confirmed**
  31 KB CFG-flattening trampoline block: movabs of sign-extended negative RVA deltas, xchg-into-stack-slot + call `[rsp+N]`, junk-byte desync, cmov-pair opaque-predicate target selection. Reached only via rel32 jmp; zero direct callers, zero absolute xrefs.

- **`eac_virt_command_dispatcher_fmix_demux`** @ `0x1402058f2` — **confirmed** (name refined from `_large`)
  19.9 KB top-tier virtualized RPC dispatcher. Runs MurmurHash3 fmix64 variant (const `0xff51afd7ed558ccd`) on first qword arg to derive routing key; selector bound-check via `imul·0xcaeb2fc1; xor·0xf3dfe0e4; cmp; ja`; 121 indirect `call [rsp+off]` to on-stack jump table; 49 direct calls to memset/memcpy/memcmp (`0x14027c200`/`0x14027bf40`/`0x14027be40`).

- **`eac_virt_dispatcher_with_keyed_handlers`** @ `0x1401ef684` — **confirmed**
  21 KB sibling demultiplexer of `0x1402058f2`. Stashes 3 decryption keys (`0x682382c05e2522c4`, `0x147baaf09b4557b9`, `0x833701a8477d056`) plus 48-bit mask into r14/rdi/r15/r8; same fmix64 keyed hash; 108 indirect dispatches, 310 per-case movabs decryption keys, per-case `imul rcx,rbp; neg; mov [rdx+rcx],…` indexed decrypt against rip-relative globals.

- **`eac_scan_handler_structured_writeback`** @ `0x14011d6a8` — **confirmed**
  10.6 KB dispatcher-entered handler. fmix64 on r8 into rbp, copies status byte `[rcx+0x190] → [rdx+0xb8]` (context→result-record field), derives two selector dwords via `imul·-0x2f`/`xor·0x63` into `[rsp+0x5c]`/`[rsp+0x34]`; marshals a 0x5b8 B scratch via 41 memset/memcpy/memcmp calls and 38 indirect sub-calls; returns a structured result. (Minor: stores are dword, not byte.)

- **`eac_scan_handler_decrypted_pointer_table_materialization`** @ `0x140140bf5` — **confirmed** (name corrected from `_global_state_offset`)
  5.3 KB handler that materializes a *local decrypted pointer table* on the stack: for each entry runs fmix64(rcx) · per-handler key (e.g. `0xebcab2f421780696`, `0xbbdc2b77f11252a0`, `0x64fb0ec8e9eb30d0`, `0x37277323ef1ebd27`), subtracts from a rip-relative global (e.g. `[rip+0x1d9e93]`), writes into consecutive slots `[rbp+0x260/0x268/0x270…]`. 42 indirect `call rax` later consume the table.

### Uncertain (no verifier verdict supplied)

- **`eac_scan_handler_table_walker`** @ `0x1400f6ebe` — walks (ptr,len) descriptor table with split-pointer reassembly (`shl rbx,0x1b | [rsp+0x280]`) and null-checks before iteration.
- **`eac_scan_handler_sse_scratch`** @ `0x1401f650c` — saves xmm6–xmm11, SSE-aware callback loop re-invoked through a single stack slot `[rsp+0xc0]`.
- **`eac_scan_handler_marshal_heavy`** @ `0x1401f820e` — 10 direct calls all memcpy-only, 70 leas, serializes a report record with two unrolled identical sub-steps.
- **`eac_scan_handler_memcpy_fanout`** @ `0x14012d294` — memcpy-only fan-out variant, tail-call terminal, two duplicated unrolled sub-steps.
- **`eac_scan_handler_imul_mba_tail`** @ `0x1400f59a7` — MBA-heavy sibling (`55 imul`), per-handler key `0xafb9a501dd8da3db`, tail-call terminal.

---

## Slice 2 — bdll-top-uncovered (EasyAntiCheat_EOS.dll, 0 IAT, direct syscalls)

Shared obfuscation idiom across this slice: canonical EAC mixer `movabs rax,0x94d049bb133111eb; imul; shr 0x20; shr cl; xor; imul; xor` derives a per-call seed used to descramble function pointers via `imul·key; mov rdx,[rip+X]; sub rdx,·` before every indirect call.

### Confirmed

- **`bdll_obf_toplevel_request_orchestrator_large`** @ `0x18017cb02` — **confirmed**
  16.8 KB top-level request/pipeline orchestrator. 0x538 B frame, saves xmm6–xmm12; 298 jmps, 44 scrambled indirect dispatches, 10 memcpy + 7 memset marshaling. Multi-stage fan-out node.

- **`bdll_obf_validated_indirect_dispatch_runner`** @ `0x18013206c` — **confirmed**
  9.6 KB validator-gated dispatcher. Up-front descrambled `call rax` on `[rip+0x1c8991]−(seed·key)`, stashes scrambled 32-bit correlation id (`imul·0xf6cf5599; xor·0x7115ff24`); `test eax,eax; je success` gates 100 indirect sub-calls. 17 memsets only.

- **`bdll_obf_vtable_or_service_struct_builder`** @ `0x180126f55` — **confirmed**
  8 KB interface/vtable constructor. Prologue writes 8 descrambled function pointers into contiguous struct slots `[rbp+0x1e0…0x208]` + `[rbp+0x330/0x338]` (each slot from a distinct `[rip+X]` encrypted global via a distinct mix constant); 61 indirect calls, 5 memcpy / 2 memset / 1 strlen.

- **`bdll_obf_multi_buffer_zero_and_fill_pipeline`** @ `0x180135891` — **confirmed**
  6 KB result-aggregation pipeline. Derives correlation id r12d = `imul·0xfb17a2db xor·0x93e8c826`, then 4 identical `mov [rcx-8],r12d; memset(rcx,0,rbx)` blocks at rcx ∈ {+0x128,+0x68,+0xa0,+0x110} create parallel tagged buffers; 71 indirect calls populate them.

- **`bdll_obf_pipeline_with_validator_front`** @ `0x180137c3f` — **confirmed**
  5.5 KB sibling of `0x180135891` with validator gate. Correlation id `imul·0x90e88956 xor·0x62526a1`; validator `imul r15,r14; mov rax,[rip+0x1c2fc4]; sub rax,r15; call rax; test eax,eax; je` guards the 60-indirect-call body. Packs descriptor `[r8], [r8+8], [r8+0x10]`.

### Uncertain (no verifier verdict supplied)

- **`bdll_obf_vtable_prefill_handler`** @ `0x18020b772` — writes 5 consecutive descrambled vtable slots `[rbp+0x258…0x278]`; terminal=ret (self-contained callee, not tail-dispatch).
- **`bdll_obf_two_stage_producer_consumer`** @ `0x1801ce236` — producer call fills 24 B header at `[rsp+0xe0]`; consumer immediately reads `[r15+0x18]` length; order-sensitive.
- **`bdll_obf_state_flag_gated_handler`** @ `0x1801c8eea` — consults global bitmap `[rip+0x13935a] + (−seed·0x5a748b68b335d0cd)` with `test byte,1; jne skip` to gate scan work.
- **`bdll_obf_vswprintf_wide_format_writer`** @ `0x1801231ef` — wide (word-stride) printf state machine with key-unwrap prelude `movabs rcx,0x5f80d093cf5c1307; call 0x180185a90`; recognizes `%`, `#`, `0`, `.`, `*`, digits with ×10 accumulator; 24 direct calls into scrambled conversion helpers.
- **`bdll_obf_vsnprintf_narrow_format_writer`** @ `0x180121dd1` — byte-stride narrow sibling sharing the key-unwrap. Adds C size-modifier dispatch `l/ll/t/z`; 26 direct calls into a *distinct* narrow helper family — confirming separate narrow vs wide paths.

---

## Slice 3 — adll-top-uncovered (EasyAntiCheat.packed (1).dll)

Same EAC mixer (`0x94d049bb133111eb`) as bdll with per-call seed and XOR-key-of-key field decryption.

### Confirmed

- **`adll_build_http_request_obfuscated`** @ `0x1800c4b00` — **confirmed**
  Builds an outbound HTTP request descriptor at `[rsp+0x108]` (stack offset, not size — decrypted buffer size is itself a seed-keyed constant). Zero-fills via memset `0x1800e88a0`, init call `0x1800e87c0`, XOR-decrypts dozens of struct fields, string ref at `0x1800ff6b4` resolves to `GET\0` (the `A:` prefix in the deep JSON is a scanner artifact).

- **`adll_dispatch_message_variant_A`** @ `0x1800cca80` — **confirmed**
  Bounds-checks discriminant `ecx` against 1 (`jg` — signed), loads callback from `[rip+0x2103bd7]` jump table via `[rdx+r8*8]`, tail-calls leaf dispatcher `0x1800cc300`; inclusion test `[r10,r10+r9)⊂[rbx,rsi)` via `sete r15b`; writes `(r10,r14)` to output at `[r12]`; `0xD` sentinel length gate.

- **`adll_dispatch_message_variant_B`** @ `0x1800da1c0` — **confirmed**
  Sibling of A for a second message family; distinct jump table at `[rip+0x20f649a]`; min-byte gate `cmp rax,0xa; jl exit`; nullable probe on `[rbp+0x6f]` before continuing.

- **`adll_reader_decode_varint_stream`** @ `0x1800e5b00` — **confirmed**
  LEB128/varint-style bitstream decoder. Reader context in rcx: buffer `[rcx]`, base `[rcx+8]`, limit `[rcx+0x10]`, pos `[rcx+0x18]`, end `[rcx+0x20]`, state counters `[rcx+0x28…0x48]`. Fast-path window `sub rax,r15; cmp rax,0xa; jge`; 7-bit-group merge via `shr rax,3; shl r10d,cl; or r10d,…`.

- **`adll_tagged_value_equals_obfuscated`** @ `0x1800ab6f8` — **confirmed**
  Tagged-variant equality operator. Reads tag `[rax+0xc]`, dispatches: tags {9,10} and 1 are primitive fast paths (`cmp [rax],rdi; sete`), tag `0x15` enters long body that unchecked-derefs `[rax]` then runs sub-comparator `0x1800c9920`; 33-bit mask `0x1fffffffff` + mod-64 bit index extracted. All other tags return "not equal" silently.

### Uncertain (no verifier verdict supplied)

- **`adll_build_module_descriptor_obfuscated`** @ `0x1800b4580` — walks linked list at offset `+0x220`, per-node decrypts 64-bit fields, null checks occur *after* load.
- **`adll_build_multipart_record_obfuscated`** @ `0x18000c512` — assembles 4+ sub-structs at distinct stack offsets, packs 5-bit tag via `shl r15,5; or r15,rdx` (overflow-prone if tag ≥ 0x20).
- **`adll_dynamic_dispatch_obfuscated`** @ `0x18002d090` — resolves callee via `[rip+0xcd3b8] − (seed·0x37bdabc9f7703dcc)`; extracts (bit,byte) pair from rbx.
- **`adll_build_fingerprint_struct_obfuscated`** @ `0x18005fbe5` — fingerprint composer writing at `r8+0x30`; uses IEEE-double-mantissa (0x1fffffffffffff) and 62-bit (0x3fffffffffffffff) masks across 5 indirect-call sub-steps.
- **`adll_decode_packed_bitstream_block`** @ `0x1800c2dbe` — standalone pure-arithmetic decoder (1067 insns, zero calls, zero callers). Seeds from rdx with the canonical hash, byte reads at `+2,+3,+6,+7,+0xA` with keyed variable shifts — bit-packed protocol-frame extractor.

---

## Slice 4 — svc-top-uncovered-1 (EasyAntiCheat_EOS.exe, I386 32-bit)

No verifier verdicts were supplied for this slice in the provided input. All items below are flagged **uncertain** pending verification, though evidence quality is high and self-consistent (string ref sets and literal constants are strongly diagnostic of well-known third-party code: MSVC CRT, libcurl, Wincrypt).

### Uncertain (high-evidence third-party identifications)

- **`msvc_dtoa_bignum_float_formatter_x86`** @ `0x48e551` (7248 B) — MSVC dtoa double→decimal formatter: 0x1D0 B / ~116-limb base-10⁹ bignum (`mul 0x3b9aca00` core loop), case-tag dispatch between 0x19 and 0x36.
- **`msvc_fp_mxcsr_to_ntstatus_translator_x86`** @ `0x4ae6e1` (5897 B) — CRT MXCSR→NTSTATUS translator: handles 0xC00002B4/B5, emits 0xC000008E/8F/90/91/93 per MXCSR exception priority; rest of cluster is C++-EH funclet thunks.
- **`mode_dispatched_unrolled_byte_lex_compare_leaf_x86`** @ `0x484356` (5066 B) — leaf 6-way mode-dispatched byte lex-compare, 32-B unrolled `movzx/sub/cmovg` with `edi=-1`, `ebx=+1` sign selectors; tail scalar loop at 0x48478A.
- **`msvc_dtoa_bignum_shift_normalize_helper_x86`** @ `0x4aa768` (3656 B) — sister bignum normalizer for dtoa: `bsr`-based top-bit find + cross-limb 2-bit shift (`shr edx,0x1e; shl eax,2; or edx,eax`); shares the same memmove/memset/memcmp helpers as `0x48e551`; bit-position anchor `0x435` ≈ IEEE-754 double exponent-bias+mantissa span.
- **`libcurl_curl_http_request_header_builder_x86`** @ `0x455ed9` (3571 B) — libcurl `Curl_http()`: builds request, multipart/chunked detection, `Content-Type:` value trim, Host/Accept/Range/Cookie/Proxy-Connection emission, FTP-through-HTTP proxy URL path.
- **`wincrypt_calg_name_string_to_id_lookup_x86`** @ `0x462a30` (3440 B) — `"CALG_*"` name→ALG_ID converter covering MD2/MD4/MD5/SHA/SHA1/MAC/RSA_SIGN/DSS_SIGN/RSA_KEYX/DES/3DES/3DES_112/DESX/RC2/RC4/SEAL/DH_SF/DH_EPHEM/AGREEDKEY_ANY; 31-byte bounded strncpy via `0x49c120`.
- **`msvc_crt_output_printf_worker_x86`** @ `0x44b8dd` (3120 B) — CRT `_output()`: two 36-char digit alphabets, `(nil)` %p-null sentinel, radix helper `0x44b230`, 64-bit int stringify `0x44b110`, double stringify `0x46a070`.
- **`libcurl_socks5_proxy_connect_negotiator_x86`** @ `0x45f453` (3101 B) — libcurl `Curl_SOCKS5()`: method-selection (0x00/0x01/0x02/0xFF/other), user+pass + GSSAPI sub-auth, remote vs local DNS, CONNECT emission; inline `"unknown\0"` placeholder constructed via `0x6e6b6e75` / `0x6e776f` dword stores.
- **`libcurl_http_response_header_parser_x86`** @ `0x458ce5` (2923 B) — response header dispatcher: Retry-After/Content-Range/Set-Cookie/Last-Modified/WWW-Authenticate/Proxy-authenticate/Persistent-Auth/Location handlers plus `"The requested URL returned error: %d"`, `"Maximum file size exceeded"`, `"Invalid Content-Length:"`, `"Unsupported HTTP version in response"` error paths.
- **`eac_registry_hwid_probe_with_xor_decoded_paths_x86`** @ `0x40b936` (2910 B) — [truncated in input] XOR-decrypts a Unicode blob at `.rdata:0x4b0542` into stack buffer with per-word 32-bit keys; decodes `SYSTEM\CurrentCo…`-style HKLM registry paths for host fingerprinting; initializes six MSVC SSO `std::string`/`std::wstring` holders.

---

## Summary counts

| Slice | Confirmed promoted | Uncertain flagged | Refuted (discarded) |
|---|---|---|---|
| driver-top-uncovered | 5 | 5 | 0 |
| bdll-top-uncovered | 5 | 5 | 0 |
| adll-top-uncovered | 5 | 6 | 0 |
| svc-top-uncovered-1 | 0 (no verify block supplied) | 10 | 0 |
| **Totals** | **15** | **26** | **0** |

Note: The task description referenced "5 slice bundles" but only 4 slice bundles were present in the provided input (and the svc slice was truncated mid-finding at `0x40b936`, with no verifier block supplied). The synthesis above reflects only the data provided; one slice bundle appears to be missing from the input.