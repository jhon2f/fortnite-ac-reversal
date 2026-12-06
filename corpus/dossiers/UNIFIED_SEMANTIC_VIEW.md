# EAC — unified per-function semantic view

Every function in every binary, with:
1. Known anchor label (if present)
2. Workflow cluster label (if representative)
3. Rule-based auto-label

---

## driver — 5602 total fns, 200 workflow-labeled representatives

### Workflow-labeled cluster representatives

| VA | Members | Verdict | Semantic name |
|---|---|---|---|
| `0x140001020` | 1 |  | Public entry parameter validator (returns HRESULT-style 0x8000x codes) |
| `0x140001b60` | 1 |  | Public entry dispatcher - argument fanout to 7 helpers |
| `0x140001ca0` | 1 |  | Public entry dispatcher with memset + cmove slow-path |
| `0x140002080` | 5 | [OK] | driver early-boot init chain |
| `0x140002490` | 3 |  | driver init table walker |
| `0x140002aa0` | 5 | [OK] | driver init helper w/ SSE ctx zero |
| `0x140003740` | 7 |  | Early driver dispatch/init helper |
| `0x140003d80` | 2 |  | driver init table dispatcher |
| `0x140004280` | 1 |  | Entry dispatcher chaining validator → 3 workers |
| `0x140004550` | 2 |  | driver init small wrapper |
| `0x1400047d0` | 1 |  | Tail-jmp router to 0x140005880 after a check |
| `0x140004ed0` | 4 |  | telemetry TLV orchestrator (msg class dispatch) |
| `0x1400055d0` | 1 |  | Central parameter validator (callers=13, one dc to 0x1400053f0) |
| `0x1400057d0` | 1 |  | /GS-protected param post-processor (ends in __security_check_cookie) |
| `0x140005880` | 1 |  | Shared dispatch stub routing to #166 or #168 |
| `0x140006500` | 6 |  | GS-protected parameter validator (returns NT status) |
| `0x140006f10` | 3 |  | driver init wrapper w/ /GS cookie |
| `0x140007bc0` | 6 |  | GS-cookie-protected driver dispatcher |
| `0x140007d00` | 36 | [?] | Non-VMP MSVC dispatcher stub with /GS cookie (table-adjacent family) |
| `0x140007e50` | 1 |  | /GS-protected handler w/ cookie + memmove_small |
| `0x140008000` | 1 |  | /GS-protected multi-call handler (2x cookie refs, 1 indirect) |
| `0x140008180` | 1 |  | Fast-path lightweight handler (test-chain + 1 ic) |
| `0x140008210` | 1 |  | /GS-protected validator-worker (2 dc incl cookie) |
| `0x140008360` | 1 |  | Zero-call BMI1/SIMD init loop (529 B, inc+paddd+movzx) |
| `0x140008640` | 2 |  | big-endian 32-bit word loader / hash state init |
| `0x140008d20` | 2 |  | BMI2 bit-manipulation / SHA sigma |
| `0x140009000` | 1 |  | BMI2 bitstream reader (andn/shrx/vpinsrb packed-byte extract) |
| `0x140009860` | 2 |  | BMI2 hash round (shrx/andn-heavy, SHA-ish) |
| `0x140009de0` | 1 |  | BMI2 bulk bit-reader (sibling of #171, 1399 B) |
| `0x14000a5c0` | 1 |  | BMI2 bitfield extractor (bzhi+shrx heavy) |
| `0x14000a820` | 2 |  | BMI2 bignum/ECC field op (shrx/bzhi) |
| `0x14000bb97` | 1 |  | RFC1951 inflate decoder (known anchor) |
| `0x14000fcd2` | 2 |  | obf serializer w/ triple intrinsic set |
| `0x1400129f2` | 15 | [REFUTED] | Object-field clear thunk (6-insn stack helper) |
| `0x140016e3a` | 1 |  | Obf 1-call stub terminating in int3 |
| `0x140017084` | 1 |  | Large obf dispatcher (4 dc + 8 ic, tail-jmp) |
| `0x140017ecd` | 1 |  | Obf tail-jmp wrapper with memmove_small |
| `0x1400193c1` | 69 | [OK] | Inline-obf concurrent hash-slot CAS (lock cmpxchg on hashed index) |
| `0x14001c5fc` | 1 |  | SHA-1 compression (SHA-NI sha1rnds4/sha1nexte/sha1msg1/2) - known anchor |
| `0x14001cb3d` | 9 |  | Two-key inline-obf resolver with indirect-jmp tail |
| `0x14001cf3d` | 1 |  | Mega obf orchestrator with int3 tail (2745 B, 28 ic) |
| `0x14001f28f` | 3 |  | pure obf scramble w/ byte decode |
| `0x14002308a` | 1 |  | Branchy obf no-call scrambler (9 je cascade) |
| `0x1400231c5` | 1 |  | Obf tail-jmp mixer (compact fmix64 + jmp) |
| `0x140026f10` | 12 |  | Major scan/telemetry orchestrator |
| `0x14002d4b2` | 3 |  | obf conditional dual-memmove copier |
| `0x14002e662` | 6 | [REFUTED] | inline-obf memmove-fanout wrapper |
| `0x14002f08e` | 2 |  | obf indirect-call leaf (pop-heavy) |
| `0x14002f71a` | 5 | [REFUTED] | obf 2-way memcpy leaf |
| `0x14002f8a8` | 1 |  | Obf 7-memmove bulk-assembler (big TLV emit) |
| `0x140039b13` | 1 |  | Obf single-memmove tail-jmp wrapper |
| `0x14003c507` | 1 |  | Obf helper calling shared scrambler 0x14014ff6f |
| `0x14003c5af` | 15 | [OK] | Inline-obf arithmetic chain (large leaf) |
| `0x14003c928` | 1 |  | Obf 1-dc + 1-ic wrapper with memmove_small |
| `0x14003d76f` | 2 |  | obf large handler w/ int3 trap tail |
| `0x14003fa4f` | 3 |  | obf mega-dispatcher (memcpy + 32 indirect) |
| `0x140046024` | 9 |  | SHA-256 compression round function |
| `0x1400479f8` | 1 |  | Obf scrambler wrapper (dc=0x14014ff6f) with tail-jmp |
| `0x140047a97` | 1 |  | Zero-call obf arithmetic (fmix64 finalizer, early-opening prologue) |
| `0x14004b82e` | 2 |  | obf mega-handler w/ int3 trap tail |
| `0x14004ea0f` | 1 |  | Obf 1-dc + 4-ic dispatcher with int3 tail |
| `0x1400510fc` | 4 |  | obf hash-dispatch stub |
| `0x1400523e7` | 1 |  | Large obf state walker (1 dc, 9 ic) |
| `0x140052aa5` | 1 |  | Pure-compute obf leaf (no calls, full NV save) |
| `0x140052c20` | 1 |  | Obf compact no-call scrambler (2-prologue variant) |
| `0x140052d16` | 3 |  | obf scramble + single indirect, tail jmp |
| `0x140052f14` | 1 |  | Obf 2-indirect mixer wrapper (push/sub prologue) |
| `0x140052ffd` | 7 |  | Mid-size orchestrator (direct-call heavy) |
| `0x1400538a5` | 7 |  | Object-builder with 3 direct calls (jmp tail) |
| `0x140053b2e` | 11 |  | Sequenced sub-routine ladder (9 direct calls) |
| `0x14005b07f` | 1 |  | Obf one-indirect mixer with sign-mask const 0xffffff…ff |
| `0x14005dc5b` | 1 |  | Large obf orchestrator (8 dc + 10 ic, int3 tail) |
| `0x1400612ec` | 3 |  | stack adjust / forwarder stub |
| `0x14006203c` | 1 |  | Tiny obf memcmp-wrapper (99 B, 1 dc to memcmp intrinsic) |
| `0x140065eb1` | 1 |  | Obf 1-dc memset wrapper with neg-heavy sign play |
| `0x1400668ec` | 1 |  | Obf byte-level comparator (13 movzx, 11 cmp, no calls) |
| `0x140066e22` | 3 |  | obf internal-helper caller |
| `0x1400670fe` | 1 |  | Obf 1-shl mixer (open with push/mov/shl/movabs fmix64) |
| `0x14006718f` | 2 | [OK] | VMP inline-obf scalar helper (fmix64 mixer leaf, indirect-tail) |
| `0x14006725d` | 2 | [REFUTED] | VMP inline-obf arithmetic chain (no-call pure-fmix64 scrambler) |
| `0x140067311` | 1 |  | Obf byte-test cascade (7 test, 8 je, no calls, tail-jmp) |
| `0x1400676bd` | 3 |  | obf memcpy+memmove pair wrapper |
| `0x1400677b4` | 1 |  | Obf sete-pair boolean decoder (162 B, 2 sete, no calls) |
| `0x1400685c6` | 2 | [OK] | VMP inline-obf helper w/ single indirect dispatch |
| `0x14006b1a6` | 3 |  | obf single-indirect decoder (framed) |
| `0x14006dbf8` | 5 |  | obf indirect-only dispatcher |
| `0x14006e62c` | 9 |  | Obf bounds-checked branch leaf |
| `0x14008091f` | 2 |  | RDMSR probe w/ inline-obf result mix |
| `0x1400819cf` | 2 | [OK] | VMP register-spill + inline-obf no-call leaf (8x push/pop balanced) |
| `0x14008bcf9` | 10 |  | Inline-obf 2-step resolver + branch |
| `0x14009762e` | 13 | [OK] | Pure inline-obf arithmetic leaf (no calls) |
| `0x14009c49e` | 4 |  | obf bounds-checked serializer |
| `0x14009cb06` | 4 |  | pure inline-obf mixer |
| `0x14009cc83` | 2 | [REFUTED] | VMP inline-obf arithmetic chain w/ cmp cascade (branchy scrambler) |
| `0x1400a1ffd` | 2 | [OK] | Large VMP-indirect dispatcher orchestrator (18 ic, nop-pad heavy) |
| `0x1400a2b1f` | 4 |  | pure obf scalar mixer (medium) |
| `0x1400a3e36` | 16 | [?] | Buffer-zeroing scan-frame initializer |
| `0x1400ab809` | 4 |  | obf conditional indirect-call leaf |
| `0x1400ab945` | 6 |  | Short obf gating leaf (cmp/je heavy) |
| `0x1400ac77b` | 6 | [REFUTED] | obf bulk byte-stream serializer |
| `0x1400b641b` | 11 |  | Inline-obf mid dispatcher (jmp-tail) |
| `0x1400bd958` | 6 |  | Inline-obf leaf with 2 indirect calls (jmp tail) |
| `0x1400c5f46` | 23 |  | Inline-obf mid fn — 2× memset-init + 1 indirect sub-processor |
| `0x1400c7788` | 3 |  | obf mega state-machine (14 KiB) |
| `0x1400cb9a9` | 2 |  | Obf wrapper around CRT memcpy+memset pair with GS cookie |
| `0x1400cd7ae` | 7 |  | Obf helper with 6 direct + 2 indirect calls |
| `0x1400d4122` | 29 |  | Inline-obf mid fn — single r9-dispatched callee |
| `0x1400d92b5` | 35 |  | Large inline-obf byte-stream parser / state machine (memset-init buffer) |
| `0x1400dc117` | 2 |  | Tiny tail-stub (65 B, 7 push/7 pop, single direct call) |
| `0x1400eaadf` | 10 |  | Inline-obf leaf with tail-call |
| `0x1400ee067` | 2 |  | Mega obf state machine (6666 B, 25 direct calls all to __memset) |
| `0x1400f149b` | 2 |  | Obf getter wrapper calling scrambler helper 0x14014ff6f |
| `0x1400f68da` | 2 | [?] | VMP inline-obf helper (neg-pair sign scrambler, single ic) |
| `0x1400f866b` | 4 |  | obf stub w/ trap terminal |
| `0x1400f9498` | 2 |  | Large obf telemetry/serializer builder (4 memmove calls) |
| `0x1400fa3f2` | 4 |  | obf single-memmove leaf w/ stack frame |
| `0x1400fffd5` | 3 |  | obf top-level record orchestrator |
| `0x140100b07` | 3 |  | obf top-level record orchestrator (sibling of C99) |
| `0x140101398` | 6 |  | Large obf arithmetic chain with indirect-only calls |
| `0x140103e49` | 4 |  | obf triple-memmove helper (shl-heavy) |
| `0x14010a94c` | 4 |  | pure obf comparison/validator |
| `0x14011142e` | 2 |  | Allocation+init wrapper (__memset + registry/helper trio) |
| `0x14011736f` | 2 |  | Large obf virtual-dispatcher (24 indirect calls, no direct) |
| `0x140118a48` | 2 |  | Huge pure-arithmetic obf compute block (zero calls, 2940 B) |
| `0x140121b16` | 9 |  | Signed-byte-read obf leaf (movsx)  |
| `0x1401226b2` | 51 | [OK] | Inline-obf mid-size fn with single r12-dispatched indirect call |
| `0x14012f743` | 2 |  | Mid obf helper w/ __memcmp intrinsic call |
| `0x140134390` | 2 |  | Small obf mixer w/ single indirect (sibling of #121) |
| `0x14013952b` | 27 |  | Inline-obf mid fn — 2× r10-dispatched callees |
| `0x140139a08` | 5 |  | obf large record serializer |
| `0x14013a74e` | 4 |  | obf large record emitter (memcpy-heavy) |
| `0x14013c84c` | 2 |  | Branchy obf scrambler (no-call, 5x je cascade) |
| `0x1401404b9` | 5 |  | obf dual-memcpy helper |
| `0x14014c94c` | 23 |  | Large inline-obf fn — memset-init + 8 multi-register indirect dispatch |
| `0x140150062` | 3 |  | obf 64x64->128 multiplier mixer |
| `0x140160cbd` | 2 |  | Obf parser w/ 3 direct helpers (incl memset) |
| `0x140161516` | 5 |  | obf indirect-call leaf |
| `0x14016a2c3` | 3 |  | obf fatal-path logger (W:\EasyAntiCheat_EOS\ fmt) |
| `0x140173402` | 5 | [OK] | SHA-256 round / message-schedule helper |
| `0x1401737ce` | 2 |  | SHA-256 with SHA-NI (sha256rnds2) - known anchor |
| `0x14017b16f` | 10 |  | Lock-OR interlocked bitfield updater (inline-obf) |
| `0x14017feb3` | 10 |  | Handle/table manipulator with 48-bit mask (0xFFFFFFFFFFFF) |
| `0x140180020` | 10 |  | Inline-obf constant/pointer decoder (pure arithmetic) |
| `0x1401894ed` | 53 | [OK] | Non-volatile reg save/restore frame zeroing one struct field (field-setter wrapp |
| `0x14018c520` | 2 |  | large non-obf XMM/register-save prologue stub |
| `0x14019e05c` | 15 | [REFUTED] | Mid-size obf dispatcher with sub-calls |
| `0x1401a367d` | 3 |  | obf large parser (movzx/cmp heavy) |
| `0x1401b0ddb` | 6 | [REFUTED] | obf memcpy leaf wrapper |
| `0x1401be860` | 3 |  | minimal frame-adjust thunk |
| `0x1401c11dd` | 9 |  | Obf dispatcher terminating in INT (bugcheck/trap) |
| `0x1401c60d9` | 2 |  | Large obf copier (2 memmove_small + 26 indirect calls) |
| `0x1401ce974` | 2 |  | Large obf dispatcher terminating in int3 guard (19 ic) |
| `0x1401d6395` | 2 |  | Obf multi-stage pipeline (9 ic, no dc, tail-jmp) |
| `0x1401d9c7d` | 19 | [OK] | Disk/MBR/partition device-identity fingerprint serializer |
| `0x1401e3388` | 3 |  | obf single-memcpy w/ branching |
| `0x1401e391c` | 6 | [REFUTED] | obf dispatcher w/ intrinsic tail |
| `0x1401ea386` | 2 |  | Obf wrapper (memset + 2x memmove_small, tail-jmp) |
| `0x1401ea788` | 7 |  | Obf leaf with 1 direct + 1 indirect call and jmp tail |
| `0x1401ee216` | 30 |  | Inline-obf dispatcher — 6× r10-indirect callees, tail-jmp |
| `0x14020065c` | 8 |  | Mega obf orchestrator (largest in bucket) |
| `0x1402053de` | 22 |  | Inline-obf mid fn — memcpy wrapper + 2× r9-dispatched callees |
| `0x140211a1c` | 25 |  | Large inline-obf serializer — 4× memset + 20 indirect sub-processors |
| `0x140212529` | 3 |  | obf tiny branch-decoder |
| `0x140213286` | 9 |  | Large obf orchestrator with 40 total calls |
| `0x1402149d8` | 3 |  | obf tiny decode-and-callback leaf |
| `0x140214a94` | 2 |  | VMP push/pop stack-rewrite indirect dispatch (full NV save) |
| `0x1402173f8` | 21 |  | Large inline-obf fn — memset + stack-vtable indirect dispatch (11×) |
| `0x14021d192` | 7 |  | Tagged-handle hashed vtable dispatcher |
| `0x14021e781` | 9 |  | Multi-step obf resolver with 7 indirect calls |
| `0x140220000` | 66 | [OK] | Inline-obf large function-pointer dispatcher (24 indirect calls, hash-decoded ta |
| `0x14022973b` | 9 |  | Inline-obf leaf with 2 indirect calls and jmp tail |
| `0x140229e34` | 2 |  | Obf table-driven comparator (cmp-heavy, 14 cmp, no calls) |
| `0x14022bf08` | 20 |  | Massive inline-obf main dispatcher (9.4 KB, 90× rax-indirect callees) |
| `0x140238e22` | 22 |  | Huge inline-obf dispatcher — memset + 20 hash-routed callees, tail-jmp |
| `0x14023e1ff` | 23 |  | Large inline-obf fn — 17 hash-dispatched helper calls (rax/r10/r8) |
| `0x1402412ca` | 2 |  | Obf multi-call wrapper (3 dc = memset+2x memmove_small) |
| `0x140241e96` | 9 |  | SSE-assisted parallel mixer (movdqa/psrlq) |
| `0x140242c08` | 2 | [REFUTED] | VMP inline-obf tail-jump scrambler (xchg/pop recrafts rsp, jmps rax) |
| `0x140248b50` | 8 |  | CMPSW word-step iterator stub |
| `0x14025c5fc` | 2 |  | Un-obfuscated bit-field parser (status=0x80200001 on malformed input) |
| `0x140261940` | 2 |  | Un-obfuscated block processor calling memcpy/memset intrinsics |
| `0x140261fe0` | 2 |  | Un-obfuscated SIMD byte-splatter (movq+paddb memory engine) |
| `0x140262760` | 3 |  | non-obf format/stream routine (3-arg home-saved) |
| `0x1402648c0` | 5 |  | non-obf block-cipher / big-int core |
| `0x140269060` | 2 |  | Un-obfuscated bitstream state machine (large mov loop + 2 helpers) |
| `0x14026a400` | 2 |  | Un-obfuscated division-by-constants arithmetic (magic 0x5555…/0x6666… multiplier |
| `0x14026b9c0` | 2 |  | Un-obfuscated SIMD LZ-match engine (movq+paddb+shr-and) |
| `0x14026e240` | 2 |  | Un-obfuscated SIMD LZ engine (sibling of #155) |
| `0x140270f60` | 2 |  | Un-obfuscated top-level compression orchestrator (21 dc) |
| `0x1402738d0` | 4 |  | 4x4 float matrix/vector math routine |
| `0x140275420` | 10 |  | Bit-array locator helper (bit-offset -> byte+bit) |
| `0x140275900` | 2 |  | Oodle compression dispatch (uses 'identity/VeryFast/SuperFast' level table) |
| `0x14038d9e3` | 15 | [OK] | VMP context WRMSR intrinsic helper |
| `0x14038e2c1` | 51 | [OK] | VMP handler — 128-bit XMM operand move |
| `0x14038ed52` | 3 |  | VMP handler - atomic compare-exchange emulator |
| `0x14038f750` | 3374 | [OK] | VMP handler body — pop operand, write result, jmp next-handler (rbp) |
| `0x1403914b5` | 618 | [OK] | VMP handler with sub-dispatcher call pair (direct+indirect) |
| `0x14039a9df` | 15 | [OK] | VMP context CRx-read intrinsic helper |
| `0x14039c37f` | 9 |  | VMP context RDMSR intrinsic helper |
| `0x140443fb2` | 3 |  | VMP handler - XSETBV emulator |

### Auto-label distribution

- `small-unknown`: 4070 (72.7%)
- `unlabeled`: 1057 (18.9%)
- `dispatch-table`: 310 (5.5%)
- `trivial-getter`: 70 (1.2%)
- `orchestrator`: 32 (0.6%)
- `MSR-op`: 26 (0.5%)
- `large-unlabeled`: 12 (0.2%)
- `tiny-stub`: 9 (0.2%)
- `thunk`: 9 (0.2%)
- `sha-primitive`: 3 (0.1%)
- `cpuid-fingerprint`: 2 (0.0%)
- `hot-helper`: 2 (0.0%)

---

## bdll — 2894 total fns, 200 workflow-labeled representatives

### Workflow-labeled cluster representatives

| VA | Members | Verdict | Semantic name |
|---|---|---|---|
| `0x180007f60` | 3 |  | inline-obf 4-round mixer with 1 direct + 2 indirect |
| `0x1800084c1` | 17 |  | Medium leaf inline-obf mixer (1 indirect call tail) |
| `0x18000b1c0` | 26 |  | Inline-obf hash-resolved vtable-dispatch wrapper (S, call [rax]/[rax+8]) |
| `0x18000bcfa` | 6 | [OK] | SHA-1 block compression with CPUID feature probe (inline-obf header) |
| `0x18000dd14` | 33 |  | Inline-obf hash-resolved API wrapper (XS, 2-reg save prologue, single indirect) |
| `0x18001043e` | 2 |  | inline-obf arithmetic leaf (tail-jmp, no calls) |
| `0x180011a72` | 15 |  | Mixed direct+indirect inline-obf helper (5 direct + 2 indirect calls) |
| `0x180011f44` | 26 | [OK] | Single-round inline-obf mixer -> one indirect call (hashed trampoline) |
| `0x18001252c` | 38 |  | Inline-obf hash-resolved API wrapper (S, 2 memcpy + 2 indirect) |
| `0x18001445f` | 3 |  | inline-obf 8-reg-save tail-jmp (2 direct + 1 indirect) |
| `0x180019a62` | 3 |  | inline-obf 9-direct-call sequencer with packed-key (no indirect) |
| `0x18001adfb` | 3 |  | inline-obf tail-jmp with 4-mask preload (1 direct + 2 indirect) |
| `0x18001dc50` | 32 |  | Inline-obf hash-resolved worker fn, called from VMP shells (5 memcpy + 1 indirec |
| `0x18001e4ca` | 87 | [OK] | Inline-obf hash-resolved API wrapper (M, 2 resolved calls + memcpy) |
| `0x180022706` | 72 | [REFUTED] | Inline-obf hash-resolved API wrapper (S, 2 indirect, pair-of-fields input) |
| `0x180025c43` | 2 |  | inline-obf conditional-branch leaf (compare-heavy) |
| `0x1800263e2` | 26 | [OK] | Two-call inline-obf trampoline (hash-tagged pair dispatcher) |
| `0x180032cab` | 2 |  | SHA-256 / BLAKE-style compression function (round-heavy) |
| `0x1800345a8` | 3 |  | inline-obf bit-shift-heavy helper (55-bit mantissa mask) |
| `0x180038620` | 70 |  | Inline-obf hash-resolved API wrapper (XS, single indirect, 4x seed re-load) |
| `0x180040b00` | 2 |  | inline-obf early-exit parameter validator (sete pair) |
| `0x180041e9f` | 3 |  | inline-obf top-tier orchestrator (45 direct + 9 indirect) |
| `0x180042c0e` | 2 |  | inline-obf crypto helper with shift-mix (shl heavy) |
| `0x180043b2e` | 2 |  | inline-obf indirect-call fan-out (3 vtable slots) |
| `0x180048740` | 9 |  | Mid-size inline-obf dispatcher (5 indirect, tail-jmp) |
| `0x180049299` | 2 |  | inline-obf keyed indirect-call trampoline (jmp terminal) |
| `0x1800493c9` | 5 |  | inline-obf bounded-loop with 2 indirect calls and tail-jmp |
| `0x18004d61e` | 2 |  | inline-obf scalar accumulator with divide |
| `0x18004f09c` | 4 |  | inline-obf small leaf with neg/mask pattern |
| `0x18004f2c4` | 9 |  | Large inline-obf fan-out dispatcher (10 indirect, tail-jmp) |
| `0x1800508bf` | 2 |  | orchestrator for ntdll resolution (W:ntdll.dll string ref) |
| `0x18005ee7a` | 5 |  | inline-obf orchestrator with tail jmp (6 direct + 2 indirect) |
| `0x180067050` | 4 |  | inline-obf giant orchestrator (huge call graph) |
| `0x18006a8f7` | 2 |  | inline-obf indirect fan-out (3 calls, bool-branch) |
| `0x18006df56` | 29 |  | Inline-obf hash-resolved API wrapper (S, 2 indirect, tail-jmp) |
| `0x18006ece6` | 22 | [OK] | Multi-callback inline-obf state machine (8 hashed callbacks) |
| `0x180071cde` | 2 |  | inline-obf 8-way state machine (6 direct + 2 indirect) |
| `0x180073be0` | 77 | [OK] | Inline-obf hash-resolved API wrapper (M, 9 indirect, neg-heavy arith) |
| `0x180079fa9` | 16 |  | Small 2-round inline-obf mixer tail-call trampoline |
| `0x180082ba4` | 4 |  | inline-obf pure-compute leaf (small) |
| `0x180084320` | 6 | [OK] | inline-obf leaf (pure compute, no calls) |
| `0x1800846f2` | 12 |  | Small inline-obf tail-call trampoline (1 indirect, jmp terminal) |
| `0x180085c7c` | 3 |  | inline-obf tree/list walker with 24 indirect callbacks |
| `0x180086959` | 2 |  | inline-obf 7-slot indirect dispatcher with repeated NULL check |
| `0x180086d8b` | 2 |  | inline-obf pointer-arithmetic chain (ret terminal) |
| `0x180089f19` | 2 |  | obfuscated syscall dispatcher super-function (int3 terminal) |
| `0x18008ccd2` | 2 |  | obfuscated syscall batch resolver (noreturn) |
| `0x1800909a4` | 7 |  | Large inline-obf fan-out orchestrator (4 direct + 14 indirect) |
| `0x1800919d9` | 13 |  | Large multi-round inline-obf dispatcher (16 indirect, tail-jmp) |
| `0x180098fe3` | 2 |  | inline-obf bit-shifter / bitstream reader (shr-dense) |
| `0x1800a25a2` | 18 | [OK] | Mega-orchestrator / module-manager (13 KB, 29 direct + 56 indirect calls) |
| `0x1800c6810` | 3 |  | inline-obf 3-round small leaf with jne chain |
| `0x1800cf62d` | 7 |  | Small 2-round inline-obf mixer (push rsi + sub rsp, 1 indirect) |
| `0x1800d0e58` | 9 |  | Mid inline-obf 2+2 dispatcher |
| `0x1800d3e10` | 28 |  | Inline-obf hash-resolved API wrapper (S, 2 indirect, tail-jmp, alt per-site cons |
| `0x1800d8b34` | 4 |  | inline-obf tail-call funclet with movaps saves (4 siblings adjacent) |
| `0x1800e594b` | 2 |  | inline-obf 3-call chained dispatcher (1 direct + 2 indirect) |
| `0x1800e6886` | 8 |  | 3-round inline-obf mixer (3-register prologue, 1 indirect call) |
| `0x1800f1afc` | 2 |  | inline-obf bitmask builder with saturation (0x7fffffffff) |
| `0x1800ffd11` | 2 |  | bignum multi-precision adder/multiplier (adc+setb heavy) |
| `0x180106442` | 11 |  | Non-frame leaf inline-obf mixer (sub-rsp prologue, 1 indirect call) |
| `0x18010e0ce` | 28 |  | Inline-obf hash-resolved API orchestrator (M, 2 memcpy + 12 indirect, neg-heavy) |
| `0x180110e48` | 6 | [OK] | inline-obf single-callee wrapper with mixed branch |
| `0x18011c2cd` | 2 |  | obfuscated big-switch handler (39 indirect) |
| `0x18011db78` | 2 |  | NTSTATUS-table -> errno translator big-switch |
| `0x180125fd5` | 2 |  | inline-obf medium orchestrator (13 calls) |
| `0x180126771` | 26 | [OK] | Large inline-obf hashed-dispatch orchestrator (W:\?\ DOS-namespace path handler) |
| `0x18012ccd2` | 2 |  | inline-obf 3-call sequencer (lea-stable prologue) |
| `0x18012d22f` | 2 |  | inline-obf 6-call validator with bool result |
| `0x180130942` | 2 |  | inline-obf bool-returning validator (double indirect call) |
| `0x180131dd6` | 4 |  | inline-obf 3-indirect-dispatch tail-call hub |
| `0x1801391e5` | 4 |  | inline-obf bounded compute with 1 direct call |
| `0x18013a602` | 6 | [OK] | inline-obf leaf with 2 indirect calls |
| `0x18013d760` | 6 | [OK] | XMM-save thunk around single indirect call (context table dispatch) |
| `0x18013f40b` | 4 |  | inline-obf 3-direct-call sequencer |
| `0x180140808` | 2 |  | obfuscated heavy-frame caller (8 GPR + 4 xmm NV save, 2 keyed calls) |
| `0x18014cb8c` | 8 |  | Pure inline-obf mixer with byte-level ops (no calls, 153 insns) |
| `0x18014cf43` | 7 |  | Medium 2-round inline-obf mixer (3-register prologue, 1 indirect) |
| `0x180161a10` | 76 | [OK] | Inline-obf hash-resolved API orchestrator (L, 22 indirect, 20 lea) |
| `0x18016e6eb` | 3 |  | inline-obf SSE-copy helper (64-byte block) with 2 direct calls |
| `0x180174b19` | 2 |  | inline-obf 12-way indirect dispatcher |
| `0x180176cb8` | 2 |  | inline-obf state-machine driver with vtable call |
| `0x180177d4e` | 9 |  | Tiny leaf inline-obf mixer (181B, 1 indirect call) |
| `0x18017acaa` | 5 |  | inline-obf 3-save leaf (1 indirect call) |
| `0x1801816ca` | 3 |  | inline-obf pure-leaf cmp/jmp chain (no calls) |
| `0x180181ad2` | 14 |  | 4-way inline-obf hashed dispatcher |
| `0x1801824b8` | 29 |  | Inline-obf hash-resolved API wrapper (S, mov-dominated, single indirect) |
| `0x18018bbbc` | 9 |  | Pure inline-obf mixer (no calls, 117 insns) |
| `0x18018bf5e` | 7 |  | Mid-size inline-obf dispatcher (5 indirect, tail-jmp, cmp-heavy) |
| `0x18018cb4a` | 5 |  | inline-obf single-indirect-call branching helper |
| `0x1801901a8` | 3 |  | calloc(1, 0x1a0) wrapper = HeapAlloc + jmp memset-zero |
| `0x1801906a3` | 6 |  | Tiny inline-obf mixer (push rsi only, no call, tail-jmp) |
| `0x180190cc1` | 16 |  | Mid-size multi-round inline-obf mixer (2 indirect calls) |
| `0x180194197` | 3 |  | inline-obf top-tier orchestrator (28 direct + 25 indirect, vtable-heavy) |
| `0x180197ab6` | 19 | [OK] | Inline-obf hashed-vtable dispatcher (24-slot) |
| `0x180199dad` | 8 |  | Large inline-obf dispatcher (19 indirect, tail-jmp) |
| `0x18019c835` | 31 |  | Inline-obf hash-resolved API wrapper (M, 1 memset + 8 indirect, bit-manip heavy) |
| `0x18019dc0c` | 2 |  | huge obfuscated processor with negation (neg-heavy) |
| `0x1801a11aa` | 3 | [?] | inline-obf keyed scalar/pointer decoder |
| `0x1801abb68` | 6 | [OK] | inline-obf orchestrator (5 direct + 6 indirect calls) |
| `0x1801ad714` | 4 |  | inline-obf mid-helper (3 direct + 2 indirect) |
| `0x1801adbd3` | 3 |  | inline-obf 7-way obf-switch (1 indirect, tail-jmp) |
| `0x1801b5c20` | 2 |  | inline-obf state-save orchestrator (5 calls, jmp terminal) |
| `0x1801b5f29` | 3 |  | non-obf stable-merge inner loop (weighted keys) |
| `0x1801b96ac` | 2 |  | inline-obf integer divider (idiv pair) |
| `0x1801bfc50` | 6 | [OK] | XOR-cookie-authenticated callback thunk (2 direct calls) |
| `0x1801bfd10` | 2 |  | keyed null-check vtable method dispatcher (0x7c5eea... key) |
| `0x1801bfe08` | 3 |  | XMM-save thunk around single direct call (XOR-cookie unlock) |
| `0x1801c146e` | 4 |  | inline-obf hash-table lookup leaf (tail-jmp) |
| `0x1801c1c70` | 4 |  | inline-obf 8-reg-save with 3 indirect dispatches |
| `0x1801c2396` | 3 |  | inline-obf SIMD saturating-pack (packuswb) leaf |
| `0x1801c6386` | 4 |  | inline-obf dense mixer (1 direct + 2 indirect) |
| `0x1801d461e` | 31 |  | Inline-obf hash-resolved API mega-orchestrator (XXL, 103 calls, tail-jmp exit) |
| `0x1801db744` | 3 |  | inline-obf orchestrator (4 direct + 2 indirect, 8-reg) |
| `0x1801dfa5e` | 5 |  | inline-obf 8-reg-save with 1 direct callee |
| `0x1801ea5dc` | 2 |  | inline-obf short predicate (single indirect call) |
| `0x1801ebd17` | 73 | [?] | Inline-obf hash-resolved API orchestrator (XL, 4 memcpy + 17 indirect, mem-indir |
| `0x1801ed36c` | 2 |  | obfuscated virtual-method vtable dispatcher |
| `0x1801ede68` | 2 |  | huge Brotli-style decoder state machine (mov-dominated) |
| `0x1801f2bd3` | 5 |  | inline-obf small FP/bit-width normalizer with 43-bit mask |
| `0x1801f2c72` | 2 |  | minimal inline-obf arithmetic leaf (tiny mixer) |
| `0x1801f2ce9` | 3 | [OK] | 0x58-byte object constructor (zero-init + allocator call) |
| `0x1801f2e92` | 3 |  | inline-obf small leaf with tail-jmp |
| `0x1801f3116` | 3 |  | inline-obf small 55-bit-mask mixer (variant of 109) |
| `0x1801f8097` | 18 | [REFUTED] | Pure-arithmetic inline-obf hash block (no calls, 689 insns) |
| `0x1801f8bfb` | 8 |  | Mid inline-obf 1+1 dispatcher (4-salt mixer, 1 direct + 1 indirect call) |
| `0x1801fbe32` | 29 |  | Inline-obf hash-resolved API mega-orchestrator (XXXL, 11KB, 30 direct + 69 indir |
| `0x180200836` | 4 |  | inline-obf 8-reg-save with 2 indirect calls |
| `0x18020586c` | 2 |  | NV register-save prologue (SEH funclet or try-block entry) |
| `0x180207a4a` | 5 |  | inline-obf pure-compute leaf (sub prologue, no calls) |
| `0x18020dda0` | 2 |  | obfuscated tiny wrapper with 2 indirect calls |
| `0x1802150fc` | 2 |  | inline-obf branched leaf (5 je paths) |
| `0x18021569e` | 6 | [OK] | inline-obf 8-reg-save dispatcher (no direct calls, 14 indirect) |
| `0x180219721` | 20 | [OK] | Large inline-obf fan-out dispatcher (~30 hashed callbacks, tail-jmp) |
| `0x18021e49c` | 99 | [OK] | Inline-obf hash-resolved API orchestrator (XL, ~40 indirect calls) |
| `0x18021f8ae` | 2 |  | inline-obf small leaf with ret (bool getter) |
| `0x180223bf1` | 9 |  | Inline-obf helper callee (callers=4, 1 direct call) |
| `0x180226ca2` | 2 |  | X.509 certificate loader/parser (.cer string ref) |
| `0x18022b5f0` | 2 |  | MSVC memcpy small-size jump table (lengths 0-15, SSE) |
| `0x18022b8a0` | 2 |  | SSE memcpy aligned-chunk main loop (reverse direction) |
| `0x18022bee0` | 2 |  | AVX memcpy jump table + AVX non-temporal main loop |
| `0x18022d1e0` | 14 |  | MSVC rep-cmpsw/cmpsd/movsb intrinsic thunk (10-insn stub) |
| `0x18022dda0` | 2 |  | hash-resolved import thunk (sub+call+add+jmp rax) |
| `0x18022ddd0` | 2 |  | hash-resolved import thunk with 3-arg save (longer variant) |
| `0x18022e504` | 2 |  | PE/ELF header-field setter (bitfield splitter) |
| `0x180232e11` | 2 |  | 1-byte ret placeholder (no-op function) |
| `0x180237a80` | 4 |  | static-lib Zstd/compressor sub-routine (wide-ctx reads) |
| `0x1802384b0` | 5 |  | shared epilogue block (restore 7 regs + ret) |
| `0x180239437` | 3 | [OK] | MSVC shared epilogue tail (restore RBX/RBP/RDI, pop NV, ret) |
| `0x180239ec0` | 3 | [?] | Brotli meta-block header writer / context-model byte dispatcher |
| `0x18023b140` | 2 |  | SWAR byte-fill / canonical-Huffman code emitter (0x101010101010101) |
| `0x18023b500` | 2 |  | compressor inner loop (lea+shr dominated) |
| `0x18023c082` | 3 | [OK] | MSVC shared epilogue tail (4-mov + 3-pop + ret) |
| `0x18023c5f0` | 9 |  | Stack-argument-forwarding thunk (shuffles 7+ stack args, tail-calls one callee) |
| `0x18023f9e0` | 3 | [?] | Knuth multiplicative hash histogram builder (frequency table) |
| `0x18024007d` | 2 |  | MSVC /GS __security_check_cookie epilogue |
| `0x180241380` | 2 |  | small 4-way call dispatcher (early je-chain) |
| `0x18024148c` | 2 |  | obfuscated hash-table lookup (Brotli hash-dict probe) |
| `0x180241663` | 3 | [OK] | MSVC shared epilogue tail (add+6 pop+ret) |
| `0x1802416c0` | 2 |  | compressor meta-block optimiser (large mov/cmp DP) |
| `0x180241ec0` | 8 |  | Compression library mid-size function (0xcf1bbcdc family, GS-cookie region) |
| `0x180246200` | 4 |  | static-lib Zstd/LZ-decoder step (with sete-counter) |
| `0x180249db0` | 13 |  | Compression/LZ library large function (0xcf1bbcdc hash state, GS-cookie region) |
| `0x18024cda0` | 4 |  | static-lib Zstd/LZ-decoder step (tail-jmp variant) |
| `0x18024f950` | 5 |  | static-lib Zstd/LZ-decoder step (shared signature w/ 81, 97-99) |
| `0x180250b13` | 2 |  | MSVC shared epilogue tail (small variant, 18 bytes) |
| `0x180251ea0` | 2 |  | compressor command emitter (movdqu-batched) |
| `0x180254c50` | 2 |  | compressor range-check / stream-parse routine |
| `0x180255460` | 2 |  | compressor top-level pipeline driver (20 helper calls) |
| `0x18025a590` | 5 |  | static-lib Zstd/LZ-decoder top-level block processor |
| `0x18025b420` | 5 |  | static-lib Zstd/LZ-decoder step (match-copy) |
| `0x18025bd00` | 4 |  | static-lib Zstd/LZ-decoder top orchestrator (variant B) |
| `0x18025ea60` | 7 |  | Compression library top-level orchestrator (37 direct calls, 51 jmp) |
| `0x1802616b0` | 5 |  | static-lib stream builder / bit-reservoir manager |
| `0x180261d3b` | 4 |  | shared epilogue (restore 5 regs + ret) |
| `0x180264070` | 9 |  | Compression/LZ decoder inner loop (prefetcht0, GS-cookie) |
| `0x180270a80` | 18 |  | Compression/LZ decoder inner function (GS-cookie + prefetcht0 window-copy) |
| `0x180272f20` | 6 |  | static-lib typed-field marshaller (append primitive to buffer builder) |
| `0x180273020` | 3 | [?] | Brotli ring-buffer append / dictionary-match extender |
| `0x180273087` | 3 |  | Brotli rolling-hash slot updater (hasher H2/H3) |
| `0x1802730f2` | 3 |  | Brotli encoder state-save/restore prologue for backtracking |
| `0x1802737d0` | 2 |  | Brotli static-dictionary transform applier |
| `0x180274b60` | 3 |  | Brotli backward-reference / Zopfli-cost searcher |
| `0x1802759b0` | 3 |  | Brotli greedy block-match finder (deeper variant) |
| `0x180278034` | 4 |  | static-lib bounded short-write loop (write-all-retry) |
| `0x18027870e` | 4 |  | two-instruction unwind trampoline (lea+jmp) |
| `0x180278cc0` | 3 |  | Brotli literal/insert cost estimator (ring-buffer bounded) |
| `0x1802797e0` | 7 |  | Compression library mid orchestrator (6 direct, no indirect, no obf) |
| `0x18027b800` | 2 |  | compressor command-list writer (very large mov-dominated) |
| `0x18027cc30` | 3 |  | Brotli meta-block boundary optimiser (shortest-path DP) |
| `0x18027e0a0` | 2 |  | compressor inner small orchestrator (3 calls, aligned SSE) |
| `0x18027ee7d` | 2 |  | MSVC shared epilogue tail (sub+add+8 pop+ret) |
| `0x1802801a0` | 2 |  | bit-counting / size-class lookup (shl+dec+cmovb) |
| `0x18028023d` | 2 |  | UTF-8 / byte-string scanner (inc+cmp+movzx) |
| `0x1802819a0` | 2 |  | Brotli literal/insert-only emitter (single call) |
| `0x180290e90` | 4 |  | non-obf wide-string / sized-buffer length helper |
| `0x180291102` | 2 |  | MSVC shared epilogue tail (6 pop + ret) |
| `0x180390a33` | 531 | [OK] | VMP continuation-pop tail trampoline (3-case) |
| `0x18039221f` | 119 | [OK] | VMP handler shell wrapping an inline-obf work fn + 3-case tag exit |
| `0x180394a93` | 14 |  | VMProtect inter-handler bridge / register-restore trampoline |

### Auto-label distribution

- `unlabeled`: 1588 (54.9%)
- `small-unknown`: 722 (24.9%)
- `dispatch-table`: 441 (15.2%)
- `trivial-getter`: 55 (1.9%)
- `orchestrator`: 35 (1.2%)
- `tiny-stub`: 24 (0.8%)
- `large-unlabeled`: 10 (0.3%)
- `thunk`: 9 (0.3%)
- `xxHash64-primitive`: 4 (0.1%)
- `sha-primitive`: 2 (0.1%)
- `cpuid-fingerprint`: 2 (0.1%)
- `hot-helper`: 2 (0.1%)

---

## adll — 689 total fns, 80 workflow-labeled representatives

### Workflow-labeled cluster representatives

| VA | Members | Verdict | Semantic name |
|---|---|---|---|
| `0x1800012e0` | 2 |  | bit-stream reader / byte-packing decoder |
| `0x1800019c0` | 2 |  | BMI2 FSE / zstd-style decoder stage |
| `0x180002500` | 2 |  | BMI2 bit-reader with andn/shrx + range check |
| `0x1800034c0` | 2 |  | BMI2 bzhi+shrx variable-width bit extractor |
| `0x180004ef8` | 2 |  | inline-obf 11-indirect fan-out callsite |
| `0x180006258` | 3 |  | inline-obf mul-high / divmod leaf |
| `0x1800065fb` | 3 |  | inline-obf large dispatcher (23 indirect calls) |
| `0x18000710e` | 3 |  | inline-obf 2-indirect-call shim (R12 shadow-arg) |
| `0x180007c08` | 9 |  | WoW64/bitness-detection orchestrator (huge, string 'SysWOW64') |
| `0x18000b15a` | 2 |  | inline-obf bounded leaf with range check |
| `0x18000b510` | 4 | [OK] | inline-obf indirect-dispatch leaf (push/pop frame) |
| `0x18000b658` | 9 |  | inline-obf jump-thunk / tail delegator |
| `0x18000fe48` | 2 |  | inline-obf two-direct-call combiner |
| `0x18001889f` | 2 |  | inline-obf state-switch with 8-way jmp |
| `0x18001ead4` | 19 | [OK] | LoadLibraryW module-loader wrapper variant-B (smaller) |
| `0x18002046b` | 4 | [OK] | LoadLibraryW dynamic-import wrapper |
| `0x18002084c` | 5 |  | LoadLibraryW module loader variant-C (jmp-terminal) |
| `0x180022c8e` | 28 | [OK] | inline-obf hash-dispatched helper (mid-size, no IAT) |
| `0x18002ae06` | 2 |  | inline-obf 51-bit-masked leaf (floating/NaN-boxing?) |
| `0x18003b706` | 2 |  | inline-obf mixed-call orchestrator (2d + 2i) |
| `0x18003c676` | 16 | [?] | LoadLibraryW module-loader + symbol resolver (direct=4) |
| `0x18003d13f` | 7 |  | inline-obf arithmetic leaf (7-member sibling of #16) |
| `0x18003f3b0` | 4 | [REFUTED] | inline-obf fan-out call site (4 direct callees) |
| `0x1800403d0` | 24 | [OK] | LoadLibraryW module-loader wrapper (inline-obf) |
| `0x180041a71` | 12 |  | small inline-obf import-resolution helper |
| `0x180042f6e` | 5 |  | inline-obf mid-size 9-slot indirect invoker (ret-terminal) |
| `0x180043a29` | 7 |  | inline-obf predicate / policy test leaf (test-heavy) |
| `0x1800449a4` | 19 | [OK] | inline-obf indirect-fan-out helper (callback batch invoker) |
| `0x18004511c` | 8 |  | bitfield-extractor / NT-struct walker (shr/and heavy) |
| `0x180049fa2` | 2 |  | inline-obf DLL-name wide-string handler (`.dll`) |
| `0x18004dd10` | 26 | [?] | giant inline-obf state-machine dispatcher |
| `0x18004f8e6` | 5 |  | inline-obf small leaf (push/xor heavy) |
| `0x1800501a0` | 7 |  | inline-obf 4-input mixing leaf |
| `0x1800515c3` | 14 | [OK] | pure inline-obf computation / table initializer (zero calls) |
| `0x18005436a` | 9 |  | inline-obf arithmetic leaf (small, 2 indirect) |
| `0x180056674` | 3 |  | inline-obf mid-leaf with 1 direct + 2 indirect calls |
| `0x18005683f` | 3 |  | inline-obf bit-field extractor leaf |
| `0x18005d293` | 2 |  | inline-obf 3-indirect fan-out tail-jmp |
| `0x1800609cb` | 6 |  | inline-obf indirect-fan leaf (jmp-terminal, 8-slot) |
| `0x180066ce2` | 9 |  | OS/CPU-architecture identity reporter (strings A:x86-32/x86-64/ARM64) |
| `0x18006aa70` | 3 |  | inline-obf 3-indirect dispatcher (ret-terminated) |
| `0x18006cb6c` | 4 |  | tiny inline-obf one-shot indirect call |
| `0x18006cbf8` | 2 |  | inline-obf very-large orchestrator (38 direct calls) |
| `0x180070701` | 3 |  | inline-obf small leaf with early flag check |
| `0x180072f62` | 5 |  | inline-obf hash-check / integrity leaf |
| `0x180074b3a` | 14 | [OK] | tail-call policy/handler dispatcher (jmp-terminal) |
| `0x18007e860` | 4 | [OK] | ErrRpt (error-report) registry state-machine init |
| `0x18008e986` | 11 |  | IPC/shared-mapping teardown helper (CloseHandle/SetEvent/UnmapViewOfFile) |
| `0x18008ed5a` | 5 |  | inline-obf 15-slot indirect leaf (jmp-terminal, smaller) |
| `0x1800a179e` | 7 |  | inline-obf vtable/callback walker (direct+indirect mix) |
| `0x1800a22aa` | 4 |  | SHA-1 compression (sha1rnds4 hardware intrinsic) |
| `0x1800a5e9f` | 3 |  | calloc-style alloc+tail-init wrapper |
| `0x1800a65b3` | 3 |  | tiny inline-obf argument-rewrite tail-jump |
| `0x1800a6629` | 2 |  | inline-obf medium combiner (1d + 1i, many movs) |
| `0x1800a6b25` | 3 |  | tiny inline-obf mask-and-jump trampoline |
| `0x1800a6ba6` | 3 |  | inline alloc + manual SSE zero-init |
| `0x1800a6c99` | 6 |  | fixed-size 0x58-byte rep-movsd memcpy stub (NOT obfuscated) |
| `0x1800a7db2` | 7 |  | shared inline-obf helper (internally reused, 4 callers) |
| `0x1800aaac5` | 3 |  | inline-obf state-compare branch tree |
| `0x1800acb56` | 2 |  | inline-obf 6-indirect sequential invoker |
| `0x1800ade19` | 5 | [OK] | inline-obf medium orchestrator (jmp tail-call) |
| `0x1800ae549` | 2 |  | inline-obf branchy mid-orchestrator (7d + 22i) |
| `0x1800afc01` | 2 |  | inline-obf huge orchestrator (25d + 36i, 51 tests) |
| `0x1800b14e0` | 5 | [OK] | inline-obf pointer-arithmetic leaf (indirect-dispatch) |
| `0x1800b1778` | 5 |  | small inline-obf stack-marshaller (push/pop heavy) |
| `0x1800b2592` | 7 |  | byte-buffer transformer (add/movzx heavy, likely UTF/CRC/hash accumulator) |
| `0x1800b5715` | 3 |  | inline-obf small leaf with single indirect call |
| `0x1800b7799` | 6 |  | inline-obf 15-way indirect dispatcher (jmp-terminal) |
| `0x1800bc8c1` | 2 |  | inline-obf mid-leaf 1d + 2i with 16 pops |
| `0x1800bcad3` | 2 |  | inline-obf shift-heavy serializer (73 shr, 250 mov) |
| `0x1800c065c` | 2 |  | COM-style virtual-method invoker (hash-tagged this-pointer) |
| `0x1800c2258` | 4 |  | inline-obf string/buffer parser (movzx-heavy leaf) |
| `0x1800c260e` | 5 | [?] | inline-obf argument-unpack leaf (ret-terminated) |
| `0x1800c28f8` | 2 |  | inline-obf small leaf with tail-jmp |
| `0x1800c41d9` | 2 |  | inline-obf test-gated 4-indirect fan-out |
| `0x1800c55fe` | 3 |  | HTTP POST request builder / network stage |
| `0x1800c86b0` | 2 |  | MSVC CRT reverse-direction SSE memmove |
| `0x1800c8b70` | 2 |  | MSVC CRT small-size memcpy jump-table (0..0xf bytes) |
| `0x1800ce480` | 5 | [REFUTED] | big-integer / curve field-arithmetic helper (aligned SIMD) |
| `0x1800e02d0` | 4 |  | float-math / timing-noise leaf (SSE scalar) |

### Auto-label distribution

- `unlabeled`: 473 (68.7%)
- `dispatch-table`: 133 (19.3%)
- `small-unknown`: 29 (4.2%)
- `orchestrator`: 17 (2.5%)
- `trivial-getter`: 11 (1.6%)
- `tiny-stub`: 8 (1.2%)
- `large-unlabeled`: 7 (1.0%)
- `service-management`: 3 (0.4%)
- `thunk`: 2 (0.3%)
- `sync-primitive`: 2 (0.3%)
- `hot-helper`: 2 (0.3%)
- `sha-primitive`: 1 (0.1%)
- `cpuid-fingerprint`: 1 (0.1%)

---

## svc — 5236 total fns, 114 workflow-labeled representatives

### Workflow-labeled cluster representatives

| VA | Members | Verdict | Semantic name |
|---|---|---|---|
| `0x401180` | 3 |  | startup/registration thunk (2-call forwarder to 0x4056b0 + 0x44c724) |
| `0x402c90` | 14 |  | Large state-machine / report-builder orchestrator (~1100 insn, 57 direct calls) |
| `0x4049e0` | 0 |  | Widely-used utility helper (52 callers) -- formatter/memmove bridge with __fail_ |
| `0x406480` | 3 |  | SSE struct-copy pipeline (12 movsd + 12 movups) |
| `0x406d50` | 0 |  | Branching comparator/validator -- many cmps/xors dispatching to sibling validato |
| `0x407750` | 27 | [OK] | MFC/ATL CStringT append-and-grow helper (int32 overflow-checked size math) |
| `0x4078b0` | 0 | [?] | One-time-init / lazy-initialization worker driving EnterCriticalSection via 0x44 |
| `0x409040` | 0 |  | Top-level orchestrator with SSE-aligned work area -- large data/payload builder  |
| `0x40a070` | 27 | [OK] | MFC/ATL CStringT release/copy-on-write helper (refcount decrement + alloc+copy) |
| `0x40d7c0` | 0 |  | Short indirect-dispatcher stub (3 indirect calls, heavy int3 pad) |
| `0x411a80` | 23 |  | Non-code data gap / embedded blob inside .text (0 insn decoded) |
| `0x413d40` | 0 |  | Minimal IAT thunk stub -- single indirect call framed by hot-patch pad and int3  |
| `0x413f20` | 0 | [OK] | MSVC _SEH3 __try/__except frame (ScopeTable + fs:[0]) wrapping small-object init |
| `0x4169c0` | 10 |  | Block-cipher / hash round transform (6 iterations of movabs-K; xor; rol; sub) |
| `0x416d10` | 0 | [?] | SEH3-wrapped buffer/container initializer (zero-init + populate with ScopeTable  |
| `0x41a670` | 0 |  | SSE-wide aggregate initializer (movups x2 zero/const-init + call tail) |
| `0x41e540` | 10 |  | Small-enum range check via BT on 7-bit bitmap (`cmp eax,6; ja; bt 0x61,eax`) |
| `0x41f030` | 3 |  | mid orchestrator chaining 9 subsystem leaves |
| `0x41fc70` | 23 |  | Inline-obfuscation long arithmetic body (movabs K; imul SEED; mov DST,[rip+T]; s |
| `0x421b20` | 4 | [OK] | mid-level orchestrator (direct+indirect dispatch mix) |
| `0x424520` | 0 |  | SEH-wrapped vtable-dispatching operation (COM-like object method body) |
| `0x4246f0` | 0 |  | Inline aggregate-copy / constant-struct initializer (24 insns, 15 movs, movabs+m |
| `0x42f100` | 3 |  | sparse code-with-data head (15 insn in 494 B, movabs blob) |
| `0x42fb70` | 0 | [REFUTED] | Byte/TLV walker state machine -- large mov-heavy parser over a packed blob |
| `0x434460` | 3 |  | SSE-populated struct initializer via 4 helpers + movups blocks |
| `0x438870` | 0 |  | Null-guarded operation sequence on this-pointer -- collection method body |
| `0x438e30` | 4 |  | predicate leaf (returns bool from field comparison) |
| `0x439af0` | 3 |  | noreturn fast-fail / abort wrapper |
| `0x43a090` | 15 |  | Context field reader+flag (returns pair: int value and 16-bit/32-bit flag) |
| `0x43a820` | 3 |  | null-check then 2-vfn forwarder (sibling of cluster 130) |
| `0x43a8c0` | 0 |  | SEH-epilog-style stack balancer around a two-way indirect dispatch (16 pops, 10  |
| `0x43a9a0` | 0 |  | Top-level service / IPC request-handler orchestrator (3.7 KB, 111 direct + 10 in |
| `0x43cec0` | 4 |  | option/flag-dispatched small wrapper to 0x44a850 |
| `0x43df90` | 0 |  | Function-pointer-array / vtable iterator -- pushes context then calls 6 slot poi |
| `0x43e890` | 3 |  | 4-indirect-call vtable iterator (adjacent trio) |
| `0x43e9b0` | 4 | [REFUTED] | small conditional wrapper with early-out jne + 2 direct + 2 indirect |
| `0x43f2a0` | 4 | [REFUTED] | __chkstk / stack-probe thunk |
| `0x43fa80` | 0 |  | memmove-based buffer shuffler with indirect callback dispatch |
| `0x440300` | 3 |  | GS-cookie + 8-step record builder with cld |
| `0x4407f0` | 3 |  | small 1-direct + 2-indirect dispatcher (adjacent sibling trio) |
| `0x440da0` | 0 | [OK] | Record deep-equality comparator -- 8 field compares dispatched to common sub-com |
| `0x441390` | 3 |  | movabs-loaded fnptr indirect-call micro-stub |
| `0x4414c0` | 0 |  | Test-then-dispatch wrapper around two indirect callbacks |
| `0x442120` | 0 | [REFUTED] | Variant selector thunk for the _vsnprintf_s-family formatter at 0x447c70 |
| `0x442770` | 4 |  | pure vtable fan-out (6 indirect, 0 direct, 3 callers) |
| `0x4431b0` | 0 |  | Mass function-pointer-table invoker -- 60 indirect calls in 237 insns (dispatch  |
| `0x4437b0` | 4 |  | vtable-cascade with single commit (16 indirect + 1 direct) |
| `0x443b90` | 3 |  | movups-prefixed 3-call builder (packed arg / struct spray) |
| `0x444590` | 4 |  | mixed direct+vtable dispatcher with multiple sibling call-outs |
| `0x4454b0` | 3 |  | GS-cookie string helper + 7-step init |
| `0x445c50` | 0 |  | 4-slot callback-table iterator -- invokes four indirect handlers over a descript |
| `0x446780` | 0 |  | Telemetry/report serializer orchestrator -- GS-cookied builder for packed messag |
| `0x447db0` | 3 |  | recursive/chain dispatcher ending via 0x44c771 |
| `0x448030` | 10 |  | Function-pointer table dispatcher (IAT-indirect validate + `call rsi` to table s |
| `0x448170` | 4 |  | iterate-and-maybe-apply wrapper (6 je early-outs, 3 indirect) |
| `0x449ef0` | 3 |  | two-stage validator-then-committer (2 direct calls, 7 je) |
| `0x44a1c0` | 3 |  | empty 16-byte adjacent return stubs (3-entry strip) |
| `0x44a830` | 0 |  | 16-byte tail-call trampoline stub -- push ebp; mov; pop ebp; jmp rel32 |
| `0x44aef0` | 3 |  | tiny arg-push + 2-call forwarder (3 consecutive siblings) |
| `0x44ccb7` | 3 |  | paired-call branch helper (test, call A; if res, call B) |
| `0x44d2eb` | 0 |  | Numeric parse/validate wrapper with signed overflow guard (cmovs tail) |
| `0x44d39b` | 4 |  | bounds-check thunk (cmp/jbe + tail-call) |
| `0x44dd6e` | 37 | [OK] | SEH/__EH_prolog-wrapped CRT helper (push exc-size, mov eax,funclet, call 0x46a73 |
| `0x44e380` | 0 |  | _SEH_prolog4_GS-wrapped formatter/orchestrator (28 directs, 0 indirect, heavy le |
| `0x44f8dd` | 3 |  | tiny 2-indirect-call shared stub (19 callers) |
| `0x452b17` | 4 |  | 5-call C++ sub-object constructor chain (hot shared ctor-slice) |
| `0x452e0a` | 4 |  | 4-call-site small iterator with bounds test |
| `0x454040` | 0 |  | Saturating 64-bit subtract -- clamps EDX:EAX to 0x7FFFFFFFFFFFFFFF on overflow |
| `0x454170` | 4 |  | pure-register leaf (no calls, 4 inc + 4 ret, 6 callers) |
| `0x457aa0` | 3 |  | mid builder / dispatcher using sibling 0x4578d0 twice |
| `0x459850` | 0 |  | Sequential field validator -- 10 cmp/jne pairs against a reference record |
| `0x45a2c0` | 18 |  | Policy/flag dispatcher: read ctx[+0x918], branch on flag, call policy callback |
| `0x45a4e0` | 4 |  | GS-cookie-guarded routine with rep-string op (cld prefix) |
| `0x45a6e0` | 27 | [REFUTED] | strlen-then-dispatch via global ctx callback slot (logger/emit) |
| `0x45b7d0` | 3 |  | mid worker with 4 cluster-leaf calls + 9 jne branching |
| `0x45e140` | 3 |  | test-then-vtable-call micro-wrapper (2 indirect only) |
| `0x45e2c0` | 3 |  | XXL orchestrator (2.7 KB, 746 insn, 61 direct + 16 indirect) |
| `0x45f450` | 3 |  | XL GS-cookie+cld orchestrator (3 KB, 905 insn, 83 direct calls) |
| `0x461390` | 4 |  | vtable iterator wrapping one direct worker (11 indirect) |
| `0x4617d0` | 4 |  | preamble + 4-helper worker (register-passed arg marshaller) |
| `0x465440` | 3 |  | mixed direct+indirect dispatcher calling tail sibling 0x44a1d0 |
| `0x4669b0` | 4 | [REFUTED] | vtable-dispatch fan-out (24 indirect calls, zero direct) |
| `0x46a44d` | 11 |  | Global variable clear/initialise leaf (`mov [rip+K], 0; ret`) |
| `0x46a9d7` | 3 |  | bounds-checked single-call forwarder (sister of cluster 100) |
| `0x46ac94` | 10 |  | CString push_back of a word/wchar (size check + append + grow to next pow2) |
| `0x46adbc` | 4 |  | tiny adjacent sibling-chain thunk (serial 3-call) |
| `0x46aeca` | 4 |  | top-level orchestrator with GS-cookie prolog (70 direct calls) |
| `0x46ba26` | 3 |  | rep-movsd small-buffer copy + call to cluster-101 ctor-chain |
| `0x46ba94` | 10 |  | SEH-wrapped mid-complexity processor (EH-prolog + 17 direct calls) |
| `0x46cfde` | 4 |  | lazy-init guard (if (!g_flag) init(); — hot shared probe) |
| `0x46d108` | 4 |  | XL orchestrator (2 KB, 773 insn, 55 direct + 4 indirect) |
| `0x46df86` | 30 | [OK] | SEH-wrapped object constructor (__EH_prolog + heap alloc + init) |
| `0x46e1ea` | 4 |  | GS-cookie-prolog entry wrapping 7-step init |
| `0x46e528` | 11 |  | Master orchestrator / top-level request or plugin dispatcher (3.1KB, 102 calls,  |
| `0x46fde0` | 3 |  | self-recursive 4x-call + tail chain to 0x44c724 |
| `0x4710c6` | 3 |  | GS-cookie-prolog large worker (39 direct, 4 indirect, 56 lea) |
| `0x471bbb` | 3 |  | GS-cookie-prolog mid worker + 4× stosd zero-init (sibling of 147) |
| `0x47461e` | 9 |  | Wide-string init: zero 16-byte struct via 4× STOSD then wcslen-style scan |
| `0x47632a` | 0 |  | _SEH_prolog4_GS-protected numeric string parser (strtol family) with sign handli |
| `0x478a01` | 0 |  | Buffer-build-and-copy helper with SEH epilog family (two memmove sites + sibling |
| `0x47a6cb` | 0 |  | SEH4_GS-wrapped parser/serializer orchestrator (28 direct + 6 indirect) with GS  |
| `0x47e4a0` | 0 |  | GS-protected workflow driver with opaque-movabs preamble, repeated calls to 0x44 |
| `0x47e7f0` | 0 |  | Guarded indirect-call thunk -- xor/cmp gate then two function-pointer calls |
| `0x482130` | 4 |  | locked-region entry wrapper (1 direct worker) |
| `0x483ab8` | 0 |  | Varargs stack marshaller for single indirect call (CRT printf-family / API passt |
| `0x483fbd` | 0 |  | Small CRT-helper wrapper around _lock-oriented dispatchers (11 callers) |
| `0x4941ea` | 17 |  | Deref-and-call thunk (fetch field from arg struct, invoke 1-arg callee) |
| `0x4948c9` | 0 |  | _SEH_prolog4 + _lock/_unlock-wrapped critical-section-protected CRT body |
| `0x49575b` | 23 |  | 1-argument forwarder trampoline (push [rbp+8]; call X; pop rcx; ret) |
| `0x499582` | 0 |  | _SEH_prolog4-wrapped CRT body (ScopeTable 0x4d0948, 12-byte frame) |
| `0x499b71` | 0 |  | Larger _SEH_prolog4 body -- SEH-wrapped CRT operation (same prolog as cluster 48 |
| `0x49c0a0` | 3 |  | call-free comparator / size-check predicate (20 callers) |
| `0x49fc4d` | 0 |  | CRT one-time-init registration thunks -- per-callback _onexit/_initterm slots fe |
| `0x4a87a5` | 5 | [REFUTED] | EH funclet / SEH filter stub with scale-by-imul |

### Auto-label distribution

- `unlabeled`: 2446 (46.7%)
- `tiny-stub`: 1289 (24.6%)
- `small-unknown`: 1256 (24.0%)
- `trivial-getter`: 64 (1.2%)
- `orchestrator`: 51 (1.0%)
- `dispatch-table`: 44 (0.8%)
- `winsock-net-io`: 17 (0.3%)
- `thunk`: 13 (0.2%)
- `eac-identifier-user`: 12 (0.2%)
- `service-management`: 7 (0.1%)
- `registry-accessor`: 7 (0.1%)
- `process-access`: 6 (0.1%)
- `runtime-linking`: 5 (0.1%)
- `crit-section-guarded`: 4 (0.1%)
- `sync-primitive`: 3 (0.1%)
- `crypto-api-user`: 3 (0.1%)
- `anti-debug-check`: 2 (0.0%)
- `virtual-memory-op`: 2 (0.0%)
- `rdtsc-timing`: 1 (0.0%)
- `error-path`: 1 (0.0%)

---

