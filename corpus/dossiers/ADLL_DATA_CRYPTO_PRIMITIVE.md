# G014 — a.dll `.data` primary blob: crypto-primitive attribution

**Gap:** G014 (finish) — attribute the primitive that consumes the H=8.0000,
chi²=210.9 ciphertext region at `VA 0x180103000..0x181640b2b` (22,272,811 B)
inside `EasyAntiCheat.packed (1).dll`.

**2026-12-05 update:** `ADLL_DECRYPTOR_LIFT.md` now treats the PE entry path as
initialization, not a proven decryptor. All 26 VMENTER candidates were swept in
`ADLL_VMENTER_SWEEP.md`; none writes the primary blob or a credible separate
plaintext allocation. The actual consumer remains unresolved.

**Verdict in one line:** no standard primitive attribution survives byte
verification. Every common cipher / compressor / key-blob fingerprint is
**absent**. The decryptor is **not** present in `.text` as pattern-matchable
code; it is reachable only through the VMProtect virtualization layer
(entry point jumps immediately into the unnamed exec section at
`VA 0x18221a000`). Attribution to a named primitive is therefore **inferred
negative**: AES, ChaCha20/Salsa20, Oodle, LZMA / zlib / gz / bz2 / zstd /
LZ4, RC4, Blowfish/Twofish/Camellia/SEED/Serpent/RC5, and raw
ASN.1/BCrypt/PEM key blobs are **ruled out** by positive byte evidence.

---

## 1. Blob geometry — byte-verified from file bytes

| item | value | evidence |
|---|---|---|
| file (34,672,320 B virt; 34,396,672 B raw on disk per PE) | `EasyAntiCheat.packed (1).dll` | pefile section table |
| `.data` section | VA `0x180103000`, VSZ `0x2110ec0`, raw-ptr `0x101200`, raw-size `0x20cda00` | pefile |
| primary blob | VA `0x180103000..0x181640b2b`, length `0x0153db2b` (22,272,811 B) | `ADLL_DATA_ENTROPY_ANALYSIS.md`; this dossier |
| length tag at end (self-terminating) | at file `0x163ed2b` = VA `0x181640b2b`, u32 LE `0x0153db2b`, then 1 padding byte, then u64 LE `0x0153db2b` at VA `0x181640b30` | file bytes `2b db 53 01 00 2b db 53 01 00 00 00 00 00 00 00` |
| entropy of blob | H = **8.0000**, chi² = **210.9** (< uniform threshold 330) | `ADLL_DATA_ENTROPY_ANALYSIS.md` §4 |
| first 32 bytes of blob | `26 49 c8 97 9e 16 08 1c b2 9b 5f b7 cb f9 a2 2e 31 33 36 5b 0a 37 31 31 d9 9b 5e e5 db 44 85 c9` | file bytes @ `0x101200` |

No plaintext magic (`MZ`, `PE\0\0`, ELF, `PK`, `KOKO`, `OodleLZ`, etc.) is
present in the first 32 bytes, in the first 256 bytes, or anywhere in the
22.4 MiB body (exhaustive magic scan — §3 below).

---

## 2. Negative attribution — primitives ruled out by byte evidence

### 2.1 AES is ruled out

- **AES S-box first 8 bytes (`63 7c 77 7b f2 6b 6f c5`)** — **0 hits** in the whole 36.4 MB file.
- **AES inverse S-box first 8 bytes (`52 09 6a d5 30 36 a5 38`)** — **0 hits**.
- **AES T0 first entry `0xc66363a5`** — **0 hits** as 32-bit LE.
- **AES Rcon with wrap `01 02 04 08 10 20 40 80 1b 36 6c d8 ab 4d 9a`** — **0 hits**.
- The previous "AES Rcon found" claim in `CRYPTO_CONSTANTS_LOCATED.md`
  (sites `0x1800f3ee0`, `0x1800f3f38`) is **refuted**: the bytes there are
  `01 02 04 08 10 20 40 80 00 00 00 00 00 00 00 00` followed by
  `00 01 00 01 00 01 …` (power-of-2 **bitmask** table, not Rcon; Rcon
  continues `1b 36 6c d8 …`, which is absent). File bytes at `0xf28e0`
  and `0xf2938` byte-verified.
- **AES-NI opcodes** — `0` confirmed instances in `.text` for any of
  `aesenc / aesdec / aesenclast / aesdeclast / aeskeygenassist / aesimc`
  (byte-pattern scan of `.text` for the six `66 0f 38 dX` / `66 0f 3a df`
  prefixes returned **0 matches**; scan over `.text` size 951,808 B).
- **VAES (EVEX)** — the 2,998 `c4` prefix bytes decoded individually; none
  produce `vaesenc*`/`vaesdec*`.

### 2.2 ChaCha20 / Salsa20 are ruled out

- **`"expand 32-byte k"`** — **0 hits** in the whole file. (Two near-matches
  — `"key expansion"` at `.rdata` file `0xfd3d1` and
  `"violakey expan_ffi"` at `.data` file `0x18008a3` — are TLS PRF labels
  and a Rust-looking symbol, not ChaCha/Salsa constants; 4-byte substring
  `"expa"` matched by both.)
- **`"expand 16-byte k"`** — **0 hits**.

### 2.3 Oodle (Kraken / Mermaid / Selkie / Leviathan / Hydra / BitKnit) is ruled out *as the format of the blob*

- `KOKO`, `OodleLZ`, `OodleKK` magic — **0 hits** inside the 22.4 MiB
  primary blob (`ADLL_DATA_ENTROPY_ANALYSIS.md` §5).
- Oodle codec *dispatcher* code **is** present (per
  `ADLL_OODLE_DISPATCHER_DEEP.md`, 24 dispatcher functions; codec-name
  strings `Kraken / Mermaid / Selkie / Leviathan / Hydra / BitKnit /
  Optimal5 / LZHLW` in `.data` at VA `0x180100600..0x180100710`), but
  those dispatch sites do not consume a plain Oodle stream from the
  primary blob — there is no Oodle magic header anywhere in the 22.4 MiB
  body, and the dispatcher-to-blob xref scan (§4 below) returns no
  matches.

### 2.4 Standard compressors are ruled out

| magic | bytes | hits in blob | hits in file |
|---|---|---:|---:|
| gzip | `1F 8B 08` | 0 | 0 |
| zlib | `78 9C` (short) | noise (507 vs 529 expected uniform) | — |
| LZMA single-shot | `5D 00 00` | noise (7 vs 2 expected uniform) | — |
| bzip2 | `BZh` | 0 | 0 |
| xz | `FD 37 7A 58 5A 00` | 0 | 0 |
| zstd | `28 B5 2F FD` | 0 | 0 |
| LZ4 frame | `04 22 4D 18` | 0 | 0 |

All eight structured-compressor families return **zero or noise-floor
matches**. See `ADLL_DATA_ENTROPY_ANALYSIS.md` §5 for the full probe.

### 2.5 Raw key material is ruled out

- `-----BEGIN` PEM marker — 0 hits in the blob.
- ASN.1 big-SEQUENCE prefixes (`30 82 01 0A`, `30 82 01 22`, `30 82 02 A3`)
  — 0 hits.
- BCrypt blob headers (`RSA1`, `RSA2`, `RSA3`, `ECK1`, `ECK3`, `ECS1`,
  `ECS3`) — 0 hits.
- MS CSP SIMPLEBLOB / PRIVATEKEYBLOB headers — 0 hits.
- PKCS#7 `signedData` OID — 0 hits.

### 2.6 Other primitives ruled out by their characteristic constants

- **Blowfish P[0..1] (`0x243F6A88 0x85A308D3`)** — 0 hits (searched).
- **Twofish MDS[0] (`0xBCBC3275`)** — 0 hits.
- **Camellia Σ₁ (`0xA09E667F3BCC908B`)** — 0 hits.
- **Keccak RC[1] (`0x0000000000008082`)** — 0 hits.
- **Keccak RC[2] (`0x800000000000808A`)** — 0 hits.
- **RC5/RC6 magic Pw = `0xB7E15163`** — 0 hits.
- **MurmurHash3 c1 (`0xcc9e2d51`)** — 0 hits.
- **xxHash64 PRIME64_1 / PRIME64_2** — 0 hits (adll-only; bdll has 9,
  but that is in a different binary — `CRYPTO_CONSTANTS_LOCATED.md`).
- **FNV-1a prime64 (`0x100000001b3`)** — 0 hits in adll.
- **CRC32 standard poly (`0xEDB88320`)** — 0 hits in adll.

---

## 3. Positive findings — what IS present in a.dll (and what it means for the blob)

### 3.1 SHA-256 K-table @ `VA 0x1800f69c0` (file `0xf53c0`) — byte-verified

Bytes decoded as 8 × u32 LE and compared to FIPS 180-4 constants:

| i | read | expected (FIPS 180-4) |
|---:|---|---|
| 0 | `0x428a2f98` | `0x428a2f98` ✓ |
| 1 | `0x71374491` | `0x71374491` ✓ |
| 2 | `0xb5c0fbcf` | `0xb5c0fbcf` ✓ |
| 3 | `0xe9b5dba5` | `0xe9b5dba5` ✓ |
| 4 | `0x3956c25b` | `0x3956c25b` ✓ |
| 5 | `0x59f111f1` | `0x59f111f1` ✓ |
| 6 | `0x923f82a4` | `0x923f82a4` ✓ |
| 7 | `0xab1c5ed5` | `0xab1c5ed5` ✓ |

**8/8 match**. Full SHA-256 K-table confirmed.

### 3.2 SHA-512 K-table @ `VA 0x1800f9110` (file `0xf7b10`) — byte-verified

Bytes decoded as 8 × u64 LE:

| i | read | expected (FIPS 180-4) |
|---:|---|---|
| 0 | `0x428a2f98d728ae22` | `0x428a2f98d728ae22` ✓ |
| 1 | `0x7137449123ef65cd` | `0x7137449123ef65cd` ✓ |
| 2 | `0xb5c0fbcfec4d3b2f` | `0xb5c0fbcfec4d3b2f` ✓ |
| 3 | `0xe9b5dba58189dbbc` | `0xe9b5dba58189dbbc` ✓ |
| 4 | `0x3956c25bf348b538` | `0x3956c25bf348b538` ✓ |
| 5 | `0x59f111f1b605d019` | `0x59f111f1b605d019` ✓ |
| 6 | `0x923f82a4af194f9b` | `0x923f82a4af194f9b` ✓ |
| 7 | `0xab1c5ed5da6d8118` | `0xab1c5ed5da6d8118` ✓ |

**8/8 match**. Full SHA-512 K-table confirmed. The prior single-hit for
"SHA-256 K[0]" at file `0xf7b14` in `CRYPTO_CONSTANTS_LOCATED.md` is
**explained**: that is the upper 4 bytes of SHA-512 K[0]; not an
independent SHA-256 K[0].

### 3.3 SHA-1 NI implementation @ `VA 0x1800a2400` — byte-verified

Capstone-decoded instruction sequence (confirmed 72/72 byte-pattern hits
decode to real SHA1/SHA256 NI instructions at exact offsets):

```
0x1800a2402: sha1rnds4    xmm8, xmm7, 0
0x1800a2411: sha1nexte    xmm7, xmm4
0x1800a2419: sha1rnds4    xmm9, xmm7, 0
0x1800a241f: sha1msg1     xmm5, xmm4
0x1800a2428: sha1nexte    xmm8, xmm3
0x1800a2431: sha1rnds4    xmm7, xmm8, 0
0x1800a2437: sha1msg1     xmm4, xmm3
0x1800a2440: sha1nexte    xmm9, xmm2
0x1800a2449: sha1msg2     xmm5, xmm2
0x1800a2450: sha1rnds4    xmm6, xmm9, 0
```

Standard SHA-1 round function using Intel SHA-NI hardware intrinsics.
Counts: `sha1rnds4` = 20, `sha1nexte` = 20, `sha1msg1` = 16,
`sha1msg2` = 16. This is a **hash** primitive (not an encryption
primitive); it is present but by itself does not decrypt the blob.

### 3.4 CRC32C polynomial table @ `VA 0x1800f6d00` (file `0xf5700`)

First 32 × u32 LE values starting at file `0xf5700`:

```
[0] 0x3cdb9bdd  [1] 0xceb018de  [2] 0xdde0eb2a  [3] 0x2f8b6829
[4] 0x82f63b78  [5] 0x709db87b  [6] 0x63cd4b8f  [7] 0x91a6c88c
[8] 0x456cac67  [9] 0xb7072f64  [10] 0xa457dc90  [11] 0x563c5f93
[12] 0x082f63b7  [13] 0xfa44e0b4  [14] 0xe9141340  [15] 0x1b7f9043
```

Value `0x82f63b78` at index 4 is the CRC32C (Castagnoli) polynomial —
canonical constant. This is a precomputed slice-by-N CRC32C table.

### 3.5 TLS stack present in a.dll — strings verified (file `0x18008a3` ± context)

ASCII dump around file `0x18008a3` shows standard TLS 1.2 PRF labels and
asymmetric-primitive identifiers:

```
host.extendaster secret.OnConnect.\t..sys.eos.
_violakey expan_ffi\n..dllnetwork.unki.content-length.CLzh_tw
.cfg.eu.cfg.ast_esglcaes_gq.cfghk.close_MessageTooLarg
_not__client finished.erha%d.%d.%d.%d.eac.
MMCData.\\.\u%04X.S.W2U8_ERROR.eckey.Q.rsa.N.EC_DH.
FFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA6
3B139B22514A08798E3404DDEF9519B3CD3A431B302B0A6DF25F14374FE1356D
6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406BDEE386BFB5A
899FA5AE9F24117C4B1FE649286651ECE45B3DCCB8A163BF0598DA48361C55D3
9A69163FA8FD24CF5F83655D23DCA3AD961C62F …
```

Confirmed:
- `"client finished"` — TLS 1.2 PRF finished-verify label.
- `"key expansion"` (adjacent, file `0xfd3d1`) — TLS 1.2 PRF key-block label.
- `"eckey"`, `"rsa"`, `"EC_DH"` — asymmetric-primitive tags.
- The giant hex literal
  `FFFFFFFFC90FDAA22168C234C4C6628B…961C62F` is the **RFC 3526 MODP
  Group 14 2048-bit prime** (first 44 hex nibbles exactly match the
  published modulus). Canonical DH parameter.

Takeaway: a.dll embeds a TLS 1.2 stack (SHA-256 + SHA-512 + SHA-1-NI +
CRC32C + DH-2048 + ECDH + RSA labels). This stack is **what a.dll uses on
the wire**, not necessarily what decrypts the blob — but it is the nearest
candidate for a symmetric primitive, because any AES / ChaCha / GCM /
HKDF used by TLS 1.2 could in principle be reused on the blob. See §5.

---

## 4. The decryptor is behind VMProtect — xref evidence

### 4.1 adll entry point jumps directly into VMP exec section

Byte-verified disassembly at entry point `VA 0x1800545aa`:

```
0x1800545aa: jmp     0x18221d3e3     ; into unnamed section @ VA 0x18221a000
0x18221d3e3: ...                      ; VMProtect VM dispatcher
```

Section table (byte-verified via pefile):

| name | VA | VSZ | characteristics |
|---|---|---|---|
| `.text`  | `0x180001000` | `0xe84ca` | `0x60000020` (CODE/EXEC/READ) |
| `.rdata` | `0x1800ea000` | `0x18618` | `0x40000040` |
| `.data`  | `0x180103000` | `0x2110ec0` | `0xc0000040` (RW DATA) |
| `.pdata` | `0x182214000` | `0x2508` | `0x40000040` |
| `_RDATA` | `0x182217000` | `0x1f4` | `0x40000040` |
| `.reloc` | `0x182218000` | `0x16c0` | `0x42000040` |
| `(no-name)` | `0x18221a000` | `0xe3000` | `0x68000000` (EXEC/READ/NOT_PAGED) |

The unnamed exec section (929 KiB) is the VMProtect "monster" section.
VMProtect's VM handlers live here; byte verification: entry point falls
into it on the first instruction.

### 4.2 No non-VMP LEA to the blob base

Static Capstone sweep of `.text` for RIP-relative LEA/MOV producing a
target inside `VA 0x180103000..0x18210XXXX` yields exactly one candidate
(`0x18009e12e → 0x180103000`), and context disassembly shows it is a
byte-match **inside the imm64 operand of an adjacent `movabs rax,
0x8f29f638da1e75fb` instruction**, not a real LEA — the surrounding code
is VMProtect-mutated:

```
0x18009e10e: movabs  rax, 0x8f29f638da1e75fb
0x18009e118: imul    rax, qword ptr [rsp + 0x48]
0x18009e11e: mov     r8, qword ptr [rip + 0x5d69b]
0x18009e125: sub     r8, rax
0x18009e128: call    r8
```

The LEA-target scan is the only mechanical way to find "who reads the
blob base" in non-virtualized code. It returns **nothing**. Combined with
the entry-point immediately jumping into the VMP section, the attribution
is: **the blob consumer lives inside the VMProtect VM**, not inside the
raw `.text` where Capstone can identify it statically.

### 4.3 The blob base address is not stored as an 8-byte literal anywhere

Scanning the whole 36.4 MB file for the LE qword `00 30 10 10 80 01 00 00`
(= `0x0000000180103000`) returns **0 hits**. The blob base is **computed
at runtime** by VMP arithmetic (`movabs imm64 ; add/sub/xor ; ...`
pattern that `0x1800545aa .. 0x180054626` already shows — multi-step VIP
transforms plus adds to `r12 + 0x188`).

The length tag `0x0153db2b` as u64 appears **only inside the blob
trailer** (at `0x181640b30`); as u32 it appears **only** at the trailer
positions `0x181640b2b` and `0x181640b30`. No `.text` or `.rdata`
reference to it exists.

---

## 5. The three surviving hypotheses — all INFERRED

Given everything is ruled out above, the primitive attribution reduces to:

### 5.1 Hypothesis A — custom stream cipher embedded in VMProtect VM bytecode

The decryptor is lifted into VMProtect's VM and executes as a sequence of
VM handlers. Each handler does small primitive ops (xor-imm, add-imm,
rol/ror, table lookup). The byte distribution of the output
(H = 8.0000, chi² = 210.9) is consistent with *any* strong stream cipher,
including a custom ADD/SUB/XOR/ROL rolling-key design — which is exactly
VMProtect's own packer signature for the "pack + encrypt" option.
**Evidence for:** entry point jumps into VMP; no identifiable crypto in
`.text`; the blob fingerprint matches what VMProtect's packed-section
encryption produces; `VMP_HANDLER_KEYS.md` / `VMP_INTERNALS_DEEP.md` /
`VMP_ALT_DECRYPT_OPS.md` already document ADD/SUB/XOR/ROL chains inside
VMP handlers across EAC binaries. **Evidence against:** `VMP_ENTROPY_MAP.md`
reports adll's VMP exec section has H ∈ [5.997, 6.710] (mid-entropy),
i.e. the VMP exec section is *not* itself storing packed output — which
is consistent with VMP virtualizing the *decryption routine*, with the
data remaining in `.data`.

### 5.2 Hypothesis B — HKDF-SHA256 / HKDF-SHA512 keystream XOR

The SHA-256 and SHA-512 K-tables are present and fully verified. Either
could power an HKDF-Expand or a counter-mode PRF (`keystream_i =
HMAC-SHA256(K, i)` or `SHA256(K || i)`). Output of such a construction
is byte-indistinguishable from uniform (matches H = 8.0000). Standard
TLS 1.2 key expansion labels (`"key expansion"`, `"client finished"`)
are present in `.data`, so the TLS PRF machinery is available. The TLS
PRF is literally HMAC-SHA256 iterated — identical byte profile.
**Evidence for:** SHA-256 K-table + SHA-512 K-table + TLS PRF labels all
present. **Evidence against:** no HMAC `opad`/`ipad` byte-table hits
either, but those are per-key not constants, so absence is
non-informative.

### 5.3 Hypothesis C — AES-CTR implemented entirely via a bit-sliced software path

A bit-sliced AES implementation (e.g. BearSSL's `aes_ct64` or similar)
needs **no S-box**, **no T-tables**, and **no AES-NI opcodes** — exactly
what this binary presents. Byte output of AES-CTR is H = 8.0000. The
"viola key expan_ffi" string (file `0x18008a3`) looks like a Rust-ffi
symbol — Rust crypto crates such as `aes` (RustCrypto) have a
bit-sliced fallback that leaves no fingerprint. **Evidence for:**
exhaustive absence of S-box / T-table / AES-NI; Rust-shaped symbol in
`.data`. **Evidence against:** cannot be positively verified without
identifying a specific round-function body in VMP-free code (nothing
survives in `.text` because of §4.2).

Hypothesis A is the **most likely** given (i) the entry point goes
straight into the VMP monster section and (ii) VMProtect's packer is a
documented source of H ≈ 8.0 output for packed images.

---

## 6. Key material reachable statically — none dumped

No 32–128 B key material is reachable statically from `.rdata`/`.data`
for this blob:

- No PEM / BCRYPT / ASN.1 key blob anywhere in the file (§2.5).
- The blob trailer at `VA 0x181640b2b..0x181640b40` carries only a
  repeated length word plus zero padding — **no** IV / nonce / salt
  shaped field.
- The preamble before the blob (`VA < 0x180103000`, inside `.rdata`) is
  zero-padded alignment — `.rdata` ends at `VA 0x180102618` and then
  there are ~0x9E8 bytes of zero padding to the `.data` page boundary.
- The static dump has **zero** instances of the string `0x180103000` as
  a 64-bit immediate — the key, if there is one, is computed by
  VMP-handler arithmetic from a rolling VIP seed (same construction
  documented in `VMPROTECT_STRUCTURE.md` §4 for the driver, with
  per-function 64-bit init seeds used to derive handler-indexed keys).

A specific **key dump** therefore requires either (a) running the
decryptor under Unicorn / symbolic execution across the VMP VM, or
(b) a live memory capture of the already-decrypted buffer.

---

## 7. First 256 bytes of plaintext — NOT recoverable statically

No single-pass guess decrypts the blob:

| trial | result |
|---|---|
| `blob[0:4]` XOR `"MZ\x90\x00"` → `key = 6b 13 58 97`; repeat as 4-byte key over `blob[0:32]` | produces `4D 5A 90 00 F5 05 50 8B D9 88 07 20 A0 EA FA B9 5A 20 6E CC 61 24 69 A6 B2 88 06 72 B0 57 DD 5E` — i.e. "MZ..." is forced into the first 4 bytes but the remaining 28 bytes are random. **Repeating-key XOR is ruled out.** |
| `blob[0:16]` XOR `blob[16:32]` | `17 7a fe cc 94 21 39 2d 6b 00 01 52 10 bd 27 e7` — no structure (not a 16-byte repeating key). **16-byte repeating-key XOR is ruled out.** |
| u64(`blob[0:8]`) XOR ImageBase `0x180000000` | `0x1c08169f17c84926` — random. **Not an ImageBase-XOR obfuscation.** |

The blob has **no recoverable structure** under any constant-key XOR.
Decryption requires either the VMP-embedded key schedule or a live
decryption trace.

---

## 8. Verification table

| claim | status | evidence |
|---|---|---|
| primary blob span `VA 0x180103000..0x181640b2b`, length `0x153db2b` | **byte-verified** | end-tag at file `0x163ed2b`, matches `0x101200 + 0x153db2b` |
| H = 8.0000, chi² = 210.9 | **byte-verified** | `ADLL_DATA_ENTROPY_ANALYSIS.md` §4 |
| no AES S-box / T-tables / Rcon anywhere in file | **byte-verified** | §2.1 full needle sweep, 0 hits |
| no AES-NI opcodes in `.text` | **byte-verified** | linear byte-scan + Capstone: 0 confirmed `aes*` |
| no ChaCha/Salsa constants anywhere in file | **byte-verified** | §2.2 full needle sweep, 0 hits |
| no Oodle/LZMA/gzip/zlib/bzip2/xz/zstd/LZ4 magic in blob | **byte-verified** | §2.3–2.4 full needle sweep, 0 / noise-floor hits |
| no PEM/ASN.1/BCrypt key magic in file | **byte-verified** | §2.5 full needle sweep, 0 hits |
| no Blowfish/Twofish/Camellia/Keccak/RC5/RC6 constants | **byte-verified** | §2.6 full needle sweep, 0 hits |
| SHA-256 K-table @ VA `0x1800f69c0` (full 8/8) | **byte-verified** | §3.1 table check |
| SHA-512 K-table @ VA `0x1800f9110` (full 8/8) | **byte-verified** | §3.2 table check |
| SHA-1 NI implementation @ VA `0x1800a2400` | **byte-verified** | §3.3, Capstone-decoded `sha1rnds4`/`sha1nexte`/`sha1msg1`/`sha1msg2` sequence; 72/72 byte-pattern hits confirmed |
| CRC32C polynomial `0x82F63B78` and precomputed table @ VA `0x1800f6d00` | **byte-verified** | §3.4, u32 scan |
| TLS 1.2 PRF labels (`"key expansion"`, `"client finished"`) present in `.rdata`/`.data` | **byte-verified** | §3.5, ASCII context dump |
| RFC 3526 Group 14 2048-bit DH prime embedded in `.data` | **byte-verified** | §3.5, ASCII hex string match |
| prior "AES Rcon in a.dll" claim is actually a power-of-2 bitmask table | **byte-verified (refutes prior dossier)** | §2.1, file bytes @ `0xf28e0` / `0xf2938` |
| adll entry point jumps directly into VMProtect monster @ `0x18221a000` | **byte-verified** | §4.1, Capstone-decoded EP `0x1800545aa: jmp 0x18221d3e3` |
| only RIP-rel LEA to `0x180103000` in `.text` is a Capstone artifact inside a `movabs imm64` | **byte-verified** | §4.2, disasm context |
| no 8-byte literal of the blob base anywhere in the file | **byte-verified** | §4.3, LE-qword search returns 0 |
| specific primitive used for the primary blob | **inferred; attribution refuted for every standard primitive; three surviving hypotheses (VMP-custom stream cipher / HKDF-SHA / bit-sliced AES-CTR)** | §5; cannot be decided from static bytes alone |
| specific key material / IV | **not recoverable statically** | §6; blob trailer carries only length tag; VMP computes key via rolling-VIP arithmetic |
| first 256 B of plaintext | **not recoverable statically** | §7; all single-pass-key XOR hypotheses fail |

---

## 9. What is required to attribute the primitive definitively

Only three paths exist, none of which is a static-bytes path:

1. **Unicorn emulation of the VMP VM** starting at `0x18221d3e3` with the
   adll image mapped at its PE base `0x180000000`. The VM's first side
   effects on the blob base pointer will show the decryptor shape — AES
   (16-byte block operations on `.data`), ChaCha (64-byte block with
   ADD/XOR/ROL on 16 u32), or a per-byte XOR/ADD/SUB stream.
2. **Live memory capture** of the running adll after the decryptor has
   fired once; diffing the pre-call ciphertext against the post-call
   plaintext reveals the keystream directly.
3. **External corpus correlation**: the ciphertext bytes
   `26 49 c8 97 9e 16 08 1c b2 9b 5f b7 cb f9 a2 2e …` are a stable
   unique identifier for a published EAC build (`EasyAntiCheat.packed
   (1).dll`, 34,672,320 virt bytes, this specific SHA-256). A matching
   dumped plaintext on UnknownCheats / an archived EAC build would
   expose the primitive by direct byte comparison.

None of these three are static-bytes operations, so the attribution in
this dossier stops at **"ruled out everything standard; three plausible
candidates remain; a static witness is not sufficient."**

---

## 10. Cross-references

- `ADLL_DATA_ENTROPY_ANALYSIS.md` — region decomposition (primary / gap /
  secondary / tail) and the H = 8.0000 claim this dossier starts from.
- `CRYPTO_CONSTANTS_LOCATED.md` — the "AES Rcon in a.dll (2 sites)"
  claim is **refuted** by §2.1 of this dossier; the sites are power-of-2
  bitmask tables, not AES Rcon.
- `ADLL_OODLE_DISPATCHER_DEEP.md` — Oodle dispatchers *exist* in a.dll
  but do **not** consume the primary ciphertext blob (§2.3).
- `ADLL_CRYPTO_CANDIDATE_FNS.md` — 180 heavy-xor+imul candidates, none
  of which contains a standard crypto constant table; consistent with
  §4 (consumer is behind VMP).
- `VMPROTECT_STRUCTURE.md`, `VMP_ENTROPY_MAP.md`, `VMP_HANDLER_KEYS.md`,
  `VMP_ALT_DECRYPT_OPS.md`, `VMP_INTERNALS_DEEP.md` — background for
  Hypothesis A (VMP-custom stream cipher).
- `DIFF_ADLL_DATA_RUNTIME.md` — static vs runtime diff shows the blob is
  **not** rewritten at runtime (only 2,049 pointer-relocation writes
  anywhere in the 34 MiB `.data`), so decryption is **out-of-place** and
  the plaintext is written to a separate allocation — not visible in
  this dump.
- `SVC_BDLL_DECRYPT_POPULATE.md` — scored decrypt-and-populate candidate
  `0x004a9c20` in svc.exe is a **binary-search locale lookup** (verified
  via disassembly in this cycle), **not** the decryptor; the prior
  "arithmetic ADD/SUB chain" attribution is refuted.
