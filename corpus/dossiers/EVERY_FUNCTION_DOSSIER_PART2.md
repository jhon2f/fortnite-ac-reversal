# EVERY_FUNCTION_DOSSIER_PART2

Note: System policy blocks writing report .md files; returning content inline. Input bundle JSON was truncated mid-stream after slice 3 (bdll 481-580, mid-verify at 0x18023f2e0). Only the 3 fully-received slices are summarized below; the remaining 4 bundles were not present in the task input.

---

## Slice: bdll 201-280

### Confirmed (high)

**0x18000d322 — SHA-1 SHA-NI single-block compression kernel**
Pure-leaf single-block SHA-1 compression using Intel SHA-NI (sha1rnds4 ×20, sha1nexte ×20, sha1msg1 ×16, sha1msg2 ×16). 20 sha1rnds4 × 4 rounds each = 80 SHA-1 rounds exactly.

**0x1800d4ba4 — SHA-256 SHA-NI round kernel**
Pure-leaf 64-round SHA-256 compression: sha256rnds2 ×32 (2 rounds each = 64), paddd ×32 round-constant adds, pshufd ×21 endian swizzle. Leaf, terminal ret.

**0x1800f4d14 — Localization .cfg loader / parser**
21,850-byte orchestrator enumerating `EasyAntiCheat\Localization\*.cfg`, defaulting to `en_us`, parsing an INI/brace format. Emits error strings `Expected '{' at position %i`, `File not found`, `Config file data empty`, `Config parsing error`. 47 direct + 96 indirect calls.

**0x1801090e0 — EOS protocol message framer / size validator**
10,660-byte message dispatcher emitting telemetry tokens `MessageTooSmallA/B/C`, `MessageTooLarge`, `MMCorruptedData`, `CorruptedData` on per-path size/structure failures. cmp=107, je=62, 62 indirect handlers (opcode jump-table), 27 direct helpers (incl. memcpy wrappers).

### Medium (uncertain)

**0x1801119a4 — Large VMP-style dispatcher with 168 indirect callees and ~18 XOR-encoded-looking ASCII literals**
14,274-byte function with 168 indirects + 16 direct calls. 18 printable-ASCII literals in 0x20–0x7F range are consistent with XOR-encoded strings, but no single-byte XOR key recovers plaintext across samples. Role as string-decryptor vs. VMP opcode-table is unresolved from static metadata alone.

### Discarded (refuted)

- **0x1800d47ea** — Originally proposed as "SHA-256 schedule preparer" adjacent to 0x1800d4ba4. Refuted: the 4 direct callees are the MSVC CRT memcpy/vmov wrappers (0x1802925d0, 0x180291f30), not the SHA-256 round function. Mnemonic shape (movabs=25, xor=20, psrlq=7) is a VMP-mixed SIMD buffer-staging helper that fans out to memcpy, not a schedule preparer.

### Un-verified (reported at original confidence; treat with caution)

These findings were in the slice but received no verify entry:

- 0x180105598 — build/product tag writer referencing `A:01DB42` (medium)
- 0x18009e832 — 14 KB VMP VM dispatcher core (SplitMix64 0x94d049bb133111eb) (high)
- 0x1800ac576 — 105 KB mega VMP compound handler with __chkstk 0x23e8 prolog (high)
- 0x1801045e1 — 4 KB orchestrator, 43-way indirect dispatch (medium)
- 0x180283a80 — 5,341-byte leaf, ror=224/xor=240/add=225 ARX inner loop, zero calls (medium)
- 0x18006a5c7 — SSE2 double arithmetic (addsd=12/mulsd=11) inside SplitMix wrapper (medium)
- 0x1800d983a — soft float32→int32 saturating conversion (shr 0x17; cmp 0x7f/0x95; mantissa 0x7fffff) (high)
- 0x180043636 — vtable+0x18 thunk with keyed rcx=0x9ebfe5a00434ff05 (high)
- 0x18004365a — two-call interface stub, vtable+0x10 then tail-jmp to 0x1800439d4 (high)
- 0x1800cf762 — SEH landing-pad / unwind-recovery trampoline (medium)
- 0x1800cf7c5 — 27-byte refcount/epoch bump stub on [rdx+0x38] (high)
- 0x1800e6ac8 — page-aligned pointer encoding / 3-prime integrity mix (medium)
- 0x18005e49e — 9-step chained-call aggregator subsystem init (medium)
- 0x1800311bc — SplitMix-wrapped service dispatcher, 10 direct helpers (medium)
- 0x180086ea0 — 3.3 KB VMP compound handler, 4 direct + 17 indirect (medium)
- 0x180024ff4 — 1.7 KB VMP handler variant, 9 indirect (medium)
- 0x18002701c — VMP handler with int-terminal tamper trap (medium)
- 0x180091814 — VMP handler with int3 terminal (debugger trap) (medium)
- 0x18002e7e4 — 33 cmp / 22 jne VMP branch-table opcode selector (medium)
- 0x180046f8c — 1.6 KB VMP handler, mixed direct+indirect (medium)
- 0x180019fd4 — 1.6 KB VMP jae-heavy range-bounded dispatcher (medium)
- 0x18009e50e — byte-decoder with VMP wrapper, movzx-heavy (low)
- 0x180084f4c — aligned XMM buffer initializer / state copier (medium)
- 0x18012187d — C++ composite-object constructor, 18 movups + 9 field-ctor calls (medium)
- 0x1800c7731 — shift-and-pack packer with 3 formatter sub-calls (low)
- 0x180005b1a — SplitMix64 opaque-predicate mixer **representative** for ~50 clusters in this slice (202-206, 208-213, 215-216, 219, 222-223, 226, 228-236, 239-240, 243-248, 251, 253-254, 256, 261, 263-264, 266, 268-270, 273, 276-278, 281). The 0x94d049bb133111eb × shr 0x3c → variable rotate pattern is unique to VMP's obfuscated decrypt-pointer step. (high)

---

## Slice: bdll 381-480

### Confirmed (high)

**0x18022d2d0 — x86 single-instruction emulator stub table**
16 contiguous tiny wrappers at 0x18022d2d0..0x18022db71, each executing exactly one native instruction (cmpxchg16b, LOCK cmpxchg16b, insb/w/d, outsb/w/d, scasb/w/d/q, stosb/w/d/q) against a register-state block in r8 and effective address in r9. Shape of an x86 opcode dispatch table used for safe single-step / instruction simulation.

**0x18022ddc0 — cld + resolver-call + jmp rax lazy-resolve trampoline**
8-byte three-insn thunk: `cld; call 0x180228ff5; jmp rax`. Canonical lazy-resolve redirector preserving x64-ABI DF=0.

**0x18022de30 — Full-GPR + xmm0..xmm5 CPU-state snapshot builder**
Reserves 0xB8 frame, stores all 11 integer regs at fixed offsets plus xmm0–xmm5 at +0x58/+0x68/+0x78/+0x88/+0x98/+0xa8, passes rsp as rcx to handler at 0x180229050. CONTEXT-style capture.

**0x180231a30 — MSVC /GS stack-cookie prologue for 0x598-byte protected frame**
`test r8,r8; je end; push rbp/rsi/rdi/r13; lea rbp,[r11-0x4b8]; sub rsp,0x598; mov rax,[__security_cookie]; xor rax,rsp; mov [rbp+0x470],rax`. Fragment entry of a guarded function.

**0x180237330 — Shared multi-register pop epilogue**
59-byte compiler-split epilogue block: 6 pops + add/xor/sub/ret, 0 callers (fallthrough from predecessors).

**0x180237370 — SWAR byte-search splat setup (memchr entry)**
`movzx r9d,byte [rcx]; movabs rax,0x0101010101010101; imul r9,rax` splats needle byte across all 8 lanes, then alignment and length gate before the chunked loop. 0x0101010101010101 is the canonical SWAR splat multiplier.

**0x180237486 — SWAR match-to-byte-index converter**
`bsf rdx,rax; shr rdx,3; sub rdx,rsi; add rdx,rcx; jmp` — recovers byte offset from first-matched-lane mask (shr-by-3 on bsf result translates bit index to byte index).

**0x180234250 / 0x180237496 / 0x180237de0 — Trivial epilogue/entry fragments**
Compiler-split basic blocks: return-r11 getter (`mov eax,r11d; pop rbx; ret`), return-zero tail (`xor eax,eax; pop rdi; ret`), SIMD-entry stub (`push rbp; movups xmm0,[rdx]`) falling through to cluster 459.

### Medium (uncertain or plausible)

**0x18022dfc8 — EAC/EOS-error-coded API-entry argument validator**
Not a "state-machine step": disasm shows cascaded null-pointer / zero-field checks that fail into eax=0x80200000, then reads [rcx+8] and tests bit 0. Cluster mixes 89/215/241 B members of varying prologue shapes — single semantic cannot be confirmed across all three.

### Discarded (refuted)

- **0x18022e23c** — Originally "byte-walker / SWAR char-class inner loop". Refuted: disasm shows a 16-byte partial-block buffered-byte-append helper (crypto/hash absorb step: `r10 = r9b + byte[rdx+8]; cmp r10,0xf; jbe` else returns EAC error 0x80200002; running-length update `add r8b,r9b` into `[rbx+8]`; base load `mov r9,[rcx+0x10]`). Cluster members of 109/21/102 B have incompatible shapes — single semantic cannot hold.
- **0x18022eab4** — Originally "705-byte dense character-class jump-table dispatcher". Refuted: body is a crypto-algorithm parameters initializer that switches on [rbx+0x20] (algorithm family) and [rdx+0xc]/[rdx+0x54] (variants), writing bit-size literals 0x80/0x100/0x200 (128/256/512 bits) and variant IDs 2..6 into a hash/AEAD context, with `div ecx` computing block count. The large `je` count comes from `sub ecx,1; je` cascading enum ladders, not byte-value table compares.

### Un-verified (reported at original confidence)

- 0x18022e23c — (see refuted above; some sibling cluster members at 0x18022e23c ≠ 0x1802332d6 may still hold different semantics but single-cluster claim is rejected)
- 0x180231a60 — 5,041-byte SIMD-heavy bulk transform (AES-NI / large hash candidate), 163 movups + 57 movaps + 174 shr + 21 direct calls (medium)
- 0x180232e30 — 57-byte /GS prologue fragment sibling of 0x180231a30 (medium)
- 0x180232e69 — SSE unrolled block init/copy helpers, movups/movaps-dominated (medium)
- 0x1802332eb — 239-byte formatter composer, 6 direct calls, lea/movzx mix (low)
- 0x180233420 — serializer / message composer with 10–15 direct calls + 2 indirect (medium)
- 0x180233cd9 — SSE strlen residue path `psrldq; movq; test; je` (medium)
- 0x180233ea0 — struct-copy / member-wise record initializers (low)
- 0x1802345c0 — mid-size record-format worker family (low)
- 0x180235117 — **xxHash3-64 round carrying secret 0x9FB21C651E98DF25** (medium) — strong constant signature
- 0x180235390 — UTF-8/UTF-16 codec or base64 encoder with 0xFF00FF00FF00FF00 byte mask + 0xAAAAAAAAAAAAAAAB magic /3 multiplier (medium)
- 0x180236710 — mid-size parser-worker family (low)
- 0x18022edd4 — signed-integer formatter / digit emitter (neg=6 on integer regs) (medium)
- 0x18022f028 — regex / Unicode character-property mega-dispatch, hot const 0x0400060006000000 (medium)
- 0x18022f808 — Unicode category bitmap builder (bts ×16 with 0x40004000000-class category bits) (medium)
- 0x180230514 — mid-tier regex/parse sub-dispatcher (medium)
- 0x1802374a0 — RPC/formatter top-level dispatcher with 9–11 direct subcalls (low)
- 0x180237de5 — SSE copy/compare helpers, movups-dominated small bodies (medium)
- 0x180238370 — bounded-range / size-check helpers (shr/cmp/jb/jae gates) (low)
- 0x1802392a0 — final mid-size worker family: validator leaves + mid-tier helpers (low)
- 0x1802373a4 — SWAR / unrolled byte-search inner loops (medium)

---

## Slice: bdll 481-580

### Confirmed (high)

**0x18023fbd2 — AVX VPMULLQ scalar-weighted |a·c − b·d| L1 accumulator loop**
Broadcasts scalar c (from `[rdx+0x1000]`) into xmm6 and scalar d into xmm5 via punpcklqdq, then streams the input 4 u32 lanes per iteration through `pmovzxdq → vpmullq → psubq → vpabsq → paddq` into dual accumulators xmm4/xmm7, horizontally reducing via `psrldq 8; paddq; movq rdi,xmm4`. Pairwise |a_i·c − b_i·d| bilinear accumulator (Manhattan-norm-after-mix).

**0x18023f0b3 — xxHash64 four-accumulator 32-byte stripe round (seeded single-shot bulk path)**
Prologue initializes v1..v4 = r8+(PRIME1+PRIME2), r8+PRIME2, r8, r8−PRIME1 (textbook xxh64 seed derivation), then applies stripe round `mov rax,[rcx+k]; imul rax,PRIME2; add lane,rax; rol lane,31; imul lane,PRIME1` for k=0/8/16/24 with `add rcx,0x20`. Finalization constants PRIME4 and 0x7A1435883D4D519D also present.

**0x18023f2e0 — xxHash64 buffered-remainder stripe round**
(Verify entry truncated in input, but partial text confirmed PRIME1/PRIME2 load + state-buffer consumption at [state+0x28]; test ecx,ecx early-out.)

**0x18023a0c0 — SRWLock-style shared-lock peek via prefetchw + lock cmpxchg**
`sub rsp,0x18; prefetchw [lock]; mov eax,[lock]; mov ecx,eax; lock cmpxchg [lock],ecx; jne self; cmp eax,0x40000000; jne fail`. 0x40000000 = reader-lock-present sentinel.

**0x18023a0ea — CPUID ISA feature probe (SSE4.1/OSXSAVE detection)**
Two CPUIDs (leaf 0 for max-leaf, leaf 1 for feature ECX) with `bt ecx,0x13` (SSE4.1 bit 19), `bt ecx,0x1b` (OSXSAVE bit 27), plus leaf-7 extended-features read. cmovae folds detected flags into the final mask.

**0x18023ad*/0x18023adfc neighbourhood** — bsr bit-length helper + Q62 fixed-point reciprocal helper (reported at high; not independently verified).

**0x18023be80 — SSE paddd packed-counter accumulator**
Canonical histogram/pop-count reduction: paddd ×5 with xorps init and lea stride, terminal ja loop exit. Zero outbound calls.

**0x180276830 — SSE paddd / xorps u32 sum reduction (compact)**
123-byte stripe-reduce loop, paddd ×5, movdqu/movdqa stripe loads, terminal jb. Sister primitive to 0x18023be80.

**0x18023a268 — SSE4.1 pmaxud running-maximum over u32 array**
pmaxud ×5 against persistent accumulator, xorps init, cmp/jb stride, tail horizontal reduction.

**0x18023a380 — pmaxud front-end wrapper (callers = 4)**
Scalar front-end for the pmaxud loop, with scratch memcpy via 0x1802925d0.

**0x18023c860 — throw/abort trampoline with terminal int3**
Non-returning; calls prior-pass-confirmed SEH thunks 0x180185a78 and 0x180185a89 then falls into int3 on unexpected return.

**0x18023e9f0 — 4-way fan-out to range-check helper 0x18023d270**
Serializer branching on tag byte, invoking the same validator with different ranges per tag.

**0x18023d270 — 5-call-site bounded range validator**
63-byte leaf with terminal jb to bounds-failure branch; invoked by 0x18023e9f0 ×4 and 0x18023eb70 ×1.

**0x180240109 — Numeric subsystem orchestrator**
Fans to bsr helpers 0x18023ad40 + 0x18023ada0, double-dispatch wrapper 0x18023afe0, and worker 0x18023b140. Paired with the bit-stream codec 0x180240427 as the slow path.

### Medium (uncertain, plausible, or flagged for further verification)

- **0x18023f49b** — xxHash64 avalanche / finalization (PRIME1/PRIME3/PRIME4 + 0x7A1435883D4D519D; imul=11, rol=8, xor=4) (high confidence but no independent verify)
- **0x18023f570** — xxHash64 full alternate-length entry (all five primes + 0x7A1435883D4D519D; cmp/jb tail-vs-stripe dispatch) (high)
- **0x18023f670** — xxHash64 chunked digest wrapper, fans 3×3 to helpers 0x18023a4c0/0x18023fb80 + memcpy 0x1802925d0 (medium)
- **0x18023f7b9** — SSE SIMD XXH3 128-bit stripe accumulator with caller-supplied accWidth callback via rbp and [rsp+0x20] (medium)
- **0x18023b9b6** — character-class multi-byte decoder (UTF-8/UTF-16) fanning to 0x18023b470 ×4 (medium)
- **0x18023b470** — two-level trie property lookup leaf (medium)
- **0x18023aec3 / 0x18023b740** — hash-bucket preamble + open-addressed probe worker pair (medium)
- **0x180241134** — 5-way dispatch loading four 0xCF1BBCDC-prefixed seed constants (medium)
- **0x180248e20 / 0x1802507a0 / 0x180250b30** — CF1BBCDC-seed hash dispatcher variants A/B/D, co-called from 0x180239460 (medium)
- **0x180240c90** — multi-stripe buffer serializer with 3×memcpy + indirect callback via r10 (medium)
- **0x180240427** — 1,772-byte pure-leaf bit-stream codec (shr=31 / shl=30 / and=25 signature; no outbound calls) (medium)

### Discarded (refuted)

- **0x18023d2dd** — Originally "double-to-decimal string formatter (Ryu/Grisu-class)". Refuted: the "IEEE-754 sign masks" (0x8000000000000000 / 0x8000000000000001) are actually used as bit-stream packing primitives — `shr r8,1; or r8,0x8000000000000000` sets the top bit after a right-shift (variable-width accumulator finalization), and `movabs rdx,0x8000000000000001` splits a bit count into (byte, bit-remainder) for a bit-aligned-write epilogue. Dispatch is a 6-way format-code jump table over ecx ∈ [6..11] at [rip+0x23e9d4]. Divide-by-10 operates on 32-bit signed int digits, not doubles. No mul/mulx widening, no xmm, no exponent extraction — none of the three Ryu signatures are present. Corrected: **bit-packed bignum / integer-to-string serializer with format-code jump-table (not FP-specific)**; plausibly a Base-N text emitter or decoder for an obfuscated VMP operand stream.

---

## Slices not received

The task listed 7 slice bundles; the input JSON was truncated inside slice 3's verify entry for 0x18023f2e0. Slices 4–7 (presumably additional bdll ranges and the adll slices) are not present in the task input and cannot be summarized.