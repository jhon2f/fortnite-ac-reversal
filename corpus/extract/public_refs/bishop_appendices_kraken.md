# Kraken entropy semantic recovery

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Outcome

The exact captured clean cluster is closed for framed entropy-array dispatch and the explicit type-0/type-2/type-4 Huffman lane. RVA `0x250100` is an explicit-type framed dispatcher structurally corresponding to `Kraken_DecodeBytes`; RVA `0x2542c0` is the Type12 old/new Huffman decoder. The package recovers the exact ABI, return contracts, scratch layout, 64-bit bitreader state, both header formats, canonical LUT layout, 11-bit reversal, one- and two-partition streams, six CPU bulk variants, scalar seam validation, Rice/range helpers, and CRT helpers.

This is exact-byte and exact offline function validation, not a live-execution claim. The source oracle establishes structural semantics only; it does not establish producer or version provenance.

## Authority

- Loaded image: `<private-capture-01>/kernel-survey-live/kernel-images/KVA-0003-EasyAntiCheat_EOS.sys-2ae7000.loaded.bin`
- Loaded image SHA-256: `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`
- Size/image base: `44986368` bytes / `KVA-0001`
- Function census SHA-256: `202603ddf03bbc52d3d25196d8106e844d3954af2b84db53ada1c2112eda61d9`
- Static direct-edge CSV SHA-256: `3ccb3fca6830634eea7a8208c5439e520f551287b0674546c70b61382ea5efcf`
- Source oracle: Oozle `kraken.cpp`, commit `38c45786dadd23fadea9308f4dc55804455db84b`, file SHA-256 `0b03d5a7403866478e60fba9674b8c25b3c1d886a29b2378ccf5a06a55cdf25d`

## Exact function map

| Start | End exclusive | Concatenated-byte SHA-256 | Recovered role |
|---|---|---|---|
| `0x250100` | `0x2502a5` | `fbea7715bcf4ed991b8c9a745821e09bbf5e026798861e2ae107c81c397d416a` | Kraken_DecodeBytes_framed_dispatch |
| `0x2542c0` | `0x25485b` | `d9d328a21b1b5449717ab62c7efb6b16f3c01625f8b2d6ac4ca961ef1f46b29d` | Kraken_DecodeBytes_Type12 |
| `0x254860` | `0x254a78` | `bf4790a6e27d8476968fc77a55f6cd927919d55a1086c5ec408fa47ed109bd50` | ReverseBitsArray2048_pair_pack |
| `0x254a80` | `0x254edc` | `e1802b1791f0a222b9a4c218491c329b22b5513f9ec20c64cc40cd7d2ef7c53a` | Huff_Decode3Streams_scalar_tail_and_seam |
| `0x254ee0` | `0x255098` | `320a128e22add67d976f2c0f25aeed5af1557d431d9793e1aba41ea95d914a13` | Huff_MakeLut |
| `0x2550a0` | `0x255962` | `550ec292a0eef4b6f1f540a93d83837a00e96fe54dc84252acef9148f9ab8e67` | Huff_ReadCodeLengthsOld |
| `0x255980` | `0x255da1` | `7dbcf2dbeceef35d831e52c37dbd53344023ba428c22353dd535b4812528e4c0` | Huff_ReadCodeLengthsNew |
| `0x256f60` | `0x257081` | `8bf9e59f8a402d6a991e55d576d3fca358f662482fc5f9cd6f88271c31913410` | DecodeGolombRiceLengths |
| `0x2570a0` | `0x257396` | `3e2a7bc3c468d605a84468112af42e30f69a482c6d4ca9f02b463ee88fdbee16` | DecodeGolombRiceBits |
| `0x2573a0` | `0x25794b` | `c79969ea31031cdb32cf059919a7cdc857b9812bcf03df484a6e38d938ff9d90` | Huff_ConvertToRanges |
| `0x258b60` | `0x258e63` | `72614b5c842ac3ca20588bcec4e50e405986a6232203c02ac5ee993a115a4546` | Huff_ConvertToRanges_SSSE3_bulk |
| `0x259000` | `0x2592aa` | `800ccd6e3f2160648e4ca53a13c032a4d161564626a1b9d15f75a4a4e9c419f0` | crt_memmove |
| `0x2592c0` | `0x2593c7` | `c20a7a0bdee4d1a09e349167a4f779d588e18d7e2d271ccf4f1346aed1300bea` | crt_memset |
| `0x8a80` | `0x8d0b` | `1450c96f98840ec233b630e46e8fd55a9e3b41f66797e7ccb1c19ec2b42c56db` | Huff_Decode3Streams_simple_baseline_bulk |
| `0x8d20` | `0x8ffc` | `24e5a5fdc806fcad7eaa9dc9c4216648da3e50fba2243400a6bf836b14dce0e8` | Huff_Decode3Streams_simple_BMI2_bulk |
| `0x9000` | `0x92e9` | `a5e76e6dd18c6eaa29adaa73e61545e6ef0420a62ee6270e40f648f1b482c540` | Huff_Decode3Streams_simple_AMD_AVX_BMI_bulk |
| `0x9300` | `0x984d` | `df4cf656157cd836e61a74b3d1455e82ca32c6b9971cfddb5367b3f70a4eebae` | Huff_Decode3Streams_dual_baseline_bulk |
| `0x9860` | `0x9dd9` | `9c783c0af698595b557f0931006e47c957a956b8582fae956820f15aa549d8f3` | Huff_Decode3Streams_dual_BMI2_bulk |
| `0x9de0` | `0xa357` | `dc575dc73a5fc9529628d7dd0c527010261027c2690df35b4cdfe1ac4a91a257` | Huff_Decode3Streams_dual_AMD_AVX_BMI_bulk |

`0x2592c0` is exactly CRT `memset`; the Type12 one-symbol lane calls it to fill output. `0x254a80` is exactly the scalar three-stream finisher and seam validator, including the optional second-partition reset. The low RVAs are not unrelated stubs: `0x8a80/0x8d20/0x9000` are baseline/BMI2/AMD-tuned single-partition bulk rounds and `0x9300/0x9860/0x9de0` are their dual-partition counterparts.

## ABI and framing

`0x250100` receives the decompressor type explicitly in `RCX`: 0 or 2 selects simple Type12, 4 selects dual Type12, and 1/3/5 select TANS/RLE/recursive. `RDX` is `u8 **output`, `R8` is source, `R9` is source end, and stack arguments are decoded-size pointer, capacity, scratch, and scratch end. Short framing selects on bit 7 and requires four total bytes for its exact dword load, while using three header bytes for 10+10-bit sizes; header bits 22..20 do not dispatch. Long framing is a five-byte 18+18-bit form and rejects `src_size >= dst_size`. It writes decoded size only after the child consumed exactly the framed source size.

`0x2542c0` uses `RCX=src`, `RDX=src_size`, `R8=output`, `R9=output_size`, with `dual_partition`, scratch, and scratch-end at stack `+0x28/+0x30/+0x38`. It returns compressed bytes consumed or `-1`. Old single-symbol input returns the positive exact header length and calls `memset`.

The scratch acceptance boundary is exact. Every path checks `end-start >= 0x1030` and `end-(align+0x1020) >= 0x500`; therefore the early one-symbol fill requires alignment padding plus `0x1520`. Multi-symbol decode additionally checks `end-(align+0x1520) >= 0x10a0`, requiring alignment padding plus `0x25c0`. Tests cover offsets 0, 1, 7, and 15 at one byte below and exactly at both boundaries.

## Bitreader and header semantics

The binary's primary reader is `{p,p_end,u64_msb_reservoir,signed_bitpos}` at offsets `0/8/0x10/0x18`. Effective bytes consumed are `p_offset - trunc((63-bitpos)/8)`. The old reader enters after selector `0` at bitpos 8; the new reader enters after selector `10` at bitpos 9. Reserved selector `11` is rejected.

Old sparse headers use an 8-bit count, a 3-bit code-length width bounded by four, and `{symbol,code_length-1}` entries; count one is the fill case. Old dense headers walk all 256 symbol positions using gamma-plus-one zero/present runs and an adaptive signed-zigzag length predictor starting at `avg_bits_x4=32`. New headers decode `count=(u8+1)`, truncated-binary `fluff`, unary Rice quotients plus 0..3 forced bits, then reconstruct lengths from `running_sum=0x1e`. This binary rejects new count one. Fluff parity encodes an initial symbol gap; pairs encode a run and following gap; strict byte-alphabet bounds apply.

Canonical starts are `[0,0,2,6,14,30,62,126,254,510,766,1022]`. `Huff_MakeLut` requires exactly 2048 entries and lays out length bytes at `+0`, symbol bytes at `+0x810`. RVA `0x254860` maps `target=reverse11(source)` and packs length in the low byte and symbol in the high byte.

## CPU dispatch

The feature word is at RVA `0x2ff290` and equals `0x1fff` in the capture. Type12 checks bit 9 first, then bit 7 through the sign of `AL`, then baseline. Bit 7 is derived from CPUID leaf-7 `EBX[8]` (BMI2). Bit 9 is restricted to the decoded AMD family condition and is finally retained only when `(mask & 0x5fe) == 0x5fe`. Exact instruction evidence and full mnemonic fingerprints are in the JSON ledger.

All six branches were executed on deterministic equal, variable, old-dense, and new-ranged fixtures. Every successful branch produced the same bytes and return and proceeded through `0x254a80`.

## Exact critical calls

| Call site | Target | Encoding | Meaning |
|---|---|---|---|
| `0x25018e` | `0x23e200` | `e86de0feff` | Kraken_DecodeBytes_framed_dispatch -> optional_decoder_callback_thunk_1 |
| `0x250193` | `0x23e220` | `e888e0feff` | Kraken_DecodeBytes_framed_dispatch -> optional_decoder_callback_thunk_2 |
| `0x250225` | `0x253ba0` | `e876390000` | Kraken_DecodeBytes_framed_dispatch -> Krak_DecodeRecursive_boundary |
| `0x250242` | `0x2566a0` | `e859640000` | Kraken_DecodeBytes_framed_dispatch -> Krak_DecodeRLE_boundary |
| `0x250260` | `0x255dc0` | `e85b5b0000` | Kraken_DecodeBytes_framed_dispatch -> Krak_DecodeTans_boundary |
| `0x250282` | `0x2542c0` | `e839400000` | Kraken_DecodeBytes_framed_dispatch -> Kraken_DecodeBytes_Type12 |
| `0x254514` | `0x255980` | `e867140000` | Kraken_DecodeBytes_Type12 -> Huff_ReadCodeLengthsNew |
| `0x254526` | `0x2550a0` | `e8750b0000` | Kraken_DecodeBytes_Type12 -> Huff_ReadCodeLengthsOld |
| `0x254540` | `0x2592c0` | `e87b4d0000` | Kraken_DecodeBytes_Type12 -> crt_memset |
| `0x25457a` | `0x254ee0` | `e861090000` | Kraken_DecodeBytes_Type12 -> Huff_MakeLut |
| `0x2545e0` | `0x23e200` | `e81b9cfeff` | Kraken_DecodeBytes_Type12 -> optional_decoder_callback_thunk_1 |
| `0x2545e5` | `0x23e220` | `e8369cfeff` | Kraken_DecodeBytes_Type12 -> optional_decoder_callback_thunk_2 |
| `0x25464e` | `0x254860` | `e80d020000` | Kraken_DecodeBytes_Type12 -> ReverseBitsArray2048_pair_pack |
| `0x254662` | `0x9000` | `e89949dbff` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_simple_AMD_AVX_BMI_bulk |
| `0x254689` | `0x8d20` | `e89246dbff` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_simple_BMI2_bulk |
| `0x2546ab` | `0x8a80` | `e8d043dbff` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_simple_baseline_bulk |
| `0x2547c0` | `0x254860` | `e89b000000` | Kraken_DecodeBytes_Type12 -> ReverseBitsArray2048_pair_pack |
| `0x2547d4` | `0x9de0` | `e80756dbff` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_dual_AMD_AVX_BMI_bulk |
| `0x2547f6` | `0x9860` | `e86550dbff` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_dual_BMI2_bulk |
| `0x254814` | `0x9300` | `e8e74adbff` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_dual_baseline_bulk |
| `0x254840` | `0x254a80` | `e83b020000` | Kraken_DecodeBytes_Type12 -> Huff_Decode3Streams_scalar_tail_and_seam |
| `0x254e40` | `0x259000` | `e8bb410000` | Huff_Decode3Streams_scalar_tail_and_seam -> crt_memmove |
| `0x254e60` | `0x259000` | `e89b410000` | Huff_Decode3Streams_scalar_tail_and_seam -> crt_memmove |
| `0x254e7a` | `0x259000` | `e881410000` | Huff_Decode3Streams_scalar_tail_and_seam -> crt_memmove |
| `0x25506d` | `0x259000` | `e88e3f0000` | Huff_MakeLut -> crt_memmove |
| `0x255a81` | `0x256f60` | `e8da140000` | Huff_ReadCodeLengthsNew -> DecodeGolombRiceLengths |
| `0x255aab` | `0x2570a0` | `e8f0150000` | Huff_ReadCodeLengthsNew -> DecodeGolombRiceBits |
| `0x255d23` | `0x2573a0` | `e878160000` | Huff_ReadCodeLengthsNew -> Huff_ConvertToRanges |
| `0x257172` | `0x259000` | `e8891e0000` | DecodeGolombRiceBits -> crt_memmove |
| `0x257188` | `0x259000` | `e8731e0000` | DecodeGolombRiceBits -> crt_memmove |
| `0x2575aa` | `0x258b60` | `e8b1150000` | Huff_ConvertToRanges -> Huff_ConvertToRanges_SSSE3_bulk |
| `0x258c14` | `0x259000` | `e8e7030000` | Huff_ConvertToRanges_SSSE3_bulk -> crt_memmove |

The census has 22 independently decoded direct call sites into `0x250100`: 0x23fbe0, 0x23fd2b, 0x23ff4d, 0x240292, 0x2403d4, 0x2404c3, 0x240610, 0x2472a0, 0x2473eb, 0x247724, 0x247873, 0x2479e4, 0x247b42, 0x2485b5, 0x2486b4, 0x24d9a0, 0x24dad0, 0x252c6b, 0x252f96, 0x2530d2, 0x253291, 0x256840.

## Constant identity

- Reverse-offset table `0x2b6450`, 32 bytes: `36841feec637842b1b6834057a0c43121fe54d810caa20f39479d42e2d78c152` (`0020103008281838042414340c2c1c3c022212320a2a1a3a062616360e2e1e3e`)
- Rice value table `0x2b6970`, 1024 bytes: `50415750b91bf73eef3c409d4713814eef14df393951e6f1fe23355153ae8514`
- Rice length table `0x2b6d70`, 256 bytes: `df7b43d5d94331aa558573f3c2532efb13d889f35db49fd0330b91e1618ebdb8`

## Reproducible validation

Run:

```sh
python3 analysis/kraken-entropy-semantics/build_kraken_entropy_semantics.py
python3 analysis/kraken-entropy-semantics/validate_kraken_entropy_semantics.py
```

The validator requires the exact image/census/edge hashes, compares this report and ledger to a fresh deterministic build, and executes 687 fixtures. The local Python model and Unicorn harness never connect to the guest and invoke no driver/device interface.

## Closure boundary

Closed: every byte extent, listed constant, direct immediate call in the recovered map, all 22 census inbound calls to the dispatcher, and the complete type-0/type-2/type-4 semantic path through final seam validation.

Boundary-only: the explicit type-1 TANS, type-3 RLE, and type-5 recursive branches are named and edge-closed but not semantically expanded. Their descendants and the remainder of the larger decompression engine are outside this package. The mutable targets behind the two optional callback thunks cannot be recovered from static bytes.

Not established: live reachability during the game capture, actual live compressed inputs/outputs, exact Oodle product/version attribution, or producer provenance. No guest instrumentation or new acquisition was performed.
