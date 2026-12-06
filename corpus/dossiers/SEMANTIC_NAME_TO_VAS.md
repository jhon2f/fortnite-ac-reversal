# EAC — semantic-name → function VA reverse index

For each of the 99 unique semantic labels, list every function (across all 4 binaries) that inherits it via signature matching.

---

## VMP handler body — pop operand, write result, jmp next-handler (rbp) (3374 fns)

- **driver** (3374): `0x14038d00a, 0x14038d4e9, 0x14038d6ec, 0x14038d7b9, 0x14038d856, 0x14038db7f, 0x14038dc9d, 0x14038dd5f, 0x14038e0f2, 0x14038e3bd, 0x14038e60a, 0x14038e665, 0x14038e6b0, 0x14038e896, 0x14038ecdd` +3359 more

## VMP handler with sub-dispatcher call pair (direct+indirect) (618 fns)

- **driver** (618): `0x14038ea3a, 0x14038ee11, 0x1403903d5, 0x14039102b, 0x1403914b5, 0x14039152b, 0x14039178d, 0x140391968, 0x140392080, 0x140392382, 0x140392a68, 0x140392cba, 0x140392f1f, 0x14039369e, 0x140393a16` +603 more

## curl_easy_phase_timeout_formatter_x86 (562 fns)

- **svc** (562): `0x405540, 0x417190, 0x417220, 0x417290, 0x417310, 0x417f50, 0x420e60, 0x434a20, 0x434c60, 0x437790, 0x437c80, 0x437d70, 0x437e00, 0x438460, 0x438ba0` +547 more

## VMP continuation-pop tail trampoline (3-case) (531 fns)

- **bdll** (531): `0x1803902a1, 0x180390a33, 0x180390b43, 0x1803910bc, 0x180391183, 0x180391562, 0x180391c2e, 0x1803923bf, 0x18039255a, 0x1803926b2, 0x180392818, 0x180392853, 0x180392de5, 0x180393449, 0x18039380c` +516 more

## mid-level orchestrator (direct+indirect dispatch mix) (279 fns)

- **svc** (279): `0x401000, 0x401500, 0x402100, 0x402950, 0x402ac0, 0x402c20, 0x402c90, 0x403cb0, 0x404960, 0x404ac0, 0x404d70, 0x404e80, 0x404fa0, 0x405060, 0x405460` +264 more

## VMP handler shell wrapping an inline-obf work fn + 3-case tag exit (119 fns)

- **bdll** (119): `0x18039221f, 0x18039329b, 0x1803939cc, 0x180393b55, 0x18039431d, 0x18039481a, 0x180395beb, 0x1803986bc, 0x180399404, 0x18039ab1f, 0x18039b419, 0x18039cb01, 0x18039d6e4, 0x18039e1de, 0x18039f9c1` +104 more

## Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapper) (53 fns)

- **driver** (53): `0x14000f991, 0x140021e16, 0x1400585e5, 0x14005d275, 0x1400611e8, 0x140061e92, 0x140084fc2, 0x140088ab6, 0x1400953bb, 0x1400a12ec, 0x1400a164e, 0x1400b5cd0, 0x1400dbb7d, 0x1400dc1e9, 0x1400dcc23` +38 more

## VMP handler — 128-bit XMM operand move (51 fns)

- **driver** (51): `0x14038e2c1, 0x14039b893, 0x1403a055e, 0x1403a3e92, 0x1403ae098, 0x1403afbfb, 0x1403b63ad, 0x1403b8364, 0x1403bc5d9, 0x1403bdb9a, 0x1403bfc0e, 0x1403cc271, 0x1403cd309, 0x1403da070, 0x1403da11f` +36 more

## Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea) (49 fns)

- **bdll** (49): `0x18002e194, 0x180037f00, 0x180039820, 0x18015246c, 0x18015351c, 0x180153e46, 0x18015477c, 0x18015509e, 0x1801559c0, 0x1801562e6, 0x180156c08, 0x180157534, 0x180157e6a, 0x1801587a2, 0x1801590ce` +34 more

## SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73b) (37 fns)

- **svc** (37): `0x44dd6e, 0x44e963, 0x44f821, 0x44fb2e, 0x44fca5, 0x46cee3, 0x46dc2a, 0x46deee, 0x46e152, 0x46e286, 0x46f178, 0x46fb3c, 0x46feb5, 0x46ffc3, 0x470efe` +22 more

## SEH-wrapped object constructor (__EH_prolog + heap alloc + init) (30 fns)

- **svc** (30): `0x44dba1, 0x44f90d, 0x44f946, 0x451a92, 0x46be13, 0x46c19b, 0x46dceb, 0x46dd24, 0x46df86, 0x46fbec, 0x46fe3e, 0x46ff4d, 0x470103, 0x470139, 0x472811` +15 more

## Single-round inline-obf mixer -> one indirect call (hashed trampoline) (26 fns)

- **bdll** (26): `0x18000f424, 0x180011f44, 0x180015e1c, 0x18004c76c, 0x180076404, 0x1800806b4, 0x1800962b4, 0x1800c7cfa, 0x1800c884e, 0x1800de6c6, 0x1800e9196, 0x1800f25b6, 0x180107038, 0x18013aa1c, 0x18013bffe` +11 more

## Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler) (25 fns)

- **bdll** (25): `0x18000a9f2, 0x18000f54c, 0x18001b532, 0x1800362be, 0x180040be2, 0x18004c88a, 0x18005f846, 0x1800857ca, 0x180093eca, 0x1800d31ec, 0x1800d755e, 0x1800e3f76, 0x1800fc530, 0x18011789c, 0x180117dce` +10 more

## Two-call inline-obf trampoline (hash-tagged pair dispatcher) (25 fns)

- **bdll** (25): `0x1800224ce, 0x1800263e2, 0x180032ba6, 0x18003c63c, 0x18003caf2, 0x180059dda, 0x18005f6fe, 0x180084992, 0x1800a6c6e, 0x1800a70ea, 0x1800e9f94, 0x1800faeca, 0x1800fafd0, 0x180111712, 0x18011b830` +10 more

## Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index) (20 fns)

- **driver** (20): `0x1400126a5, 0x1400132e2, 0x1400193c1, 0x14003b1ce, 0x140077dcb, 0x1400bdebb, 0x1400be060, 0x1400c53bf, 0x1400cc7f2, 0x1400ccabd, 0x1400ea023, 0x1400eae4f, 0x14016faa0, 0x140171b32, 0x14018028e` +5 more

## LoadLibraryW module-loader wrapper variant-B (smaller) (17 fns)

- **adll** (17): `0x1800059e8, 0x180005d0c, 0x180005fe2, 0x18000afec, 0x180011b37, 0x18001ead4, 0x18001f9bb, 0x180020c37, 0x1800221d9, 0x18002238b, 0x18003be01, 0x18003bf1c, 0x180040bc4, 0x18004cf8a, 0x180070803` +2 more

## VMP context WRMSR intrinsic helper (15 fns)

- **driver** (15): `0x14038d9e3, 0x14039d05f, 0x1403a3387, 0x1403b2894, 0x1403b35e8, 0x1403ba736, 0x1403bede3, 0x1403e3c43, 0x1403f5400, 0x1404485f0, 0x140453d19, 0x140457c66, 0x140467007, 0x14047c2d5, 0x14049eb69`

## VMP context CRx-read intrinsic helper (15 fns)

- **driver** (15): `0x14039375c, 0x14039a9df, 0x14039b4e2, 0x1403bf470, 0x1403c5d09, 0x1403c7dce, 0x1403d9d47, 0x14040269b, 0x14040aaf3, 0x14041da9e, 0x140450b83, 0x140464940, 0x140466a8a, 0x14046b723, 0x14049231e`

## Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded targets) (13 fns)

- **driver** (13): `0x14001f6a4, 0x1400236ec, 0x1400bd356, 0x14011ab4c, 0x1401498f1, 0x14019f628, 0x1401b8417, 0x1401b9df3, 0x1401ba6dc, 0x1401bb7f5, 0x1401c7dc5, 0x140220000, 0x14022115d`

## adll_tagged_value_equals_obfuscated (13 fns)

- **adll** (13): `0x180022552, 0x18003f937, 0x18004b629, 0x18004c3fd, 0x18004d1f5, 0x180065871, 0x18006664a, 0x18006c098, 0x18006c4c6, 0x1800a127c, 0x1800ab6f8, 0x1800ad550, 0x1800b8803`

## Mega-orchestrator / module-manager (13 KB, 29 direct + 56 indirect calls) (12 fns)

- **bdll** (12): `0x180002e6a, 0x18001283e, 0x18003d106, 0x1800a25a2, 0x1800a7792, 0x1801011a9, 0x18010c9b2, 0x180188356, 0x1801af57d, 0x1801cc138, 0x1801cf9c0, 0x1801ff69a`

## Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp) (12 fns)

- **bdll** (12): `0x1800f446a, 0x1800fd9fe, 0x180134619, 0x180134eba, 0x1801ae88a, 0x1801c6bd8, 0x1801c7376, 0x1801dbad0, 0x1801e42dc, 0x180207b7a, 0x180219721, 0x180220b1c`

## Inline-obf arithmetic chain (large leaf) (11 fns)

- **driver** (11): `0x14003a612, 0x14003c5af, 0x1400438f0, 0x14005a6ac, 0x1400a2d45, 0x1400bddaf, 0x1401227b2, 0x140146c3a, 0x1401623c2, 0x1401a7314, 0x14020a6b4`

## Record deep-equality comparator -- 8 field compares dispatched to common sub-comparator 0x44a8c0 (11 fns)

- **svc** (11): `0x40eee0, 0x418930, 0x422000, 0x439140, 0x440da0, 0x44cdb7, 0x457500, 0x45df70, 0x4637a0, 0x4a3b0f, 0x4a972d`

## inline-obf hash-dispatched helper (mid-size, no IAT) (7 fns)

- **adll** (7): `0x180003b1c, 0x1800046e8, 0x180022c8e, 0x18003ffa5, 0x180044123, 0x18004865c, 0x1800c1664`

## inline-obf leaf (pure compute, no calls) (6 fns)

- **bdll** (6): `0x18000fb76, 0x18000fc42, 0x180025da8, 0x180084320, 0x18014a172, 0x18016e5ee`

## XMM-save thunk around single indirect call (context table dispatch) (6 fns)

- **bdll** (6): `0x1800151b1, 0x18011a906, 0x18011a962, 0x18013d760, 0x18013d7c2, 0x18013d812`

## XOR-cookie-authenticated callback thunk (2 direct calls) (6 fns)

- **bdll** (6): `0x1800463f6, 0x180096f8c, 0x1801308f6, 0x1801bfb92, 0x1801bfc50, 0x1801d1300`

## inline-obf orchestrator (5 direct + 6 indirect calls) (6 fns)

- **bdll** (6): `0x180050496, 0x180082ff4, 0x180175268, 0x1801abb68, 0x1801b0ceb, 0x1801f5091`

## Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith) (6 fns)

- **bdll** (6): `0x180073be0, 0x180121422, 0x18019d2ed, 0x1801a2aac, 0x1801bac4b, 0x180215231`

## SHA-256 round / message-schedule helper (5 fns)

- **driver** (5): `0x14001abe8, 0x140043b16, 0x1400c2302, 0x140173402, 0x140241786`

## Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy) (5 fns)

- **bdll** (5): `0x18001e4ca, 0x18004129e, 0x1800d1df7, 0x1800d29c6, 0x1800d2dca`

## inline-obf single-callee wrapper with mixed branch (5 fns)

- **bdll** (5): `0x180076e7a, 0x18010fadc, 0x18010fd8c, 0x180110e48, 0x1801ff33e`

## inline-obf medium orchestrator (jmp tail-call) (5 fns)

- **adll** (5): `0x18002c312, 0x1800a59f7, 0x1800aa31d, 0x1800ade19, 0x1800b7f35`

## SHA-1 block compression with CPUID feature probe (inline-obf header) (4 fns)

- **bdll** (4): `0x18000bcfa, 0x18004d8f2, 0x18005b28a, 0x180077131`

## Multi-callback inline-obf state machine (8 hashed callbacks) (4 fns)

- **bdll** (4): `0x18000de4b, 0x18006ece6, 0x1800f1bdd, 0x18019bb0d`

## Inline-obf hashed-vtable dispatcher (24-slot) (4 fns)

- **bdll** (4): `0x180088f6b, 0x18010c132, 0x180197ab6, 0x1802192bf`

## inline-obf indirect-dispatch leaf (push/pop frame) (4 fns)

- **adll** (4): `0x180007258, 0x18000b510, 0x180018b48, 0x18003e8fe`

## ErrRpt (error-report) registry state-machine init (4 fns)

- **adll** (4): `0x1800126e6, 0x1800258d4, 0x180034dc0, 0x18007e860`

## LoadLibraryW dynamic-import wrapper (4 fns)

- **adll** (4): `0x18001e005, 0x18001eea3, 0x18001f5fc, 0x18002046b`

## driver init helper w/ SSE ctx zero (3 fns)

- **driver** (3): `0x140002aa0, 0x140002fb0, 0x1400038a0`

## Disk/MBR/partition device-identity fingerprint serializer (3 fns)

- **driver** (3): `0x14001fe4e, 0x14017bf7e, 0x1401d9c7d`

## 0x58-byte object constructor (zero-init + allocator call) (3 fns)

- **bdll** (3): `0x1801f2ce9, 0x1801f2f77, 0x1801f32c1`

## MSVC shared epilogue tail (restore RBX/RBP/RDI, pop NV, ret) (3 fns)

- **bdll** (3): `0x180238c9b, 0x180239437, 0x18023fd51`

## MSVC shared epilogue tail (add+6 pop+ret) (3 fns)

- **bdll** (3): `0x18023cf3b, 0x180241663, 0x1802804a1`

## inline-obf pointer-arithmetic leaf (indirect-dispatch) (3 fns)

- **adll** (3): `0x18003c03a, 0x1800b1366, 0x1800b14e0`

## VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-tail) (2 fns)

- **driver** (2): `0x14006718f, 0x140234410`

## VMP inline-obf helper w/ single indirect dispatch (2 fns)

- **driver** (2): `0x1400685c6, 0x1401a7a6b`

## inline-obf leaf with 2 indirect calls (2 fns)

- **bdll** (2): `0x18013a602, 0x180142b3b`

## pure inline-obf computation / table initializer (zero calls) (2 fns)

- **adll** (2): `0x1800515c3, 0x18005bf7c`

## adll_build_http_request_obfuscated (2 fns)

- **adll** (2): `0x18005394a, 0x1800c4b00`

## SSE unrolled 16-byte block mover/copier (2 fns)

- **adll** (2): `0x1800c8fa0, 0x1800c9680`

## driver early-boot init chain (1 fns)

- **driver** (1): `0x140002080`

## VMP register-spill + inline-obf no-call leaf (8x push/pop balanced) (1 fns)

- **driver** (1): `0x1400819cf`

## Pure inline-obf arithmetic leaf (no calls) (1 fns)

- **driver** (1): `0x14009762e`

## Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad heavy) (1 fns)

- **driver** (1): `0x1400a1ffd`

## eac_scan_handler_structured_writeback (1 fns)

- **driver** (1): `0x14011d6a8`

## Inline-obf mid-size fn with single r12-dispatched indirect call (1 fns)

- **driver** (1): `0x1401226b2`

## eac_scan_handler_global_state_offset (1 fns)

- **driver** (1): `0x140140bf5`

## eac_virt_dispatcher_with_keyed_handlers (1 fns)

- **driver** (1): `0x1401ef684`

## eac_virt_command_dispatcher_large (1 fns)

- **driver** (1): `0x1402058f2`

## eac_obf_indirect_call_trampoline_block (1 fns)

- **driver** (1): `0x140385000`

## SHA-1 hardware-accelerated compression (SHA-NI) (1 fns)

- **bdll** (1): `0x18000d322`

## SHA-256 hardware-accelerated round function (SHA-NI) (1 fns)

- **bdll** (1): `0x1800d4ba4`

## Localization .cfg file loader / parser (EasyAntiCheat\Localization\*.cfg) (1 fns)

- **bdll** (1): `0x1800f4d14`

## EOS-protocol message framer / size-and-integrity validator (1 fns)

- **bdll** (1): `0x1801090e0`

## bdll_obf_vtable_or_service_struct_builder (1 fns)

- **bdll** (1): `0x180126f55`

## bdll_obf_validated_indirect_dispatch_runner (1 fns)

- **bdll** (1): `0x18013206c`

## bdll_obf_multi_buffer_zero_and_fill_pipeline (1 fns)

- **bdll** (1): `0x180135891`

## bdll_obf_pipeline_with_validator_front (1 fns)

- **bdll** (1): `0x180137c3f`

## bdll_obf_toplevel_request_orchestrator_large (1 fns)

- **bdll** (1): `0x18017cb02`

## inline-obf 8-reg-save dispatcher (no direct calls, 14 indirect) (1 fns)

- **bdll** (1): `0x18021569e`

## Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls) (1 fns)

- **bdll** (1): `0x18021e49c`

## x86 single-instruction emulator stubs for cmpxchg16b / string-op / port-IO family (1 fns)

- **bdll** (1): `0x18022d2d0`

## cld + indirect-call + jmp rax ABI-safety trampoline (1 fns)

- **bdll** (1): `0x18022ddc0`

## full-GPR + XMM CPU-context snapshot builder (1 fns)

- **bdll** (1): `0x18022de30`

## MSVC shared epilogue tail (4-mov + 3-pop + ret) (1 fns)

- **bdll** (1): `0x18023c082`

## xxHash64 scalar single-shot digest (short-input path) (1 fns)

- **bdll** (1): `0x18023f0b3`

## xxHash64 four-lane 32-byte stripe round (bulk-block path) (1 fns)

- **bdll** (1): `0x18023f2e0`

## xxHash64 avalanche/finalization (mergeAccumulator + tail-merge) (1 fns)

- **bdll** (1): `0x18023f49b`

## AVX-VPMULLQ SIMD |a*c - b*d| accumulator (cross-product L1) (1 fns)

- **bdll** (1): `0x18023fbd2`

## LoadLibraryW module-loader wrapper (inline-obf) (1 fns)

- **adll** (1): `0x1800403d0`

## inline-obf indirect-fan-out helper (callback batch invoker) (1 fns)

- **adll** (1): `0x1800449a4`

## tail-call policy/handler dispatcher (jmp-terminal) (1 fns)

- **adll** (1): `0x180074b3a`

## launcher-preinit-orchestrator-arm64-win10-22H2 (1 fns)

- **adll** (1): `0x18008f1b6`

## eac-service-controller-sc-manager-driver (1 fns)

- **adll** (1): `0x180097740`

## service-ipc-bridge-filemap-event (1 fns)

- **adll** (1): `0x18009bb6e`

## vmp-leaf-handler-small-mba-128B (1 fns)

- **adll** (1): `0x1800a6a9b`

## vmp-leaf-handler-small-mba-133B (1 fns)

- **adll** (1): `0x1800a6f3a`

## vmp-leaf-handler-mba-137B-pop3 (1 fns)

- **adll** (1): `0x1800a73ce`

## adll_dispatch_message_variant_A (1 fns)

- **adll** (1): `0x1800cca80`

## adll_dispatch_message_variant_B (1 fns)

- **adll** (1): `0x1800da1c0`

## identity-key parser / prefix classifier (1 fns)

- **adll** (1): `0x1800e2300`

## adll_reader_decode_varint_stream (1 fns)

- **adll** (1): `0x1800e5b00`

## libcurl_curl_http_request_header_builder_x86 (1 fns)

- **svc** (1): `0x455ed9`

## mode_dispatched_unrolled_byte_lex_compare_leaf_x86 (1 fns)

- **svc** (1): `0x484356`

## msvc_dtoa_bignum_float_formatter_x86 (1 fns)

- **svc** (1): `0x48e551`

## msvc_dtoa_bignum_shift_normalize_helper_x86 (1 fns)

- **svc** (1): `0x4aa768`

## msvc_fp_mxcsr_to_ntstatus_translator_x86 (1 fns)

- **svc** (1): `0x4ae6e1`

