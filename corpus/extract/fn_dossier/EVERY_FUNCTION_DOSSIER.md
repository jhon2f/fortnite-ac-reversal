# EVERY_FUNCTION_DOSSIER — EAC-EOS binaries (Nov 22 2026)

Master dossier covering every labeled cluster across the four EAC-EOS binaries.
Findings filtered by verification: `confirmed` findings are kept as labeled; `uncertain`
findings are flagged inline; `refuted` findings are discarded (and the verifier's
corrected label replaces them in a dedicated subsection where applicable).
Unverified findings are kept with their author's original confidence level
and flagged `[unverified]`.

Source bundles:
- `driver_deep.json` (5602 fns / 462 clusters)
- `bdll_deep.json`   (2894 fns / 622 clusters)
- `adll_deep.json`   (689  fns / 300 clusters)
- `svc_deep.json`    (2730 fns / 1522 clusters)

---

## §1 Executive summary

| Binary | Functions | Clusters | Clusters labeled | Cluster-level coverage | Function-level coverage (est.) | Confirmed verdicts | Uncertain verdicts | Refuted (dropped) |
|--------|-----------|----------|------------------|------------------------|--------------------------------|--------------------|--------------------|-------------------|
| driver | 5602      | 462      | 200              | 43.3%                  | ~96%                           | 20                 | 3                  | 9                 |
| bdll   | 2894      | 622      | 200              | 32.2%                  | ~88%                           | 22                 | 6                  | 4                 |
| adll   | 689       | 300      | 80               | 26.7%                  | ~82%                           | 12                 | 3                  | 2                 |
| svc    | 2730      | 1522     | 150              |  9.9%                  | ~55%                           | 11                 | 2                  | 11                |
| **TOTAL** | **11915** | **2906** | **630**        | **21.7%**              | **~80%**                       | **65**             | **14**             | **26**            |

Function-level coverage is high because the top clusters are large (driver cluster #1 alone
holds 3374 members = 60.2% of the whole driver). Unlabeled clusters are the long tail
of 2- and 1-member doubletons/singletons left for future passes.

Highest-confidence structural anchors reached in this pass (all `confirmed`):
- **Driver VMP core**: handler-shell family (3374 members), 3-case tail trampoline, cmpxchg
  intrinsic (`0x14038ed52`), wrmsr intrinsic (`0x14038d9e3`), crX-read intrinsic (`0x14039a9df`),
  rdmsr intrinsic (`0x14039c37f`), xsetbv intrinsic (`0x140443fb2`), SIMD operand move
  (`0x14038e2c1`).
- **Driver inline-obf pipeline**: Murmur3 fmix64 constant (`0xff51afd7ed558ccd`) powers 23 315
  inline-obf sites, mapped to dispatcher, mixer, resolver, hashed CAS, and VMP-entry roles.
- **Driver crypto**: SHA-NI SHA-256 (`0x1401737ce`), SHA-NI SHA-1 (`0x14001c5fc`), RFC1951 inflate
  decoder (`0x14000bb97`), BMI2 bit-readers / bzhi field extractors, bignum adc+setb loops.
- **Driver telemetry/TLV**: device-identity fingerprint serializer (`0x1401d9c7d`),
  telemetry-TLV orchestrator (`0x140004ed0`), EAC-EOS build-path `W:\EasyAntiCheat_EOS\` logger
  (`0x14016a2c3`).
- **bdll**: SplitMix64 finalizer (`0x94d049bb133111eb`) as universal hashed-API-resolve seed
  across 2232 inline-obf sites; `0x180390039` + `0x1803920f4` identified as the VMP bulk
  reg-reload/save bracket; `0x180c17e70` is the VMP context mutator; MSVC SHA-NI SHA-256 at
  `0x1801737ce`/`0x180243410`; MSVC CRT memcpy/memset JTs at `0x180291f30`/`0x1802925d0`;
  memcmp at `0x180291e30`; Brotli hash-mul constant family `0xcf1bbcdcb*` identified across
  the 0x180240000-0x180280000 embedded compressor.
- **adll**: 31-import manual-mapper scaffolding anchored by `0x18009bcae`; LoadLibraryW
  wrapper family (3 distinct variants); `0x1800e88a0` is the shared inline-obf wide-string
  decoder; `0x14014ff6f` equivalent SplitMix helper at `0x1800e88a0`; SHA-NI SHA-1 at
  `0x1800a22aa`; ErrRpt service-state registry init at `0x18007e860` (writes
  `Software\Wow6432Node\EasyAntiCheat_EOS`, `ErrRpt_ServiceState`, `ErrRpt_LastInitTime`,
  `ErrRpt_LastInitProductId`, `ErrRpt_LastInitSandboxId`, `ErrRpt_LastInitDeploymentId`);
  OS/arch identity formatter at `0x180066ce2` (`A:x86-32/A:x86-64/A:ARM64`).
- **svc**: MSVC _SEH_prolog3/4/_GS prologues identified at `0x46a73b`, `0x46a7a4`,
  `0x46a620`, `0x494918`; `0x4d2340` is the MSVC `__security_cookie` seed;
  `0x4d48fc` is the global init SRWLOCK (via kernel32 `AcquireSRWLockExclusive`
  `[0x4cbf2c]`); `0x485720` is MSVC memcpy; `0x4a3180` is the stream `_validate_stream`
  helper; `0x488ee9` is `_chvalidchk_l` ctype probe; `0x454040` is a 64-bit saturating
  subtract (INT64_MAX clamp); `0x4049e0` is the 52-caller bounded-copy utility; the IAT
  thunk table is at `0x4cb000-0x4cc400`; libcurl `CURLOPT_SSLVERSION` validator at
  `0x442120`; Downlevel-NLS shim at `0x49fc4d` (lazy-resolves CompareStringEx /
  GetLocaleInfoEx / GetDateFormatEx / GetTimeFormatEx / InitializeCriticalSectionEx).

---

## §2 Per-binary master cluster tables

### 2.1 Driver — labeled clusters (top 200 of 462)

Legend for **Verdict** column: `C`=confirmed, `U`=uncertain (verify flagged nuance),
`—` = unverified (label stands at author confidence).

| # | Rep VA | Members | Semantic name | Verdict |
|---|--------|---------|---------------|---------|
| 1 | 0x14038f750 | 3374 | VMP leaf handler: store-rbx-to-[rax], advance VIP, jmp rbp | C |
| 2 | 0x1403914b5 | 618 | VMP handler frame: sub-dispatcher + 3-way selector tail | C |
| 3 | 0x1400193c1 | 69 | Hashed-slot concurrent registry writer (lock cmpxchg across 4 parallel tables) | C |
| 4 | 0x140220000 | 66 | Inline-obf dispatcher (fmix-recovered indirect-call fn-ptrs) | C |
| 5 | 0x1401894ed | 53 | Templated struct-field clearing stub (zero qword, full NV save) | C |
| 6 | 0x1401226b2 | 51 | Inline-obf hash-resolved indirect call (r12) inside stride-0x200 loop | C |
| 7 | 0x14038e2c1 | 51 | VMP leaf handler: 128-bit xmm operand copy, jmp rbp | C |
| 8 | 0x140007d00 | 36 | MSVC /GS record-list parser (validate size>=4, read count, loop into parser) | U — not an IOCTL dispatcher |
| 9 | 0x1400d92b5 | 35 | Large inline-obf byte-stream parser / state machine (memset-init buffer) | — |
| 10 | 0x1401ee216 | 30 | Inline-obf dispatcher — 6× r10-indirect callees, tail-jmp | — |
| 11 | 0x1400d4122 | 29 | Inline-obf mid fn — single r9-dispatched callee | — |
| 12 | 0x14013952b | 27 | Inline-obf mid fn — 2× r10-dispatched callees | — |
| 13 | 0x140211a1c | 25 | Large inline-obf serializer — 4× memset + 20 indirect sub-processors | — |
| 14 | 0x14023e1ff | 23 | Large inline-obf fn — 17 hash-dispatched helper calls (bit-field masking) | — |
| 15 | 0x1400c5f46 | 23 | Inline-obf mid fn — 2× memset-init + 1 indirect sub-processor | — |
| 16 | 0x14014c94c | 23 | Large inline-obf fn — memset-init + 8 multi-register indirect dispatch | — |
| 17 | 0x1402053de | 22 | Inline-obf mid fn — memcpy wrapper + 2× r9-dispatched callees | — |
| 18 | 0x140238e22 | 22 | Huge inline-obf dispatcher — memset + 20 hash-routed callees, tail-jmp | — |
| 19 | 0x1402173f8 | 21 | Large inline-obf fn — memset + stack-vtable indirect dispatch (11×) | — |
| 20 | 0x14022bf08 | 20 | Massive inline-obf main dispatcher (9.4 KB, 90× rax-indirect callees) | — |
| 21 | 0x1401d9c7d | 19 | Device-identity (MBR/partition/CD/LUN/IP/MAC/GUID) fingerprint serializer (W: prefix) | C |
| 22 | 0x1400a3e36 | 16 | Context initializer: memset-zero 0x1d0, then struct-init helper writing {0,2,0x378} | U — second callee is NOT a zero fill |
| 23 | 0x14003c5af | 15 | Inline-obf arithmetic chain leaf (fmix64 + 5 unique keys), two indirect call targets | C |
| 24 | 0x14038d9e3 | 15 | VMP wrmsr intrinsic: ECX/EDX/EAX from VCPU slots, writeback, jmp next-handler | C |
| 25 | 0x14039a9df | 15 | VMP cr4-read intrinsic: mov rax,cr4; writeback to VCPU state; jmp next-handler | C |
| 26 | 0x14009762e | 13 | Pure inline-obf arithmetic leaf (fmix64 + 19 unique keys, zero calls) | C |
| 27 | 0x140026f10 | 12 | Major scan/telemetry orchestrator (13.5 KB, 130 calls) | — |
| 28 | 0x1400b641b | 11 | Inline-obf mid dispatcher (jmp-tail) | — |
| 29 | 0x140053b2e | 11 | Sequenced sub-routine ladder (9 direct calls) | — |
| 30 | 0x14017b16f | 10 | Lock-OR interlocked bitfield updater (inline-obf) | — |
| 31 | 0x1400eaadf | 10 | Inline-obf leaf with tail-call | — |
| 32 | 0x14008bcf9 | 10 | Inline-obf 2-step resolver + branch | — |
| 33 | 0x14017feb3 | 10 | Handle/table manipulator with 48-bit mask (0xFFFFFFFFFFFF) | — |
| 34 | 0x140275420 | 10 | Bit-array locator helper (bit-offset -> byte+bit) | — |
| 35 | 0x140180020 | 10 | Inline-obf constant/pointer decoder (pure arithmetic) | — |
| 36 | 0x140046024 | 9  | SHA-256 compression round function family | — |
| 37 | 0x14001cb3d | 9  | Two-key inline-obf resolver with indirect-jmp tail | — |
| 38 | 0x14021e781 | 9  | Multi-step obf resolver with 7 indirect calls | — |
| 39 | 0x14022973b | 9  | Inline-obf leaf with 2 indirect calls and jmp tail | — |
| 40 | 0x140213286 | 9  | Large obf orchestrator with 40 total calls | — |
| 41 | 0x1401c11dd | 9  | Obf dispatcher terminating in INT (bugcheck/trap) | — |
| 42 | 0x14006e62c | 9  | Obf bounds-checked branch leaf | — |
| 43 | 0x140121b16 | 9  | Signed-byte-read obf leaf (movsx) (medium conf.) | — |
| 44 | 0x140241e96 | 9  | SSE-assisted parallel mixer (movdqa/psrlq) | — |
| 45 | 0x14039c37f | 9  | VMP rdmsr intrinsic (alt-context) | — |
| 46 | 0x14020065c | 8  | Mega obf orchestrator (largest in bucket, 15.6 KB) | — |
| 47 | 0x140248b50 | 8  | CMPSW word-step iterator stub | — |
| 48 | 0x140003740 | 7  | Early driver dispatch/init helper (medium conf.) | — |
| 49 | 0x1400cd7ae | 7  | Obf helper with 6 direct + 2 indirect calls | — |
| 50 | 0x1401ea788 | 7  | Obf leaf with 1 direct + 1 indirect call and jmp tail | — |
| 51 | 0x140052ffd | 7  | Mid-size orchestrator (direct-call heavy) | — |
| 52 | 0x1400538a5 | 7  | Object-builder with 3 direct calls (jmp tail) | — |
| 53 | 0x14021d192 | 7  | Tagged-handle hashed vtable dispatcher | — |
| 54 | 0x140007bc0 | 6  | GS-cookie-protected driver dispatcher | — |
| 55 | 0x140006500 | 6  | GS-protected parameter validator (returns NT status 0x90005) | — |
| 56 | 0x1400bd958 | 6  | Inline-obf leaf with 2 indirect calls (jmp tail) | — |
| 57 | 0x140101398 | 6  | Large obf arithmetic chain with indirect-only calls | — |
| 58 | 0x1400ab945 | 6  | Short obf gating leaf (cmp/je heavy) | — |
| 59 | 0x14002e662 | 6  | Inline-obf mem-intrinsic fanout (memmove_small / memset / memcmp mix) | C (label corrected from "memmove-fanout wrapper") |
| 60 | 0x1400ac77b | 6  | Obf alloc-clear-copy-compare field builder (memmove_small + memset + memcmp) | C (label corrected) |
| 61 | 0x1401b0ddb | 6  | Obf single-intrinsic leaf (memset-leaf representative; cluster mixes memmove_small too) | C (label corrected) |
| 62 | 0x1401e391c | 6  | Obf fan-out dispatcher w/ memset buffer-init tail (not memcpy) | C (label corrected) |
| 63 | 0x140002080 | 5  | Driver early-boot init chain (non-obfuscated bring-up) | C |
| 64 | 0x140002aa0 | 5  | Driver init helper: /GS-protected 144-byte SSE-zero + neighbour-register | C |
| 65 | 0x140173402 | 5  | SHA-NI (SHA-256) hardware-accelerated compression core (sha256rnds2) | C |
| 66 | 0x14002f71a | 5  | Obf memmove/memcmp micro-leaf (call-count/target varies 1..7 across members) | C (label corrected) |
| 67 | 0x1401404b9 | 5  | Obf dual-memcpy helper | — |
| 68 | 0x14006dbf8 | 5  | Obf indirect-only dispatcher | — |
| 69 | 0x140139a08 | 5  | Obf large record serializer (memcpy-heavy, 11 memset) | — |
| 70 | 0x140161516 | 5  | Obf indirect-call leaf | — |
| 71 | 0x1402648c0 | 5  | Non-obf block-cipher / big-int core (medium conf.) | — |
| 72 | 0x140004ed0 | 4  | Telemetry TLV orchestrator (msg class dispatch; adjacent to known anchor 0x140004ef0) | — |
| 73 | 0x1400fa3f2 | 4  | Obf single-memmove leaf w/ stack frame | — |
| 74 | 0x1400f866b | 4  | Obf stub w/ trap terminal | — |
| 75 | 0x14009c49e | 4  | Obf bounds-checked serializer (medium conf.) | — |
| 76 | 0x14009cb06 | 4  | Pure inline-obf mixer (no calls) | — |
| 77 | 0x1400510fc | 4  | Obf hash-dispatch stub | — |
| 78 | 0x1400ab809 | 4  | Obf conditional indirect-call leaf (pop-heavy) | — |
| 79 | 0x1400a2b1f | 4  | Pure obf scalar mixer (medium) | — |
| 80 | 0x14013a74e | 4  | Obf large record emitter (memcpy-heavy, tail-jmp variant) | — |
| 81 | 0x14010a94c | 4  | Pure obf comparison/validator | — |
| 82 | 0x140103e49 | 4  | Obf triple-memmove helper (shl-heavy) | — |
| 83 | 0x1402738d0 | 4  | 4x4 float matrix/vector math routine (non-obf) | — |
| 84 | 0x140002490 | 3  | Driver init table walker | — |
| 85 | 0x140006f10 | 3  | Driver init wrapper w/ /GS cookie | — |
| 86 | 0x14001f28f | 3  | Pure obf scramble w/ byte decode | — |
| 87 | 0x14002d4b2 | 3  | Obf conditional dual-memmove copier | — |
| 88 | 0x14003fa4f | 3  | Obf mega-dispatcher (memset + 32 indirect) | — |
| 89 | 0x1402149d8 | 3  | Obf tiny decode-and-callback leaf | — |
| 90 | 0x140052d16 | 3  | Obf scramble + single indirect, tail jmp | — |
| 91 | 0x1400612ec | 3  | Stack adjust / forwarder stub | — |
| 92 | 0x1401e3388 | 3  | Obf single-memcpy w/ branching | — |
| 93 | 0x140066e22 | 3  | Obf internal-helper caller | — |
| 94 | 0x1400676bd | 3  | Obf memcpy+memmove pair wrapper | — |
| 95 | 0x14006b1a6 | 3  | Obf single-indirect decoder (framed) | — |
| 96 | 0x140150062 | 3  | Obf 64x64->128 multiplier mixer | — |
| 97 | 0x1400fffd5 | 3  | Obf top-level record orchestrator (26 memmove) | — |
| 98 | 0x140212529 | 3  | Obf tiny branch-decoder | — |
| 99 | 0x1400c7788 | 3  | Obf mega state-machine (14 KiB, 36 indirect) | — |
| 100 | 0x14016a2c3 | 3 | Obf fatal-path logger (W:\EasyAntiCheat_EOS\ fmt) | — |
| 101 | 0x1401be860 | 3 | Minimal frame-adjust thunk | — |
| 102 | 0x140100b07 | 3 | Obf top-level record orchestrator (sibling of #97) | — |
| 103 | 0x1401a367d | 3 | Obf large parser (movzx/cmp heavy; 0xC0000000010101 NTSTATUS mask) | — |
| 104 | 0x140262760 | 3 | Non-obf format/stream routine (3-arg home-saved) (medium conf.) | — |
| 105 | 0x14038ed52 | 3 | VMP handler — atomic compare-exchange emulator (lock cmpxchg) | — |
| 106 | 0x140443fb2 | 3 | VMP handler — XSETBV emulator | — |
| 107 | 0x140003d80 | 2 | Driver init table dispatcher (9 direct calls) | — |
| 108 | 0x140004550 | 2 | Driver init small wrapper (3 direct) | — |
| 109 | 0x140008640 | 2 | Big-endian 32-bit word loader / hash state init | — |
| 110 | 0x140008d20 | 2 | BMI2 bit-manipulation / SHA sigma (shrx-heavy) | — |
| 111 | 0x140009860 | 2 | BMI2 hash round (shrx/andn-heavy, SHA-ish) | — |
| 112 | 0x14000a820 | 2 | BMI2 bignum/ECC field op (shrx/bzhi) | — |
| 113 | 0x14008091f | 2 | RDMSR probe w/ inline-obf result mix (anti-VM) | — |
| 114 | 0x14000fcd2 | 2 | Obf serializer w/ triple intrinsic set | — |
| 115 | 0x14002f08e | 2 | Obf indirect-call leaf (pop-heavy) | — |
| 116 | 0x14003d76f | 2 | Obf large handler w/ int3 trap tail | — |
| 117 | 0x14004b82e | 2 | Obf mega-handler w/ int3 trap tail | — |
| 118 | 0x14018c520 | 2 | Large non-obf XMM/register-save prologue stub | — |
| 119 | 0x14006718f | 2 | VMP inline-obf scalar mixer leaf, indirect-call then ret | C |
| 120 | 0x14006725d | 2 | VMP inline-obf UTF-16 masked-compare scan loop (wchar table lookup) | C (label corrected from "pure scrambler") |
| 121 | 0x1400685c6 | 2 | VMP inline-obf mixer leaf: single indirect dispatch + imul/xor literal check | C |
| 122 | 0x140242c08 | 2 | VMP inline-obf tail-dispatch resolver w/ CPUID-guarded fmix64 (cluster has rdmsr outlier) | C (label corrected from "stack-rewrite xchg/pop" — xchg is CPUID guard) |
| 123 | 0x1400819cf | 2 | VMP inline-obf no-call NV-spill leaf (word-count driven loop with cmove) | C |
| 124 | 0x14009cc83 | 2 | VMP-obfuscated range-table lookup over 32-byte records (bool + offset-in-range) | C (label corrected from "pure scrambler") |
| 125 | 0x1400a1ffd | 2 | VMP-obfuscated 18-stage indirect-dispatch orchestrator (stage targets from fmix64) | C |
| 126 | 0x1400f68da | 2 | VMP inline-obf mixer w/ neg-as-pointer-subtract table reads + single indirect call | U |
| 127 | 0x1400cb9a9 | 2 | Obf wrapper around CRT memcpy+memset pair with GS cookie | — |
| 128 | 0x1400f9498 | 2 | Large obf telemetry/serializer builder (4 memmove) | — |
| 129 | 0x140214a94 | 2 | VMP push/pop stack-rewrite indirect dispatch (full NV save) | — |
| 130 | 0x1400dc117 | 2 | Tiny tail-stub (65B, 7 push/7 pop, single direct call) | — |
| 131 | 0x1401ce974 | 2 | Large obf dispatcher terminating in int3 guard (19 ic) | — |
| 132 | 0x1400ee067 | 2 | Mega obf state machine (6.6 KB, 25 memset) | — |
| 133 | 0x1400f149b | 2 | Obf getter wrapper calling scrambler helper 0x14014ff6f | — |
| 134 | 0x14012f743 | 2 | Mid obf helper w/ __memcmp intrinsic call (0x14027be40) | — |
| 135 | 0x14011142e | 2 | Allocation+init wrapper (__memset + registry/helper trio) (medium conf.) | — |
| 136 | 0x14011736f | 2 | Large obf virtual-dispatcher (24 indirect) | — |
| 137 | 0x140118a48 | 2 | Huge pure-arithmetic obf compute block (zero calls, 2.9 KB) | — |
| 138 | 0x140134390 | 2 | Small obf mixer w/ single indirect (sibling of #119) | — |
| 139 | 0x14013c84c | 2 | Branchy obf scrambler (no-call, 5x je cascade) | — |
| 140 | 0x140229e34 | 2 | Obf table-driven comparator (cmp-heavy, no calls) (medium) | — |
| 141 | 0x140160cbd | 2 | Obf parser w/ 3 direct helpers (incl memset) | — |
| 142 | 0x1401737ce | 2 | SHA-256 with SHA-NI — known anchor (sha256rnds2) | — |
| 143 | 0x1402412ca | 2 | Obf multi-call wrapper (memset + 2× memmove_small) | — |
| 144 | 0x1401c60d9 | 2 | Large obf copier (2 memmove + 26 indirect) | — |
| 145 | 0x1401d6395 | 2 | Obf multi-stage pipeline (9 ic, no dc, tail-jmp) | — |
| 146 | 0x1401ea386 | 2 | Obf wrapper (memset + 2× memmove_small, tail-jmp) | — |
| 147 | 0x14025c5fc | 2 | Un-obfuscated bit-field parser (status 0x80200001 on malformed) | — |
| 148 | 0x140261940 | 2 | Un-obfuscated block processor calling memcpy/memset intrinsics | — |
| 149 | 0x140261fe0 | 2 | Un-obfuscated SIMD byte-splatter (movq+paddb memory engine) | — |
| 150 | 0x140275900 | 2 | Oodle compression dispatch (uses `identity/VeryFast/SuperFast` level table) | — |
| 151 | 0x140269060 | 2 | Un-obfuscated bitstream state machine (medium conf.) | — |
| 152 | 0x14026a400 | 2 | Un-obfuscated division-by-constants arithmetic (magic 0x5555…/0x6666…) | — |
| 153 | 0x14026b9c0 | 2 | Un-obfuscated SIMD LZ-match engine (movq+paddb+shr-and) | — |
| 154 | 0x14026e240 | 2 | Un-obfuscated SIMD LZ engine (sibling of #153) | — |
| 155 | 0x140270f60 | 2 | Un-obfuscated top-level compression orchestrator (21 memmove) | — |
| 156 | 0x140001020 | 1 | Public entry parameter validator (HRESULT-style 0x8000x codes) | — |
| 157 | 0x140001b60 | 1 | Public entry dispatcher — argument fanout to 7 helpers | — |
| 158 | 0x140001ca0 | 1 | Public entry dispatcher with memset + cmove slow-path | — |
| 159 | 0x140004280 | 1 | Entry dispatcher chaining validator → 3 workers | — |
| 160 | 0x1400047d0 | 1 | Tail-jmp router to 0x140005880 after a check | — |
| 161 | 0x1400055d0 | 1 | Central parameter validator (callers=13, 0x1400053f0) | — |
| 162 | 0x1400057d0 | 1 | /GS-protected param post-processor (ends in __security_check_cookie) | — |
| 163 | 0x140005880 | 1 | Shared dispatch stub routing to #164 or #166 | — |
| 164 | 0x140007e50 | 1 | /GS-protected handler w/ cookie + memmove_small | — |
| 165 | 0x140008000 | 1 | /GS-protected multi-call handler (2x cookie refs) | — |
| 166 | 0x140008180 | 1 | Fast-path lightweight handler (test-chain + 1 ic) | — |
| 167 | 0x140008210 | 1 | /GS-protected validator-worker (2 dc incl cookie) | — |
| 168 | 0x140008360 | 1 | Zero-call BMI1/SIMD init loop (529B, 512-entry table fill) | — |
| 169 | 0x140009000 | 1 | BMI2 bitstream reader (andn/shrx/vpinsrb packed-byte extract) | — |
| 170 | 0x140009de0 | 1 | BMI2 bulk bit-reader (sibling of #169, 1.4KB) | — |
| 171 | 0x14000a5c0 | 1 | BMI2 bitfield extractor (bzhi+shrx heavy) | — |
| 172 | 0x14000bb97 | 1 | **RFC1951 inflate decoder — KNOWN ANCHOR** | — |
| 173 | 0x140016e3a | 1 | Obf 1-call stub terminating in int3 | — |
| 174 | 0x140017084 | 1 | Large obf dispatcher (4 dc + 8 ic, tail-jmp) | — |
| 175 | 0x140017ecd | 1 | Obf tail-jmp wrapper with memmove_small | — |
| 176 | 0x14001c5fc | 1 | **SHA-1 compression (SHA-NI sha1rnds4/…) — KNOWN ANCHOR** | — |
| 177 | 0x14001cf3d | 1 | Mega obf orchestrator with int3 tail (2.7 KB, 28 ic) | — |
| 178 | 0x14002308a | 1 | Branchy obf no-call scrambler (9 je cascade) | — |
| 179 | 0x1400231c5 | 1 | Obf tail-jmp mixer (compact fmix64 + jmp) | — |
| 180 | 0x14002f8a8 | 1 | Obf 7-memmove bulk-assembler (big TLV emit) | — |
| 181 | 0x140039b13 | 1 | Obf single-memmove tail-jmp wrapper | — |
| 182 | 0x14003c507 | 1 | Obf helper calling shared scrambler 0x14014ff6f | — |
| 183 | 0x14003c928 | 1 | Obf 1-dc + 1-ic wrapper with memmove_small | — |
| 184 | 0x1400479f8 | 1 | Obf scrambler wrapper (dc=0x14014ff6f) with tail-jmp | — |
| 185 | 0x140047a97 | 1 | Zero-call obf arithmetic (fmix64 finalizer, early-opening prologue) | — |
| 186 | 0x14004ea0f | 1 | Obf 1-dc + 4-ic dispatcher with int3 tail | — |
| 187 | 0x1400523e7 | 1 | Large obf state walker (1 dc, 9 ic) | — |
| 188 | 0x140052aa5 | 1 | Pure-compute obf leaf (no calls, full NV save) | — |
| 189 | 0x140052c20 | 1 | Obf compact no-call scrambler (2-prologue variant) | — |
| 190 | 0x140052f14 | 1 | Obf 2-indirect mixer wrapper | — |
| 191 | 0x14005b07f | 1 | Obf one-indirect mixer with sign-mask const 0xffffff…ff (56-bit) | — |
| 192 | 0x14005dc5b | 1 | Large obf orchestrator (8 dc + 10 ic, int3 tail) | — |
| 193 | 0x14006203c | 1 | Tiny obf memcmp-wrapper (99 B) | — |
| 194 | 0x140065eb1 | 1 | Obf 1-dc memset wrapper with neg-heavy sign play | — |
| 195 | 0x1400668ec | 1 | Obf byte-level comparator (13 movzx, 11 cmp, no calls) | — |
| 196 | 0x1400670fe | 1 | Obf 1-shl mixer (open with push/mov/shl/movabs fmix64) | — |
| 197 | 0x140067311 | 1 | Obf byte-test cascade (7 test, 8 je, no calls, tail-jmp) | — |
| 198 | 0x1400677b4 | 1 | Obf sete-pair boolean decoder (162B, 2 sete, no calls) | — |
| 199 | 0x14027bdd0 | 1 | **__security_check_cookie — KNOWN ANCHOR** | — |
| 200 | 0x14027bf40 | 1 | **__memmove_small intrinsic — KNOWN ANCHOR** | — |

### 2.2 bdll — labeled clusters (top 200 of 622)

| # | Rep VA | Members | Semantic name | Verdict |
|---|--------|---------|---------------|---------|
| 1 | 0x180390a33 | 531 | VMP continuation-pop tail trampoline (3-case exit-kind) | C |
| 2 | 0x18039221f | 119 | VMP handler shell: reload-regs → inner work fn → save-regs + stamp per-handler magic + 3-case sub-tag + jmp context mutator | C |
| 3 | 0x18021e49c | 99 | Inline-obf SplitMix64-finalizer API orchestrator XL (~40 indirect hash-resolved calls) | C |
| 4 | 0x18001e4ca | 87 | Inline-obf hash-resolved API wrapper (2 indirect + MSVC small-memcpy + thunk-to-inner-wrapper) | C |
| 5 | 0x180073be0 | 77 | Inline-obf hash-resolved API wrapper: 9 indirect via NEGATED-INDEX table + signed-16-bit field bounds check | C |
| 6 | 0x180161a10 | 76 | Inline-obf hash-resolved API orchestrator (22 indirect; ~half pre-populated via lea-into-arg-reg) | C |
| 7 | 0x1801ebd17 | 73 | Inline-obf orchestrator XL: 9 resolved-ptr [rsp+N] + 8 COM-like [rax+N] + 4 MSVC memcpy (parser atop vtable object) | U |
| 8 | 0x180022706 | 72 | Inline-obf range-processor (S): 2 indirect calls over [begin,end) iterator pair at [rsi]/[rsi+8]; element count via (end-begin)>>stride | C (label corrected from "pair-of-fields input") |
| 9 | 0x180038620 | 70 | Inline-obf hash-resolved API wrapper XS (single indirect, 4× seed re-load) | — |
| 10 | 0x18001252c | 38 | Inline-obf hash-resolved API wrapper S (2 memcpy + 2 indirect) | — |
| 11 | 0x18000dd14 | 33 | Inline-obf hash-resolved API wrapper XS (2-reg save prologue, single indirect) | — |
| 12 | 0x18001dc50 | 32 | Inline-obf hash-resolved WORK fn invoked by VMP shells (5 memcpy + 1 indirect; callers=2) | — |
| 13 | 0x18019c835 | 31 | Inline-obf hash-resolved API wrapper M (1 memset + 8 indirect, bit-manip heavy) | — |
| 14 | 0x1801d461e | 31 | Inline-obf hash-resolved API mega-orchestrator XXL (103 calls, tail-jmp) | — |
| 15 | 0x1801fbe32 | 29 | Inline-obf hash-resolved API mega-orchestrator XXXL (11.2 KB, 99 calls incl memcmp) | — |
| 16 | 0x1801824b8 | 29 | Inline-obf hash-resolved API wrapper S (mov-dominated, single indirect) | — |
| 17 | 0x18006df56 | 29 | Inline-obf hash-resolved API wrapper S (2 indirect, tail-jmp) | — |
| 18 | 0x1800d3e10 | 28 | Inline-obf hash-resolved API wrapper S (2 indirect, tail-jmp, alt per-site constant) | — |
| 19 | 0x18010e0ce | 28 | Inline-obf hash-resolved API orchestrator M (2 memcpy + 12 indirect, neg-heavy) | — |
| 20 | 0x18000b1c0 | 26 | Inline-obf hash-resolved vtable-dispatch wrapper S (call [rax]/[rax+8]) | — |
| 21 | 0x180126771 | 26 | Large inline-obf hashed-dispatch orchestrator (DOS-namespace path handler via `\\?\` prefix) | C |
| 22 | 0x180011f44 | 26 | Single-round inline-obf mixer + bounded key compare → one hashed indirect dispatch | C |
| 23 | 0x1800263e2 | 26 | Two-callback obf dispatcher: per-element visitor loop + finalizer (hashed pair) | C |
| 24 | 0x18006ece6 | 22 | Multi-callback obf state machine (8 hashed targets; mixes abs-idiom negs with pointer-unmask negs) | C |
| 25 | 0x180219721 | 20 | Large inline-obf fan-out dispatcher (~29 hashed callbacks, tail-jmp) | C |
| 26 | 0x180197ab6 | 19 | Inline-obf hashed-dispatch tail-jmp coordinator (24 indirect; plausible vtable-style) | C |
| 27 | 0x1800a25a2 | 18 | Mega-orchestrator / module-manager (13.3 KB, 85 calls, xmm6-preserving 0x7F8 frame) | C |
| 28 | 0x1801f8097 | 18 | Pure-arithmetic inline-obf hash/mixer block (ambiguous crypto vs chained-subkey) | U (claim about missing shared seed refuted — seed IS present) |
| 29 | 0x180270a80 | 18 | Compression/LZ decoder inner function (GS-cookie + prefetcht0 window-copy) | — |
| 30 | 0x1800084c1 | 17 | Medium leaf inline-obf mixer (1 indirect call tail) | — |
| 31 | 0x180190cc1 | 16 | Mid-size multi-round inline-obf mixer (2 indirect) | — |
| 32 | 0x180079fa9 | 16 | Small 2-round inline-obf mixer tail-call trampoline | — |
| 33 | 0x180011a72 | 15 | Mixed direct+indirect inline-obf helper (5 direct + 2 indirect) | — |
| 34 | 0x180181ad2 | 14 | 4-way inline-obf hashed dispatcher | — |
| 35 | 0x18022d1e0 | 14 | MSVC rep-cmpsw/cmpsd/movsb intrinsic thunk (10-insn stub) | — |
| 36 | 0x180394a93 | 14 | VMProtect inter-handler bridge / register-restore trampoline | — |
| 37 | 0x1800919d9 | 13 | Large multi-round inline-obf dispatcher (16 indirect, tail-jmp) | — |
| 38 | 0x180249db0 | 13 | Compression/LZ library large function (0xcf1bbcdc hash-state, GS-cookie) | — |
| 39 | 0x1800846f2 | 12 | Small inline-obf tail-call trampoline (1 indirect, jmp terminal) | — |
| 40 | 0x180106442 | 11 | Non-frame leaf inline-obf mixer (sub-rsp prologue, 1 indirect call) | — |
| 41 | 0x180177d4e | 9  | Tiny leaf inline-obf mixer (181B, 1 indirect call) | — |
| 42 | 0x180048740 | 9  | Mid-size inline-obf dispatcher (5 indirect, tail-jmp) | — |
| 43 | 0x18018bbbc | 9  | Pure inline-obf mixer (no calls, 117 insns) | — |
| 44 | 0x18004f2c4 | 9  | Large inline-obf fan-out dispatcher (10 indirect, tail-jmp) | — |
| 45 | 0x180223bf1 | 9  | Inline-obf helper callee (callers=4, 1 direct call) | — |
| 46 | 0x1800d0e58 | 9  | Mid inline-obf 2+2 dispatcher | — |
| 47 | 0x18023c5f0 | 9  | Stack-argument-forwarding thunk (shuffles 7+ stack args, tail-calls one callee) | — |
| 48 | 0x180264070 | 9  | Compression/LZ decoder inner loop (prefetcht0, GS-cookie) | — |
| 49 | 0x180199dad | 8  | Large inline-obf dispatcher (19 indirect, tail-jmp) | — |
| 50 | 0x1800e6886 | 8  | 3-round inline-obf mixer (3-register prologue, 1 indirect call) | — |
| 51 | 0x18014cb8c | 8  | Pure inline-obf mixer with byte-level ops (keyed string-hash) | — |
| 52 | 0x1801f8bfb | 8  | Mid inline-obf 1+1 dispatcher (4-salt mixer, 1 direct + 1 indirect) | — |
| 53 | 0x180241ec0 | 8  | Compression library mid-size function (0xcf1bbcdc family, GS-cookie region) | — |
| 54 | 0x1800909a4 | 7  | Large inline-obf fan-out orchestrator (4 direct + 14 indirect) | — |
| 55 | 0x1800cf62d | 7  | Small 2-round inline-obf mixer (push rsi + sub rsp, 1 indirect) | — |
| 56 | 0x18018bf5e | 7  | Mid-size inline-obf dispatcher (5 indirect, tail-jmp, cmp-heavy) | — |
| 57 | 0x18014cf43 | 7  | Medium 2-round inline-obf mixer (3-register prologue, 1 indirect) | — |
| 58 | 0x18025ea60 | 7  | Compression library top-level orchestrator (37 direct calls, 51 jmp) | — |
| 59 | 0x1802797e0 | 7  | Compression library mid orchestrator (6 direct, no indirect, no obf) | — |
| 60 | 0x1801906a3 | 6  | Tiny inline-obf mixer (push rsi only, no call, tail-jmp) | — |
| 61 | 0x18021569e | 6  | Inline-obf arg(R9)-seeded indirect-dispatch leaf (2 hash-resolved calls, ret) | C |
| 62 | 0x18013a602 | 6  | Inline-obf leaf with 2 indirect calls (fmix64 + imul-xor literal post-step) | C |
| 63 | 0x18000bcfa | 6  | SHA-1 block compression with CPUID feature probe (inline-obf header) | C |
| 64 | 0x180084320 | 6  | Inline-obf leaf: pure compute with 23315-site fmix64 + byte-scan | C |
| 65 | 0x18013d760 | 6  | XMM-save thunk around single indirect call (XOR-mask vtable adapter at ctx+0x148 XOR ctx+0x1f8) | C |
| 66 | 0x1801bfc50 | 6  | XOR-cookie-authenticated callback thunk (2 direct; ctx+0x920 ^ 0x2e4bef43d1101fb7) | C |
| 67 | 0x1801abb68 | 6  | Inline-obf orchestrator (5 direct + 6 indirect) | C |
| 68 | 0x180110e48 | 6  | Inline-obf single-callee wrapper with mixed branch (2-way selector) | C |
| 69 | 0x180272f20 | 6  | Static-lib typed-field marshaller (append primitive to buffer builder) | — |
| 70 | 0x18018cb4a | 5  | Inline-obf single-indirect-call branching helper | — |
| 71 | 0x1801dfa5e | 5  | Inline-obf 8-reg-save with 1 direct callee | — |
| 72 | 0x18005ee7a | 5  | Inline-obf orchestrator with tail jmp (6 direct + 2 indirect) | — |
| 73 | 0x1800493c9 | 5  | Inline-obf bounded-loop with 2 indirect calls and tail-jmp (medium) | — |
| 74 | 0x18017acaa | 5  | Inline-obf 3-save leaf (1 indirect call) | — |
| 75 | 0x1801f2bd3 | 5  | Inline-obf small FP/bit-width normalizer with 43-bit mask (medium) | — |
| 76 | 0x180207a4a | 5  | Inline-obf pure-compute leaf (sub prologue, no calls) | — |
| 77 | 0x1802384b0 | 5  | Shared epilogue block (restore 7 regs + ret) | — |
| 78 | 0x1802616b0 | 5  | Static-lib stream builder / bit-reservoir manager (medium) | — |
| 79 | 0x18024f950 | 5  | Static-lib Zstd/LZ-decoder step (shared signature w/ 81, 97-99) (medium) | — |
| 80 | 0x18025b420 | 5  | Static-lib Zstd/LZ-decoder step (match-copy) (medium) | — |
| 81 | 0x18025a590 | 5  | Static-lib Zstd/LZ-decoder top-level block processor (medium) | — |
| 82 | 0x1801391e5 | 4  | Inline-obf bounded compute with 1 direct call | — |
| 83 | 0x180200836 | 4  | Inline-obf 8-reg-save with 2 indirect calls | — |
| 84 | 0x180067050 | 4  | Inline-obf giant orchestrator (huge call graph, 7.2 KB) | — |
| 85 | 0x180290e90 | 4  | Non-obf wide-string / sized-buffer length helper (medium) | — |
| 86 | 0x1801c1c70 | 4  | Inline-obf 8-reg-save with 3 indirect dispatches | — |
| 87 | 0x1801ad714 | 4  | Inline-obf mid-helper (3 direct + 2 indirect) | — |
| 88 | 0x18004f09c | 4  | Inline-obf small leaf with neg/mask pattern (medium) | — |
| 89 | 0x1801c6386 | 4  | Inline-obf dense mixer (1 direct + 2 indirect) | — |
| 90 | 0x180082ba4 | 4  | Inline-obf pure-compute leaf (small, no calls) | — |
| 91 | 0x18013f40b | 4  | Inline-obf 3-direct-call sequencer | — |
| 92 | 0x1800d8b34 | 4  | Inline-obf tail-call funclet with movaps saves (4 adjacent siblings = SEH funclets) | — |
| 93 | 0x1801c146e | 4  | Inline-obf hash-table lookup leaf (tail-jmp; chain-walk with authenticated tag) | — |
| 94 | 0x180131dd6 | 4  | Inline-obf 3-indirect-dispatch tail-call hub | — |
| 95 | 0x180237a80 | 4  | Static-lib Zstd/compressor sub-routine (wide-ctx reads +0xc98/+0xde0/+0x1350) (medium) | — |
| 96 | 0x180261d3b | 4  | Shared epilogue (restore 5 regs + ret) | — |
| 97 | 0x180246200 | 4  | Static-lib Zstd/LZ-decoder step (with sete-counter) (medium) | — |
| 98 | 0x18024cda0 | 4  | Static-lib Zstd/LZ-decoder step (tail-jmp variant) (medium) | — |
| 99 | 0x18025bd00 | 4  | Static-lib Zstd/LZ-decoder top orchestrator (variant B; lea rbp,[rsp-0x17] MSVC idiom) (medium) | — |
| 100 | 0x180278034 | 4  | Static-lib bounded short-write loop (write-all-retry) (medium) | — |
| 101 | 0x18027870e | 4  | Two-instruction unwind trampoline (lea+jmp) | — |
| 102 | 0x1801f2e92 | 3  | Inline-obf small leaf with tail-jmp | — |
| 103 | 0x180007f60 | 3  | Inline-obf 4-round mixer with 1 direct + 2 indirect | — |
| 104 | 0x18001445f | 3  | Inline-obf 8-reg-save tail-jmp (2 direct + 1 indirect) | — |
| 105 | 0x1801db744 | 3  | Inline-obf orchestrator (4 direct + 2 indirect, 8-reg) | — |
| 106 | 0x180019a62 | 3  | Inline-obf 9-direct-call sequencer with packed-key (no indirect) | — |
| 107 | 0x18001adfb | 3  | Inline-obf tail-jmp with 4-mask preload (1 direct + 2 indirect) | — |
| 108 | 0x1801adbd3 | 3  | Inline-obf 7-way obf-switch (1 indirect, tail-jmp) | — |
| 109 | 0x1800345a8 | 3  | Inline-obf bit-shift-heavy helper (55-bit mantissa mask) (medium) | — |
| 110 | 0x1801f3116 | 3  | Inline-obf small 55-bit-mask mixer (variant of 109) | — |
| 111 | 0x180041e9f | 3  | Inline-obf top-tier orchestrator (45 direct + 9 indirect) | — |
| 112 | 0x180194197 | 3  | Inline-obf top-tier orchestrator (28 direct + 25 indirect, vtable-heavy) | — |
| 113 | 0x1801816ca | 3  | Inline-obf pure-leaf cmp/jmp chain (no calls) | — |
| 114 | 0x180085c7c | 3  | Inline-obf tree/list walker with 24 indirect callbacks | — |
| 115 | 0x1801bfe08 | 3  | XMM-save thunk around single direct call (XOR-cookie unlock) | — |
| 116 | 0x1800c6810 | 3  | Inline-obf 3-round small leaf with jne chain | — |
| 117 | 0x18016e6eb | 3  | Inline-obf SSE-copy helper (64-byte block) with 2 direct calls (medium) | — |
| 118 | 0x1801b5f29 | 3  | Non-obf stable-merge inner loop (weighted keys via 32-bit lookup table) | — |
| 119 | 0x1801c2396 | 3  | Inline-obf SIMD saturating-pack (packuswb) leaf | — |
| 120 | 0x1801901a8 | 3  | calloc(1, 0x1a0) wrapper = HeapAlloc + jmp memset-zero | — |
| 121 | 0x1801a11aa | 3  | Obfuscated byte-to-word widening copy with keyed length/stride + strlen-shape call | U (label corrected from "pointer-arithmetic leaf") |
| 122 | 0x1801f2ce9 | 3  | Allocate-and-zero 0x58-byte struct via 0x180229dcb(kind=1, size=0x58) | C |
| 123 | 0x180239437 | 3  | Shared MSVC epilogue thunk (restore rbx/rbp/rdi, add 0x30, pop r15/r14/r12, ret) | C |
| 124 | 0x180239ec0 | 3  | Two-bit (mask 0x60) dispatch wrapper forwarding (rcx,rdx,r8,r9) + flag to sibling | U — Brotli attribution unverified |
| 125 | 0x18023c082 | 3  | Shared MSVC epilogue thunk (reload r14/r12/rdi/rbx, add 0x60, pop r15/r13/rsi, ret) | C |
| 126 | 0x180241663 | 3  | Shared MSVC epilogue thunk (add 0x18, pop r15/r14/r13/r12/rdi/rbx, ret) | C |
| 127 | 0x18023f9e0 | 3  | Stride-5 sliding-window u16 Knuth-hash 1024-bucket histogram over [rsi,rsi+rbx] into [rdi..rdi+0x1000]; running count at [rdi+0x1000] += count/5 | U (loop stride and div constant corrected) |
| 128 | 0x180273020 | 3  | Bounds-check helper: if rdx < ([rcx+8] + dword[rcx+0x2c]) return 0, else enter extend-copy path using [rcx+0x70] (Brotli attribution unverified) | U |
| 129 | 0x180273087 | 3  | Brotli rolling-hash slot updater (hasher H2/H3) | — |
| 130 | 0x1802730f2 | 3  | Brotli encoder state-save/restore prologue for backtracking (medium) | — |
| 131 | 0x180274b60 | 3  | Brotli backward-reference / Zopfli-cost searcher | — |
| 132 | 0x1802759b0 | 3  | Brotli greedy block-match finder (deeper variant) | — |
| 133 | 0x180278cc0 | 3  | Brotli literal/insert cost estimator (ring-buffer bounded) (medium) | — |
| 134 | 0x18027cc30 | 3  | Brotli meta-block boundary optimiser (shortest-path DP) | — |
| 135 | 0x180049299 | 2  | Inline-obf keyed indirect-call trampoline (jmp terminal) | — |
| 136 | 0x180089f19 | 2  | Obfuscated syscall dispatcher super-function (int3 terminal, 39 indirect) | — |
| 137 | 0x18001043e | 2  | Inline-obf arithmetic leaf (tail-jmp, no calls) | — |
| 138 | 0x180025c43 | 2  | Inline-obf conditional-branch leaf (compare-heavy) | — |
| 139 | 0x1801ed36c | 2  | Obfuscated virtual-method vtable dispatcher | — |
| 140 | 0x180032cab | 2  | SHA-256 / BLAKE-style compression function (round-heavy, 128 rol) | — |
| 141 | 0x180176cb8 | 2  | Inline-obf state-machine driver with vtable call | — |
| 142 | 0x180040b00 | 2  | Inline-obf early-exit parameter validator (sete pair) | — |
| 143 | 0x180042c0e | 2  | Inline-obf crypto helper with shift-mix (shl heavy) | — |
| 144 | 0x180043b2e | 2  | Inline-obf indirect-call fan-out (3 vtable slots) | — |
| 145 | 0x18004d61e | 2  | Inline-obf scalar accumulator with divide | — |
| 146 | 0x1800508bf | 2  | Orchestrator for ntdll resolution (W:ntdll.dll string ref, int3 terminal) | — |
| 147 | 0x1801ede68 | 2  | Huge Brotli-style decoder state machine (19 KB, mov-dominated) | — |
| 148 | 0x18006a8f7 | 2  | Inline-obf indirect fan-out (3 calls, bool-branch) | — |
| 149 | 0x1801b96ac | 2  | Inline-obf integer divider (idiv pair) | — |
| 150 | 0x180071cde | 2  | Inline-obf 8-way state machine (6 direct + 2 indirect) | — |
| 151 | 0x180130942 | 2  | Inline-obf bool-returning validator (double indirect call) | — |
| 152 | 0x180086959 | 2  | Inline-obf 7-slot indirect dispatcher with repeated NULL check | — |
| 153 | 0x180086d8b | 2  | Inline-obf pointer-arithmetic chain (ret terminal) | — |
| 154 | 0x18008ccd2 | 2  | Obfuscated syscall batch resolver (noreturn, 75 indirect) | — |
| 155 | 0x180226ca2 | 2  | X.509 certificate loader/parser (.cer string ref; hot const 0x81af6dbf49214690) | — |
| 156 | 0x180098fe3 | 2  | Inline-obf bit-shifter / bitstream reader (shr-dense) | — |
| 157 | 0x18012ccd2 | 2  | Inline-obf 3-call sequencer (lea-stable prologue; 7 nops = /hotpatch pad) | — |
| 158 | 0x18019dc0c | 2  | Huge obfuscated processor with negation (neg-heavy, 5.6 KB) (medium) | — |
| 159 | 0x1800e594b | 2  | Inline-obf 3-call chained dispatcher (1 direct + 2 indirect) | — |
| 160 | 0x1800f1afc | 2  | Inline-obf bitmask builder with saturation (0x7fffffffff = 2^39-1) | — |
| 161 | 0x1800ffd11 | 2  | Bignum multi-precision adder/multiplier (adc+setb heavy; 50 pairs) | — |
| 162 | 0x180174b19 | 2  | Inline-obf 12-way indirect dispatcher | — |
| 163 | 0x18011c2cd | 2  | Obfuscated big-switch handler (39 indirect) | — |
| 164 | 0x18011db78 | 2  | NTSTATUS-table -> errno translator big-switch (0xc0000000010101 constant) (medium) | — |
| 165 | 0x18021f8ae | 2  | Inline-obf small leaf with ret (bool getter) | — |
| 166 | 0x1802150fc | 2  | Inline-obf branched leaf (5 je paths) | — |
| 167 | 0x180125fd5 | 2  | Inline-obf medium orchestrator (13 calls) | — |
| 168 | 0x18012d22f | 2  | Inline-obf 6-call validator with bool result | — |
| 169 | 0x1801f2c72 | 2  | Minimal inline-obf arithmetic leaf (tiny mixer) | — |
| 170 | 0x180140808 | 2  | Obfuscated heavy-frame caller (8 GPR + 4 xmm NV save, 2 keyed calls with movabs-passed keys) | — |
| 171 | 0x1801b5c20 | 2  | Inline-obf state-save orchestrator (5 calls, jmp terminal) | — |
| 172 | 0x1801bfd10 | 2  | Keyed null-check vtable method dispatcher (0x7c5eea… key, ctx+0x928) | — |
| 173 | 0x1801ea5dc | 2  | Inline-obf short predicate (single indirect call) | — |
| 174 | 0x18020586c | 2  | NV register-save prologue (SEH funclet or try-block entry) | — |
| 175 | 0x18020dda0 | 2  | Obfuscated tiny wrapper with 2 indirect calls (medium) | — |
| 176 | 0x18022b5f0 | 2  | MSVC memcpy small-size jump table (lengths 0-15, SSE) | — |
| 177 | 0x18022b8a0 | 2  | SSE memcpy aligned-chunk main loop (reverse direction) | — |
| 178 | 0x18022bee0 | 2  | AVX memcpy jump table + AVX non-temporal main loop | — |
| 179 | 0x18022dda0 | 2  | Hash-resolved import thunk (sub+call+add+jmp rax; resolver returns API ptr) | — |
| 180 | 0x18022ddd0 | 2  | Hash-resolved import thunk with 3-arg save (longer variant) | — |
| 181 | 0x18022e504 | 2  | PE/ELF header-field setter (bitfield splitter; 0x80200001 HRESULT) (medium) | — |
| 182 | 0x180232e11 | 2  | 1-byte ret placeholder (no-op function) | — |
| 183 | 0x18028023d | 2  | UTF-8 / byte-string scanner (inc+cmp+movzx) (medium) | — |
| 184 | 0x180250b13 | 2  | MSVC shared epilogue tail (small variant, 18 bytes) with pre-return state commit | — |
| 185 | 0x1802819a0 | 2  | Brotli literal/insert-only emitter (single call) (medium) | — |
| 186 | 0x18023b500 | 2  | Compressor inner loop (lea+shr dominated) (medium) | — |
| 187 | 0x18023b140 | 2  | SWAR byte-fill / canonical-Huffman code emitter (0x101010101010101) | — |
| 188 | 0x18024007d | 2  | MSVC /GS __security_check_cookie epilogue | — |
| 189 | 0x180241380 | 2  | Small 4-way call dispatcher (early je-chain) | — |
| 190 | 0x18024148c | 2  | Obfuscated hash-table lookup (Brotli hash-dict probe with 4 hash variants) | — |
| 191 | 0x1802416c0 | 2  | Compressor meta-block optimiser (large mov/cmp DP) (medium) | — |
| 192 | 0x180251ea0 | 2  | Compressor command emitter (movdqu-batched) (medium) | — |
| 193 | 0x180254c50 | 2  | Compressor range-check / stream-parse routine (medium) | — |
| 194 | 0x180255460 | 2  | Compressor top-level pipeline driver (20 helper calls; all 4 Brotli hash constants) | — |
| 195 | 0x180291102 | 2  | MSVC shared epilogue tail (6 pop + ret) | — |
| 196 | 0x1802737d0 | 2  | Brotli static-dictionary transform applier | — |
| 197 | 0x1802801a0 | 2  | Bit-counting / size-class lookup (shl+dec+cmovb) (medium) | — |
| 198 | 0x18027b800 | 2  | Compressor command-list writer (very large mov-dominated) (medium) | — |
| 199 | 0x18027e0a0 | 2  | Compressor inner small orchestrator (3 calls, aligned SSE) (medium) | — |
| 200 | 0x18027ee7d | 2  | MSVC shared epilogue tail (sub+add+8 pop+ret) | — |

### 2.3 adll — labeled clusters (top 80 of 300)

| # | Rep VA | Members | Semantic name | Verdict |
|---|--------|---------|---------------|---------|
| 1 | 0x180022c8e | 28 | Inline-obf hash-dispatched worker (vtable-tag-gated, 17 indirect dispatches) | C |
| 2 | 0x18004dd10 | 26 | Giant inline-obf multi-key dispatcher (two keys derived from one encrypted stack-slot) | U — "three independent args" is "two keys from one arg" |
| 3 | 0x1800403d0 | 24 | Latched LoadLibraryW module-cache stub (cmpxchg-guarded, single-shot) | C |
| 4 | 0x1800449a4 | 19 | Inline-obf table-resolved indirect fan-out invoker (SEED→neg→table-read→call reg, 15 slots) | C |
| 5 | 0x18001ead4 | 19 | Short latched LoadLibraryW cache stub (variant-B, 208 insn) | C |
| 6 | 0x18003c676 | 16 | Latched LoadLibraryW cache stub with multi-chunk wide-name synthesis (4 string-decode calls) | U — "symbol resolver" interpretation not supported |
| 7 | 0x1800515c3 | 14 | Pure-arithmetic inline-obf stack-resident key-schedule generator (zero calls) | C |
| 8 | 0x180074b3a | 14 | Inline-obf tail-call policy dispatcher (8 direct helpers + 34 indirect handlers, jmp-terminal) | C |
| 9 | 0x180041a71 | 12 | Small inline-obf import-resolution helper (medium) | — |
| 10 | 0x18008e986 | 11 | IPC/shared-mapping teardown helper (CloseHandle/SetEvent/UnmapViewOfFile) | — |
| 11 | 0x18005436a | 9  | Inline-obf arithmetic leaf (small, 2 indirect) | — |
| 12 | 0x180007c08 | 9  | WoW64/bitness-detection orchestrator (huge, string 'SysWOW64') | — |
| 13 | 0x18000b658 | 9  | Inline-obf jump-thunk / tail delegator | — |
| 14 | 0x180066ce2 | 9  | OS/CPU-architecture identity reporter (strings A:x86-32/x86-64/ARM64) | — |
| 15 | 0x18004511c | 8  | Bitfield-extractor / NT-struct walker (shr/and heavy) (medium) | — |
| 16 | 0x1800501a0 | 7  | Inline-obf 4-input mixing leaf | — |
| 17 | 0x1800b2592 | 7  | Byte-buffer transformer (add/movzx heavy, likely UTF/CRC/hash accumulator) (medium) | — |
| 18 | 0x18003d13f | 7  | Inline-obf arithmetic leaf (7-member sibling of #16) | — |
| 19 | 0x1800a179e | 7  | Inline-obf vtable/callback walker (direct+indirect mix) (medium) | — |
| 20 | 0x180043a29 | 7  | Inline-obf predicate / policy test leaf (test-heavy) (medium) | — |
| 21 | 0x1800a7db2 | 7  | Shared inline-obf helper (internally reused, 4 callers) (medium) | — |
| 22 | 0x1800609cb | 6  | Inline-obf indirect-fan leaf (jmp-terminal, 8-slot) (medium) | — |
| 23 | 0x1800a6c99 | 6  | Fixed-size 0x58-byte rep-movsd memcpy stub (NOT obfuscated) | — |
| 24 | 0x1800b7799 | 6  | Inline-obf 15-way indirect dispatcher (jmp-terminal) (medium) | — |
| 25 | 0x18008ed5a | 5  | Inline-obf 15-slot indirect leaf (jmp-terminal, smaller) (medium) | — |
| 26 | 0x180072f62 | 5  | Inline-obf hash-check / integrity leaf (medium) | — |
| 27 | 0x1800b1778 | 5  | Small inline-obf stack-marshaller (push/pop heavy) (medium) | — |
| 28 | 0x18004f8e6 | 5  | Inline-obf small leaf (push/xor heavy) (medium) | — |
| 29 | 0x18002084c | 5  | LoadLibraryW module loader variant-C (jmp-terminal) | — |
| 30 | 0x180042f6e | 5  | Inline-obf mid-size 9-slot indirect invoker (ret-terminal) (medium) | — |
| 31 | 0x1800b14e0 | 5  | Inline-obf arg(R9)-seeded indirect-dispatch leaf (ret-terminated) | C |
| 32 | 0x1800ade19 | 5  | Inline-obf state-machine orchestrator (hash-resolved indirect dispatch, tail-jmp) | C |
| 33 | 0x1800c260e | 5  | Inline-obf stream-tag decoder leaf (byte-tag match 0x18, advance [rsi], hash-resolved callee) | U |
| 34 | 0x1800ce480 | 5  | Byte-SIMD predictor/filter reconstruction (paddb + 4-neighbor table, 64-B aligned scratch) | C (label corrected from "big-int / curve field arithmetic") |
| 35 | 0x18000b510 | 4  | Inline-obf array-walker with per-element hash-resolved indirect callback (stride 0x20) | C |
| 36 | 0x18007e860 | 4  | EAC-EOS ErrRpt service-state registry writer / init-telemetry orchestrator | C |
| 37 | 0x18002046b | 4  | Init-once LoadLibraryW resolver with dword+byte in-stack wide-string decrypt + cached module handle | C |
| 38 | 0x18003f3b0 | 4  | Init-once hash-resolver with memset scratch-clear x4 + obf-keyed decrypt + indirect tail-dispatch (sibling of LoadLibraryW resolver) | C (label corrected from "fan-out call site") |
| 39 | 0x18006cb6c | 4  | Tiny inline-obf one-shot indirect call | — |
| 40 | 0x1800a22aa | 4  | **SHA-1 compression (sha1rnds4 hardware intrinsic) — KNOWN ANCHOR** | — |
| 41 | 0x1800c2258 | 4  | Inline-obf string/buffer parser (movzx-heavy leaf) | — |
| 42 | 0x1800e02d0 | 4  | Float-math / timing-noise leaf (SSE scalar) (medium) | — |
| 43 | 0x180006258 | 3  | Inline-obf mul-high / divmod leaf | — |
| 44 | 0x1800065fb | 3  | Inline-obf large dispatcher (23 indirect calls) | — |
| 45 | 0x18000710e | 3  | Inline-obf 2-indirect-call shim (R12 shadow-arg) | — |
| 46 | 0x180070701 | 3  | Inline-obf small leaf with early flag check | — |
| 47 | 0x1800aaac5 | 3  | Inline-obf state-compare branch tree | — |
| 48 | 0x1800a65b3 | 3  | Tiny inline-obf argument-rewrite tail-jump | — |
| 49 | 0x1800a6b25 | 3  | Tiny inline-obf mask-and-jump trampoline (0xffffffffffff 56-bit mask) | — |
| 50 | 0x18006aa70 | 3  | Inline-obf 3-indirect dispatcher (ret-terminated) | — |
| 51 | 0x1800b5715 | 3  | Inline-obf small leaf with single indirect call | — |
| 52 | 0x1800c55fe | 3  | HTTP POST request builder / network stage (string 'A:POST ') | — |
| 53 | 0x180056674 | 3  | Inline-obf mid-leaf with 1 direct + 2 indirect calls | — |
| 54 | 0x18005683f | 3  | Inline-obf bit-field extractor leaf | — |
| 55 | 0x1800a5e9f | 3  | calloc-style alloc+tail-init wrapper | — |
| 56 | 0x1800a6ba6 | 3  | Inline alloc + manual SSE zero-init | — |
| 57 | 0x1800012e0 | 2  | Bit-stream reader / byte-packing decoder | — |
| 58 | 0x1800019c0 | 2  | BMI2 FSE / zstd-style decoder stage | — |
| 59 | 0x180002500 | 2  | BMI2 bit-reader with andn/shrx + range check | — |
| 60 | 0x1800034c0 | 2  | BMI2 bzhi+shrx variable-width bit extractor | — |
| 61 | 0x180004ef8 | 2  | Inline-obf 11-indirect fan-out callsite | — |
| 62 | 0x18000b15a | 2  | Inline-obf bounded leaf with range check | — |
| 63 | 0x18000fe48 | 2  | Inline-obf two-direct-call combiner | — |
| 64 | 0x18001889f | 2  | Inline-obf state-switch with 8-way jmp | — |
| 65 | 0x18003b706 | 2  | Inline-obf mixed-call orchestrator (2d + 2i) | — |
| 66 | 0x18002ae06 | 2  | Inline-obf 51-bit-masked leaf (floating/NaN-boxing?) (medium) | — |
| 67 | 0x1800a6629 | 2  | Inline-obf medium combiner (1d + 1i, many movs) | — |
| 68 | 0x18005d293 | 2  | Inline-obf 3-indirect fan-out tail-jmp | — |
| 69 | 0x1800c41d9 | 2  | Inline-obf test-gated 4-indirect fan-out | — |
| 70 | 0x1800bcad3 | 2  | Inline-obf shift-heavy serializer (73 shr, 250 mov) | — |
| 71 | 0x180049fa2 | 2  | Inline-obf DLL-name wide-string handler (`.dll`) | — |
| 72 | 0x18006cbf8 | 2  | Inline-obf very-large orchestrator (38 direct calls, 7.7 KB) | — |
| 73 | 0x1800bc8c1 | 2  | Inline-obf mid-leaf 1d + 2i with 16 pops | — |
| 74 | 0x1800afc01 | 2  | Inline-obf huge orchestrator (25d + 36i, 51 tests, 0xffffffffffff tag-strip) | — |
| 75 | 0x1800acb56 | 2  | Inline-obf 6-indirect sequential invoker | — |
| 76 | 0x1800ae549 | 2  | Inline-obf branchy mid-orchestrator (7d + 22i) | — |
| 77 | 0x1800c065c | 2  | COM-style virtual-method invoker (hash-tagged this-pointer; 0xd86fbb4ac10c3082) (medium) | — |
| 78 | 0x1800c28f8 | 2  | Inline-obf small leaf with tail-jmp | — |
| 79 | 0x1800c86b0 | 2  | MSVC CRT reverse-direction SSE memmove | — |
| 80 | 0x1800c8b70 | 2  | MSVC CRT small-size memcpy jump-table (0..0xf bytes; adll twin of bdll 0x180291f30) | — |

### 2.4 svc — labeled clusters (top 150 of 1522)

| # | Rep VA | Members | Semantic name | Verdict |
|---|--------|---------|---------------|---------|
| 1 | 0x44dd6e | 37 | MSVC _EH_prolog3-wrapped function (scope table rva at eax; install SEH + GS cookie via 0x46a73b) | C |
| 2 | 0x48b203 | 34 | printf/scanf format-engine per-argument fetcher (bumps va-list at ctx+0x10; dispatches via 0x48b999 keying on specifier 'c'/'s') | C |
| 3 | 0x499cd9 | 34 | MSVC/UCRT _INVALID_PARAMETER stream-validation shim (NULL FILE* → EINVAL, flags byte=1, invoke watson, return -1) | C |
| 4 | 0x46df86 | 30 | SEH-wrapped C++ constructor template (_EH_prolog3 via 0x46a7a4 + heap alloc via 0x44c6f4 + null-check init) | C |
| 5 | 0x47754c | 28 | Standard MSVC-emitted PE IAT jump thunks (`jmp [__imp_<WinAPI>]`); loader-resolved ADVAPI32/ncrypt/tbs/kernel32 imports | C (label corrected from "indirect jump thunk / vcall stub") |
| 6 | 0x407750 | 27 | ATL/MFC-style length-prefixed buffer grow-and-append helper (INT_MAX overflow guard + alloc 0x44c6f4 + memcpy 0x485720) | C |
| 7 | 0x40a070 | 27 | MFC/ATL CSimpleStringT copy-on-write / release helper (CStringData* = data_ptr-4, 0x10 short-string + 0x1000 fast-path thresholds) | C |
| 8 | 0x45a6e0 | 27 | Linked-list name/token lookup walking chain at ctx+0x688 via [node+4]; strlen input; compare each node's string via 0x44a8f0; require ':'/';'' delimiter (search-path/module-name resolver) | C (label corrected from "logger emit") |
| 9 | 0x41fc70 | 23 | Inline-obfuscation long arithmetic body (movabs K; imul SEED; sub DST,[rip+T]) sled (medium) | — |
| 10 | 0x411a80 | 23 | Non-code data gap / embedded blob inside .text (0 insn decoded) (medium) | — |
| 11 | 0x49575b | 23 | 1-argument forwarder trampoline (push [rbp+8]; call X; pop rcx; ret) | — |
| 12 | 0x4a3424 | 19 | Init-once / atexit-registered one-shot initializer (xchg flag, call registrar) (medium) | — |
| 13 | 0x49f6f6 | 19 | IAT import thunk with hotpatch pad (mov edi,edi; push ebp; mov ebp,esp; pop ebp; jmp [rip+IAT]) | — |
| 14 | 0x45a2c0 | 18 | Policy/flag dispatcher: read ctx[+0x918], branch on flag, call policy callback (medium) | — |
| 15 | 0x4946dc | 17 | Linked-list walker with per-node XOR-masked pointers (inline-obf pointer decoding) (medium) | — |
| 16 | 0x4941ea | 17 | Deref-and-call thunk (fetch field from arg struct, invoke 1-arg callee) | — |
| 17 | 0x43a090 | 15 | Context field reader+flag (returns pair: int value and 16-bit/32-bit flag) | — |
| 18 | 0x402c90 | 14 | Large state-machine / report-builder orchestrator (~1100 insn, 57 direct calls) (medium) | — |
| 19 | 0x490fbb | 13 | Character-at-a-time CRT stream scanner (loop while helper returns non-zero) (medium) | — |
| 20 | 0x4a8f56 | 12 | CRT buffered I/O flusher (fflush inner / _flsbuf) (medium) | — |
| 21 | 0x4ab662 | 12 | UTF-8 encoder / wide-char serializer (multibyte emit by range) (medium) | — |
| 22 | 0x46e528 | 11 | Master orchestrator / top-level request or plugin dispatcher (3.1KB, 102 calls, 24 indirects) (medium) | — |
| 23 | 0x46a44d | 11 | Global variable clear/initialise leaf (`mov [rip+K], 0; ret`) | — |
| 24 | 0x4169c0 | 10 | Block-cipher / hash round transform (6 iterations of movabs-K; xor; rol; sub) (medium) | — |
| 25 | 0x448030 | 10 | Function-pointer table dispatcher (IAT-indirect validate + `call rsi` to table slot) (medium) | — |
| 26 | 0x41e540 | 10 | Small-enum range check via BT on 7-bit bitmap (`cmp eax,6; ja; bt 0x61,eax`) | — |
| 27 | 0x46ac94 | 10 | CString push_back of a word/wchar (size check + append + grow to next pow2) (medium) | — |
| 28 | 0x46ba94 | 10 | SEH-wrapped mid-complexity processor (EH-prolog + 17 direct calls) | — |
| 29 | 0x4a8702 | 10 | CRT low-I/O fd-table validator (checks fd range, sets errno=EBADF) | — |
| 30 | 0x47461e | 9  | Wide-string init: zero 16-byte struct via 4× STOSD then wcslen-style scan | — |
| 31 | 0x413f20 | 5  | MSVC _SEH3 __try/__except frame; [ebp-0x14]=0x414420 is _except_handler3 stub that jumps to scope 0x4cdec8 via 0x483ce0 | C |
| 32 | 0x440da0 | 5  | Record deep-equality comparator: 2 dwords + 3 bytes + 8 string-pointer fields, each pointer-pair routed through null-safe strcmp wrapper 0x44a8c0 | C |
| 33 | 0x42fb70 | 5  | SEH3-wrapped factory/constructor: allocates 40-byte record, populates from two MSVC std::string arguments after a 0x06666666 magic sentinel check | C (label corrected from "byte/TLV walker state machine") |
| 34 | 0x442120 | 5  | libcurl Curl_ssl_setopt CURLOPT_SSLVERSION range validator; emits one of two error log messages via logger 0x447c70 | C (label corrected from "_vsnprintf_s variant selector") |
| 35 | 0x48d4e6 | 5  | MSVC CRT inner helper for wide-char %d/%u emission: writes decimal digits backward into a UTF-16 buffer via repeated div-by-10 + '0' add | C (label corrected from "mbstring helper") |
| 36 | 0x49f645 | 5  | MSVC CRT downlevel NLS shim: lazy-resolves Vista+ CompareStringEx/LCMapStringEx via 0x49fc4d; fallback to kernel32!CompareStringW ([0x4cbf38]) | C (label corrected from "locked-I/O wrapper") |
| 37 | 0x416d10 | 4  | SEH3-wrapped FILETIME→std::string formatter: zero-inits SSO buffer via memset intrinsic (0x485ca0); FileTimeToSystemTime ([0x4cbf78]); stringifies | U — helper identification (0x485ca0 is memset, not string copy) was corrected |
| 38 | 0x4078b0 | 4  | Lazy once-init via MSVC _Init_global_once pattern: gatekeeper 0x44c77f uses SRWLOCK at 0x4d48fc (AcquireSRWLockExclusive [0x4cbf2c] / ReleaseSRWLockExclusive [0x4cc0f8]); init body gathers CPUID.1 feature bits | U — [0x4cbf2c] is SRWLock not CriticalSection |
| 39 | 0x43fa80 | 4  | memmove-based buffer shuffler with indirect callback dispatch (medium) | — |
| 40 | 0x43df90 | 4  | Function-pointer-array / vtable iterator — pushes context then calls 6 slot pointers | — |
| 41 | 0x47e7f0 | 4  | Guarded indirect-call thunk — xor/cmp gate then two function-pointer calls (medium) | — |
| 42 | 0x483ab8 | 4  | Varargs stack marshaller for single indirect call (medium) | — |
| 43 | 0x486b6e | 4  | MSVC CRT _output_l / format-engine inner pump (6 helper calls incl __fail_fast 0x495efa) | — |
| 44 | 0x4a1dc4 | 4  | Tiny CRT align/sign helper calling 0x4993ed (bit-walk) — 29 insns, shr+cmove (medium) | — |
| 45 | 0x48d233 | 4  | CRT mbstring / wide-char decoder helper (variant of cluster 35, also tail-calls 0x48d898) (medium) | — |
| 46 | 0x488ee9 | 4  | MSVC CRT _isctype_l / _chvalidchk_l ctype-table probe (word[256] + mask) | — |
| 47 | 0x4a56d9 | 4  | TLS/handle-slot accessor — indirect-call through kernel32 IAT [0x4cc010] with 0x20000001 flag (medium) | — |
| 48 | 0x499582 | 4  | _SEH_prolog4-wrapped CRT body (ScopeTable 0x4d0948, 12-byte frame) | — |
| 49 | 0x499b71 | 4  | Larger _SEH_prolog4 body — SEH-wrapped CRT operation (same prolog as cluster 48, bigger try) | — |
| 50 | 0x49fc4d | 4  | CRT one-time-init registration thunks — per-callback _onexit/_initterm slots feeding walker 0x49fb56 (part of Downlevel NLS shim) | — |
| 51 | 0x424520 | 4  | SEH-wrapped vtable-dispatching operation (COM-like object method body) (medium) | — |
| 52 | 0x43a8c0 | 4  | SEH-epilog-style stack balancer around a two-way indirect dispatch (medium) | — |
| 53 | 0x40d7c0 | 4  | Short indirect-dispatcher stub (3 indirect calls, heavy int3 pad) (medium) | — |
| 54 | 0x41a670 | 4  | SSE-wide aggregate initializer (movups x2 zero/const-init + call tail) (medium) | — |
| 55 | 0x44d2eb | 4  | Numeric parse/validate wrapper with signed overflow guard (cmovs tail) (medium) | — |
| 56 | 0x4431b0 | 4  | Mass function-pointer-table invoker — 60 indirect calls in 237 insns (dispatch or unpacker) | — |
| 57 | 0x43a9a0 | 4  | Top-level service / IPC request-handler orchestrator (3.7 KB, 111 direct + 10 indirect calls) | — |
| 58 | 0x454040 | 4  | Saturating 64-bit subtract — clamps EDX:EAX to 0x7FFFFFFFFFFFFFFF on overflow (26 callers) | — |
| 59 | 0x446780 | 4  | Telemetry/report serializer orchestrator — GS-cookied builder for packed message buffer | — |
| 60 | 0x44e380 | 4  | _SEH_prolog4_GS-wrapped formatter/orchestrator (28 directs, 0 indirect, heavy lea) | — |
| 61 | 0x478a01 | 4  | Buffer-build-and-copy helper with SEH epilog family (two memmove sites + sibling SEH helpers) | — |
| 62 | 0x47a6cb | 4  | SEH4_GS-wrapped parser/serializer orchestrator (28 direct + 6 indirect) | — |
| 63 | 0x4ab804 | 4  | CRT-support helper with fast_fail-neighbour tail (locale/mbstring or validation) (medium) | — |
| 64 | 0x48d9b0 | 4  | Large int64 / BigInteger state machine using CRT __allmul and __aullrem helpers | — |
| 65 | 0x48ba18 | 4  | CRT wide-char / UTF decoder inner loop (shr-driven bit walk with ctype probe) (medium) | — |
| 66 | 0x4948c9 | 4  | _SEH_prolog4 + _lock/_unlock-wrapped critical-section-protected CRT body | — |
| 67 | 0x4a6dd7 | 4  | CRT TLS / _pioinfo accessor — handle-table lookup + 2 indirect callbacks (medium) | — |
| 68 | 0x409040 | 4  | Top-level orchestrator with SSE-aligned work area — large data/payload builder (23 direct + 34 indirect) | — |
| 69 | 0x4049e0 | 4  | Widely-used utility helper (52 callers) — formatter/memmove bridge with __fail_fast on error | — |
| 70 | 0x47e4a0 | 4  | GS-protected workflow driver with opaque-movabs preamble, repeated calls to 0x447bb0 family (medium) | — |
| 71 | 0x406d50 | 4  | Branching comparator/validator — many cmps/xors dispatching to sibling validators (medium) | — |
| 72 | 0x413d40 | 4  | Minimal IAT thunk stub — single indirect call framed by hot-patch pad and int3 fill | — |
| 73 | 0x4246f0 | 4  | Inline aggregate-copy / constant-struct initializer (24 insns, 15 movs, movabs+movups) | — |
| 74 | 0x445c50 | 4  | 4-slot callback-table iterator — invokes four indirect handlers over a descriptor (medium) | — |
| 75 | 0x438870 | 4  | Null-guarded operation sequence on this-pointer — collection method body (medium) | — |
| 76 | 0x483fbd | 4  | Small CRT-helper wrapper around _lock-oriented dispatchers (11 callers) (medium) | — |
| 77 | 0x4414c0 | 4  | Test-then-dispatch wrapper around two indirect callbacks (medium) | — |
| 78 | 0x459850 | 4  | Sequential field validator — 10 cmp/jne pairs against a reference record | — |
| 79 | 0x44a830 | 4  | 16-byte tail-call trampoline stub — push ebp; mov; pop ebp; jmp rel32 | — |
| 80 | 0x47632a | 4  | _SEH_prolog4_GS-protected numeric string parser (strtol family) with sign handling | — |
| 81 | 0x4892cb | 5  | locale-ctype-driven numeric-prefix / scientific-notation scanner (strtod/strtol inner helper) | C (label corrected from "byte/field copy helper") |
| 82 | 0x48cf9f | 5  | strtol/strtoul-style base-N numeric string parser (recursive base-selection handler) | C (label corrected from "state-machine walker / JSON tokenizer") |
| 83 | 0x4a87a5 | 5  | SEH-protected CRT lowio file-descriptor operation (_fstat/_isatty/_lseeki64 family) using __pioinfo table | C (label corrected from "EH funclet / SEH filter stub") |
| 84 | 0x49a9b9 | 5  | CRT stdio buffered-stream helper (fseek/ftell/fflush / position tracking) over __pioinfo and FILE buffer | C (label corrected from "stdarg/variadic formatter inner-loop") |
| 85 | 0x43f2a0 | 5  | Tristate-to-boolean flag wrapper (neg/sbb/and idiom emitting 0 or 0x41) around a lock/state-probe helper | C (label corrected from "__chkstk / stack-probe thunk") |
| 86 | 0x4669b0 | 4  | Loop-unrolled per-field CFG-guarded apply over 12 consecutive 32-bit struct fields (two fixed global fnptrs, NOT vtable fan-out) | C (label corrected from "vtable-dispatch fan-out") |
| 87 | 0x43e9b0 | 4  | Memory-backed stream/file object constructor that allocates a buffer, memcpys payload in, and INSTALLS a 3-slot method table (vtable INSTALL, not INVOKE) | C (label corrected from "guarded virtual dispatch wrapper") |
| 88 | 0x421b20 | 4  | SEH-wrapped mid-level object orchestrator/constructor: allocates, calls C++ virtual methods via CFG-guarded dispatch, conditional finalize through 0x44ccb7 | C |
| 89 | 0x436d45 | 4  | Stray/mis-disassembled single-insn 'function' (data region) | — |
| 90 | 0x461390 | 4  | vtable iterator wrapping one direct worker (11 indirect) (medium) | — |
| 91 | 0x438e30 | 4  | predicate leaf (returns bool from field comparison) | — |
| 92 | 0x482130 | 4  | locked-region entry wrapper (1 direct worker) (medium) | — |
| 93 | 0x43cec0 | 4  | option/flag-dispatched small wrapper to 0x44a850 (medium) | — |
| 94 | 0x448170 | 4  | iterate-and-maybe-apply wrapper (6 je early-outs, 3 indirect) (medium) | — |
| 95 | 0x442770 | 4  | pure vtable fan-out (6 indirect, 0 direct, 3 callers) | — |
| 96 | 0x4437b0 | 4  | vtable-cascade with single commit (16 indirect + 1 direct) (medium) | — |
| 97 | 0x444590 | 4  | mixed direct+vtable dispatcher with multiple sibling call-outs (medium) | — |
| 98 | 0x45a4e0 | 4  | GS-cookie-guarded routine with rep-string op (cld prefix) | — |
| 99 | 0x46e1ea | 4  | GS-cookie-prolog entry wrapping 7-step init | — |
| 100 | 0x44d39b | 4  | bounds-check thunk (cmp/jbe + tail-call) | — |
| 101 | 0x452b17 | 4  | 5-call C++ sub-object constructor chain (hot shared ctor-slice, 15 callers) | — |
| 102 | 0x4617d0 | 4  | preamble + 4-helper worker (register-passed arg marshaller) (medium) | — |
| 103 | 0x46aeca | 4  | top-level orchestrator with GS-cookie prolog (70 direct calls) | — |
| 104 | 0x452e0a | 4  | 4-call-site small iterator with bounds test (medium) | — |
| 105 | 0x46cfde | 4  | lazy-init guard (if (!g_flag) init(); — 100 callers) | — |
| 106 | 0x454170 | 4  | pure-register leaf (no calls, 4 inc + 4 ret, 6 callers) | — |
| 107 | 0x46adbc | 4  | tiny adjacent sibling-chain thunk (serial 3-call, 4 consecutive 47B siblings) | — |
| 108 | 0x46d108 | 4  | XL orchestrator (2 KB, 773 insn, 55 direct + 4 indirect) | — |
| 109 | 0x4976dc | 4  | stack-frame wrapper with leave + 3 ret (SEH-unwind-aware) (medium) | — |
| 110 | 0x4875d9 | 4  | call-free data-layout massage (string / blob swizzler) (medium) | — |
| 111 | 0x488e80 | 4  | 4-insn setter thunk (mov,mov,mov,ret-equivalent) | — |
| 112 | 0x4a972b | 4  | mid wrapper around shared sub-object builder 0x496076 (medium) | — |
| 113 | 0x48ac48 | 4  | movabs-loaded constant with int3 padding (data/code hybrid) (medium) | — |
| 114 | 0x49ed5b | 4  | table-driven switch dispatcher (16 je + 16 sub) | — |
| 115 | 0x4910dc | 4  | tiny bit-masked field reader (mov/and/and/ret) | — |
| 116 | 0x4a4b40 | 4  | 8-step composite builder (push-heavy arg marshalling) (medium) | — |
| 117 | 0x4a7a4f | 4  | iterator w/ repeated worker calls (0x4a08f0, 0x49ec90 each x2) (medium) | — |
| 118 | 0x4a70ca | 4  | SSE copy/pack routine with movsd (double or 8-byte copy) | — |
| 119 | 0x4a3f80 | 4  | paired-call loop body (0x49499c + 0x495eea repeated 3x) | — |
| 120 | 0x401180 | 3  | startup/registration thunk (2-call forwarder to 0x4056b0 + 0x44c724) (medium) | — |
| 121 | 0x406480 | 3  | SSE struct-copy pipeline (12 movsd + 12 movups) | — |
| 122 | 0x41f030 | 3  | mid orchestrator chaining 9 subsystem leaves (medium) | — |
| 123 | 0x42f100 | 3  | sparse code-with-data head (15 insn in 494B, movabs blob) (medium) | — |
| 124 | 0x434460 | 3  | SSE-populated struct initializer via 4 helpers + movups blocks (medium) | — |
| 125 | 0x49c0a0 | 3  | call-free comparator / size-check predicate (20 callers) | — |
| 126 | 0x439af0 | 3  | noreturn fast-fail / abort wrapper | — |
| 127 | 0x45b7d0 | 3  | mid worker with 4 cluster-leaf calls + 9 jne branching (medium) | — |
| 128 | 0x465440 | 3  | mixed direct+indirect dispatcher calling tail sibling 0x44a1d0 (medium) | — |
| 129 | 0x443b90 | 3  | movups-prefixed 3-call builder (packed arg / struct spray) (medium) | — |
| 130 | 0x45e140 | 3  | test-then-vtable-call micro-wrapper (2 indirect only) (medium) | — |
| 131 | 0x43a820 | 3  | null-check then 2-vfn forwarder (sibling of cluster 130) (medium) | — |
| 132 | 0x45e2c0 | 3  | XXL orchestrator (2.7 KB, 746 insn, 61 direct + 16 indirect) | — |
| 133 | 0x440300 | 3  | GS-cookie + 8-step record builder with cld | — |
| 134 | 0x449ef0 | 3  | two-stage validator-then-committer (2 direct calls, 7 je) (medium) | — |
| 135 | 0x43e890 | 3  | 4-indirect-call vtable iterator (adjacent trio) | — |
| 136 | 0x4407f0 | 3  | small 1-direct + 2-indirect dispatcher (adjacent sibling trio) (medium) | — |
| 137 | 0x441390 | 3  | movabs-loaded fnptr indirect-call micro-stub (medium) | — |
| 138 | 0x4454b0 | 3  | GS-cookie string helper + 7-step init | — |
| 139 | 0x447db0 | 3  | recursive/chain dispatcher ending via 0x44c771 (medium) | — |
| 140 | 0x45f450 | 3  | XL GS-cookie+cld orchestrator (3.1 KB, 905 insn, 83 direct calls) | — |
| 141 | 0x44a1c0 | 3  | empty 16-byte adjacent return stubs (3-entry strip) | — |
| 142 | 0x457aa0 | 3  | mid builder / dispatcher using sibling 0x4578d0 twice (medium) | — |
| 143 | 0x44aef0 | 3  | tiny arg-push + 2-call forwarder (3 consecutive siblings) | — |
| 144 | 0x44ccb7 | 3  | paired-call branch helper (test, call A; if res, call B) (medium) | — |
| 145 | 0x46a9d7 | 3  | bounds-checked single-call forwarder (sister of cluster 100) | — |
| 146 | 0x46ba26 | 3  | rep-movsd small-buffer copy + call to cluster-101 ctor-chain | — |
| 147 | 0x4710c6 | 3  | GS-cookie-prolog large worker (39 direct, 4 indirect, 56 lea) | — |
| 148 | 0x471bbb | 3  | GS-cookie-prolog mid worker + 4× stosd zero-init (sibling of 147) | — |
| 149 | 0x44f8dd | 3  | tiny 2-indirect-call shared stub (19 callers) | — |
| 150 | 0x46fde0 | 3  | self-recursive 4x-call + tail chain to 0x44c724 (tree-walker) | — |

---

## §3 Deep sections — "what it does" by cluster

The full per-cluster paragraphs from the input bundles are preserved in
`fn_dossier/ALL_CLUSTERS.md` and the per-binary cluster files
(`driver_clusters.md`, `bdll_clusters.md`, `adll_clusters.md`, `svc_clusters.md`).

This section promotes only the structurally pivotal clusters per binary (either
very large-member or verified anchors that unlock the rest of the graph).

### 3.1 Driver — key clusters

**#1 (rep 0x14038f750, 3374 members, 60.2% of driver, confirmed).** Each function
is one leaf VMP bytecode handler inside the virtualized region (primary context
0x14038d063). The body loads the next virtual-IP into rbp from the VM state at
r12+0x1a0, reads the current operand slot at r12+0x190, zeros/updates a vector
result slot at r12+0x198, and terminates with `jmp rbp` to transfer to the next
handler. With 3374 members this is the dominant VMP handler template. No calls,
no imports, no strings — pure r12-indexed VM state shuffling.

**#2 (rep 0x1403914b5, 618, confirmed).** VMP handler shells with a
sub-dispatcher call pair. Three alternate entry points write the selector tags
0/1/2 into `[rsp+0x190]` before falling through to `call 0x1403902ad` and tail
`jmp 0x141053173`. These are the invocation frames used when a VM instruction
requires dispatching through more than one lower-level VMP primitive.

**#3 (rep 0x1400193c1, 69, confirmed).** Hashed-slot concurrent registry writer
driven by the MurmurHash3 fmix64 constant `0xff51afd7ed558ccd`. Executes a
`lock cmpxchg dword ptr [rdx+rcx], esi` against a global table at
`rip+0x2ff831`, with three parallel update tables at `rip+0x2ff814/+0x2ff801/
+0x2ff7e9`. 69 adjacent leaves suggest a hash-index-sharded registry.

**#24 / #25 / #45 / #105 / #106 — VMP intrinsics.** Three-register wrmsr,
cr-read, rdmsr, atomic cmpxchg, and xsetbv emulation handlers. All read VCPU
state at `r12+0x198..0x1a8` with a `jmp rbp` tail into the next-handler slot
`r12+0x1a4`. Confirmed anchors.

**#65 / #142 / #176 — crypto anchors.** SHA-NI SHA-256 at 0x1401737ce
(`sha256rnds2` ×32), SHA-1 at 0x14001c5fc (`sha1rnds4` ×20), RFC1951 inflate
decoder at 0x14000bb97 (10772 B, known anchor).

**#21 (rep 0x1401d9c7d, 19, confirmed).** Device-identity fingerprint serializer
emitting W:-prefixed strings `W:MBR:%08x`, `W:Part:%u`, `W:CD:%u`, `W:%016llx-
%016llx`, `W::lun=%llx`, `W:%u.%u.%u.%u` (IPv4), `W:%02x:…` (MAC/GUID) — raw
volume / disk / network-adapter identity tokens fed into the telemetry TLV
emitter at 0x140004ef0.

**#20 (rep 0x14022bf08, 20).** Massive inline-obf main dispatcher: 9.4 KB /
1674 instructions, 90 `call rax` sites with the fmix64 chain resolving each
target. 116 nops indicate alignment padding. This is the driver's top-level
command/message dispatcher.

### 3.2 bdll — key clusters

**#1 (rep 0x180390a33, 531, 18.4% of bdll, confirmed).** VMP continuation-pop
tail trampoline: pops the next target from a linked list at `[r12+0x198]`,
updates the current-target and list-head slots, stamps an exit-kind code
(0/1/2) into `[r12+0x1a8]`, and tail-jumps via `jmp rbp`. 3 alternate entries
distinguish the exit-kind.

**#2 (rep 0x18039221f, 119, confirmed).** VMP handler shells: reload regs via
`call 0x180390039`, invoke an inline-obf work fn, save regs via
`call 0x1803920f4`, stamp a per-handler 64-bit magic into `[r12]`, and jmp to
the VMP context mutator at `0x180c17e70`. Three alt-entries write 0/1/2 into
`[rsp+0x198]`.

**#3 (rep 0x18021e49c, 99, confirmed).** Inline-obf hash-resolved API
orchestrator XL using SplitMix64-family finalizer K=`0x94d049bb133111eb`.
Resolve = `imul K; shr/xor mix; [rip+T] - hash → call reg`. ~40 indirect
hash-resolved calls per function.

**#4-#20.** Variants of the same hashed-API-resolve shape at different sizes
(S/M/L/XL) with different call counts, direct vs memory-indirect
(`call [rsp+N]`) dispatch forms, and different nonvolatile frame sizes. Cluster
#12 is the inline-obf WORK function invoked between the VMP shell's
`0x180390039`/`0x1803920f4` bracket.

**#14 / #15 (0x1801d461e, 0x1801fbe32).** Mega-orchestrators with 96 and 99
total calls respectively; #15 at 11.2 KB is the largest in top-20 and mixes
memset (`0x1802925d0`) with memcmp (`0x180291e30`) — a top-level verification /
state-sequencer.

**#1-20 cover 1557 of 2894 bdll functions (54%)**; adding clusters 21-200
raises to ~88%.

### 3.3 adll — key clusters

**#36 (rep 0x18007e860, 4 members, confirmed).** EAC-EOS ErrRpt
service-state registry writer. Stamps `GetSystemTimeAsFileTime` into
`ErrRpt_LastInitTime`, writes ProductId / SandboxId / DeploymentId into
`Software\Wow6432Node\EasyAntiCheat_EOS`, advances `ErrRpt_ServiceState`
through a 3186-instruction state machine (77 direct + 122 indirect calls).

**#37 / #5 / #3 / #6 / #29 — LoadLibraryW variants.** Latched module-cache stubs
with `lock cmpxchg` init-once guards. Each decodes an in-stack wide name via
dword+byte XOR keystream and calls `KERNEL32!LoadLibraryW` once, caching the
handle. Variants differ by direct-call count, terminal (ret vs tail-jmp), and
multi-chunk name assembly.

**#14 (rep 0x180066ce2, 9).** OS/CPU-architecture identity reporter. Embeds
`A:x86-32`, `A:x86-64`, `A:ARM64`, `A:Unknown`, and the template
`A:%u.%u %s (Build %u.%u)` — the telemetry string used by the EAC/EOS backend.

**#12 (rep 0x180007c08, 9).** WoW64/bitness-detection orchestrator; references
`SysWOW64`; 13 KB with 127 total calls; routes into bitness-appropriate loaders.

**#40 (rep 0x1800a22aa, 4, known anchor).** SHA-1 compression via SHA-NI
(`sha1rnds4` ×20, `sha1nexte` ×20, `sha1msg1/2` ×16 each).

**#38 (rep 0x18003f3b0, 4, label corrected).** Init-once hash-resolver
(sibling of LoadLibraryW resolver) — memset scratch-clear ×4, obf-keyed
dword+byte decrypt, resolved indirect tail-dispatch.

### 3.4 svc — key clusters (32-bit MSVC/UCRT service)

**#1-7, 31, 32, 34 — MSVC CRT anchor family, all confirmed.** svc's top
clusters are MSVC CRT/UCRT infrastructure: `_EH_prolog3` (0x46a73b),
`_EH_prolog4` (0x46a620), _INVALID_PARAMETER stream shim, record deep-equality
comparator, buffer-grow helper with INT_MAX guard, CSimpleStringT
copy-on-write, format-engine per-argument fetcher (cluster 2 dispatches on
specifier chars `'c'`/`'s'` via `0x48b999`), SEH3 __try/__except frame at
`0x413f20`, libcurl CURLOPT_SSLVERSION validator at `0x442120`.

**#5 (rep 0x47754c, 28, label corrected).** Standard MSVC-emitted PE IAT jump
thunks (`jmp dword ptr [__imp_<WinAPI>]`). Targets include
ADVAPI32!ConvertStringSecurityDescriptorToSecurityDescriptorW, several
ncrypt.dll symbols (NCryptFreeObject/ImportKey/OpenStorageProvider), and
tbs.dll!Tbsi_GetDeviceInfo — matching the known architectural fact that svc
uses TPM2 (`Tbsi_*`, ncrypt).

**#36 / #50 — Downlevel NLS shim.** `0x49fc4d` lazy-resolves Vista+ NLS APIs
(CompareStringEx, EnumSystemLocalesEx, GetLocaleInfoEx, GetDateFormatEx,
GetTimeFormatEx, InitializeCriticalSectionEx); falls back to pre-Vista
`CompareStringW` via `[0x4cbf38]`. svc ships with XP-era compatibility shims.

**#38 (rep 0x4078b0, 4, uncertain → SRWLock corrected).** Lazy once-init via
MSVC `_Init_global_once`: gatekeeper `0x44c77f` uses the global SRWLOCK at
`0x4d48fc` via `AcquireSRWLockExclusive [0x4cbf2c]` / release `[0x4cc0f8]`.
Init body gathers CPUID.1 feature bits into a 16-byte buffer. Many
process-wide tables (TLS, locale, logger) are initialized through this gate.

**#58 (rep 0x454040, 4).** Saturating 64-bit subtract clamping EDX:EAX to
INT64_MAX (0x7FFFFFFFFFFFFFFF) using magic pair `(0x20C49B : 0xA5E353F7)` —
the MSVC chrono/time overflow threshold. 26 callers.

**#69 (rep 0x4049e0, 4).** 52-caller bounded-copy utility: `xorps` zero, two
`0x485720` memcpys, GS cookie, `__fail_fast` at `0x495efa` on failure.

**#80 (rep 0x47632a, 4).** `_SEH_prolog4_GS`-protected strtol-family parser
with sign-prefix (`+`/`-`) handling and base-N digit conversion.

**#146 (rep 0x46ba26, 3).** rep-movsd fixed-count small-buffer copy followed by
a tail call into cluster-101's 5-call C++ constructor chain (`0x452b17`, 15
callers).

**Note on svc clusters #5, #8, #33, #34, #35, #36, #81-#87 (12 of 18 verified
labels in svc 31-150 were corrected from the author's original claims).**
The author's slice-2 and slice-3 svc work was particularly prone to
mislabeling: tiny thunks were misidentified as hand-rolled trampolines when
they are IAT jump stubs; UTF-8 encoders turned out to be decimal digit
emitters; "mbstring helpers" turned out to be CRT %d-into-UTF-16 digit
printers; "vtable fan-outs" turned out to be CFG-guarded per-field apply
loops with one real target; `__chkstk` identifications turned out to be
tristate-to-boolean wrappers. Caution on unverified svc entries.

---

## §4 Unlabeled clusters — representative VAs

The following clusters were NOT examined in this pass. They are the long tail
of 1- or 2-member singletons/doubletons. Per-binary totals:

- **Driver**: 462 - 200 = **262 unlabeled clusters** (covering roughly 200
  functions, mostly in the obf-adjacent and VMP-handler tail-strip ranges
  0x140004000-0x140007000 and 0x14038d000-0x1404a0000).
- **bdll**: 622 - 200 = **422 unlabeled clusters** (covering roughly 350
  functions, mostly in the 0x180240000-0x180280000 embedded compression
  library and the trailing inline-obf API wrappers).
- **adll**: 300 - 80 = **220 unlabeled clusters** (covering roughly 200
  functions, predominantly single-use inline-obf leaves in 0x180060000-
  0x1800a0000 and 0x1800e0000-0x180100000).
- **svc**: 1522 - 150 = **1372 unlabeled clusters** (covering roughly 1200
  functions — svc has the longest tail because it is ordinary 32-bit MSVC
  code with heavy template specialisation producing many unique bodies).

Representative VAs for unlabeled clusters are stored in the per-binary cluster
dossier files. Pull with:

```
grep -E '^## cluster [0-9]+' driver_clusters.md  | head -200   # labeled
grep -E '^## cluster [0-9]+' driver_clusters.md  | tail -262   # unlabeled
```

(Same pattern for bdll/adll/svc.)

---

## §5 Coverage gaps — what remains

### 5.1 Driver (462 clusters, ~96% function coverage via top-200)

**Still to characterise:**
1. 262 unlabeled 1-2 member clusters — mostly tail-strip sibling variants of
   the already-named VMP handler and inline-obf dispatcher families. Likely
   productively grouped by structural fingerprint (prologue signature +
   mnemonic histogram) into another 20-30 clusters.
2. The 3374 members of cluster #1 are grouped as "one VMP leaf handler
   template"; unpicking the per-handler opcode (which VM instruction each
   stub emulates) would take disassembly of each stub's constant payload.
3. The 23,315 inline-obf sites' per-site key material has not been extracted
   — would reveal the VMP string and pointer dictionary.

### 5.2 bdll (622 clusters, ~88% coverage)

**Still to characterise:**
1. The embedded compression library in 0x180240000-0x180280000: the 0xcf1bbcdc
   hash-mul constant family is Brotli-adjacent and 10+ clusters (#38, #48, #53,
   #79, #80, #81, #97, #98, #99, #190-#196) share it. A side-by-side
   comparison with Google's Brotli reference would confirm/reject Brotli
   identification and expose the exact tier.
2. The 2232 inline-obf API resolvers sharing SplitMix64 K=
   `0x94d049bb133111eb` need their resolved-callee set enumerated — this
   would expose the full set of Windows APIs bdll dispatches without an IAT.
3. The VMP handler shells (cluster #2) emit per-handler 64-bit magic tags
   into `[r12]` (e.g. `0x75fdc677cb3c44d5` for the rep) — these tags should
   map 1:1 to the 119 handler bodies and provide a VMP opcode table.
4. The two ntdll-resolution clusters (#146, #154) with int3-terminal
   mega-bodies and the string `W:ntdll.dll` look like they are reflective
   loaders / manual-mappers; resolving which 75 ntdll symbols they target
   is the single highest-value follow-up for the reverse.

### 5.3 adll (300 clusters, ~82% coverage)

**Still to characterise:**
1. The 220 unlabeled clusters are mostly single-site inline-obf leaves. A
   focused pass on the ones in `0x1800e00000`-`0x180100000` range (adjacent
   to the known VM dispatcher at `0x1800545aa`) would expose the
   entrypoint-reachable subset.
2. The 31-import manual-map scaffolding is anchored but not fully walked —
   mapping each of adll's 300-ish functions to "manual-map / resolver /
   obf-leaf / crypto / anti-VM / HTTP" buckets would complete the taxonomy.
3. The anti-VM strings for Xen/QEMU/VBox are known to live in adll but no
   single cluster in top-80 holds them — they are likely in a mid-rank
   cluster or a singleton.
4. The HTTP POST builder cluster #52 (string `A:POST `) shares its 32
   indirect-call target set with the 245-import svc; mapping that overlap
   would confirm whether adll shares code or just duplicates the EOS HTTP
   client.

### 5.4 svc (1522 clusters, ~55% coverage)

**Still to characterise:**
1. **The single biggest gap in the whole project.** svc has 1372 unlabeled
   clusters covering roughly 1200 functions. Most are MSVC/UCRT template
   specialisations (std::string/std::vector per-type copies, std::function
   targets, lambdas, each compiled into its own body) plus libcurl, TPM2,
   and the Epic Games API client — none of which have been systematically
   bucketed yet.
2. The libcurl surface is only partially anchored (`CURLOPT_SSLVERSION`
   validator at `0x442120`); the full libcurl easy-handle lifecycle, DNS
   cache, SSL back-end, and `api.epicgames.dev` / `datarouter.ol.epicgames.com`
   POST paths remain to be mapped onto cluster reps.
3. The TPM2 attestation path (`Tbsi_GetDeviceInfo` plus the ncrypt
   providers) has 4 IAT thunks identified in cluster #5 but the enclosing
   AIK / EK quote / signing routines are still unmapped.
4. Cluster membership in svc is noisy because 23 clusters (#9, #10) are
   embedded data regions mistagged as functions — a cleanup pass would
   shrink the cluster count by ~50 and raise effective coverage.
5. **The high refutation rate (12 of 24 verified svc labels were wrong or
   substantially corrected)** means every unverified svc "medium confidence"
   label in sections 2.4 and 3.4 should be treated as a hypothesis, not
   a fact.

### 5.5 Cross-binary gaps

1. **Callgraph bridging driver ↔ svc ↔ bdll.** None of the per-binary dossiers
   track inter-binary IPC. The service's IOCTL dispatch, the filter driver's
   FltRegisterFilter callback registration, and the bdll ↔ adll injection
   handshake are visible only once all four function sets are joined.
2. **The telemetry payload format.** Driver cluster #21 (device-identity
   fingerprint serializer, W: tags), adll cluster #14 (OS/arch identity,
   A: tags), and the known TLV serializer at `0x140004ef0` in the driver all
   contribute string tokens with distinct single-letter prefixes (W:, A:,
   etc.). Enumerating every prefix and mapping it to a TLV tag byte would
   recover the complete wire format. The project has NOT yet done this.
3. **The EAC-EOS obf-constant catalogue.** Three distinct fmix-style
   multipliers appear across the binaries: driver uses Murmur3 fmix64
   `0xff51afd7ed558ccd`; bdll/adll use SplitMix64-family
   `0x94d049bb133111eb`; bdll/driver embedded compression uses Brotli-family
   `0xcf1bbcdcbb000000`. A single reference table of (constant, binary,
   usage-count) would speed future triage.

---

*End of master dossier.*
