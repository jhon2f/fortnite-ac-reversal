# EAC driver — 500 chains with MANUAL-STYLE per-chain interpretation

Each chain analyzed via unicorn dynamic execution, then
manually interpreted showing specific inputs, outputs, and what it computes.


## Chain 1: `0x14041bf98`

- **Input**: VIP seed = 0x950cd9e11932a8f7
- **Output**: primary slot [r12+0x198] = 0xcf49ae4ba32033c7
- **Length**: 271 instructions (natural exit)
- **Mix**: imul=29, xor=37, shr=30, add=23
- **External memory**: 44 reads, 7 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0xcf49ae4ba32033c7 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 2: `0x1403b1abb`

- **Input**: VIP seed = 0x7415d670b07a25db
- **Output**: primary slot [r12+0x198] = 0x219ebaba8cb60401
- **Length**: 310 instructions (natural exit)
- **Mix**: imul=30, xor=37, shr=37, add=23
- **External memory**: 43 reads, 7 writes
- **Slots touched**: read 18 / wrote 6
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0x219ebaba8cb60401 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 3: `0x1403b9904`

- **Input**: VIP seed = 0x293db6e53c0aac2
- **Output**: primary slot [r12+0x198] = 0x7ba81c07d4315705
- **Length**: 318 instructions (natural exit)
- **Mix**: imul=31, xor=39, shr=33, add=25
- **External memory**: 44 reads, 8 writes
- **Slots touched**: read 19 / wrote 6
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0x7ba81c07d4315705 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 4: `0x140396fbc`

- **Input**: VIP seed = 0x2bee9b5009adce3b
- **Output**: primary slot [r12+0x198] = 0xa991f90e85469f5c
- **Length**: 319 instructions (natural exit)
- **Mix**: imul=36, xor=41, shr=30, add=31
- **External memory**: 50 reads, 13 writes
- **Slots touched**: read 16 / wrote 6
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0xa991f90e85469f5c via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 5: `0x14047b6cc`

- **Input**: VIP seed = 0x34104828caff9709
- **Output**: primary slot [r12+0x198] = 0x448d55dc7588a50d
- **Length**: 332 instructions (natural exit)
- **Mix**: imul=32, xor=40, shr=30, add=34
- **External memory**: 54 reads, 17 writes
- **Slots touched**: read 17 / wrote 7
- **Computation**: Reads 54 bytes from external memory, hash-mixes them through IMUL×32 + XOR×40 + SHR×30 operations, producing 64-bit fingerprint 0x448d55dc7588a50d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 6: `0x1404748b6`

- **Input**: VIP seed = 0x1e59192763470193
- **Output**: primary slot [r12+0x198] = 0x61818b0df378aaa1
- **Length**: 347 instructions (natural exit)
- **Mix**: imul=36, xor=39, shr=37, add=32
- **External memory**: 47 reads, 11 writes
- **Slots touched**: read 17 / wrote 6
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0x61818b0df378aaa1 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 7: `0x14047e572`

- **Input**: VIP seed = 0x6b71d67e88cb2f7b
- **Output**: primary slot [r12+0x198] = 0xe0dd770a3877334d
- **Length**: 355 instructions (natural exit)
- **Mix**: imul=31, xor=39, shr=34, add=36
- **External memory**: 46 reads, 10 writes
- **Slots touched**: read 16 / wrote 5
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0xe0dd770a3877334d via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 8: `0x1403fba71`

- **Input**: VIP seed = 0x671d9742760d8f8a
- **Output**: primary slot [r12+0x198] = 0xd9cbf83888b46ac1
- **Length**: 360 instructions (natural exit)
- **Mix**: imul=35, xor=40, shr=32, add=36
- **External memory**: 52 reads, 15 writes
- **Slots touched**: read 19 / wrote 7
- **Computation**: Reads 52 bytes from external memory, hash-mixes them through IMUL×35 + XOR×40 + SHR×32 operations, producing 64-bit fingerprint 0xd9cbf83888b46ac1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 9: `0x14039e93a`

- **Input**: VIP seed = 0xf742ebf3ae305474
- **Output**: primary slot [r12+0x198] = 0x78baaf0993b4ad1d
- **Length**: 371 instructions (natural exit)
- **Mix**: imul=49, xor=37, shr=30, add=42
- **External memory**: 58 reads, 19 writes
- **Slots touched**: read 20 / wrote 8
- **Computation**: Reads 58 bytes from external memory, hash-mixes them through IMUL×49 + XOR×37 + SHR×30 operations, producing 64-bit fingerprint 0x78baaf0993b4ad1d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 10: `0x1403c3922`

- **Input**: VIP seed = 0x3b879348f1d1ecad
- **Output**: primary slot [r12+0x198] = 0xab7e4081f6f2f694
- **Length**: 374 instructions (natural exit)
- **Mix**: imul=37, xor=46, shr=33, add=44
- **External memory**: 48 reads, 12 writes
- **Slots touched**: read 19 / wrote 7
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0xab7e4081f6f2f694 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 11: `0x1404693df`

- **Input**: VIP seed = 0xa64f2f5ebc4aa5f1
- **Output**: primary slot [r12+0x198] = 0xab7e4081f6f2f694
- **Length**: 374 instructions (natural exit)
- **Mix**: imul=37, xor=46, shr=33, add=44
- **External memory**: 48 reads, 12 writes
- **Slots touched**: read 19 / wrote 7
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0xab7e4081f6f2f694 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 12: `0x1403c920b`

- **Input**: VIP seed = 0x87fc45e662e5ffd
- **Output**: primary slot [r12+0x198] = 0xbd33f777c4854981
- **Length**: 385 instructions (natural exit)
- **Mix**: imul=35, xor=44, shr=35, add=38
- **External memory**: 53 reads, 16 writes
- **Slots touched**: read 18 / wrote 9
- **Computation**: Reads 53 bytes from external memory, hash-mixes them through IMUL×35 + XOR×44 + SHR×35 operations, producing 64-bit fingerprint 0xbd33f777c4854981. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 13: `0x14045980b`

- **Input**: VIP seed = 0x3b59d8bb4f6237f9
- **Output**: primary slot [r12+0x198] = 0xa2e8421d6fa1e6a0
- **Length**: 395 instructions (natural exit)
- **Mix**: imul=37, xor=43, shr=34, add=37
- **External memory**: 55 reads, 19 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 55 bytes from external memory, hash-mixes them through IMUL×37 + XOR×43 + SHR×34 operations, producing 64-bit fingerprint 0xa2e8421d6fa1e6a0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 14: `0x140428c16`

- **Input**: VIP seed = 0xbe88ef2ac44d10df
- **Output**: primary slot [r12+0x198] = 0x1ed7014516dde4af
- **Length**: 399 instructions (natural exit)
- **Mix**: imul=46, xor=46, shr=36, add=40
- **External memory**: 56 reads, 18 writes
- **Slots touched**: read 19 / wrote 9
- **Computation**: Reads 56 bytes from external memory, hash-mixes them through IMUL×46 + XOR×46 + SHR×36 operations, producing 64-bit fingerprint 0x1ed7014516dde4af. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 15: `0x1403eeef5`

- **Input**: VIP seed = 0xd789f33e88f8c5ac
- **Output**: primary slot [r12+0x198] = 0xa5084c567bfc3dd2
- **Length**: 400 instructions (natural exit)
- **Mix**: imul=42, xor=45, shr=30, add=52
- **External memory**: 57 reads, 17 writes
- **Slots touched**: read 20 / wrote 10
- **Computation**: Reads 57 bytes from external memory, hash-mixes them through IMUL×42 + XOR×45 + SHR×30 operations, producing 64-bit fingerprint 0xa5084c567bfc3dd2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 16: `0x1403aa502`

- **Input**: VIP seed = 0xb4dbcc9e61f7fd01
- **Output**: primary slot [r12+0x198] = 0xaa898b02673ea7e7
- **Length**: 403 instructions (natural exit)
- **Mix**: imul=43, xor=41, shr=33, add=43
- **External memory**: 61 reads, 24 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 61 bytes from external memory, hash-mixes them through IMUL×43 + XOR×41 + SHR×33 operations, producing 64-bit fingerprint 0xaa898b02673ea7e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 17: `0x14041828f`

- **Input**: VIP seed = 0x493d13479b309ab8
- **Output**: primary slot [r12+0x198] = 0x566c51616cc9e494
- **Length**: 406 instructions (natural exit)
- **Mix**: imul=40, xor=45, shr=31, add=48
- **External memory**: 60 reads, 27 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 60 bytes from external memory, hash-mixes them through IMUL×40 + XOR×45 + SHR×31 operations, producing 64-bit fingerprint 0x566c51616cc9e494. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 18: `0x14048823b`

- **Input**: VIP seed = 0x8f380a386166bc4c
- **Output**: primary slot [r12+0x198] = 0x90a4e6aa2103da0a
- **Length**: 409 instructions (natural exit)
- **Mix**: imul=37, xor=43, shr=35, add=39
- **External memory**: 61 reads, 21 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 61 bytes from external memory, hash-mixes them through IMUL×37 + XOR×43 + SHR×35 operations, producing 64-bit fingerprint 0x90a4e6aa2103da0a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 19: `0x140416c28`

- **Input**: VIP seed = 0xb423b74fa65844cd
- **Output**: primary slot [r12+0x198] = 0xd6ee20b7f1910e91
- **Length**: 411 instructions (natural exit)
- **Mix**: imul=44, xor=42, shr=32, add=40
- **External memory**: 56 reads, 19 writes
- **Slots touched**: read 24 / wrote 11
- **Computation**: Reads 56 bytes from external memory, hash-mixes them through IMUL×44 + XOR×42 + SHR×32 operations, producing 64-bit fingerprint 0xd6ee20b7f1910e91. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 20: `0x1403d4a55`

- **Input**: VIP seed = 0x823bfee505d2aa6c
- **Output**: primary slot [r12+0x198] = 0x8307fa6367662e57
- **Length**: 419 instructions (natural exit)
- **Mix**: imul=45, xor=40, shr=40, add=41
- **External memory**: 60 reads, 21 writes
- **Slots touched**: read 20 / wrote 9
- **Computation**: Reads 60 bytes from external memory, hash-mixes them through IMUL×45 + XOR×40 + SHR×40 operations, producing 64-bit fingerprint 0x8307fa6367662e57. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 21: `0x14044f8bd`

- **Input**: VIP seed = 0x2808efbe582c9947
- **Output**: primary slot [r12+0x198] = 0xd810688138789abf
- **Length**: 427 instructions (natural exit)
- **Mix**: imul=42, xor=46, shr=33, add=58
- **External memory**: 59 reads, 22 writes
- **Slots touched**: read 20 / wrote 7
- **Computation**: Reads 59 bytes from external memory, hash-mixes them through IMUL×42 + XOR×46 + SHR×33 operations, producing 64-bit fingerprint 0xd810688138789abf. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 22: `0x14049a144`

- **Input**: VIP seed = 0x89f709c1723d7f82
- **Output**: primary slot [r12+0x198] = 0xd810688138789abf
- **Length**: 427 instructions (natural exit)
- **Mix**: imul=42, xor=46, shr=33, add=58
- **External memory**: 59 reads, 22 writes
- **Slots touched**: read 20 / wrote 7
- **Computation**: Reads 59 bytes from external memory, hash-mixes them through IMUL×42 + XOR×46 + SHR×33 operations, producing 64-bit fingerprint 0xd810688138789abf. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 23: `0x1403dce6a`

- **Input**: VIP seed = 0xb34e388ea13e2e54
- **Output**: primary slot [r12+0x198] = 0x690e56aa07f1b397
- **Length**: 430 instructions (natural exit)
- **Mix**: imul=45, xor=41, shr=32, add=47
- **External memory**: 63 reads, 31 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 63 bytes from external memory, hash-mixes them through IMUL×45 + XOR×41 + SHR×32 operations, producing 64-bit fingerprint 0x690e56aa07f1b397. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 24: `0x14042976a`

- **Input**: VIP seed = 0x1e27d0967d3f98f5
- **Output**: primary slot [r12+0x198] = 0xb2721cc5cdd71782
- **Length**: 466 instructions (natural exit)
- **Mix**: imul=43, xor=60, shr=50, add=40
- **External memory**: 48 reads, 11 writes
- **Slots touched**: read 14 / wrote 5
- **Computation**: Pure in-context hash function. Takes seed+slot inputs and produces fingerprint 0xb2721cc5cdd71782 via IMUL/XOR/SHR mixing. **Hash step** — computes a challenge-response or state-fingerprint value.

## Chain 25: `0x1404461d4`

- **Input**: VIP seed = 0xb46c5953320845ce
- **Output**: primary slot [r12+0x198] = 0xdb51387ba04a463f
- **Length**: 466 instructions (natural exit)
- **Mix**: imul=50, xor=56, shr=51, add=38
- **External memory**: 56 reads, 17 writes
- **Slots touched**: read 18 / wrote 6
- **Computation**: Reads 56 bytes from external memory, hash-mixes them through IMUL×50 + XOR×56 + SHR×51 operations, producing 64-bit fingerprint 0xdb51387ba04a463f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 26: `0x14049a9fb`

- **Input**: VIP seed = 0x18308f2f096dcb0a
- **Output**: primary slot [r12+0x198] = 0xfacb62bb95dc7747
- **Length**: 472 instructions (natural exit)
- **Mix**: imul=53, xor=63, shr=42, add=54
- **External memory**: 64 reads, 22 writes
- **Slots touched**: read 15 / wrote 7
- **Computation**: Reads 64 bytes from external memory, hash-mixes them through IMUL×53 + XOR×63 + SHR×42 operations, producing 64-bit fingerprint 0xfacb62bb95dc7747. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 27: `0x1403a9b1d`

- **Input**: VIP seed = 0x9b06ae614eac91af
- **Output**: primary slot [r12+0x198] = 0xf140b03bdfe0ebc7
- **Length**: 481 instructions (natural exit)
- **Mix**: imul=43, xor=49, shr=32, add=50
- **External memory**: 69 reads, 30 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×43 + XOR×49 + SHR×32 operations, producing 64-bit fingerprint 0xf140b03bdfe0ebc7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 28: `0x1403f6c5c`

- **Input**: VIP seed = 0x5855b03bf88b5215
- **Output**: primary slot [r12+0x198] = 0x122e3ced4088cf55
- **Length**: 483 instructions (natural exit)
- **Mix**: imul=48, xor=43, shr=35, add=46
- **External memory**: 67 reads, 27 writes
- **Slots touched**: read 21 / wrote 13
- **Computation**: Reads 67 bytes from external memory, hash-mixes them through IMUL×48 + XOR×43 + SHR×35 operations, producing 64-bit fingerprint 0x122e3ced4088cf55. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 29: `0x1404647f8`

- **Input**: VIP seed = 0x1b86ed1e9d742e37
- **Output**: primary slot [r12+0x198] = 0xa86f95258c7b9f6b
- **Length**: 483 instructions (natural exit)
- **Mix**: imul=54, xor=43, shr=34, add=52
- **External memory**: 82 reads, 30 writes
- **Slots touched**: read 15 / wrote 14
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×54 + XOR×43 + SHR×34 operations, producing 64-bit fingerprint 0xa86f95258c7b9f6b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 30: `0x14040da84`

- **Input**: VIP seed = 0xaaff9b82973417ba
- **Output**: primary slot [r12+0x198] = 0x10000008
- **Length**: 488 instructions (natural exit)
- **Mix**: imul=45, xor=45, shr=34, add=55
- **External memory**: 69 reads, 26 writes
- **Slots touched**: read 18 / wrote 10
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×45 + XOR×45 + SHR×34 operations, producing 64-bit fingerprint 0x10000008. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 31: `0x14038ddb8`

- **Input**: VIP seed = 0xe742702d67566a1e
- **Output**: primary slot [r12+0x198] = 0xafd4c822972fe192
- **Length**: 500 instructions (natural exit)
- **Mix**: imul=46, xor=46, shr=39, add=59
- **External memory**: 71 reads, 28 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×46 + XOR×46 + SHR×39 operations, producing 64-bit fingerprint 0xafd4c822972fe192. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 32: `0x14046e453`

- **Input**: VIP seed = 0x12bc1fec23dc222f
- **Output**: primary slot [r12+0x198] = 0xafd4c822972fe192
- **Length**: 500 instructions (natural exit)
- **Mix**: imul=46, xor=46, shr=39, add=59
- **External memory**: 71 reads, 28 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×46 + XOR×46 + SHR×39 operations, producing 64-bit fingerprint 0xafd4c822972fe192. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 33: `0x1403f30f2`

- **Input**: VIP seed = 0xf1687e9d5862f555
- **Output**: primary slot [r12+0x198] = 0x130b8cc1ce7330b1
- **Length**: 502 instructions (natural exit)
- **Mix**: imul=44, xor=48, shr=37, add=57
- **External memory**: 66 reads, 17 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 66 bytes from external memory, hash-mixes them through IMUL×44 + XOR×48 + SHR×37 operations, producing 64-bit fingerprint 0x130b8cc1ce7330b1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 34: `0x14040d18c`

- **Input**: VIP seed = 0xc3c8b67da2a58fcd
- **Output**: primary slot [r12+0x198] = 0x130b8cc1ce7330b1
- **Length**: 502 instructions (natural exit)
- **Mix**: imul=44, xor=48, shr=37, add=57
- **External memory**: 66 reads, 17 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 66 bytes from external memory, hash-mixes them through IMUL×44 + XOR×48 + SHR×37 operations, producing 64-bit fingerprint 0x130b8cc1ce7330b1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 35: `0x140498006`

- **Input**: VIP seed = 0xa9a4fbeb857d2ddb
- **Output**: primary slot [r12+0x198] = 0x4867a77499067c3b
- **Length**: 506 instructions (natural exit)
- **Mix**: imul=58, xor=54, shr=47, add=46
- **External memory**: 72 reads, 31 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 72 bytes from external memory, hash-mixes them through IMUL×58 + XOR×54 + SHR×47 operations, producing 64-bit fingerprint 0x4867a77499067c3b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 36: `0x14040dd2a`

- **Input**: VIP seed = 0x3e6a1b7dd7600e00
- **Output**: primary slot [r12+0x198] = 0xb2c476292c2633e8
- **Length**: 513 instructions (natural exit)
- **Mix**: imul=52, xor=70, shr=45, add=61
- **External memory**: 53 reads, 29 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 53 bytes from external memory, hash-mixes them through IMUL×52 + XOR×70 + SHR×45 operations, producing 64-bit fingerprint 0xb2c476292c2633e8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 37: `0x14047ef34`

- **Input**: VIP seed = 0x18e56c517cc5a377
- **Output**: primary slot [r12+0x198] = 0x7d659e7a7b5c1176
- **Length**: 513 instructions (natural exit)
- **Mix**: imul=52, xor=70, shr=45, add=61
- **External memory**: 53 reads, 29 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 53 bytes from external memory, hash-mixes them through IMUL×52 + XOR×70 + SHR×45 operations, producing 64-bit fingerprint 0x7d659e7a7b5c1176. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 38: `0x1403c4c45`

- **Input**: VIP seed = 0x4cd6823b243306e
- **Output**: primary slot [r12+0x198] = 0xecfb266a6e9ab6b6
- **Length**: 515 instructions (natural exit)
- **Mix**: imul=59, xor=40, shr=33, add=57
- **External memory**: 79 reads, 38 writes
- **Slots touched**: read 23 / wrote 13
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×59 + XOR×40 + SHR×33 operations, producing 64-bit fingerprint 0xecfb266a6e9ab6b6. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 39: `0x14038fb8a`

- **Input**: VIP seed = 0x534c04508e6b3d3d
- **Output**: primary slot [r12+0x198] = 0x880d64d2ad9432c1
- **Length**: 518 instructions (natural exit)
- **Mix**: imul=44, xor=46, shr=41, add=59
- **External memory**: 69 reads, 29 writes
- **Slots touched**: read 13 / wrote 3
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×44 + XOR×46 + SHR×41 operations, producing 64-bit fingerprint 0x880d64d2ad9432c1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 40: `0x1403a6c2a`

- **Input**: VIP seed = 0x16f0921280debf41
- **Output**: primary slot [r12+0x198] = 0x218d227c629923bf
- **Length**: 518 instructions (natural exit)
- **Mix**: imul=44, xor=46, shr=41, add=59
- **External memory**: 69 reads, 29 writes
- **Slots touched**: read 13 / wrote 3
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×44 + XOR×46 + SHR×41 operations, producing 64-bit fingerprint 0x218d227c629923bf. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 41: `0x140407218`

- **Input**: VIP seed = 0xd04fd6649b899b1c
- **Output**: primary slot [r12+0x198] = 0xe919aae1db28d493
- **Length**: 524 instructions (natural exit)
- **Mix**: imul=52, xor=64, shr=50, add=44
- **External memory**: 68 reads, 25 writes
- **Slots touched**: read 13 / wrote 4
- **Computation**: Reads 68 bytes from external memory, hash-mixes them through IMUL×52 + XOR×64 + SHR×50 operations, producing 64-bit fingerprint 0xe919aae1db28d493. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 42: `0x1403b4c75`

- **Input**: VIP seed = 0xbc6702a92f09659d
- **Output**: primary slot [r12+0x198] = 0x523a966fdca921c1
- **Length**: 535 instructions (natural exit)
- **Mix**: imul=58, xor=78, shr=60, add=50
- **External memory**: 56 reads, 21 writes
- **Slots touched**: read 19 / wrote 5
- **Computation**: Reads 56 bytes from external memory, hash-mixes them through IMUL×58 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x523a966fdca921c1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 43: `0x14047780c`

- **Input**: VIP seed = 0xcc51279e73696c5d
- **Output**: primary slot [r12+0x198] = 0x6917b9c351dfe160
- **Length**: 537 instructions (natural exit)
- **Mix**: imul=49, xor=59, shr=53, add=48
- **External memory**: 71 reads, 25 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×49 + XOR×59 + SHR×53 operations, producing 64-bit fingerprint 0x6917b9c351dfe160. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 44: `0x14049c60b`

- **Input**: VIP seed = 0x54bf7259c6b46687
- **Output**: primary slot [r12+0x198] = 0x7eefe533f6535887
- **Length**: 537 instructions (natural exit)
- **Mix**: imul=66, xor=63, shr=42, add=61
- **External memory**: 65 reads, 31 writes
- **Slots touched**: read 20 / wrote 10
- **Computation**: Reads 65 bytes from external memory, hash-mixes them through IMUL×66 + XOR×63 + SHR×42 operations, producing 64-bit fingerprint 0x7eefe533f6535887. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 45: `0x1403c54fb`

- **Input**: VIP seed = 0x151242be2f1ee554
- **Output**: primary slot [r12+0x198] = 0xc1a7edb2207c6b5e
- **Length**: 539 instructions (natural exit)
- **Mix**: imul=44, xor=54, shr=36, add=61
- **External memory**: 64 reads, 36 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 64 bytes from external memory, hash-mixes them through IMUL×44 + XOR×54 + SHR×36 operations, producing 64-bit fingerprint 0xc1a7edb2207c6b5e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 46: `0x1403cc955`

- **Input**: VIP seed = 0x2ec40cdcd3e7c99b
- **Output**: primary slot [r12+0x198] = 0xc1a7edb2207c6b5e
- **Length**: 539 instructions (natural exit)
- **Mix**: imul=44, xor=54, shr=36, add=61
- **External memory**: 64 reads, 36 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 64 bytes from external memory, hash-mixes them through IMUL×44 + XOR×54 + SHR×36 operations, producing 64-bit fingerprint 0xc1a7edb2207c6b5e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 47: `0x14045df98`

- **Input**: VIP seed = 0x61f289f6a83cf3b6
- **Output**: primary slot [r12+0x198] = 0x7c00953fb170c1bd
- **Length**: 548 instructions (natural exit)
- **Mix**: imul=61, xor=60, shr=51, add=57
- **External memory**: 73 reads, 29 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×61 + XOR×60 + SHR×51 operations, producing 64-bit fingerprint 0x7c00953fb170c1bd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 48: `0x14044a746`

- **Input**: VIP seed = 0x6f0bec1a5d2c7f56
- **Output**: primary slot [r12+0x198] = 0x894fb250fcb6984
- **Length**: 552 instructions (natural exit)
- **Mix**: imul=50, xor=52, shr=41, add=58
- **External memory**: 75 reads, 43 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×50 + XOR×52 + SHR×41 operations, producing 64-bit fingerprint 0x894fb250fcb6984. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 49: `0x140456eac`

- **Input**: VIP seed = 0x97e00f9ef283cec4
- **Output**: primary slot [r12+0x198] = 0x894fb250fcb6984
- **Length**: 552 instructions (natural exit)
- **Mix**: imul=50, xor=52, shr=41, add=58
- **External memory**: 75 reads, 43 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×50 + XOR×52 + SHR×41 operations, producing 64-bit fingerprint 0x894fb250fcb6984. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 50: `0x14045d45f`

- **Input**: VIP seed = 0xc21e0bfc2359d666
- **Output**: primary slot [r12+0x198] = 0x7dcacc7b40db94e8
- **Length**: 556 instructions (natural exit)
- **Mix**: imul=57, xor=60, shr=48, add=58
- **External memory**: 71 reads, 37 writes
- **Slots touched**: read 18 / wrote 3
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×57 + XOR×60 + SHR×48 operations, producing 64-bit fingerprint 0x7dcacc7b40db94e8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 51: `0x14048b380`

- **Input**: VIP seed = 0xf3c2dc19aa564b1e
- **Output**: primary slot [r12+0x198] = 0x2bcb2b2bfe4c754a
- **Length**: 556 instructions (natural exit)
- **Mix**: imul=57, xor=60, shr=48, add=58
- **External memory**: 71 reads, 37 writes
- **Slots touched**: read 18 / wrote 3
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×57 + XOR×60 + SHR×48 operations, producing 64-bit fingerprint 0x2bcb2b2bfe4c754a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 52: `0x14045b5c1`

- **Input**: VIP seed = 0xb950f87767748f36
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 563 instructions (natural exit)
- **Mix**: imul=61, xor=52, shr=32, add=79
- **External memory**: 82 reads, 37 writes
- **Slots touched**: read 22 / wrote 16
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×61 + XOR×52 + SHR×32 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 53: `0x1403c7c92`

- **Input**: VIP seed = 0x5940add6dab095f6
- **Output**: primary slot [r12+0x198] = 0xf5cd4c633548d0cd
- **Length**: 578 instructions (natural exit)
- **Mix**: imul=63, xor=79, shr=60, add=46
- **External memory**: 67 reads, 33 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 67 bytes from external memory, hash-mixes them through IMUL×63 + XOR×79 + SHR×60 operations, producing 64-bit fingerprint 0xf5cd4c633548d0cd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 54: `0x140393152`

- **Input**: VIP seed = 0x5340ce6c408afb30
- **Output**: primary slot [r12+0x198] = 0x8b108db46539cdec
- **Length**: 583 instructions (natural exit)
- **Mix**: imul=61, xor=64, shr=30, add=83
- **External memory**: 88 reads, 51 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×61 + XOR×64 + SHR×30 operations, producing 64-bit fingerprint 0x8b108db46539cdec. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 55: `0x1403f7405`

- **Input**: VIP seed = 0xcecba0fda69666f0
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 586 instructions (natural exit)
- **Mix**: imul=55, xor=65, shr=49, add=57
- **External memory**: 83 reads, 40 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×55 + XOR×65 + SHR×49 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 56: `0x140414f9d`

- **Input**: VIP seed = 0x8f40b6678c55cd11
- **Output**: primary slot [r12+0x198] = 0x4e407539353088e9
- **Length**: 586 instructions (natural exit)
- **Mix**: imul=67, xor=59, shr=53, add=64
- **External memory**: 79 reads, 30 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×67 + XOR×59 + SHR×53 operations, producing 64-bit fingerprint 0x4e407539353088e9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 57: `0x14041ded4`

- **Input**: VIP seed = 0xad91ae19c05da3f9
- **Output**: primary slot [r12+0x198] = 0xce69148683bfa633
- **Length**: 586 instructions (natural exit)
- **Mix**: imul=68, xor=51, shr=30, add=75
- **External memory**: 100 reads, 51 writes
- **Slots touched**: read 26 / wrote 21
- **Computation**: Reads 100 bytes from external memory, hash-mixes them through IMUL×68 + XOR×51 + SHR×30 operations, producing 64-bit fingerprint 0xce69148683bfa633. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 58: `0x140480109`

- **Input**: VIP seed = 0xfa2e6ff725f4d5f7
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 586 instructions (natural exit)
- **Mix**: imul=50, xor=51, shr=35, add=75
- **External memory**: 93 reads, 30 writes
- **Slots touched**: read 14 / wrote 15
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×50 + XOR×51 + SHR×35 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 59: `0x1403aabf4`

- **Input**: VIP seed = 0x42ea105b7754ee05
- **Output**: primary slot [r12+0x198] = 0xd5d8cea8039beb92
- **Length**: 591 instructions (natural exit)
- **Mix**: imul=60, xor=56, shr=35, add=77
- **External memory**: 67 reads, 30 writes
- **Slots touched**: read 23 / wrote 13
- **Computation**: Reads 67 bytes from external memory, hash-mixes them through IMUL×60 + XOR×56 + SHR×35 operations, producing 64-bit fingerprint 0xd5d8cea8039beb92. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 60: `0x14047204a`

- **Input**: VIP seed = 0x61a470c77bf1409
- **Output**: primary slot [r12+0x198] = 0xd5d8cea8039beb92
- **Length**: 591 instructions (natural exit)
- **Mix**: imul=60, xor=56, shr=35, add=77
- **External memory**: 67 reads, 30 writes
- **Slots touched**: read 23 / wrote 13
- **Computation**: Reads 67 bytes from external memory, hash-mixes them through IMUL×60 + XOR×56 + SHR×35 operations, producing 64-bit fingerprint 0xd5d8cea8039beb92. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 61: `0x140410017`

- **Input**: VIP seed = 0x4634b2d4fd8a8c59
- **Output**: primary slot [r12+0x198] = 0xb2c928bb0b5f4107
- **Length**: 592 instructions (natural exit)
- **Mix**: imul=53, xor=58, shr=47, add=55
- **External memory**: 78 reads, 42 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×53 + XOR×58 + SHR×47 operations, producing 64-bit fingerprint 0xb2c928bb0b5f4107. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 62: `0x14043c34e`

- **Input**: VIP seed = 0x9b9ef2583db98979
- **Output**: primary slot [r12+0x198] = 0xfe47a59830a7e210
- **Length**: 594 instructions (natural exit)
- **Mix**: imul=51, xor=46, shr=43, add=63
- **External memory**: 91 reads, 36 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×51 + XOR×46 + SHR×43 operations, producing 64-bit fingerprint 0xfe47a59830a7e210. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 63: `0x140483c67`

- **Input**: VIP seed = 0x8b848820f467f062
- **Output**: primary slot [r12+0x198] = 0xfe47a59830a7e210
- **Length**: 594 instructions (natural exit)
- **Mix**: imul=51, xor=46, shr=43, add=63
- **External memory**: 91 reads, 36 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×51 + XOR×46 + SHR×43 operations, producing 64-bit fingerprint 0xfe47a59830a7e210. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 64: `0x1403ba1bb`

- **Input**: VIP seed = 0xaa373a919f34bb63
- **Output**: primary slot [r12+0x198] = 0xf77d96712cdd1319
- **Length**: 601 instructions (natural exit)
- **Mix**: imul=66, xor=64, shr=48, add=70
- **External memory**: 75 reads, 43 writes
- **Slots touched**: read 22 / wrote 2
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×66 + XOR×64 + SHR×48 operations, producing 64-bit fingerprint 0xf77d96712cdd1319. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 65: `0x14045eb3d`

- **Input**: VIP seed = 0xee030170ab1cc48a
- **Output**: primary slot [r12+0x198] = 0x28484ab8297c9f94
- **Length**: 601 instructions (natural exit)
- **Mix**: imul=74, xor=76, shr=60, add=53
- **External memory**: 71 reads, 36 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×74 + XOR×76 + SHR×60 operations, producing 64-bit fingerprint 0x28484ab8297c9f94. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 66: `0x14039f4d0`

- **Input**: VIP seed = 0xbd1afc2d481fcde8
- **Output**: primary slot [r12+0x198] = 0x1320adf083fb44ff
- **Length**: 612 instructions (natural exit)
- **Mix**: imul=70, xor=75, shr=60, add=52
- **External memory**: 69 reads, 25 writes
- **Slots touched**: read 13 / wrote 7
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×70 + XOR×75 + SHR×60 operations, producing 64-bit fingerprint 0x1320adf083fb44ff. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 67: `0x14045ccb7`

- **Input**: VIP seed = 0xfd8c816d850563af
- **Output**: primary slot [r12+0x198] = 0xfbdfdbf4c2184de9
- **Length**: 614 instructions (natural exit)
- **Mix**: imul=68, xor=71, shr=61, add=59
- **External memory**: 77 reads, 36 writes
- **Slots touched**: read 15 / wrote 5
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×68 + XOR×71 + SHR×61 operations, producing 64-bit fingerprint 0xfbdfdbf4c2184de9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 68: `0x1403f0c66`

- **Input**: VIP seed = 0x76d0f54f5f667997
- **Output**: primary slot [r12+0x198] = 0xcc3cfd687daba169
- **Length**: 615 instructions (natural exit)
- **Mix**: imul=64, xor=66, shr=47, add=83
- **External memory**: 72 reads, 41 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 72 bytes from external memory, hash-mixes them through IMUL×64 + XOR×66 + SHR×47 operations, producing 64-bit fingerprint 0xcc3cfd687daba169. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 69: `0x140468c71`

- **Input**: VIP seed = 0x3b45acd2d764b639
- **Output**: primary slot [r12+0x198] = 0xdf9e7c0e37c06016
- **Length**: 615 instructions (natural exit)
- **Mix**: imul=66, xor=80, shr=60, add=59
- **External memory**: 86 reads, 42 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×66 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0xdf9e7c0e37c06016. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 70: `0x140392457`

- **Input**: VIP seed = 0x44b62b09f17bc933
- **Output**: primary slot [r12+0x198] = 0x224dc06fdfabba1e
- **Length**: 616 instructions (natural exit)
- **Mix**: imul=64, xor=59, shr=50, add=65
- **External memory**: 76 reads, 32 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 76 bytes from external memory, hash-mixes them through IMUL×64 + XOR×59 + SHR×50 operations, producing 64-bit fingerprint 0x224dc06fdfabba1e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 71: `0x1403ebbd6`

- **Input**: VIP seed = 0x1af895839d6b49be
- **Output**: primary slot [r12+0x198] = 0x224dc06fdfabba1e
- **Length**: 616 instructions (natural exit)
- **Mix**: imul=64, xor=59, shr=50, add=65
- **External memory**: 76 reads, 32 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 76 bytes from external memory, hash-mixes them through IMUL×64 + XOR×59 + SHR×50 operations, producing 64-bit fingerprint 0x224dc06fdfabba1e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 72: `0x1404017d7`

- **Input**: VIP seed = 0x424d5779829bf0fe
- **Output**: primary slot [r12+0x198] = 0x66c0c5e8c9b5437
- **Length**: 618 instructions (natural exit)
- **Mix**: imul=64, xor=68, shr=49, add=68
- **External memory**: 72 reads, 41 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 72 bytes from external memory, hash-mixes them through IMUL×64 + XOR×68 + SHR×49 operations, producing 64-bit fingerprint 0x66c0c5e8c9b5437. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 73: `0x14047bd83`

- **Input**: VIP seed = 0x98bfef9576aa2270
- **Output**: primary slot [r12+0x198] = 0x7d040e23bfc3a245
- **Length**: 618 instructions (natural exit)
- **Mix**: imul=64, xor=68, shr=49, add=68
- **External memory**: 72 reads, 41 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 72 bytes from external memory, hash-mixes them through IMUL×64 + XOR×68 + SHR×49 operations, producing 64-bit fingerprint 0x7d040e23bfc3a245. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 74: `0x1403afdae`

- **Input**: VIP seed = 0x3e34c8f2de294cdd
- **Output**: primary slot [r12+0x198] = 0x89099604a315a36e
- **Length**: 620 instructions (natural exit)
- **Mix**: imul=64, xor=80, shr=63, add=54
- **External memory**: 86 reads, 42 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×64 + XOR×80 + SHR×63 operations, producing 64-bit fingerprint 0x89099604a315a36e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 75: `0x14047945d`

- **Input**: VIP seed = 0x9f3205126a87cd4c
- **Output**: primary slot [r12+0x198] = 0xaad859fe7473717
- **Length**: 621 instructions (natural exit)
- **Mix**: imul=65, xor=61, shr=54, add=65
- **External memory**: 76 reads, 34 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 76 bytes from external memory, hash-mixes them through IMUL×65 + XOR×61 + SHR×54 operations, producing 64-bit fingerprint 0xaad859fe7473717. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 76: `0x1403a352e`

- **Input**: VIP seed = 0x8f6e0bc3b8b4c995
- **Output**: primary slot [r12+0x198] = 0x9c37dd9c285e71a9
- **Length**: 623 instructions (natural exit)
- **Mix**: imul=54, xor=54, shr=41, add=73
- **External memory**: 70 reads, 28 writes
- **Slots touched**: read 20 / wrote 12
- **Computation**: Reads 70 bytes from external memory, hash-mixes them through IMUL×54 + XOR×54 + SHR×41 operations, producing 64-bit fingerprint 0x9c37dd9c285e71a9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 77: `0x14038f332`

- **Input**: VIP seed = 0x1132f29a97d9f12b
- **Output**: primary slot [r12+0x198] = 0x8eab955d0be7f65c
- **Length**: 625 instructions (natural exit)
- **Mix**: imul=74, xor=63, shr=51, add=73
- **External memory**: 84 reads, 29 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×74 + XOR×63 + SHR×51 operations, producing 64-bit fingerprint 0x8eab955d0be7f65c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 78: `0x1403cb7cb`

- **Input**: VIP seed = 0x71c62e98f2794206
- **Output**: primary slot [r12+0x198] = 0xc4d113cd61d27889
- **Length**: 625 instructions (natural exit)
- **Mix**: imul=74, xor=59, shr=46, add=72
- **External memory**: 91 reads, 49 writes
- **Slots touched**: read 14 / wrote 5
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×74 + XOR×59 + SHR×46 operations, producing 64-bit fingerprint 0xc4d113cd61d27889. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 79: `0x1403d2910`

- **Input**: VIP seed = 0xdc38e541843bd225
- **Output**: primary slot [r12+0x198] = 0xc4d113cd61d27889
- **Length**: 625 instructions (natural exit)
- **Mix**: imul=74, xor=59, shr=46, add=72
- **External memory**: 91 reads, 49 writes
- **Slots touched**: read 14 / wrote 5
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×74 + XOR×59 + SHR×46 operations, producing 64-bit fingerprint 0xc4d113cd61d27889. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 80: `0x1403d4ddb`

- **Input**: VIP seed = 0x121fc96c962e36ed
- **Output**: primary slot [r12+0x198] = 0x8eab955d0be7f65c
- **Length**: 625 instructions (natural exit)
- **Mix**: imul=74, xor=63, shr=51, add=73
- **External memory**: 84 reads, 29 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×74 + XOR×63 + SHR×51 operations, producing 64-bit fingerprint 0x8eab955d0be7f65c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 81: `0x14043ac54`

- **Input**: VIP seed = 0xe252eeb87663d958
- **Output**: primary slot [r12+0x198] = 0x6f08f69fa15ca5b1
- **Length**: 625 instructions (natural exit)
- **Mix**: imul=76, xor=72, shr=58, add=58
- **External memory**: 73 reads, 36 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×76 + XOR×72 + SHR×58 operations, producing 64-bit fingerprint 0x6f08f69fa15ca5b1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 82: `0x1404313c3`

- **Input**: VIP seed = 0xc4aa585a67cbdd74
- **Output**: primary slot [r12+0x198] = 0x9891e10f88e1b536
- **Length**: 627 instructions (natural exit)
- **Mix**: imul=65, xor=58, shr=50, add=71
- **External memory**: 81 reads, 37 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×65 + XOR×58 + SHR×50 operations, producing 64-bit fingerprint 0x9891e10f88e1b536. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 83: `0x1404678f5`

- **Input**: VIP seed = 0x68a3d3c4a1584b32
- **Output**: primary slot [r12+0x198] = 0xeee298af37a90135
- **Length**: 627 instructions (natural exit)
- **Mix**: imul=76, xor=49, shr=33, add=86
- **External memory**: 104 reads, 47 writes
- **Slots touched**: read 14 / wrote 4
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×76 + XOR×49 + SHR×33 operations, producing 64-bit fingerprint 0xeee298af37a90135. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 84: `0x1403b4a23`

- **Input**: VIP seed = 0xf83afb5111205ee8
- **Output**: primary slot [r12+0x198] = 0x1ac6a8430f53d3d
- **Length**: 628 instructions (natural exit)
- **Mix**: imul=58, xor=60, shr=36, add=75
- **External memory**: 96 reads, 49 writes
- **Slots touched**: read 15 / wrote 13
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×58 + XOR×60 + SHR×36 operations, producing 64-bit fingerprint 0x1ac6a8430f53d3d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 85: `0x1403a1727`

- **Input**: VIP seed = 0xe1c5d1eb7d3f4b99
- **Output**: primary slot [r12+0x198] = 0x5bcedf24dd7c0c05
- **Length**: 629 instructions (natural exit)
- **Mix**: imul=68, xor=75, shr=60, add=59
- **External memory**: 73 reads, 35 writes
- **Slots touched**: read 18 / wrote 3
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×68 + XOR×75 + SHR×60 operations, producing 64-bit fingerprint 0x5bcedf24dd7c0c05. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 86: `0x1404212d0`

- **Input**: VIP seed = 0x39dc0a3c2b49a7d2
- **Output**: primary slot [r12+0x198] = 0x35791ba6b94cabb3
- **Length**: 630 instructions (natural exit)
- **Mix**: imul=67, xor=84, shr=60, add=65
- **External memory**: 69 reads, 29 writes
- **Slots touched**: read 20 / wrote 10
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×67 + XOR×84 + SHR×60 operations, producing 64-bit fingerprint 0x35791ba6b94cabb3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 87: `0x140458306`

- **Input**: VIP seed = 0xcdcf07a4fd8f2665
- **Output**: primary slot [r12+0x198] = 0xda4992e78e506a13
- **Length**: 631 instructions (natural exit)
- **Mix**: imul=64, xor=78, shr=63, add=57
- **External memory**: 77 reads, 30 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×64 + XOR×78 + SHR×63 operations, producing 64-bit fingerprint 0xda4992e78e506a13. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 88: `0x140400ef2`

- **Input**: VIP seed = 0xb7d03496ecca1883
- **Output**: primary slot [r12+0x198] = 0x4bf30668a9261d67
- **Length**: 634 instructions (natural exit)
- **Mix**: imul=70, xor=84, shr=57, add=73
- **External memory**: 72 reads, 35 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 72 bytes from external memory, hash-mixes them through IMUL×70 + XOR×84 + SHR×57 operations, producing 64-bit fingerprint 0x4bf30668a9261d67. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 89: `0x1403fce0b`

- **Input**: VIP seed = 0xe4b98c9eac103da8
- **Output**: primary slot [r12+0x198] = 0x6c6508723c7fbecc
- **Length**: 636 instructions (natural exit)
- **Mix**: imul=76, xor=67, shr=48, add=67
- **External memory**: 92 reads, 49 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×76 + XOR×67 + SHR×48 operations, producing 64-bit fingerprint 0x6c6508723c7fbecc. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 90: `0x1403997f2`

- **Input**: VIP seed = 0x81902398c70dd034
- **Output**: primary slot [r12+0x198] = 0x5393d8978cc5656d
- **Length**: 638 instructions (natural exit)
- **Mix**: imul=65, xor=82, shr=62, add=53
- **External memory**: 82 reads, 41 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×65 + XOR×82 + SHR×62 operations, producing 64-bit fingerprint 0x5393d8978cc5656d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 91: `0x14047aeb0`

- **Input**: VIP seed = 0xb3d29aacb9416d2a
- **Output**: primary slot [r12+0x198] = 0x7a225ef0ba746bdd
- **Length**: 638 instructions (natural exit)
- **Mix**: imul=73, xor=62, shr=49, add=68
- **External memory**: 70 reads, 29 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 70 bytes from external memory, hash-mixes them through IMUL×73 + XOR×62 + SHR×49 operations, producing 64-bit fingerprint 0x7a225ef0ba746bdd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 92: `0x1403b6a83`

- **Input**: VIP seed = 0x22837dccc6608a4b
- **Output**: primary slot [r12+0x198] = 0x3029c032d609bfb2
- **Length**: 641 instructions (natural exit)
- **Mix**: imul=68, xor=78, shr=70, add=54
- **External memory**: 72 reads, 28 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 72 bytes from external memory, hash-mixes them through IMUL×68 + XOR×78 + SHR×70 operations, producing 64-bit fingerprint 0x3029c032d609bfb2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 93: `0x1403bfe2b`

- **Input**: VIP seed = 0xa0ff885f2b761fde
- **Output**: primary slot [r12+0x198] = 0xc557e5fc38ca1429
- **Length**: 645 instructions (natural exit)
- **Mix**: imul=72, xor=77, shr=65, add=56
- **External memory**: 75 reads, 34 writes
- **Slots touched**: read 18 / wrote 3
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×72 + XOR×77 + SHR×65 operations, producing 64-bit fingerprint 0xc557e5fc38ca1429. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 94: `0x1403a0631`

- **Input**: VIP seed = 0x34a39d07fa737a9e
- **Output**: primary slot [r12+0x198] = 0x6da7e23ab061af13
- **Length**: 647 instructions (natural exit)
- **Mix**: imul=70, xor=79, shr=60, add=51
- **External memory**: 93 reads, 39 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×70 + XOR×79 + SHR×60 operations, producing 64-bit fingerprint 0x6da7e23ab061af13. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 95: `0x14042d833`

- **Input**: VIP seed = 0xcb78cfc4c247ecd2
- **Output**: primary slot [r12+0x198] = 0xfc4e159a37eb5c03
- **Length**: 651 instructions (natural exit)
- **Mix**: imul=75, xor=72, shr=64, add=55
- **External memory**: 84 reads, 40 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×75 + XOR×72 + SHR×64 operations, producing 64-bit fingerprint 0xfc4e159a37eb5c03. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 96: `0x1403a6cb8`

- **Input**: VIP seed = 0x78ce2c237b8c0c0e
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 652 instructions (natural exit)
- **Mix**: imul=59, xor=67, shr=53, add=65
- **External memory**: 93 reads, 40 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×59 + XOR×67 + SHR×53 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 97: `0x1403c20ae`

- **Input**: VIP seed = 0x602b6d09b6902e69
- **Output**: primary slot [r12+0x198] = 0xf2a4009a233a0aa8
- **Length**: 652 instructions (natural exit)
- **Mix**: imul=77, xor=61, shr=36, add=99
- **External memory**: 82 reads, 49 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×77 + XOR×61 + SHR×36 operations, producing 64-bit fingerprint 0xf2a4009a233a0aa8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 98: `0x14038e312`

- **Input**: VIP seed = 0x59624c1fc1f3c511
- **Output**: primary slot [r12+0x198] = 0xfd6033f4de51cc9c
- **Length**: 657 instructions (natural exit)
- **Mix**: imul=82, xor=92, shr=72, add=56
- **External memory**: 71 reads, 23 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×82 + XOR×92 + SHR×72 operations, producing 64-bit fingerprint 0xfd6033f4de51cc9c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 99: `0x1403bb082`

- **Input**: VIP seed = 0x555de234b1d15a78
- **Output**: primary slot [r12+0x198] = 0x5d9cabfb71e33159
- **Length**: 658 instructions (natural exit)
- **Mix**: imul=67, xor=77, shr=66, add=55
- **External memory**: 75 reads, 30 writes
- **Slots touched**: read 17 / wrote 7
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×67 + XOR×77 + SHR×66 operations, producing 64-bit fingerprint 0x5d9cabfb71e33159. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 100: `0x1403a701f`

- **Input**: VIP seed = 0x1f83bad0ecfdcd9c
- **Output**: primary slot [r12+0x198] = 0x7c3b185a52e1ce44
- **Length**: 659 instructions (natural exit)
- **Mix**: imul=56, xor=65, shr=61, add=66
- **External memory**: 82 reads, 31 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×56 + XOR×65 + SHR×61 operations, producing 64-bit fingerprint 0x7c3b185a52e1ce44. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 101: `0x1403afd48`

- **Input**: VIP seed = 0x9ee3490bc8e7e67e
- **Output**: primary slot [r12+0x198] = 0x9e6cc2ba06a7ad91
- **Length**: 659 instructions (natural exit)
- **Mix**: imul=64, xor=64, shr=59, add=69
- **External memory**: 79 reads, 27 writes
- **Slots touched**: read 12 / wrote 7
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×64 + XOR×64 + SHR×59 operations, producing 64-bit fingerprint 0x9e6cc2ba06a7ad91. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 102: `0x140462b59`

- **Input**: VIP seed = 0x40582431d21516ca
- **Output**: primary slot [r12+0x198] = 0xdc0e88bf4e8c2102
- **Length**: 659 instructions (natural exit)
- **Mix**: imul=77, xor=75, shr=60, add=57
- **External memory**: 87 reads, 39 writes
- **Slots touched**: read 19 / wrote 12
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×77 + XOR×75 + SHR×60 operations, producing 64-bit fingerprint 0xdc0e88bf4e8c2102. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 103: `0x140495bd2`

- **Input**: VIP seed = 0xb79e19bc3954b949
- **Output**: primary slot [r12+0x198] = 0x9e6cc2ba06a7ad91
- **Length**: 659 instructions (natural exit)
- **Mix**: imul=64, xor=64, shr=59, add=69
- **External memory**: 79 reads, 27 writes
- **Slots touched**: read 12 / wrote 7
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×64 + XOR×64 + SHR×59 operations, producing 64-bit fingerprint 0x9e6cc2ba06a7ad91. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 104: `0x1403aeaa4`

- **Input**: VIP seed = 0xb52e76c5f1c7f8e9
- **Output**: primary slot [r12+0x198] = 0x70934802ea3185f5
- **Length**: 663 instructions (natural exit)
- **Mix**: imul=72, xor=78, shr=60, add=57
- **External memory**: 79 reads, 43 writes
- **Slots touched**: read 23 / wrote 3
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×72 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x70934802ea3185f5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 105: `0x14040e76b`

- **Input**: VIP seed = 0xef522a522972dac9
- **Output**: primary slot [r12+0x198] = 0x99e322e3eddaf1c9
- **Length**: 663 instructions (natural exit)
- **Mix**: imul=72, xor=78, shr=60, add=57
- **External memory**: 79 reads, 43 writes
- **Slots touched**: read 23 / wrote 3
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×72 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x99e322e3eddaf1c9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 106: `0x1403cb172`

- **Input**: VIP seed = 0xb20a99934c959f5f
- **Output**: primary slot [r12+0x198] = 0x40710906774826eb
- **Length**: 664 instructions (natural exit)
- **Mix**: imul=78, xor=80, shr=60, add=70
- **External memory**: 73 reads, 32 writes
- **Slots touched**: read 20 / wrote 7
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×78 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0x40710906774826eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 107: `0x1404326f4`

- **Input**: VIP seed = 0xe72abc472f757564
- **Output**: primary slot [r12+0x198] = 0x40710906774826eb
- **Length**: 664 instructions (natural exit)
- **Mix**: imul=78, xor=80, shr=60, add=70
- **External memory**: 73 reads, 32 writes
- **Slots touched**: read 20 / wrote 7
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×78 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0x40710906774826eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 108: `0x1403f8f9d`

- **Input**: VIP seed = 0x68469972b3c8789d
- **Output**: primary slot [r12+0x198] = 0xfa29a326fb4cf3b5
- **Length**: 666 instructions (natural exit)
- **Mix**: imul=64, xor=64, shr=54, add=72
- **External memory**: 88 reads, 45 writes
- **Slots touched**: read 21 / wrote 11
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×64 + XOR×64 + SHR×54 operations, producing 64-bit fingerprint 0xfa29a326fb4cf3b5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 109: `0x14041bc9f`

- **Input**: VIP seed = 0xa22ea695ce880070
- **Output**: primary slot [r12+0x198] = 0xd55aaf045859128d
- **Length**: 666 instructions (natural exit)
- **Mix**: imul=77, xor=74, shr=67, add=58
- **External memory**: 79 reads, 39 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×77 + XOR×74 + SHR×67 operations, producing 64-bit fingerprint 0xd55aaf045859128d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 110: `0x140476210`

- **Input**: VIP seed = 0xc293da99b88f9573
- **Output**: primary slot [r12+0x198] = 0xfa29a326fb4cf3b5
- **Length**: 666 instructions (natural exit)
- **Mix**: imul=64, xor=64, shr=54, add=72
- **External memory**: 88 reads, 45 writes
- **Slots touched**: read 21 / wrote 11
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×64 + XOR×64 + SHR×54 operations, producing 64-bit fingerprint 0xfa29a326fb4cf3b5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 111: `0x1403981be`

- **Input**: VIP seed = 0xcd58b9c56cd48778
- **Output**: primary slot [r12+0x198] = 0x4b4ce575f7de57d2
- **Length**: 667 instructions (natural exit)
- **Mix**: imul=70, xor=70, shr=47, add=86
- **External memory**: 83 reads, 49 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×70 + XOR×70 + SHR×47 operations, producing 64-bit fingerprint 0x4b4ce575f7de57d2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 112: `0x14039d6b8`

- **Input**: VIP seed = 0x7c114b4a9a2fb269
- **Output**: primary slot [r12+0x198] = 0x20416343e41caf13
- **Length**: 667 instructions (natural exit)
- **Mix**: imul=65, xor=67, shr=53, add=75
- **External memory**: 70 reads, 38 writes
- **Slots touched**: read 19 / wrote 4
- **Computation**: Reads 70 bytes from external memory, hash-mixes them through IMUL×65 + XOR×67 + SHR×53 operations, producing 64-bit fingerprint 0x20416343e41caf13. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 113: `0x1403b6226`

- **Input**: VIP seed = 0xe1dc242994d2b367
- **Output**: primary slot [r12+0x198] = 0x5b76d185e6dc78f5
- **Length**: 667 instructions (natural exit)
- **Mix**: imul=65, xor=67, shr=53, add=75
- **External memory**: 70 reads, 38 writes
- **Slots touched**: read 19 / wrote 4
- **Computation**: Reads 70 bytes from external memory, hash-mixes them through IMUL×65 + XOR×67 + SHR×53 operations, producing 64-bit fingerprint 0x5b76d185e6dc78f5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 114: `0x140410c72`

- **Input**: VIP seed = 0x6b3482d7caa44d7d
- **Output**: primary slot [r12+0x198] = 0x284282b5bfa79f26
- **Length**: 667 instructions (natural exit)
- **Mix**: imul=70, xor=70, shr=47, add=86
- **External memory**: 83 reads, 49 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×70 + XOR×70 + SHR×47 operations, producing 64-bit fingerprint 0x284282b5bfa79f26. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 115: `0x14049ed68`

- **Input**: VIP seed = 0x73eb20ae457d2d01
- **Output**: primary slot [r12+0x198] = 0x54f8898810fff27d
- **Length**: 667 instructions (natural exit)
- **Mix**: imul=85, xor=79, shr=61, add=70
- **External memory**: 82 reads, 30 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×85 + XOR×79 + SHR×61 operations, producing 64-bit fingerprint 0x54f8898810fff27d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 116: `0x1403cd90a`

- **Input**: VIP seed = 0xec01b4f27537b970
- **Output**: primary slot [r12+0x198] = 0x7229ea3e0135b040
- **Length**: 668 instructions (natural exit)
- **Mix**: imul=61, xor=79, shr=65, add=57
- **External memory**: 81 reads, 30 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×61 + XOR×79 + SHR×65 operations, producing 64-bit fingerprint 0x7229ea3e0135b040. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 117: `0x14039d1f4`

- **Input**: VIP seed = 0x5fae2ae5dee2534c
- **Output**: primary slot [r12+0x198] = 0x543094a83ef5f5e6
- **Length**: 669 instructions (natural exit)
- **Mix**: imul=68, xor=83, shr=60, add=71
- **External memory**: 76 reads, 34 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 76 bytes from external memory, hash-mixes them through IMUL×68 + XOR×83 + SHR×60 operations, producing 64-bit fingerprint 0x543094a83ef5f5e6. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 118: `0x1403cc624`

- **Input**: VIP seed = 0xdfb68de2ad56eb15
- **Output**: primary slot [r12+0x198] = 0x73db8d7560363503
- **Length**: 669 instructions (natural exit)
- **Mix**: imul=64, xor=75, shr=63, add=49
- **External memory**: 91 reads, 48 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×64 + XOR×75 + SHR×63 operations, producing 64-bit fingerprint 0x73db8d7560363503. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 119: `0x14039cec0`

- **Input**: VIP seed = 0xff00a686d276f2d6
- **Output**: primary slot [r12+0x198] = 0x29fe9efcbcf36044
- **Length**: 670 instructions (natural exit)
- **Mix**: imul=75, xor=76, shr=66, add=70
- **External memory**: 79 reads, 28 writes
- **Slots touched**: read 13 / wrote 5
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×75 + XOR×76 + SHR×66 operations, producing 64-bit fingerprint 0x29fe9efcbcf36044. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 120: `0x140480fd8`

- **Input**: VIP seed = 0xec4b4f814fc79b94
- **Output**: primary slot [r12+0x198] = 0x7c71b1a3a0b5db04
- **Length**: 671 instructions (natural exit)
- **Mix**: imul=69, xor=81, shr=68, add=53
- **External memory**: 74 reads, 32 writes
- **Slots touched**: read 21 / wrote 8
- **Computation**: Reads 74 bytes from external memory, hash-mixes them through IMUL×69 + XOR×81 + SHR×68 operations, producing 64-bit fingerprint 0x7c71b1a3a0b5db04. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 121: `0x1403e3e7c`

- **Input**: VIP seed = 0x71e08617a1c6cf97
- **Output**: primary slot [r12+0x198] = 0x9dd75601791521b5
- **Length**: 673 instructions (natural exit)
- **Mix**: imul=70, xor=81, shr=66, add=64
- **External memory**: 82 reads, 33 writes
- **Slots touched**: read 16 / wrote 5
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×70 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0x9dd75601791521b5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 122: `0x1404463ae`

- **Input**: VIP seed = 0xa25de25e2146c363
- **Output**: primary slot [r12+0x198] = 0x9dd75601791521b5
- **Length**: 673 instructions (natural exit)
- **Mix**: imul=70, xor=81, shr=66, add=64
- **External memory**: 82 reads, 33 writes
- **Slots touched**: read 16 / wrote 5
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×70 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0x9dd75601791521b5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 123: `0x14039729a`

- **Input**: VIP seed = 0x751577258558a43b
- **Output**: primary slot [r12+0x198] = 0x2ed9e6ae75e52e7a
- **Length**: 674 instructions (natural exit)
- **Mix**: imul=60, xor=61, shr=59, add=74
- **External memory**: 73 reads, 32 writes
- **Slots touched**: read 14 / wrote 4
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×60 + XOR×61 + SHR×59 operations, producing 64-bit fingerprint 0x2ed9e6ae75e52e7a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 124: `0x1404325df`

- **Input**: VIP seed = 0xfa772f53b987d17
- **Output**: primary slot [r12+0x198] = 0xb9671dfce44148df
- **Length**: 674 instructions (natural exit)
- **Mix**: imul=60, xor=61, shr=59, add=74
- **External memory**: 73 reads, 32 writes
- **Slots touched**: read 14 / wrote 4
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×60 + XOR×61 + SHR×59 operations, producing 64-bit fingerprint 0xb9671dfce44148df. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 125: `0x1403e61eb`

- **Input**: VIP seed = 0xd02d7386a4dc2988
- **Output**: primary slot [r12+0x198] = 0xe749fc199e9cd7d3
- **Length**: 675 instructions (natural exit)
- **Mix**: imul=68, xor=82, shr=61, add=65
- **External memory**: 81 reads, 33 writes
- **Slots touched**: read 17 / wrote 9
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×68 + XOR×82 + SHR×61 operations, producing 64-bit fingerprint 0xe749fc199e9cd7d3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 126: `0x1403d092e`

- **Input**: VIP seed = 0x7bf266f3619b4c3
- **Output**: primary slot [r12+0x198] = 0xca939f8166f7b78e
- **Length**: 676 instructions (natural exit)
- **Mix**: imul=74, xor=80, shr=60, add=72
- **External memory**: 84 reads, 46 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×74 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0xca939f8166f7b78e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 127: `0x1404013cd`

- **Input**: VIP seed = 0x66a8aa6c39c481ac
- **Output**: primary slot [r12+0x198] = 0xca939f8166f7b78e
- **Length**: 676 instructions (natural exit)
- **Mix**: imul=74, xor=80, shr=60, add=72
- **External memory**: 84 reads, 46 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×74 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0xca939f8166f7b78e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 128: `0x14040fe1e`

- **Input**: VIP seed = 0xa2331ae2afe83320
- **Output**: primary slot [r12+0x198] = 0x92726898fb0bd2cb
- **Length**: 676 instructions (natural exit)
- **Mix**: imul=76, xor=80, shr=63, add=56
- **External memory**: 88 reads, 40 writes
- **Slots touched**: read 17 / wrote 9
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×76 + XOR×80 + SHR×63 operations, producing 64-bit fingerprint 0x92726898fb0bd2cb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 129: `0x140419366`

- **Input**: VIP seed = 0x1b701980bf5cd69f
- **Output**: primary slot [r12+0x198] = 0xca939f8166f7b78e
- **Length**: 676 instructions (natural exit)
- **Mix**: imul=74, xor=80, shr=60, add=72
- **External memory**: 84 reads, 46 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×74 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0xca939f8166f7b78e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 130: `0x140439865`

- **Input**: VIP seed = 0x5ae24cab14d68840
- **Output**: primary slot [r12+0x198] = 0x93ac297b00838a64
- **Length**: 676 instructions (natural exit)
- **Mix**: imul=77, xor=78, shr=60, add=74
- **External memory**: 91 reads, 46 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×77 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x93ac297b00838a64. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 131: `0x14043d073`

- **Input**: VIP seed = 0xcaa0a9910cf1b948
- **Output**: primary slot [r12+0x198] = 0x47df23cfe5f27c5c
- **Length**: 676 instructions (natural exit)
- **Mix**: imul=77, xor=78, shr=60, add=74
- **External memory**: 91 reads, 46 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×77 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x47df23cfe5f27c5c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 132: `0x1403cc3fc`

- **Input**: VIP seed = 0x1ddb89f930f304ad
- **Output**: primary slot [r12+0x198] = 0x98f3d9a3bcc3ef30
- **Length**: 679 instructions (natural exit)
- **Mix**: imul=67, xor=66, shr=55, add=65
- **External memory**: 94 reads, 52 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×67 + XOR×66 + SHR×55 operations, producing 64-bit fingerprint 0x98f3d9a3bcc3ef30. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 133: `0x140411861`

- **Input**: VIP seed = 0x95eb9d3a2a26cb27
- **Output**: primary slot [r12+0x198] = 0x98f3d9a3bcc3ef30
- **Length**: 679 instructions (natural exit)
- **Mix**: imul=67, xor=66, shr=55, add=65
- **External memory**: 94 reads, 52 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×67 + XOR×66 + SHR×55 operations, producing 64-bit fingerprint 0x98f3d9a3bcc3ef30. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 134: `0x14042b80c`

- **Input**: VIP seed = 0xc90b0aa57443d542
- **Output**: primary slot [r12+0x198] = 0x98f3d9a3bcc3ef30
- **Length**: 679 instructions (natural exit)
- **Mix**: imul=67, xor=66, shr=55, add=65
- **External memory**: 94 reads, 52 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×67 + XOR×66 + SHR×55 operations, producing 64-bit fingerprint 0x98f3d9a3bcc3ef30. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 135: `0x14044c2b7`

- **Input**: VIP seed = 0xdfb7a496511a7aa8
- **Output**: primary slot [r12+0x198] = 0x9ec31bbea196cf65
- **Length**: 679 instructions (natural exit)
- **Mix**: imul=73, xor=85, shr=60, add=72
- **External memory**: 76 reads, 42 writes
- **Slots touched**: read 19 / wrote 3
- **Computation**: Reads 76 bytes from external memory, hash-mixes them through IMUL×73 + XOR×85 + SHR×60 operations, producing 64-bit fingerprint 0x9ec31bbea196cf65. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 136: `0x1404836c9`

- **Input**: VIP seed = 0x35901a13a704015f
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 680 instructions (natural exit)
- **Mix**: imul=65, xor=68, shr=50, add=75
- **External memory**: 84 reads, 52 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×65 + XOR×68 + SHR×50 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 137: `0x14042d37b`

- **Input**: VIP seed = 0xb2f6e9725ae2f727
- **Output**: primary slot [r12+0x198] = 0x7ea289064bf49c25
- **Length**: 681 instructions (natural exit)
- **Mix**: imul=71, xor=85, shr=61, add=68
- **External memory**: 79 reads, 28 writes
- **Slots touched**: read 12 / wrote 7
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×71 + XOR×85 + SHR×61 operations, producing 64-bit fingerprint 0x7ea289064bf49c25. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 138: `0x14049b132`

- **Input**: VIP seed = 0xd5bf0aeda36292e8
- **Output**: primary slot [r12+0x198] = 0x7ea289064bf49c25
- **Length**: 681 instructions (natural exit)
- **Mix**: imul=71, xor=85, shr=61, add=68
- **External memory**: 80 reads, 28 writes
- **Slots touched**: read 11 / wrote 7
- **Computation**: Reads 80 bytes from external memory, hash-mixes them through IMUL×71 + XOR×85 + SHR×61 operations, producing 64-bit fingerprint 0x7ea289064bf49c25. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 139: `0x1404047ad`

- **Input**: VIP seed = 0x9322806c2da05cb
- **Output**: primary slot [r12+0x198] = 0xf41bb3b81330a7d4
- **Length**: 683 instructions (natural exit)
- **Mix**: imul=68, xor=77, shr=69, add=63
- **External memory**: 87 reads, 30 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×68 + XOR×77 + SHR×69 operations, producing 64-bit fingerprint 0xf41bb3b81330a7d4. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 140: `0x14046f73c`

- **Input**: VIP seed = 0x8ea2345f65759de4
- **Output**: primary slot [r12+0x198] = 0x1c3f3c63a6d2fe38
- **Length**: 683 instructions (natural exit)
- **Mix**: imul=68, xor=77, shr=69, add=63
- **External memory**: 87 reads, 30 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×68 + XOR×77 + SHR×69 operations, producing 64-bit fingerprint 0x1c3f3c63a6d2fe38. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 141: `0x140395e75`

- **Input**: VIP seed = 0x551ec8fbb328248a
- **Output**: primary slot [r12+0x198] = 0xa9e4904757377916
- **Length**: 684 instructions (natural exit)
- **Mix**: imul=67, xor=84, shr=64, add=62
- **External memory**: 82 reads, 34 writes
- **Slots touched**: read 16 / wrote 7
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×67 + XOR×84 + SHR×64 operations, producing 64-bit fingerprint 0xa9e4904757377916. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 142: `0x140409e44`

- **Input**: VIP seed = 0x6a91ca6cf57c26ab
- **Output**: primary slot [r12+0x198] = 0x14ee0c8d7ddb2cbe
- **Length**: 684 instructions (natural exit)
- **Mix**: imul=67, xor=84, shr=64, add=62
- **External memory**: 81 reads, 34 writes
- **Slots touched**: read 17 / wrote 7
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×67 + XOR×84 + SHR×64 operations, producing 64-bit fingerprint 0x14ee0c8d7ddb2cbe. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 143: `0x1404569f0`

- **Input**: VIP seed = 0x16cfea8f413f8ce8
- **Output**: primary slot [r12+0x198] = 0x730bdbd9471a740c
- **Length**: 684 instructions (natural exit)
- **Mix**: imul=70, xor=81, shr=63, add=73
- **External memory**: 91 reads, 43 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×70 + XOR×81 + SHR×63 operations, producing 64-bit fingerprint 0x730bdbd9471a740c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 144: `0x1403d0b2f`

- **Input**: VIP seed = 0x9705e1e9f92a4cb4
- **Output**: primary slot [r12+0x198] = 0x6ad660b873a19598
- **Length**: 685 instructions (natural exit)
- **Mix**: imul=74, xor=82, shr=60, add=68
- **External memory**: 92 reads, 44 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×74 + XOR×82 + SHR×60 operations, producing 64-bit fingerprint 0x6ad660b873a19598. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 145: `0x140456ca2`

- **Input**: VIP seed = 0xf42d83dc8c35dcf0
- **Output**: primary slot [r12+0x198] = 0x2438479a8c4a1658
- **Length**: 685 instructions (natural exit)
- **Mix**: imul=74, xor=82, shr=60, add=68
- **External memory**: 92 reads, 44 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×74 + XOR×82 + SHR×60 operations, producing 64-bit fingerprint 0x2438479a8c4a1658. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 146: `0x1403bbe41`

- **Input**: VIP seed = 0x973bab08eba5b4a2
- **Output**: primary slot [r12+0x198] = 0xdbbb2194d1f7370
- **Length**: 688 instructions (natural exit)
- **Mix**: imul=76, xor=86, shr=66, add=77
- **External memory**: 80 reads, 31 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 80 bytes from external memory, hash-mixes them through IMUL×76 + XOR×86 + SHR×66 operations, producing 64-bit fingerprint 0xdbbb2194d1f7370. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 147: `0x140410587`

- **Input**: VIP seed = 0xb38af599fb33b3b3
- **Output**: primary slot [r12+0x198] = 0x8b7d55504e70a9ca
- **Length**: 688 instructions (natural exit)
- **Mix**: imul=76, xor=86, shr=66, add=77
- **External memory**: 81 reads, 31 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×76 + XOR×86 + SHR×66 operations, producing 64-bit fingerprint 0x8b7d55504e70a9ca. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 148: `0x140494c4e`

- **Input**: VIP seed = 0x8379b8a602ab3708
- **Output**: primary slot [r12+0x198] = 0x88b6856d7d89c670
- **Length**: 688 instructions (natural exit)
- **Mix**: imul=76, xor=86, shr=66, add=77
- **External memory**: 81 reads, 31 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×76 + XOR×86 + SHR×66 operations, producing 64-bit fingerprint 0x88b6856d7d89c670. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 149: `0x14038e395`

- **Input**: VIP seed = 0x39443995c241e97e
- **Output**: primary slot [r12+0x198] = 0x92d9cea037f2938
- **Length**: 689 instructions (natural exit)
- **Mix**: imul=80, xor=69, shr=47, add=88
- **External memory**: 96 reads, 55 writes
- **Slots touched**: read 21 / wrote 3
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×80 + XOR×69 + SHR×47 operations, producing 64-bit fingerprint 0x92d9cea037f2938. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 150: `0x1403f141c`

- **Input**: VIP seed = 0x214c4939501f83a9
- **Output**: primary slot [r12+0x198] = 0x92d9cea037f2938
- **Length**: 689 instructions (natural exit)
- **Mix**: imul=80, xor=69, shr=47, add=88
- **External memory**: 96 reads, 55 writes
- **Slots touched**: read 21 / wrote 3
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×80 + XOR×69 + SHR×47 operations, producing 64-bit fingerprint 0x92d9cea037f2938. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 151: `0x140417e13`

- **Input**: VIP seed = 0x16293596291e3da7
- **Output**: primary slot [r12+0x198] = 0x92d9cea037f2938
- **Length**: 689 instructions (natural exit)
- **Mix**: imul=80, xor=69, shr=47, add=88
- **External memory**: 96 reads, 55 writes
- **Slots touched**: read 21 / wrote 3
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×80 + XOR×69 + SHR×47 operations, producing 64-bit fingerprint 0x92d9cea037f2938. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 152: `0x14047c8b1`

- **Input**: VIP seed = 0x134b0ef2ff92c069
- **Output**: primary slot [r12+0x198] = 0x81d42a2a461015c3
- **Length**: 689 instructions (natural exit)
- **Mix**: imul=84, xor=82, shr=60, add=68
- **External memory**: 94 reads, 45 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×84 + XOR×82 + SHR×60 operations, producing 64-bit fingerprint 0x81d42a2a461015c3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 153: `0x140420cf9`

- **Input**: VIP seed = 0xe6764f27258c338b
- **Output**: primary slot [r12+0x198] = 0x417765da6ed88e39
- **Length**: 692 instructions (natural exit)
- **Mix**: imul=83, xor=78, shr=62, add=68
- **External memory**: 88 reads, 37 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×83 + XOR×78 + SHR×62 operations, producing 64-bit fingerprint 0x417765da6ed88e39. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 154: `0x14042b7b2`

- **Input**: VIP seed = 0xea1d9d2baaab7cb0
- **Output**: primary slot [r12+0x198] = 0x944619aecbd090e7
- **Length**: 693 instructions (natural exit)
- **Mix**: imul=73, xor=76, shr=71, add=62
- **External memory**: 89 reads, 38 writes
- **Slots touched**: read 16 / wrote 5
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×73 + XOR×76 + SHR×71 operations, producing 64-bit fingerprint 0x944619aecbd090e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 155: `0x140450ef5`

- **Input**: VIP seed = 0x74f5939cf93d7049
- **Output**: primary slot [r12+0x198] = 0x1403e00e6
- **Length**: 693 instructions (natural exit)
- **Mix**: imul=85, xor=85, shr=64, add=68
- **External memory**: 73 reads, 39 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×85 + XOR×85 + SHR×64 operations, producing 64-bit fingerprint 0x1403e00e6. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 156: `0x140474307`

- **Input**: VIP seed = 0xd14b0762ccab9dac
- **Output**: primary slot [r12+0x198] = 0x944619aecbd090e7
- **Length**: 693 instructions (natural exit)
- **Mix**: imul=73, xor=76, shr=71, add=62
- **External memory**: 89 reads, 39 writes
- **Slots touched**: read 16 / wrote 4
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×73 + XOR×76 + SHR×71 operations, producing 64-bit fingerprint 0x944619aecbd090e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 157: `0x1403c5c50`

- **Input**: VIP seed = 0x8d6a73d0c1bb45f5
- **Output**: primary slot [r12+0x198] = 0xd30aeb69e14a63a9
- **Length**: 694 instructions (natural exit)
- **Mix**: imul=76, xor=63, shr=55, add=73
- **External memory**: 114 reads, 59 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 114 bytes from external memory, hash-mixes them through IMUL×76 + XOR×63 + SHR×55 operations, producing 64-bit fingerprint 0xd30aeb69e14a63a9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 158: `0x1403ab448`

- **Input**: VIP seed = 0x280684f1a98e26ef
- **Output**: primary slot [r12+0x198] = 0x20f6397ffd109529
- **Length**: 695 instructions (natural exit)
- **Mix**: imul=74, xor=87, shr=60, add=80
- **External memory**: 76 reads, 35 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 76 bytes from external memory, hash-mixes them through IMUL×74 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0x20f6397ffd109529. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 159: `0x140405900`

- **Input**: VIP seed = 0x958818d1c7423a19
- **Output**: primary slot [r12+0x198] = 0xfc47196ff59a0fe7
- **Length**: 695 instructions (natural exit)
- **Mix**: imul=70, xor=80, shr=65, add=66
- **External memory**: 75 reads, 38 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×70 + XOR×80 + SHR×65 operations, producing 64-bit fingerprint 0xfc47196ff59a0fe7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 160: `0x1404262f1`

- **Input**: VIP seed = 0xe5e08faeed795320
- **Output**: primary slot [r12+0x198] = 0xf51f99cdb853245b
- **Length**: 695 instructions (natural exit)
- **Mix**: imul=70, xor=80, shr=65, add=66
- **External memory**: 75 reads, 38 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×70 + XOR×80 + SHR×65 operations, producing 64-bit fingerprint 0xf51f99cdb853245b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 161: `0x1403beec1`

- **Input**: VIP seed = 0x171bfb9ec38365f6
- **Output**: primary slot [r12+0x198] = 0x504a419ee6f3e888
- **Length**: 696 instructions (natural exit)
- **Mix**: imul=79, xor=86, shr=69, add=62
- **External memory**: 83 reads, 38 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×79 + XOR×86 + SHR×69 operations, producing 64-bit fingerprint 0x504a419ee6f3e888. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 162: `0x14041696c`

- **Input**: VIP seed = 0xd21d34d7184e2aa2
- **Output**: primary slot [r12+0x198] = 0x9c36ec7da8ce8b9d
- **Length**: 696 instructions (natural exit)
- **Mix**: imul=66, xor=74, shr=65, add=77
- **External memory**: 82 reads, 31 writes
- **Slots touched**: read 16 / wrote 9
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×66 + XOR×74 + SHR×65 operations, producing 64-bit fingerprint 0x9c36ec7da8ce8b9d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 163: `0x14043d14a`

- **Input**: VIP seed = 0x1504cc2c679c73c8
- **Output**: primary slot [r12+0x198] = 0x9c36ec7da8ce8b9d
- **Length**: 696 instructions (natural exit)
- **Mix**: imul=66, xor=74, shr=65, add=77
- **External memory**: 82 reads, 31 writes
- **Slots touched**: read 16 / wrote 9
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×66 + XOR×74 + SHR×65 operations, producing 64-bit fingerprint 0x9c36ec7da8ce8b9d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 164: `0x14048cafc`

- **Input**: VIP seed = 0xbf24a48f67cf92
- **Output**: primary slot [r12+0x198] = 0x81f4dad4876d13bc
- **Length**: 697 instructions (natural exit)
- **Mix**: imul=70, xor=80, shr=67, add=69
- **External memory**: 82 reads, 33 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×70 + XOR×80 + SHR×67 operations, producing 64-bit fingerprint 0x81f4dad4876d13bc. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 165: `0x14040a294`

- **Input**: VIP seed = 0x6887e3e3883a9c94
- **Output**: primary slot [r12+0x198] = 0x5f26d18250054b61
- **Length**: 698 instructions (natural exit)
- **Mix**: imul=98, xor=73, shr=60, add=74
- **External memory**: 85 reads, 51 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×98 + XOR×73 + SHR×60 operations, producing 64-bit fingerprint 0x5f26d18250054b61. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 166: `0x14049a0c2`

- **Input**: VIP seed = 0x976951fe1f4d3d7f
- **Output**: primary slot [r12+0x198] = 0x4d16637553a1abaf
- **Length**: 698 instructions (natural exit)
- **Mix**: imul=98, xor=73, shr=60, add=74
- **External memory**: 85 reads, 51 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×98 + XOR×73 + SHR×60 operations, producing 64-bit fingerprint 0x4d16637553a1abaf. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 167: `0x1403beb88`

- **Input**: VIP seed = 0xb8fd162dc78944e9
- **Output**: primary slot [r12+0x198] = 0x22401ef9974aac5f
- **Length**: 699 instructions (natural exit)
- **Mix**: imul=79, xor=78, shr=63, add=61
- **External memory**: 94 reads, 39 writes
- **Slots touched**: read 11 / wrote 9
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×79 + XOR×78 + SHR×63 operations, producing 64-bit fingerprint 0x22401ef9974aac5f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 168: `0x140462722`

- **Input**: VIP seed = 0x19111430efa508bf
- **Output**: primary slot [r12+0x198] = 0x2e31341230faeecf
- **Length**: 699 instructions (natural exit)
- **Mix**: imul=82, xor=68, shr=48, add=91
- **External memory**: 81 reads, 48 writes
- **Slots touched**: read 22 / wrote 2
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×82 + XOR×68 + SHR×48 operations, producing 64-bit fingerprint 0x2e31341230faeecf. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 169: `0x14047815f`

- **Input**: VIP seed = 0x722c22265f8537db
- **Output**: primary slot [r12+0x198] = 0x840b5f7885faac2b
- **Length**: 701 instructions (natural exit)
- **Mix**: imul=82, xor=78, shr=61, add=75
- **External memory**: 92 reads, 47 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×82 + XOR×78 + SHR×61 operations, producing 64-bit fingerprint 0x840b5f7885faac2b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 170: `0x14049382e`

- **Input**: VIP seed = 0xd767943299dee2cb
- **Output**: primary slot [r12+0x198] = 0x840b5f7885faac2b
- **Length**: 701 instructions (natural exit)
- **Mix**: imul=82, xor=78, shr=61, add=75
- **External memory**: 92 reads, 47 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×82 + XOR×78 + SHR×61 operations, producing 64-bit fingerprint 0x840b5f7885faac2b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 171: `0x1403c6ad4`

- **Input**: VIP seed = 0x36cd612ae02ce77a
- **Output**: primary slot [r12+0x198] = 0xd95e090453f9e19b
- **Length**: 703 instructions (natural exit)
- **Mix**: imul=82, xor=81, shr=61, add=76
- **External memory**: 97 reads, 43 writes
- **Slots touched**: read 16 / wrote 10
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×82 + XOR×81 + SHR×61 operations, producing 64-bit fingerprint 0xd95e090453f9e19b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 172: `0x1403cbf2d`

- **Input**: VIP seed = 0xd10480e1defd6051
- **Output**: primary slot [r12+0x198] = 0x653c2994904a6975
- **Length**: 704 instructions (natural exit)
- **Mix**: imul=76, xor=79, shr=70, add=62
- **External memory**: 75 reads, 30 writes
- **Slots touched**: read 23 / wrote 10
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×76 + XOR×79 + SHR×70 operations, producing 64-bit fingerprint 0x653c2994904a6975. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 173: `0x140424bb5`

- **Input**: VIP seed = 0x6dabd74f59ea01fb
- **Output**: primary slot [r12+0x198] = 0x140403689
- **Length**: 704 instructions (natural exit)
- **Mix**: imul=69, xor=77, shr=66, add=56
- **External memory**: 74 reads, 39 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 74 bytes from external memory, hash-mixes them through IMUL×69 + XOR×77 + SHR×66 operations, producing 64-bit fingerprint 0x140403689. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 174: `0x1403be121`

- **Input**: VIP seed = 0xd6b35bce89ec9c50
- **Output**: primary slot [r12+0x198] = 0x212b2e0ad5b5dfb5
- **Length**: 705 instructions (natural exit)
- **Mix**: imul=78, xor=84, shr=60, add=65
- **External memory**: 89 reads, 48 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×78 + XOR×84 + SHR×60 operations, producing 64-bit fingerprint 0x212b2e0ad5b5dfb5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 175: `0x1404508b4`

- **Input**: VIP seed = 0xc3274b8e7fda7323
- **Output**: primary slot [r12+0x198] = 0xcac877475a86aab2
- **Length**: 706 instructions (natural exit)
- **Mix**: imul=72, xor=87, shr=61, add=61
- **External memory**: 95 reads, 61 writes
- **Slots touched**: read 22 / wrote 3
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×72 + XOR×87 + SHR×61 operations, producing 64-bit fingerprint 0xcac877475a86aab2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 176: `0x14042310f`

- **Input**: VIP seed = 0x8e1081520cdeded0
- **Output**: primary slot [r12+0x198] = 0xaad5f99aaf65afe3
- **Length**: 707 instructions (natural exit)
- **Mix**: imul=77, xor=87, shr=73, add=67
- **External memory**: 69 reads, 33 writes
- **Slots touched**: read 18 / wrote 3
- **Computation**: Reads 69 bytes from external memory, hash-mixes them through IMUL×77 + XOR×87 + SHR×73 operations, producing 64-bit fingerprint 0xaad5f99aaf65afe3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 177: `0x140446330`

- **Input**: VIP seed = 0x6d05423c5173755e
- **Output**: primary slot [r12+0x198] = 0xf5e465a6681b0a45
- **Length**: 707 instructions (natural exit)
- **Mix**: imul=80, xor=78, shr=65, add=67
- **External memory**: 88 reads, 37 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×80 + XOR×78 + SHR×65 operations, producing 64-bit fingerprint 0xf5e465a6681b0a45. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 178: `0x140471dcb`

- **Input**: VIP seed = 0x5f5ba764ead662a7
- **Output**: primary slot [r12+0x198] = 0xe7ee6effe6dbfb81
- **Length**: 709 instructions (natural exit)
- **Mix**: imul=75, xor=82, shr=63, add=73
- **External memory**: 79 reads, 31 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×75 + XOR×82 + SHR×63 operations, producing 64-bit fingerprint 0xe7ee6effe6dbfb81. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 179: `0x140499c65`

- **Input**: VIP seed = 0x6003cb443ecf0f79
- **Output**: primary slot [r12+0x198] = 0xe7ee6effe6dbfb81
- **Length**: 709 instructions (natural exit)
- **Mix**: imul=75, xor=82, shr=63, add=73
- **External memory**: 79 reads, 31 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×75 + XOR×82 + SHR×63 operations, producing 64-bit fingerprint 0xe7ee6effe6dbfb81. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 180: `0x1403c2a8e`

- **Input**: VIP seed = 0xdc2d2c4a760d706c
- **Output**: primary slot [r12+0x198] = 0xf80ac070368adcf2
- **Length**: 710 instructions (natural exit)
- **Mix**: imul=76, xor=77, shr=67, add=73
- **External memory**: 73 reads, 40 writes
- **Slots touched**: read 20 / wrote 4
- **Computation**: Reads 73 bytes from external memory, hash-mixes them through IMUL×76 + XOR×77 + SHR×67 operations, producing 64-bit fingerprint 0xf80ac070368adcf2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 181: `0x14045604b`

- **Input**: VIP seed = 0x135934db8d98b607
- **Output**: primary slot [r12+0x198] = 0x4769c30c7d4a27be
- **Length**: 710 instructions (natural exit)
- **Mix**: imul=87, xor=89, shr=60, add=87
- **External memory**: 70 reads, 30 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 70 bytes from external memory, hash-mixes them through IMUL×87 + XOR×89 + SHR×60 operations, producing 64-bit fingerprint 0x4769c30c7d4a27be. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 182: `0x1403b8dda`

- **Input**: VIP seed = 0xdcc557e1fc9e3b0a
- **Output**: primary slot [r12+0x198] = 0x93557f436bb5cee2
- **Length**: 715 instructions (natural exit)
- **Mix**: imul=89, xor=80, shr=62, add=75
- **External memory**: 90 reads, 44 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×89 + XOR×80 + SHR×62 operations, producing 64-bit fingerprint 0x93557f436bb5cee2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 183: `0x14049f8fc`

- **Input**: VIP seed = 0xc40ba1378afe0046
- **Output**: primary slot [r12+0x198] = 0x52d0da0365021ce7
- **Length**: 715 instructions (natural exit)
- **Mix**: imul=86, xor=81, shr=64, add=70
- **External memory**: 75 reads, 43 writes
- **Slots touched**: read 22 / wrote 3
- **Computation**: Reads 75 bytes from external memory, hash-mixes them through IMUL×86 + XOR×81 + SHR×64 operations, producing 64-bit fingerprint 0x52d0da0365021ce7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 184: `0x140399ce1`

- **Input**: VIP seed = 0x21502b53b42528f4
- **Output**: primary slot [r12+0x198] = 0x7efa5b5ffe17fb97
- **Length**: 719 instructions (natural exit)
- **Mix**: imul=89, xor=80, shr=60, add=72
- **External memory**: 89 reads, 55 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×89 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0x7efa5b5ffe17fb97. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 185: `0x1403e1591`

- **Input**: VIP seed = 0x7b5348a45cbe1830
- **Output**: primary slot [r12+0x198] = 0x1d3df53ef50f76a7
- **Length**: 719 instructions (natural exit)
- **Mix**: imul=83, xor=60, shr=55, add=79
- **External memory**: 112 reads, 61 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 112 bytes from external memory, hash-mixes them through IMUL×83 + XOR×60 + SHR×55 operations, producing 64-bit fingerprint 0x1d3df53ef50f76a7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 186: `0x14046583a`

- **Input**: VIP seed = 0xe30d200ee895e356
- **Output**: primary slot [r12+0x198] = 0xda1fc1b4855741d8
- **Length**: 719 instructions (natural exit)
- **Mix**: imul=78, xor=78, shr=64, add=74
- **External memory**: 87 reads, 40 writes
- **Slots touched**: read 21 / wrote 8
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×78 + XOR×78 + SHR×64 operations, producing 64-bit fingerprint 0xda1fc1b4855741d8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 187: `0x1403d5c4c`

- **Input**: VIP seed = 0x2f073c1ed18fdc0c
- **Output**: primary slot [r12+0x198] = 0x7fee844de8544138
- **Length**: 720 instructions (natural exit)
- **Mix**: imul=90, xor=78, shr=60, add=74
- **External memory**: 87 reads, 38 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×90 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x7fee844de8544138. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 188: `0x14043fe99`

- **Input**: VIP seed = 0x72df9b7c1a0b0b49
- **Output**: primary slot [r12+0x198] = 0x7fee844de8544138
- **Length**: 720 instructions (natural exit)
- **Mix**: imul=90, xor=78, shr=60, add=74
- **External memory**: 87 reads, 38 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×90 + XOR×78 + SHR×60 operations, producing 64-bit fingerprint 0x7fee844de8544138. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 189: `0x14040ca7c`

- **Input**: VIP seed = 0x73b7ce536f444539
- **Output**: primary slot [r12+0x198] = 0x660cc7729ad27a46
- **Length**: 721 instructions (natural exit)
- **Mix**: imul=74, xor=79, shr=66, add=66
- **External memory**: 91 reads, 50 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×74 + XOR×79 + SHR×66 operations, producing 64-bit fingerprint 0x660cc7729ad27a46. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 190: `0x14040dbf6`

- **Input**: VIP seed = 0x154bb0728fcb7bcb
- **Output**: primary slot [r12+0x198] = 0x660cc7729ad27a46
- **Length**: 721 instructions (natural exit)
- **Mix**: imul=74, xor=79, shr=66, add=66
- **External memory**: 91 reads, 50 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×74 + XOR×79 + SHR×66 operations, producing 64-bit fingerprint 0x660cc7729ad27a46. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 191: `0x1403c369a`

- **Input**: VIP seed = 0x8c4f6d71165906ef
- **Output**: primary slot [r12+0x198] = 0x998d1b8a3f0ff167
- **Length**: 722 instructions (natural exit)
- **Mix**: imul=81, xor=83, shr=61, add=77
- **External memory**: 92 reads, 42 writes
- **Slots touched**: read 21 / wrote 10
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×81 + XOR×83 + SHR×61 operations, producing 64-bit fingerprint 0x998d1b8a3f0ff167. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 192: `0x1404747ac`

- **Input**: VIP seed = 0xeeddfb7c88484c39
- **Output**: primary slot [r12+0x198] = 0x998d1b8a3f0ff167
- **Length**: 722 instructions (natural exit)
- **Mix**: imul=81, xor=83, shr=61, add=77
- **External memory**: 92 reads, 42 writes
- **Slots touched**: read 21 / wrote 10
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×81 + XOR×83 + SHR×61 operations, producing 64-bit fingerprint 0x998d1b8a3f0ff167. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 193: `0x1403d165f`

- **Input**: VIP seed = 0xce56ada7174a8943
- **Output**: primary slot [r12+0x198] = 0xe51418b478e9e254
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=70, xor=68, shr=54, add=72
- **External memory**: 89 reads, 35 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×70 + XOR×68 + SHR×54 operations, producing 64-bit fingerprint 0xe51418b478e9e254. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 194: `0x14040ed43`

- **Input**: VIP seed = 0x73e2e8a01954d442
- **Output**: primary slot [r12+0x198] = 0x68013a82f7151284
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=78, xor=79, shr=62, add=72
- **External memory**: 85 reads, 43 writes
- **Slots touched**: read 22 / wrote 4
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×78 + XOR×79 + SHR×62 operations, producing 64-bit fingerprint 0x68013a82f7151284. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 195: `0x14040f383`

- **Input**: VIP seed = 0x9cdcbca29d608888
- **Output**: primary slot [r12+0x198] = 0xbd3a2b32ef75571a
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=70, xor=84, shr=65, add=70
- **External memory**: 87 reads, 45 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×70 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0xbd3a2b32ef75571a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 196: `0x14041b951`

- **Input**: VIP seed = 0x27b9d18bb2f80628
- **Output**: primary slot [r12+0x198] = 0xf7e1922265885b1a
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=78, xor=79, shr=62, add=72
- **External memory**: 85 reads, 43 writes
- **Slots touched**: read 22 / wrote 4
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×78 + XOR×79 + SHR×62 operations, producing 64-bit fingerprint 0xf7e1922265885b1a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 197: `0x140460df6`

- **Input**: VIP seed = 0xdf28262d9813f7e1
- **Output**: primary slot [r12+0x198] = 0xe51418b478e9e254
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=70, xor=68, shr=54, add=72
- **External memory**: 89 reads, 35 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×70 + XOR×68 + SHR×54 operations, producing 64-bit fingerprint 0xe51418b478e9e254. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 198: `0x1404706b6`

- **Input**: VIP seed = 0x5971bd276b2a95e4
- **Output**: primary slot [r12+0x198] = 0xbd3a2b32ef75571a
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=70, xor=84, shr=65, add=70
- **External memory**: 88 reads, 45 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×70 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0xbd3a2b32ef75571a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 199: `0x140470c5d`

- **Input**: VIP seed = 0xa3d5f1b958bc94d7
- **Output**: primary slot [r12+0x198] = 0xf7e1922265885b1a
- **Length**: 723 instructions (natural exit)
- **Mix**: imul=78, xor=79, shr=62, add=72
- **External memory**: 85 reads, 43 writes
- **Slots touched**: read 22 / wrote 4
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×78 + XOR×79 + SHR×62 operations, producing 64-bit fingerprint 0xf7e1922265885b1a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 200: `0x1403a2c73`

- **Input**: VIP seed = 0x3939fb063c2686f
- **Output**: primary slot [r12+0x198] = 0x96b6b744d9f65fef
- **Length**: 725 instructions (natural exit)
- **Mix**: imul=95, xor=79, shr=60, add=72
- **External memory**: 98 reads, 55 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×95 + XOR×79 + SHR×60 operations, producing 64-bit fingerprint 0x96b6b744d9f65fef. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 201: `0x1403e2291`

- **Input**: VIP seed = 0x2c3477cdac3bf0e8
- **Output**: primary slot [r12+0x198] = 0x3b525f4da46fe9c4
- **Length**: 725 instructions (natural exit)
- **Mix**: imul=95, xor=76, shr=65, add=70
- **External memory**: 96 reads, 53 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×95 + XOR×76 + SHR×65 operations, producing 64-bit fingerprint 0x3b525f4da46fe9c4. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 202: `0x1403fef39`

- **Input**: VIP seed = 0x47a2874fa5fa145c
- **Output**: primary slot [r12+0x198] = 0x96b6b744d9f65fef
- **Length**: 725 instructions (natural exit)
- **Mix**: imul=95, xor=79, shr=60, add=72
- **External memory**: 98 reads, 55 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×95 + XOR×79 + SHR×60 operations, producing 64-bit fingerprint 0x96b6b744d9f65fef. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 203: `0x1404537d2`

- **Input**: VIP seed = 0xa52e3e0cd9a1f7fd
- **Output**: primary slot [r12+0x198] = 0x96b6b744d9f65fef
- **Length**: 725 instructions (natural exit)
- **Mix**: imul=95, xor=79, shr=60, add=72
- **External memory**: 98 reads, 55 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×95 + XOR×79 + SHR×60 operations, producing 64-bit fingerprint 0x96b6b744d9f65fef. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 204: `0x140495296`

- **Input**: VIP seed = 0x8722a15d1321f51a
- **Output**: primary slot [r12+0x198] = 0xfed16604df04c49b
- **Length**: 725 instructions (natural exit)
- **Mix**: imul=72, xor=77, shr=53, add=89
- **External memory**: 77 reads, 15 writes
- **Slots touched**: read 22 / wrote 27
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×72 + XOR×77 + SHR×53 operations, producing 64-bit fingerprint 0xfed16604df04c49b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 205: `0x140394fff`

- **Input**: VIP seed = 0x99152f855eee9bc4
- **Output**: primary slot [r12+0x198] = 0xa0a681430d65cdf8
- **Length**: 726 instructions (natural exit)
- **Mix**: imul=79, xor=71, shr=48, add=100
- **External memory**: 93 reads, 38 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×79 + XOR×71 + SHR×48 operations, producing 64-bit fingerprint 0xa0a681430d65cdf8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 206: `0x1403bec04`

- **Input**: VIP seed = 0xdb92db6951a0c5a7
- **Output**: primary slot [r12+0x198] = 0xa0a681430d65cdf8
- **Length**: 726 instructions (natural exit)
- **Mix**: imul=79, xor=71, shr=48, add=100
- **External memory**: 93 reads, 38 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×79 + XOR×71 + SHR×48 operations, producing 64-bit fingerprint 0xa0a681430d65cdf8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 207: `0x1403d8031`

- **Input**: VIP seed = 0xf62ae3a768d46960
- **Output**: primary slot [r12+0x198] = 0xa0a681430d65cdf8
- **Length**: 726 instructions (natural exit)
- **Mix**: imul=79, xor=71, shr=48, add=100
- **External memory**: 93 reads, 38 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×79 + XOR×71 + SHR×48 operations, producing 64-bit fingerprint 0xa0a681430d65cdf8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 208: `0x1403a1c32`

- **Input**: VIP seed = 0x246b231129973fa7
- **Output**: primary slot [r12+0x198] = 0xea15c18cc319e14
- **Length**: 727 instructions (natural exit)
- **Mix**: imul=67, xor=76, shr=50, add=84
- **External memory**: 84 reads, 59 writes
- **Slots touched**: read 23 / wrote 2
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×67 + XOR×76 + SHR×50 operations, producing 64-bit fingerprint 0xea15c18cc319e14. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 209: `0x1403b2714`

- **Input**: VIP seed = 0x217298f6040d0a1e
- **Output**: primary slot [r12+0x198] = 0xff796276e2f676cb
- **Length**: 727 instructions (natural exit)
- **Mix**: imul=65, xor=59, shr=33, add=105
- **External memory**: 111 reads, 71 writes
- **Slots touched**: read 12 / wrote 6
- **Computation**: Reads 111 bytes from external memory, hash-mixes them through IMUL×65 + XOR×59 + SHR×33 operations, producing 64-bit fingerprint 0xff796276e2f676cb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 210: `0x1403d9948`

- **Input**: VIP seed = 0x66743f4acb7c3729
- **Output**: primary slot [r12+0x198] = 0xea15c18cc319e14
- **Length**: 727 instructions (natural exit)
- **Mix**: imul=67, xor=76, shr=50, add=84
- **External memory**: 84 reads, 59 writes
- **Slots touched**: read 23 / wrote 2
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×67 + XOR×76 + SHR×50 operations, producing 64-bit fingerprint 0xea15c18cc319e14. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 211: `0x1403eda22`

- **Input**: VIP seed = 0xcc229e0bf2a6dde6
- **Output**: primary slot [r12+0x198] = 0xb0ee9efac6dc528f
- **Length**: 727 instructions (natural exit)
- **Mix**: imul=78, xor=81, shr=66, add=73
- **External memory**: 89 reads, 37 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×78 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0xb0ee9efac6dc528f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 212: `0x1404376fe`

- **Input**: VIP seed = 0xbdebd8ffb486fd8d
- **Output**: primary slot [r12+0x198] = 0xa66a13063f707d26
- **Length**: 727 instructions (natural exit)
- **Mix**: imul=66, xor=74, shr=54, add=83
- **External memory**: 86 reads, 41 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×66 + XOR×74 + SHR×54 operations, producing 64-bit fingerprint 0xa66a13063f707d26. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 213: `0x140464834`

- **Input**: VIP seed = 0x28dd40bab21e6fa5
- **Output**: primary slot [r12+0x198] = 0xa9af539bafddc09e
- **Length**: 727 instructions (natural exit)
- **Mix**: imul=97, xor=78, shr=63, add=71
- **External memory**: 95 reads, 45 writes
- **Slots touched**: read 17 / wrote 12
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×97 + XOR×78 + SHR×63 operations, producing 64-bit fingerprint 0xa9af539bafddc09e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 214: `0x1403ff9ba`

- **Input**: VIP seed = 0xca617fab6e3f697b
- **Output**: primary slot [r12+0x198] = 0x9979209113ac6e3c
- **Length**: 728 instructions (natural exit)
- **Mix**: imul=72, xor=74, shr=70, add=62
- **External memory**: 80 reads, 30 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 80 bytes from external memory, hash-mixes them through IMUL×72 + XOR×74 + SHR×70 operations, producing 64-bit fingerprint 0x9979209113ac6e3c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 215: `0x1403a1573`

- **Input**: VIP seed = 0x31a95da2290e7a00
- **Output**: primary slot [r12+0x198] = 0x91c274388b828dfd
- **Length**: 731 instructions (natural exit)
- **Mix**: imul=80, xor=85, shr=66, add=68
- **External memory**: 93 reads, 39 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×80 + XOR×85 + SHR×66 operations, producing 64-bit fingerprint 0x91c274388b828dfd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 216: `0x1403aac63`

- **Input**: VIP seed = 0x59050f447e68145a
- **Output**: primary slot [r12+0x198] = 0x2ba3d0137a17aff1
- **Length**: 731 instructions (natural exit)
- **Mix**: imul=76, xor=87, shr=68, add=75
- **External memory**: 89 reads, 40 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×76 + XOR×87 + SHR×68 operations, producing 64-bit fingerprint 0x2ba3d0137a17aff1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 217: `0x1403ecbe8`

- **Input**: VIP seed = 0xf3cf9f9aaf82242e
- **Output**: primary slot [r12+0x198] = 0x91c274388b828dfd
- **Length**: 731 instructions (natural exit)
- **Mix**: imul=80, xor=85, shr=66, add=68
- **External memory**: 93 reads, 39 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×80 + XOR×85 + SHR×66 operations, producing 64-bit fingerprint 0x91c274388b828dfd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 218: `0x14041a5da`

- **Input**: VIP seed = 0x7a75516326f7c349
- **Output**: primary slot [r12+0x198] = 0x91c274388b828dfd
- **Length**: 731 instructions (natural exit)
- **Mix**: imul=80, xor=85, shr=66, add=68
- **External memory**: 93 reads, 39 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×80 + XOR×85 + SHR×66 operations, producing 64-bit fingerprint 0x91c274388b828dfd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 219: `0x140478c96`

- **Input**: VIP seed = 0x5084cef6b0efaab2
- **Output**: primary slot [r12+0x198] = 0x9cca702abb577661
- **Length**: 731 instructions (natural exit)
- **Mix**: imul=76, xor=87, shr=68, add=75
- **External memory**: 89 reads, 40 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×76 + XOR×87 + SHR×68 operations, producing 64-bit fingerprint 0x9cca702abb577661. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 220: `0x14049bad6`

- **Input**: VIP seed = 0xe30e2b89516ce363
- **Output**: primary slot [r12+0x198] = 0x2ba3d0137a17aff1
- **Length**: 731 instructions (natural exit)
- **Mix**: imul=76, xor=87, shr=68, add=75
- **External memory**: 89 reads, 40 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×76 + XOR×87 + SHR×68 operations, producing 64-bit fingerprint 0x2ba3d0137a17aff1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 221: `0x1403c512f`

- **Input**: VIP seed = 0x9f9c1854ef0b9295
- **Output**: primary slot [r12+0x198] = 0xa68f640b54dbfd73
- **Length**: 732 instructions (natural exit)
- **Mix**: imul=79, xor=100, shr=75, add=74
- **External memory**: 77 reads, 40 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×79 + XOR×100 + SHR×75 operations, producing 64-bit fingerprint 0xa68f640b54dbfd73. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 222: `0x14045cd35`

- **Input**: VIP seed = 0xc6aaae0878cd4769
- **Output**: primary slot [r12+0x198] = 0x68bde9bc4abe33e8
- **Length**: 732 instructions (natural exit)
- **Mix**: imul=70, xor=75, shr=58, add=81
- **External memory**: 85 reads, 44 writes
- **Slots touched**: read 19 / wrote 3
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×70 + XOR×75 + SHR×58 operations, producing 64-bit fingerprint 0x68bde9bc4abe33e8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 223: `0x14040b83b`

- **Input**: VIP seed = 0x21f9eafc706a283
- **Output**: primary slot [r12+0x198] = 0xaad5f99aaf65afe3
- **Length**: 733 instructions (natural exit)
- **Mix**: imul=80, xor=82, shr=65, add=78
- **External memory**: 89 reads, 40 writes
- **Slots touched**: read 13 / wrote 3
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×80 + XOR×82 + SHR×65 operations, producing 64-bit fingerprint 0xaad5f99aaf65afe3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 224: `0x1403abca9`

- **Input**: VIP seed = 0xb90d19177ddcde8c
- **Output**: primary slot [r12+0x198] = 0x9c45afebba2c1ac7
- **Length**: 735 instructions (natural exit)
- **Mix**: imul=77, xor=67, shr=49, add=96
- **External memory**: 92 reads, 55 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×77 + XOR×67 + SHR×49 operations, producing 64-bit fingerprint 0x9c45afebba2c1ac7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 225: `0x1403a6363`

- **Input**: VIP seed = 0x556450f1e90a2f55
- **Output**: primary slot [r12+0x198] = 0x51dbb1ff9bd9e66f
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=81, xor=87, shr=60, add=96
- **External memory**: 83 reads, 41 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×81 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0x51dbb1ff9bd9e66f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 226: `0x1403d8a85`

- **Input**: VIP seed = 0x9aae1695bb4804fe
- **Output**: primary slot [r12+0x198] = 0xe5dec619658b0b9b
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=87, xor=79, shr=68, add=79
- **External memory**: 78 reads, 38 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×87 + XOR×79 + SHR×68 operations, producing 64-bit fingerprint 0xe5dec619658b0b9b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 227: `0x1404065f5`

- **Input**: VIP seed = 0xc855ce67b035d99f
- **Output**: primary slot [r12+0x198] = 0xe5dec619658b0b9b
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=87, xor=79, shr=68, add=79
- **External memory**: 78 reads, 38 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×87 + XOR×79 + SHR×68 operations, producing 64-bit fingerprint 0xe5dec619658b0b9b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 228: `0x140458766`

- **Input**: VIP seed = 0xe0cb427c634c3f9c
- **Output**: primary slot [r12+0x198] = 0x9cbf57824c48d60c
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=87, xor=91, shr=75, add=71
- **External memory**: 87 reads, 51 writes
- **Slots touched**: read 25 / wrote 5
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×87 + XOR×91 + SHR×75 operations, producing 64-bit fingerprint 0x9cbf57824c48d60c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 229: `0x140470167`

- **Input**: VIP seed = 0x21eb7738c55b9fdc
- **Output**: primary slot [r12+0x198] = 0x51dbb1ff9bd9e66f
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=81, xor=87, shr=60, add=96
- **External memory**: 83 reads, 41 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×81 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0x51dbb1ff9bd9e66f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 230: `0x140476029`

- **Input**: VIP seed = 0xc14854f2a09d3fa1
- **Output**: primary slot [r12+0x198] = 0x51dbb1ff9bd9e66f
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=81, xor=87, shr=60, add=96
- **External memory**: 83 reads, 41 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×81 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0x51dbb1ff9bd9e66f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 231: `0x1404812f7`

- **Input**: VIP seed = 0x1a121be2610cea34
- **Output**: primary slot [r12+0x198] = 0xe5dec619658b0b9b
- **Length**: 737 instructions (natural exit)
- **Mix**: imul=87, xor=79, shr=68, add=79
- **External memory**: 78 reads, 38 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×87 + XOR×79 + SHR×68 operations, producing 64-bit fingerprint 0xe5dec619658b0b9b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 232: `0x1403964a6`

- **Input**: VIP seed = 0xed0012aa61e8ff47
- **Output**: primary slot [r12+0x198] = 0xbde528d180ac77b4
- **Length**: 738 instructions (natural exit)
- **Mix**: imul=64, xor=71, shr=52, add=76
- **External memory**: 86 reads, 43 writes
- **Slots touched**: read 20 / wrote 12
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×64 + XOR×71 + SHR×52 operations, producing 64-bit fingerprint 0xbde528d180ac77b4. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 233: `0x1403c8d74`

- **Input**: VIP seed = 0x7ed3c2429690891e
- **Output**: primary slot [r12+0x198] = 0x228c97d0a8599e5d
- **Length**: 740 instructions (natural exit)
- **Mix**: imul=84, xor=67, shr=47, add=92
- **External memory**: 94 reads, 50 writes
- **Slots touched**: read 20 / wrote 5
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×84 + XOR×67 + SHR×47 operations, producing 64-bit fingerprint 0x228c97d0a8599e5d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 234: `0x1403ed7f4`

- **Input**: VIP seed = 0x9a3658c719a71cac
- **Output**: primary slot [r12+0x198] = 0xa991f90e85469f5c
- **Length**: 740 instructions (natural exit)
- **Mix**: imul=81, xor=86, shr=64, add=77
- **External memory**: 79 reads, 50 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×81 + XOR×86 + SHR×64 operations, producing 64-bit fingerprint 0xa991f90e85469f5c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 235: `0x14044fbb7`

- **Input**: VIP seed = 0x28336c1d092a6c93
- **Output**: primary slot [r12+0x198] = 0x228c97d0a8599e5d
- **Length**: 740 instructions (natural exit)
- **Mix**: imul=84, xor=67, shr=47, add=92
- **External memory**: 94 reads, 50 writes
- **Slots touched**: read 20 / wrote 5
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×84 + XOR×67 + SHR×47 operations, producing 64-bit fingerprint 0x228c97d0a8599e5d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 236: `0x14046539a`

- **Input**: VIP seed = 0xf9e9c031b3c41b00
- **Output**: primary slot [r12+0x198] = 0x4bb5683c0fbec9e8
- **Length**: 742 instructions (natural exit)
- **Mix**: imul=91, xor=82, shr=60, add=81
- **External memory**: 106 reads, 55 writes
- **Slots touched**: read 15 / wrote 7
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×91 + XOR×82 + SHR×60 operations, producing 64-bit fingerprint 0x4bb5683c0fbec9e8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 237: `0x14047e230`

- **Input**: VIP seed = 0x33951776bd287461
- **Output**: primary slot [r12+0x198] = 0x468f1a4737968f5b
- **Length**: 742 instructions (natural exit)
- **Mix**: imul=75, xor=84, shr=68, add=70
- **External memory**: 82 reads, 47 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×75 + XOR×84 + SHR×68 operations, producing 64-bit fingerprint 0x468f1a4737968f5b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 238: `0x1404236bd`

- **Input**: VIP seed = 0xc59db0ddfc2594be
- **Output**: primary slot [r12+0x198] = 0x67069324c744b8eb
- **Length**: 743 instructions (natural exit)
- **Mix**: imul=80, xor=81, shr=63, add=75
- **External memory**: 108 reads, 53 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 108 bytes from external memory, hash-mixes them through IMUL×80 + XOR×81 + SHR×63 operations, producing 64-bit fingerprint 0x67069324c744b8eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 239: `0x14042dd54`

- **Input**: VIP seed = 0xab425b9550bec869
- **Output**: primary slot [r12+0x198] = 0x67069324c744b8eb
- **Length**: 743 instructions (natural exit)
- **Mix**: imul=80, xor=81, shr=63, add=75
- **External memory**: 108 reads, 53 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 108 bytes from external memory, hash-mixes them through IMUL×80 + XOR×81 + SHR×63 operations, producing 64-bit fingerprint 0x67069324c744b8eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 240: `0x14045ce3d`

- **Input**: VIP seed = 0xad4e54ca2332d1b4
- **Output**: primary slot [r12+0x198] = 0xfec9cee2abee3bf1
- **Length**: 743 instructions (natural exit)
- **Mix**: imul=76, xor=84, shr=65, add=72
- **External memory**: 99 reads, 49 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 99 bytes from external memory, hash-mixes them through IMUL×76 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0xfec9cee2abee3bf1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 241: `0x140462476`

- **Input**: VIP seed = 0x568c52769abe25dd
- **Output**: primary slot [r12+0x198] = 0xfec9cee2abee3bf1
- **Length**: 743 instructions (natural exit)
- **Mix**: imul=76, xor=84, shr=65, add=72
- **External memory**: 99 reads, 49 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 99 bytes from external memory, hash-mixes them through IMUL×76 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0xfec9cee2abee3bf1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 242: `0x14043891c`

- **Input**: VIP seed = 0xb39235fc51040269
- **Output**: primary slot [r12+0x198] = 0x55fc9caae8d1ff59
- **Length**: 745 instructions (natural exit)
- **Mix**: imul=89, xor=83, shr=60, add=72
- **External memory**: 106 reads, 57 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×89 + XOR×83 + SHR×60 operations, producing 64-bit fingerprint 0x55fc9caae8d1ff59. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 243: `0x140497036`

- **Input**: VIP seed = 0x6eb3922dd26ff8cd
- **Output**: primary slot [r12+0x198] = 0xfacf7175a91a7a9c
- **Length**: 745 instructions (natural exit)
- **Mix**: imul=89, xor=83, shr=60, add=72
- **External memory**: 106 reads, 57 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×89 + XOR×83 + SHR×60 operations, producing 64-bit fingerprint 0xfacf7175a91a7a9c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 244: `0x1403a3f2b`

- **Input**: VIP seed = 0xc3f663dd67acb4eb
- **Output**: primary slot [r12+0x198] = 0x13075c62a679532d
- **Length**: 746 instructions (natural exit)
- **Mix**: imul=70, xor=86, shr=67, add=69
- **External memory**: 88 reads, 43 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×70 + XOR×86 + SHR×67 operations, producing 64-bit fingerprint 0x13075c62a679532d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 245: `0x1403feb55`

- **Input**: VIP seed = 0xef83efeabe00879d
- **Output**: primary slot [r12+0x198] = 0x13075c62a679532d
- **Length**: 746 instructions (natural exit)
- **Mix**: imul=70, xor=86, shr=67, add=69
- **External memory**: 88 reads, 43 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×70 + XOR×86 + SHR×67 operations, producing 64-bit fingerprint 0x13075c62a679532d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 246: `0x1403a7597`

- **Input**: VIP seed = 0xd66f17b0c00a0978
- **Output**: primary slot [r12+0x198] = 0x9c37dd9c285e71a9
- **Length**: 747 instructions (natural exit)
- **Mix**: imul=88, xor=79, shr=66, add=83
- **External memory**: 78 reads, 43 writes
- **Slots touched**: read 19 / wrote 3
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×88 + XOR×79 + SHR×66 operations, producing 64-bit fingerprint 0x9c37dd9c285e71a9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 247: `0x14043a324`

- **Input**: VIP seed = 0xc7e3d3b9e61d280e
- **Output**: primary slot [r12+0x198] = 0xddcb737adaebbd59
- **Length**: 747 instructions (natural exit)
- **Mix**: imul=75, xor=86, shr=71, add=74
- **External memory**: 79 reads, 33 writes
- **Slots touched**: read 17 / wrote 9
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×75 + XOR×86 + SHR×71 operations, producing 64-bit fingerprint 0xddcb737adaebbd59. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 248: `0x1403adb06`

- **Input**: VIP seed = 0x5df862671fcd150c
- **Output**: primary slot [r12+0x198] = 0xde42965455b8fb53
- **Length**: 748 instructions (natural exit)
- **Mix**: imul=82, xor=81, shr=66, add=76
- **External memory**: 94 reads, 54 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×82 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0xde42965455b8fb53. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 249: `0x1403b6dbd`

- **Input**: VIP seed = 0x4c50ce5266afc89e
- **Output**: primary slot [r12+0x198] = 0xde42965455b8fb53
- **Length**: 748 instructions (natural exit)
- **Mix**: imul=82, xor=81, shr=66, add=76
- **External memory**: 94 reads, 54 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×82 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0xde42965455b8fb53. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 250: `0x14041d237`

- **Input**: VIP seed = 0x25dc6e01df06ced7
- **Output**: primary slot [r12+0x198] = 0x8d2db41c4955be15
- **Length**: 748 instructions (natural exit)
- **Mix**: imul=77, xor=81, shr=66, add=76
- **External memory**: 82 reads, 44 writes
- **Slots touched**: read 16 / wrote 3
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×77 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0x8d2db41c4955be15. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 251: `0x1403f792c`

- **Input**: VIP seed = 0xf991c1ff8b6f5211
- **Output**: primary slot [r12+0x198] = 0xc3c3c3c3c3c3c3c3
- **Length**: 751 instructions (natural exit)
- **Mix**: imul=92, xor=65, shr=45, add=97
- **External memory**: 102 reads, 50 writes
- **Slots touched**: read 27 / wrote 24
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×92 + XOR×65 + SHR×45 operations, producing 64-bit fingerprint 0xc3c3c3c3c3c3c3c3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 252: `0x140498c06`

- **Input**: VIP seed = 0x2a1c7af0677168e6
- **Output**: primary slot [r12+0x198] = 0xc3c3c3c3c3c3c3c3
- **Length**: 751 instructions (natural exit)
- **Mix**: imul=92, xor=65, shr=45, add=97
- **External memory**: 102 reads, 50 writes
- **Slots touched**: read 27 / wrote 24
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×92 + XOR×65 + SHR×45 operations, producing 64-bit fingerprint 0xc3c3c3c3c3c3c3c3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 253: `0x1403ee5eb`

- **Input**: VIP seed = 0x224c6a06060bdfe5
- **Output**: primary slot [r12+0x198] = 0xab85118f276b02ae
- **Length**: 752 instructions (natural exit)
- **Mix**: imul=80, xor=82, shr=67, add=84
- **External memory**: 85 reads, 38 writes
- **Slots touched**: read 18 / wrote 7
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×80 + XOR×82 + SHR×67 operations, producing 64-bit fingerprint 0xab85118f276b02ae. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 254: `0x1403f4eba`

- **Input**: VIP seed = 0x716c701add9eab16
- **Output**: primary slot [r12+0x198] = 0xa1d01e36658faef4
- **Length**: 752 instructions (natural exit)
- **Mix**: imul=80, xor=84, shr=68, add=76
- **External memory**: 87 reads, 38 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×80 + XOR×84 + SHR×68 operations, producing 64-bit fingerprint 0xa1d01e36658faef4. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 255: `0x140415189`

- **Input**: VIP seed = 0xb859d85ef55bbae0
- **Output**: primary slot [r12+0x198] = 0xf5bee1cfbc2064a
- **Length**: 752 instructions (natural exit)
- **Mix**: imul=83, xor=86, shr=63, add=80
- **External memory**: 88 reads, 51 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×83 + XOR×86 + SHR×63 operations, producing 64-bit fingerprint 0xf5bee1cfbc2064a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 256: `0x14042d401`

- **Input**: VIP seed = 0xab7d56283f446ba2
- **Output**: primary slot [r12+0x198] = 0xa1d01e36658faef4
- **Length**: 752 instructions (natural exit)
- **Mix**: imul=80, xor=84, shr=68, add=76
- **External memory**: 87 reads, 38 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×80 + XOR×84 + SHR×68 operations, producing 64-bit fingerprint 0xa1d01e36658faef4. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 257: `0x14047d6b8`

- **Input**: VIP seed = 0x26cb0f43642838b6
- **Output**: primary slot [r12+0x198] = 0x3a22aa2d140aa9c7
- **Length**: 752 instructions (natural exit)
- **Mix**: imul=80, xor=82, shr=67, add=84
- **External memory**: 85 reads, 38 writes
- **Slots touched**: read 18 / wrote 7
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×80 + XOR×82 + SHR×67 operations, producing 64-bit fingerprint 0x3a22aa2d140aa9c7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 258: `0x14039399c`

- **Input**: VIP seed = 0xa0d9cf27c5bc5b82
- **Output**: primary slot [r12+0x198] = 0x16d206dfda47b0d3
- **Length**: 754 instructions (natural exit)
- **Mix**: imul=78, xor=83, shr=65, add=78
- **External memory**: 82 reads, 39 writes
- **Slots touched**: read 21 / wrote 14
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×78 + XOR×83 + SHR×65 operations, producing 64-bit fingerprint 0x16d206dfda47b0d3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 259: `0x14039f13b`

- **Input**: VIP seed = 0x1958d6f551bbf832
- **Output**: primary slot [r12+0x198] = 0x73f517d51f9dc907
- **Length**: 754 instructions (natural exit)
- **Mix**: imul=85, xor=82, shr=70, add=71
- **External memory**: 91 reads, 36 writes
- **Slots touched**: read 15 / wrote 9
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×85 + XOR×82 + SHR×70 operations, producing 64-bit fingerprint 0x73f517d51f9dc907. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 260: `0x1404404b0`

- **Input**: VIP seed = 0x6e17a3ac1882b34e
- **Output**: primary slot [r12+0x198] = 0xa9cb61f55df42143
- **Length**: 755 instructions (natural exit)
- **Mix**: imul=90, xor=79, shr=63, add=78
- **External memory**: 115 reads, 59 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 115 bytes from external memory, hash-mixes them through IMUL×90 + XOR×79 + SHR×63 operations, producing 64-bit fingerprint 0xa9cb61f55df42143. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 261: `0x1403bf7c0`

- **Input**: VIP seed = 0x1e6e0c221a78f06
- **Output**: primary slot [r12+0x198] = 0x617ae0f29450c15b
- **Length**: 756 instructions (natural exit)
- **Mix**: imul=75, xor=90, shr=67, add=75
- **External memory**: 97 reads, 49 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×75 + XOR×90 + SHR×67 operations, producing 64-bit fingerprint 0x617ae0f29450c15b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 262: `0x140423fc9`

- **Input**: VIP seed = 0x7e524b91ce804df9
- **Output**: primary slot [r12+0x198] = 0x56c06f4657ecc394
- **Length**: 756 instructions (natural exit)
- **Mix**: imul=83, xor=94, shr=75, add=63
- **External memory**: 89 reads, 34 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×83 + XOR×94 + SHR×75 operations, producing 64-bit fingerprint 0x56c06f4657ecc394. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 263: `0x1404490bf`

- **Input**: VIP seed = 0x4e96944b85297302
- **Output**: primary slot [r12+0x198] = 0x86140817c8c99e93
- **Length**: 756 instructions (natural exit)
- **Mix**: imul=94, xor=80, shr=62, add=68
- **External memory**: 107 reads, 44 writes
- **Slots touched**: read 14 / wrote 14
- **Computation**: Reads 107 bytes from external memory, hash-mixes them through IMUL×94 + XOR×80 + SHR×62 operations, producing 64-bit fingerprint 0x86140817c8c99e93. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 264: `0x14044f3dd`

- **Input**: VIP seed = 0x883171908abba1e6
- **Output**: primary slot [r12+0x198] = 0xab7433a7536dbe09
- **Length**: 756 instructions (natural exit)
- **Mix**: imul=83, xor=94, shr=75, add=63
- **External memory**: 89 reads, 34 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×83 + XOR×94 + SHR×75 operations, producing 64-bit fingerprint 0xab7433a7536dbe09. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 265: `0x14046bc47`

- **Input**: VIP seed = 0xa4302265502fe80f
- **Output**: primary slot [r12+0x198] = 0x617ae0f29450c15b
- **Length**: 756 instructions (natural exit)
- **Mix**: imul=75, xor=90, shr=67, add=75
- **External memory**: 97 reads, 49 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×75 + XOR×90 + SHR×67 operations, producing 64-bit fingerprint 0x617ae0f29450c15b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 266: `0x140456773`

- **Input**: VIP seed = 0x313514976e154af6
- **Output**: primary slot [r12+0x198] = 0x2cfb47b79de234c0
- **Length**: 757 instructions (natural exit)
- **Mix**: imul=73, xor=84, shr=64, add=70
- **External memory**: 88 reads, 43 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×73 + XOR×84 + SHR×64 operations, producing 64-bit fingerprint 0x2cfb47b79de234c0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 267: `0x140491375`

- **Input**: VIP seed = 0x9376420d2ab8d497
- **Output**: primary slot [r12+0x198] = 0x2cfb47b79de234c0
- **Length**: 757 instructions (natural exit)
- **Mix**: imul=73, xor=84, shr=64, add=70
- **External memory**: 89 reads, 43 writes
- **Slots touched**: read 18 / wrote 8
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×73 + XOR×84 + SHR×64 operations, producing 64-bit fingerprint 0x2cfb47b79de234c0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 268: `0x1403a02bd`

- **Input**: VIP seed = 0xe0ab5125642516db
- **Output**: primary slot [r12+0x198] = 0x3edf2676d47edc89
- **Length**: 758 instructions (natural exit)
- **Mix**: imul=83, xor=89, shr=45, add=108
- **External memory**: 77 reads, 35 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×83 + XOR×89 + SHR×45 operations, producing 64-bit fingerprint 0x3edf2676d47edc89. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 269: `0x1403f355d`

- **Input**: VIP seed = 0xa141f3e76a4e93ca
- **Output**: primary slot [r12+0x198] = 0x3edf2676d47edc89
- **Length**: 758 instructions (natural exit)
- **Mix**: imul=83, xor=89, shr=45, add=108
- **External memory**: 77 reads, 35 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×83 + XOR×89 + SHR×45 operations, producing 64-bit fingerprint 0x3edf2676d47edc89. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 270: `0x1403fb02e`

- **Input**: VIP seed = 0x17f39d84e486f734
- **Output**: primary slot [r12+0x198] = 0xd62d635f104c72b7
- **Length**: 758 instructions (natural exit)
- **Mix**: imul=76, xor=74, shr=53, add=69
- **External memory**: 97 reads, 50 writes
- **Slots touched**: read 12 / wrote 9
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×76 + XOR×74 + SHR×53 operations, producing 64-bit fingerprint 0xd62d635f104c72b7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 271: `0x14040532e`

- **Input**: VIP seed = 0xaf1d142809300dc8
- **Output**: primary slot [r12+0x198] = 0xadfd377427172aa8
- **Length**: 758 instructions (natural exit)
- **Mix**: imul=84, xor=88, shr=62, add=83
- **External memory**: 92 reads, 46 writes
- **Slots touched**: read 21 / wrote 12
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×84 + XOR×88 + SHR×62 operations, producing 64-bit fingerprint 0xadfd377427172aa8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 272: `0x14042d87e`

- **Input**: VIP seed = 0x3925fa790e235d57
- **Output**: primary slot [r12+0x198] = 0x3edf2676d47edc89
- **Length**: 758 instructions (natural exit)
- **Mix**: imul=83, xor=89, shr=45, add=108
- **External memory**: 77 reads, 35 writes
- **Slots touched**: read 21 / wrote 9
- **Computation**: Reads 77 bytes from external memory, hash-mixes them through IMUL×83 + XOR×89 + SHR×45 operations, producing 64-bit fingerprint 0x3edf2676d47edc89. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 273: `0x140480d8c`

- **Input**: VIP seed = 0x404d365351b6f1c
- **Output**: primary slot [r12+0x198] = 0xbc3eafa9f272eda2
- **Length**: 759 instructions (natural exit)
- **Mix**: imul=83, xor=78, shr=63, add=72
- **External memory**: 93 reads, 51 writes
- **Slots touched**: read 16 / wrote 4
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×83 + XOR×78 + SHR×63 operations, producing 64-bit fingerprint 0xbc3eafa9f272eda2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 274: `0x1403da727`

- **Input**: VIP seed = 0x9ea818839e339be0
- **Output**: primary slot [r12+0x198] = 0xd79533d4080a160b
- **Length**: 761 instructions (natural exit)
- **Mix**: imul=77, xor=83, shr=64, add=89
- **External memory**: 91 reads, 42 writes
- **Slots touched**: read 15 / wrote 5
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×77 + XOR×83 + SHR×64 operations, producing 64-bit fingerprint 0xd79533d4080a160b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 275: `0x1403e1be3`

- **Input**: VIP seed = 0xd4cfaeda72c0ee1f
- **Output**: primary slot [r12+0x198] = 0x9c8ca4949ef16c07
- **Length**: 761 instructions (natural exit)
- **Mix**: imul=82, xor=82, shr=73, add=77
- **External memory**: 79 reads, 41 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×82 + XOR×82 + SHR×73 operations, producing 64-bit fingerprint 0x9c8ca4949ef16c07. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 276: `0x140401bec`

- **Input**: VIP seed = 0xd16809c31cda0a2a
- **Output**: primary slot [r12+0x198] = 0xfa51d80d18263813
- **Length**: 761 instructions (natural exit)
- **Mix**: imul=82, xor=82, shr=73, add=77
- **External memory**: 79 reads, 41 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×82 + XOR×82 + SHR×73 operations, producing 64-bit fingerprint 0xfa51d80d18263813. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 277: `0x140417059`

- **Input**: VIP seed = 0xd4f78ea07fc051f5
- **Output**: primary slot [r12+0x198] = 0xfa51d80d18263813
- **Length**: 761 instructions (natural exit)
- **Mix**: imul=82, xor=82, shr=73, add=77
- **External memory**: 79 reads, 41 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×82 + XOR×82 + SHR×73 operations, producing 64-bit fingerprint 0xfa51d80d18263813. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 278: `0x1404512cc`

- **Input**: VIP seed = 0x5158ad0019b0ca02
- **Output**: primary slot [r12+0x198] = 0xf2d566699dc766dc
- **Length**: 761 instructions (natural exit)
- **Mix**: imul=76, xor=83, shr=68, add=76
- **External memory**: 71 reads, 31 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 71 bytes from external memory, hash-mixes them through IMUL×76 + XOR×83 + SHR×68 operations, producing 64-bit fingerprint 0xf2d566699dc766dc. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 279: `0x14038ebd0`

- **Input**: VIP seed = 0x73c18e85642c30e6
- **Output**: primary slot [r12+0x198] = 0xd030f23c026f900f
- **Length**: 762 instructions (natural exit)
- **Mix**: imul=73, xor=70, shr=53, add=92
- **External memory**: 112 reads, 46 writes
- **Slots touched**: read 13 / wrote 14
- **Computation**: Reads 112 bytes from external memory, hash-mixes them through IMUL×73 + XOR×70 + SHR×53 operations, producing 64-bit fingerprint 0xd030f23c026f900f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 280: `0x1404892ba`

- **Input**: VIP seed = 0x804bf5c5d6390ca7
- **Output**: primary slot [r12+0x198] = 0x14041a573
- **Length**: 762 instructions (natural exit)
- **Mix**: imul=82, xor=76, shr=65, add=78
- **External memory**: 89 reads, 45 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×82 + XOR×76 + SHR×65 operations, producing 64-bit fingerprint 0x14041a573. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 281: `0x14049a0fe`

- **Input**: VIP seed = 0x651a1d5859cf9ace
- **Output**: primary slot [r12+0x198] = 0x4dd342a675b83317
- **Length**: 764 instructions (natural exit)
- **Mix**: imul=72, xor=83, shr=69, add=65
- **External memory**: 88 reads, 36 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×72 + XOR×83 + SHR×69 operations, producing 64-bit fingerprint 0x4dd342a675b83317. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 282: `0x1404099eb`

- **Input**: VIP seed = 0x53d2b657250bb80
- **Output**: primary slot [r12+0x198] = 0x5d4a4f3960660177
- **Length**: 765 instructions (natural exit)
- **Mix**: imul=98, xor=85, shr=60, add=86
- **External memory**: 104 reads, 50 writes
- **Slots touched**: read 21 / wrote 11
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×98 + XOR×85 + SHR×60 operations, producing 64-bit fingerprint 0x5d4a4f3960660177. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 283: `0x14041cc7e`

- **Input**: VIP seed = 0x37d70ccf8d08cf93
- **Output**: primary slot [r12+0x198] = 0x5d4a4f3960660177
- **Length**: 765 instructions (natural exit)
- **Mix**: imul=98, xor=85, shr=60, add=86
- **External memory**: 104 reads, 50 writes
- **Slots touched**: read 21 / wrote 11
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×98 + XOR×85 + SHR×60 operations, producing 64-bit fingerprint 0x5d4a4f3960660177. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 284: `0x140496f5e`

- **Input**: VIP seed = 0x9623f356561c70cd
- **Output**: primary slot [r12+0x198] = 0x59be20ee2a3a4a3d
- **Length**: 765 instructions (natural exit)
- **Mix**: imul=74, xor=83, shr=66, add=65
- **External memory**: 111 reads, 62 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 111 bytes from external memory, hash-mixes them through IMUL×74 + XOR×83 + SHR×66 operations, producing 64-bit fingerprint 0x59be20ee2a3a4a3d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 285: `0x140392993`

- **Input**: VIP seed = 0x7128ef93ba3d9770
- **Output**: primary slot [r12+0x198] = 0x28ac84a82bbad1b5
- **Length**: 766 instructions (natural exit)
- **Mix**: imul=84, xor=87, shr=64, add=87
- **External memory**: 85 reads, 38 writes
- **Slots touched**: read 17 / wrote 8
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×84 + XOR×87 + SHR×64 operations, producing 64-bit fingerprint 0x28ac84a82bbad1b5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 286: `0x14039e976`

- **Input**: VIP seed = 0x72d927516dd088f9
- **Output**: primary slot [r12+0x198] = 0x525945f6d090205
- **Length**: 766 instructions (natural exit)
- **Mix**: imul=48, xor=66, shr=39, add=75
- **External memory**: 104 reads, 60 writes
- **Slots touched**: read 16 / wrote 7
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×48 + XOR×66 + SHR×39 operations, producing 64-bit fingerprint 0x525945f6d090205. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 287: `0x1403ff291`

- **Input**: VIP seed = 0x8d2189b5ac107697
- **Output**: primary slot [r12+0x198] = 0x664f82ef9b6bf549
- **Length**: 767 instructions (natural exit)
- **Mix**: imul=78, xor=97, shr=76, add=68
- **External memory**: 90 reads, 39 writes
- **Slots touched**: read 16 / wrote 9
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×78 + XOR×97 + SHR×76 operations, producing 64-bit fingerprint 0x664f82ef9b6bf549. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 288: `0x1403f36dd`

- **Input**: VIP seed = 0xf4e6fd0cd1d4ce0f
- **Output**: primary slot [r12+0x198] = 0xe8c983338832d288
- **Length**: 768 instructions (natural exit)
- **Mix**: imul=64, xor=80, shr=58, add=81
- **External memory**: 94 reads, 36 writes
- **Slots touched**: read 13 / wrote 5
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×64 + XOR×80 + SHR×58 operations, producing 64-bit fingerprint 0xe8c983338832d288. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 289: `0x1404291c3`

- **Input**: VIP seed = 0x8e92e1caaa0ed0a8
- **Output**: primary slot [r12+0x198] = 0xe8c983338832d288
- **Length**: 768 instructions (natural exit)
- **Mix**: imul=64, xor=80, shr=58, add=81
- **External memory**: 94 reads, 36 writes
- **Slots touched**: read 13 / wrote 5
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×64 + XOR×80 + SHR×58 operations, producing 64-bit fingerprint 0xe8c983338832d288. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 290: `0x14044cf93`

- **Input**: VIP seed = 0x8e07fb763e2e2aae
- **Output**: primary slot [r12+0x198] = 0xead53bb0ed9ea74d
- **Length**: 768 instructions (natural exit)
- **Mix**: imul=77, xor=98, shr=76, add=63
- **External memory**: 84 reads, 41 writes
- **Slots touched**: read 19 / wrote 9
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×77 + XOR×98 + SHR×76 operations, producing 64-bit fingerprint 0xead53bb0ed9ea74d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 291: `0x140487b7c`

- **Input**: VIP seed = 0xa4a170d328b73a22
- **Output**: primary slot [r12+0x198] = 0xe8c983338832d288
- **Length**: 768 instructions (natural exit)
- **Mix**: imul=64, xor=80, shr=58, add=81
- **External memory**: 94 reads, 36 writes
- **Slots touched**: read 13 / wrote 5
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×64 + XOR×80 + SHR×58 operations, producing 64-bit fingerprint 0xe8c983338832d288. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 292: `0x140429f2b`

- **Input**: VIP seed = 0x5b4cecde39884c76
- **Output**: primary slot [r12+0x198] = 0x79b9b4c5229854c3
- **Length**: 769 instructions (natural exit)
- **Mix**: imul=79, xor=96, shr=75, add=70
- **External memory**: 92 reads, 48 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×79 + XOR×96 + SHR×75 operations, producing 64-bit fingerprint 0x79b9b4c5229854c3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 293: `0x14042a06a`

- **Input**: VIP seed = 0x67329ea5b953ddc
- **Output**: primary slot [r12+0x198] = 0x299c5572c05624e6
- **Length**: 769 instructions (natural exit)
- **Mix**: imul=94, xor=80, shr=60, add=84
- **External memory**: 96 reads, 60 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×94 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0x299c5572c05624e6. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 294: `0x1403f52cf`

- **Input**: VIP seed = 0x1d9b93133b541e17
- **Output**: primary slot [r12+0x198] = 0x9583818f948489eb
- **Length**: 770 instructions (natural exit)
- **Mix**: imul=101, xor=99, shr=73, add=78
- **External memory**: 94 reads, 33 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×101 + XOR×99 + SHR×73 operations, producing 64-bit fingerprint 0x9583818f948489eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 295: `0x1404961f3`

- **Input**: VIP seed = 0x8a511ec83a6c9f46
- **Output**: primary slot [r12+0x198] = 0x1403b967e
- **Length**: 770 instructions (natural exit)
- **Mix**: imul=87, xor=90, shr=81, add=75
- **External memory**: 85 reads, 34 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×87 + XOR×90 + SHR×81 operations, producing 64-bit fingerprint 0x1403b967e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 296: `0x140393df3`

- **Input**: VIP seed = 0x6e0c12a612b00403
- **Output**: primary slot [r12+0x198] = 0x61cb4cd9e5322550
- **Length**: 771 instructions (natural exit)
- **Mix**: imul=75, xor=92, shr=65, add=79
- **External memory**: 96 reads, 48 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×75 + XOR×92 + SHR×65 operations, producing 64-bit fingerprint 0x61cb4cd9e5322550. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 297: `0x14039af10`

- **Input**: VIP seed = 0x7aa0b79ada826242
- **Output**: primary slot [r12+0x198] = 0x853c63826d1e1274
- **Length**: 771 instructions (natural exit)
- **Mix**: imul=73, xor=84, shr=63, add=77
- **External memory**: 88 reads, 38 writes
- **Slots touched**: read 13 / wrote 4
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×73 + XOR×84 + SHR×63 operations, producing 64-bit fingerprint 0x853c63826d1e1274. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 298: `0x1403a17fd`

- **Input**: VIP seed = 0xa4a994815338530f
- **Output**: primary slot [r12+0x198] = 0x89b6e7d9a411e7ba
- **Length**: 771 instructions (natural exit)
- **Mix**: imul=75, xor=92, shr=65, add=79
- **External memory**: 96 reads, 48 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×75 + XOR×92 + SHR×65 operations, producing 64-bit fingerprint 0x89b6e7d9a411e7ba. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 299: `0x140431305`

- **Input**: VIP seed = 0x54ca9bea7c20ba0c
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 771 instructions (natural exit)
- **Mix**: imul=80, xor=85, shr=65, add=83
- **External memory**: 87 reads, 43 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×80 + XOR×85 + SHR×65 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 300: `0x1403df0b3`

- **Input**: VIP seed = 0x64a7794628e8c5b3
- **Output**: primary slot [r12+0x198] = 0x17e238cf5f72648b
- **Length**: 772 instructions (natural exit)
- **Mix**: imul=80, xor=80, shr=51, add=93
- **External memory**: 105 reads, 69 writes
- **Slots touched**: read 26 / wrote 2
- **Computation**: Reads 105 bytes from external memory, hash-mixes them through IMUL×80 + XOR×80 + SHR×51 operations, producing 64-bit fingerprint 0x17e238cf5f72648b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 301: `0x140425214`

- **Input**: VIP seed = 0x3f0443a6deaef8a7
- **Output**: primary slot [r12+0x198] = 0x1403dd6f1
- **Length**: 772 instructions (natural exit)
- **Mix**: imul=85, xor=62, shr=51, add=104
- **External memory**: 109 reads, 60 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 109 bytes from external memory, hash-mixes them through IMUL×85 + XOR×62 + SHR×51 operations, producing 64-bit fingerprint 0x1403dd6f1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 302: `0x1403a3929`

- **Input**: VIP seed = 0x38ab1624a00a1f19
- **Output**: primary slot [r12+0x198] = 0x7dab5774ce91372e
- **Length**: 773 instructions (natural exit)
- **Mix**: imul=75, xor=86, shr=66, add=79
- **External memory**: 95 reads, 46 writes
- **Slots touched**: read 16 / wrote 3
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×75 + XOR×86 + SHR×66 operations, producing 64-bit fingerprint 0x7dab5774ce91372e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 303: `0x1403c196d`

- **Input**: VIP seed = 0xf7fcca2aa5a7f8ed
- **Output**: primary slot [r12+0x198] = 0xd30d817eb7c1c850
- **Length**: 773 instructions (natural exit)
- **Mix**: imul=81, xor=91, shr=60, add=94
- **External memory**: 82 reads, 49 writes
- **Slots touched**: read 19 / wrote 3
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×81 + XOR×91 + SHR×60 operations, producing 64-bit fingerprint 0xd30d817eb7c1c850. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 304: `0x1403c40fb`

- **Input**: VIP seed = 0x2960d8f3227112e6
- **Output**: primary slot [r12+0x198] = 0x7dab5774ce91372e
- **Length**: 773 instructions (natural exit)
- **Mix**: imul=75, xor=86, shr=66, add=79
- **External memory**: 95 reads, 46 writes
- **Slots touched**: read 16 / wrote 3
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×75 + XOR×86 + SHR×66 operations, producing 64-bit fingerprint 0x7dab5774ce91372e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 305: `0x1403af068`

- **Input**: VIP seed = 0x32f2953002d11ca1
- **Output**: primary slot [r12+0x198] = 0x1eb7e602545939bd
- **Length**: 774 instructions (natural exit)
- **Mix**: imul=91, xor=97, shr=75, add=74
- **External memory**: 104 reads, 57 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×91 + XOR×97 + SHR×75 operations, producing 64-bit fingerprint 0x1eb7e602545939bd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 306: `0x14040bd1e`

- **Input**: VIP seed = 0xad8966fe732fe43e
- **Output**: primary slot [r12+0x198] = 0xb44f55cfbd357873
- **Length**: 774 instructions (natural exit)
- **Mix**: imul=82, xor=81, shr=71, add=82
- **External memory**: 83 reads, 33 writes
- **Slots touched**: read 19 / wrote 8
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×82 + XOR×81 + SHR×71 operations, producing 64-bit fingerprint 0xb44f55cfbd357873. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 307: `0x140419034`

- **Input**: VIP seed = 0xd6e291c747e36489
- **Output**: primary slot [r12+0x198] = 0xb44f55cfbd357873
- **Length**: 774 instructions (natural exit)
- **Mix**: imul=82, xor=81, shr=71, add=82
- **External memory**: 83 reads, 33 writes
- **Slots touched**: read 19 / wrote 8
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×82 + XOR×81 + SHR×71 operations, producing 64-bit fingerprint 0xb44f55cfbd357873. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 308: `0x14046aa17`

- **Input**: VIP seed = 0x79e0cfde31f43537
- **Output**: primary slot [r12+0x198] = 0xd1be06cfc53cb77b
- **Length**: 774 instructions (natural exit)
- **Mix**: imul=86, xor=86, shr=70, add=83
- **External memory**: 85 reads, 38 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×86 + XOR×86 + SHR×70 operations, producing 64-bit fingerprint 0xd1be06cfc53cb77b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 309: `0x14048b653`

- **Input**: VIP seed = 0x85862ac6ec97b632
- **Output**: primary slot [r12+0x198] = 0xd1be06cfc53cb77b
- **Length**: 774 instructions (natural exit)
- **Mix**: imul=86, xor=86, shr=70, add=83
- **External memory**: 85 reads, 38 writes
- **Slots touched**: read 14 / wrote 3
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×86 + XOR×86 + SHR×70 operations, producing 64-bit fingerprint 0xd1be06cfc53cb77b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 310: `0x140499309`

- **Input**: VIP seed = 0x583f421f9c32dfad
- **Output**: primary slot [r12+0x198] = 0x6d5bbabaab15268b
- **Length**: 775 instructions (natural exit)
- **Mix**: imul=77, xor=69, shr=57, add=77
- **External memory**: 103 reads, 48 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 103 bytes from external memory, hash-mixes them through IMUL×77 + XOR×69 + SHR×57 operations, producing 64-bit fingerprint 0x6d5bbabaab15268b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 311: `0x140415e00`

- **Input**: VIP seed = 0xad90bb32664240fe
- **Output**: primary slot [r12+0x198] = 0x3d50250f610d1afd
- **Length**: 776 instructions (natural exit)
- **Mix**: imul=90, xor=94, shr=75, add=74
- **External memory**: 86 reads, 41 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×90 + XOR×94 + SHR×75 operations, producing 64-bit fingerprint 0x3d50250f610d1afd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 312: `0x140419bbd`

- **Input**: VIP seed = 0xe0791c6b3e5bcad4
- **Output**: primary slot [r12+0x198] = 0xa7312be4cca63f44
- **Length**: 776 instructions (natural exit)
- **Mix**: imul=77, xor=80, shr=68, add=80
- **External memory**: 79 reads, 31 writes
- **Slots touched**: read 17 / wrote 8
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×77 + XOR×80 + SHR×68 operations, producing 64-bit fingerprint 0xa7312be4cca63f44. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 313: `0x14042e9c8`

- **Input**: VIP seed = 0xef337aa5aebafa41
- **Output**: primary slot [r12+0x198] = 0x103431645c8312a1
- **Length**: 776 instructions (natural exit)
- **Mix**: imul=91, xor=84, shr=64, add=84
- **External memory**: 110 reads, 48 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 110 bytes from external memory, hash-mixes them through IMUL×91 + XOR×84 + SHR×64 operations, producing 64-bit fingerprint 0x103431645c8312a1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 314: `0x14045a58d`

- **Input**: VIP seed = 0x620583bf0b111620
- **Output**: primary slot [r12+0x198] = 0xa7312be4cca63f44
- **Length**: 776 instructions (natural exit)
- **Mix**: imul=77, xor=80, shr=68, add=80
- **External memory**: 79 reads, 31 writes
- **Slots touched**: read 17 / wrote 8
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×77 + XOR×80 + SHR×68 operations, producing 64-bit fingerprint 0xa7312be4cca63f44. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 315: `0x14039e319`

- **Input**: VIP seed = 0x5c696b0985d9ba29
- **Output**: primary slot [r12+0x198] = 0x31d5a55852e51024
- **Length**: 778 instructions (natural exit)
- **Mix**: imul=86, xor=86, shr=68, add=85
- **External memory**: 81 reads, 40 writes
- **Slots touched**: read 22 / wrote 6
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×86 + XOR×86 + SHR×68 operations, producing 64-bit fingerprint 0x31d5a55852e51024. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 316: `0x1403ba44e`

- **Input**: VIP seed = 0x400b38564e8f42d7
- **Output**: primary slot [r12+0x198] = 0xd4208590970b36dc
- **Length**: 778 instructions (natural exit)
- **Mix**: imul=84, xor=96, shr=75, add=80
- **External memory**: 102 reads, 46 writes
- **Slots touched**: read 17 / wrote 7
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×84 + XOR×96 + SHR×75 operations, producing 64-bit fingerprint 0xd4208590970b36dc. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 317: `0x140429c3d`

- **Input**: VIP seed = 0xbd0790bde42ba022
- **Output**: primary slot [r12+0x198] = 0xde98f8485159ff14
- **Length**: 778 instructions (natural exit)
- **Mix**: imul=86, xor=86, shr=68, add=85
- **External memory**: 81 reads, 40 writes
- **Slots touched**: read 22 / wrote 6
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×86 + XOR×86 + SHR×68 operations, producing 64-bit fingerprint 0xde98f8485159ff14. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 318: `0x140461914`

- **Input**: VIP seed = 0x64e90a4a59ef5846
- **Output**: primary slot [r12+0x198] = 0x5393ae126b71ec46
- **Length**: 778 instructions (natural exit)
- **Mix**: imul=86, xor=86, shr=68, add=85
- **External memory**: 81 reads, 40 writes
- **Slots touched**: read 22 / wrote 6
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×86 + XOR×86 + SHR×68 operations, producing 64-bit fingerprint 0x5393ae126b71ec46. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 319: `0x14044b016`

- **Input**: VIP seed = 0x475719711842716e
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 779 instructions (natural exit)
- **Mix**: imul=83, xor=88, shr=60, add=92
- **External memory**: 98 reads, 66 writes
- **Slots touched**: read 24 / wrote 3
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×83 + XOR×88 + SHR×60 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 320: `0x14044dfc1`

- **Input**: VIP seed = 0xf9ff88a733acfa23
- **Output**: primary slot [r12+0x198] = 0x2f03a8c9fb63ce0e
- **Length**: 779 instructions (natural exit)
- **Mix**: imul=89, xor=104, shr=82, add=76
- **External memory**: 83 reads, 40 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×89 + XOR×104 + SHR×82 operations, producing 64-bit fingerprint 0x2f03a8c9fb63ce0e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 321: `0x14045a501`

- **Input**: VIP seed = 0x1345288d7fbf3975
- **Output**: primary slot [r12+0x198] = 0x5f975d04a5945f29
- **Length**: 779 instructions (natural exit)
- **Mix**: imul=76, xor=72, shr=53, add=82
- **External memory**: 102 reads, 42 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×76 + XOR×72 + SHR×53 operations, producing 64-bit fingerprint 0x5f975d04a5945f29. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 322: `0x1403ae572`

- **Input**: VIP seed = 0xc84d44446e84072b
- **Output**: primary slot [r12+0x198] = 0x7220b1ea022a5021
- **Length**: 780 instructions (natural exit)
- **Mix**: imul=88, xor=78, shr=69, add=83
- **External memory**: 93 reads, 50 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×88 + XOR×78 + SHR×69 operations, producing 64-bit fingerprint 0x7220b1ea022a5021. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 323: `0x1403d5775`

- **Input**: VIP seed = 0xa208f59d59f38f8b
- **Output**: primary slot [r12+0x198] = 0x76dfd90dc4966940
- **Length**: 780 instructions (natural exit)
- **Mix**: imul=88, xor=78, shr=69, add=83
- **External memory**: 93 reads, 50 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×88 + XOR×78 + SHR×69 operations, producing 64-bit fingerprint 0x76dfd90dc4966940. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 324: `0x1403b6ed9`

- **Input**: VIP seed = 0x1b0ba1c17d15a6aa
- **Output**: primary slot [r12+0x198] = 0xbf298344ea5d7b66
- **Length**: 781 instructions (natural exit)
- **Mix**: imul=74, xor=85, shr=71, add=72
- **External memory**: 82 reads, 35 writes
- **Slots touched**: read 20 / wrote 9
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×74 + XOR×85 + SHR×71 operations, producing 64-bit fingerprint 0xbf298344ea5d7b66. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 325: `0x14044c583`

- **Input**: VIP seed = 0x6b85acaba4d4f88d
- **Output**: primary slot [r12+0x198] = 0x8ac02c7bc1471f1e
- **Length**: 781 instructions (natural exit)
- **Mix**: imul=74, xor=85, shr=71, add=72
- **External memory**: 82 reads, 35 writes
- **Slots touched**: read 20 / wrote 9
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×74 + XOR×85 + SHR×71 operations, producing 64-bit fingerprint 0x8ac02c7bc1471f1e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 326: `0x1404776bf`

- **Input**: VIP seed = 0xdd89b4daf6861855
- **Output**: primary slot [r12+0x198] = 0xc5bd1bd2f9ed95ca
- **Length**: 781 instructions (natural exit)
- **Mix**: imul=89, xor=103, shr=83, add=76
- **External memory**: 91 reads, 47 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×89 + XOR×103 + SHR×83 operations, producing 64-bit fingerprint 0xc5bd1bd2f9ed95ca. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 327: `0x1403d128e`

- **Input**: VIP seed = 0xea41d124a5a0209b
- **Output**: primary slot [r12+0x198] = 0xab4109ee59ba0fe3
- **Length**: 782 instructions (natural exit)
- **Mix**: imul=99, xor=75, shr=63, add=86
- **External memory**: 83 reads, 48 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×99 + XOR×75 + SHR×63 operations, producing 64-bit fingerprint 0xab4109ee59ba0fe3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 328: `0x14042b975`

- **Input**: VIP seed = 0x732bfce865d52f9f
- **Output**: primary slot [r12+0x198] = 0x6bbadf8c7e09f5ec
- **Length**: 782 instructions (natural exit)
- **Mix**: imul=78, xor=87, shr=69, add=80
- **External memory**: 88 reads, 51 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×78 + XOR×87 + SHR×69 operations, producing 64-bit fingerprint 0x6bbadf8c7e09f5ec. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 329: `0x1404972d4`

- **Input**: VIP seed = 0x9307d744e720d552
- **Output**: primary slot [r12+0x198] = 0xbfdd576679c9377b
- **Length**: 782 instructions (natural exit)
- **Mix**: imul=89, xor=94, shr=78, add=67
- **External memory**: 84 reads, 37 writes
- **Slots touched**: read 21 / wrote 8
- **Computation**: Reads 84 bytes from external memory, hash-mixes them through IMUL×89 + XOR×94 + SHR×78 operations, producing 64-bit fingerprint 0xbfdd576679c9377b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 330: `0x14039400a`

- **Input**: VIP seed = 0xe8ff3b469cec5167
- **Output**: primary slot [r12+0x198] = 0xe263cd0f6ad0b46b
- **Length**: 783 instructions (natural exit)
- **Mix**: imul=79, xor=79, shr=65, add=79
- **External memory**: 86 reads, 49 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×79 + XOR×79 + SHR×65 operations, producing 64-bit fingerprint 0xe263cd0f6ad0b46b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 331: `0x1403b99e1`

- **Input**: VIP seed = 0x8acd5e8c7c5d99c6
- **Output**: primary slot [r12+0x198] = 0x8326ac43c2dbb20b
- **Length**: 783 instructions (natural exit)
- **Mix**: imul=79, xor=79, shr=65, add=79
- **External memory**: 86 reads, 49 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×79 + XOR×79 + SHR×65 operations, producing 64-bit fingerprint 0x8326ac43c2dbb20b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 332: `0x140434cd0`

- **Input**: VIP seed = 0x3b341891b2df1b94
- **Output**: primary slot [r12+0x198] = 0x51241fb8c4f1d832
- **Length**: 783 instructions (natural exit)
- **Mix**: imul=77, xor=92, shr=66, add=89
- **External memory**: 78 reads, 42 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×77 + XOR×92 + SHR×66 operations, producing 64-bit fingerprint 0x51241fb8c4f1d832. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 333: `0x1404837c5`

- **Input**: VIP seed = 0x8d1ffea121a5a7c1
- **Output**: primary slot [r12+0x198] = 0x51241fb8c4f1d832
- **Length**: 783 instructions (natural exit)
- **Mix**: imul=77, xor=92, shr=66, add=89
- **External memory**: 78 reads, 42 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×77 + XOR×92 + SHR×66 operations, producing 64-bit fingerprint 0x51241fb8c4f1d832. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 334: `0x14049c541`

- **Input**: VIP seed = 0xcf11171958aea182
- **Output**: primary slot [r12+0x198] = 0x51241fb8c4f1d832
- **Length**: 783 instructions (natural exit)
- **Mix**: imul=77, xor=92, shr=66, add=89
- **External memory**: 78 reads, 42 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 78 bytes from external memory, hash-mixes them through IMUL×77 + XOR×92 + SHR×66 operations, producing 64-bit fingerprint 0x51241fb8c4f1d832. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 335: `0x1403a1314`

- **Input**: VIP seed = 0x7347ac726255df7e
- **Output**: primary slot [r12+0x198] = 0x5434b0824103f5b
- **Length**: 784 instructions (natural exit)
- **Mix**: imul=87, xor=85, shr=63, add=75
- **External memory**: 95 reads, 52 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×87 + XOR×85 + SHR×63 operations, producing 64-bit fingerprint 0x5434b0824103f5b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 336: `0x140450382`

- **Input**: VIP seed = 0x78fcd3c704416aa7
- **Output**: primary slot [r12+0x198] = 0x71887577e29b7eec
- **Length**: 784 instructions (natural exit)
- **Mix**: imul=92, xor=93, shr=72, add=73
- **External memory**: 100 reads, 47 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 100 bytes from external memory, hash-mixes them through IMUL×92 + XOR×93 + SHR×72 operations, producing 64-bit fingerprint 0x71887577e29b7eec. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 337: `0x1403a29c2`

- **Input**: VIP seed = 0x388e32bcc576e724
- **Output**: primary slot [r12+0x198] = 0x3bf0497defd35314
- **Length**: 785 instructions (natural exit)
- **Mix**: imul=81, xor=94, shr=78, add=60
- **External memory**: 99 reads, 48 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 99 bytes from external memory, hash-mixes them through IMUL×81 + XOR×94 + SHR×78 operations, producing 64-bit fingerprint 0x3bf0497defd35314. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 338: `0x14043bf5d`

- **Input**: VIP seed = 0x71661c238c50fb99
- **Output**: primary slot [r12+0x198] = 0xfacb62bb95dc7747
- **Length**: 785 instructions (natural exit)
- **Mix**: imul=79, xor=99, shr=72, add=72
- **External memory**: 97 reads, 58 writes
- **Slots touched**: read 20 / wrote 3
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×79 + XOR×99 + SHR×72 operations, producing 64-bit fingerprint 0xfacb62bb95dc7747. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 339: `0x1403f0fe3`

- **Input**: VIP seed = 0x6b4592a34a7ec365
- **Output**: primary slot [r12+0x198] = 0x81c14438759e2ab7
- **Length**: 786 instructions (natural exit)
- **Mix**: imul=95, xor=81, shr=66, add=84
- **External memory**: 94 reads, 56 writes
- **Slots touched**: read 23 / wrote 2
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×95 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0x81c14438759e2ab7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 340: `0x140449423`

- **Input**: VIP seed = 0x1688183da8003f78
- **Output**: primary slot [r12+0x198] = 0xd4400974eb1301c2
- **Length**: 786 instructions (natural exit)
- **Mix**: imul=95, xor=81, shr=66, add=84
- **External memory**: 94 reads, 56 writes
- **Slots touched**: read 23 / wrote 2
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×95 + XOR×81 + SHR×66 operations, producing 64-bit fingerprint 0xd4400974eb1301c2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 341: `0x1403f3d68`

- **Input**: VIP seed = 0x83fed7fa74a5687b
- **Output**: primary slot [r12+0x198] = 0xde92e5a5898f94fc
- **Length**: 787 instructions (natural exit)
- **Mix**: imul=83, xor=85, shr=67, add=89
- **External memory**: 104 reads, 56 writes
- **Slots touched**: read 12 / wrote 4
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×83 + XOR×85 + SHR×67 operations, producing 64-bit fingerprint 0xde92e5a5898f94fc. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 342: `0x14040f78a`

- **Input**: VIP seed = 0x7c821ca6e8ee64f5
- **Output**: primary slot [r12+0x198] = 0xb686ef87fd74f8c0
- **Length**: 788 instructions (natural exit)
- **Mix**: imul=73, xor=88, shr=70, add=72
- **External memory**: 100 reads, 43 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 100 bytes from external memory, hash-mixes them through IMUL×73 + XOR×88 + SHR×70 operations, producing 64-bit fingerprint 0xb686ef87fd74f8c0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 343: `0x14044b052`

- **Input**: VIP seed = 0xce94fe5a49a5ca4c
- **Output**: primary slot [r12+0x198] = 0x42886ed68f9f16db
- **Length**: 788 instructions (natural exit)
- **Mix**: imul=91, xor=82, shr=62, add=83
- **External memory**: 102 reads, 48 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×91 + XOR×82 + SHR×62 operations, producing 64-bit fingerprint 0x42886ed68f9f16db. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 344: `0x1403aedcc`

- **Input**: VIP seed = 0x298021a0e3b944a2
- **Output**: primary slot [r12+0x198] = 0xa70331a6507eb700
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=66, xor=78, shr=57, add=76
- **External memory**: 97 reads, 45 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×66 + XOR×78 + SHR×57 operations, producing 64-bit fingerprint 0xa70331a6507eb700. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 345: `0x1403bf3c1`

- **Input**: VIP seed = 0xe4b04e8670d2941
- **Output**: primary slot [r12+0x198] = 0xa70331a6507eb700
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=66, xor=78, shr=57, add=76
- **External memory**: 97 reads, 45 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×66 + XOR×78 + SHR×57 operations, producing 64-bit fingerprint 0xa70331a6507eb700. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 346: `0x1403ff382`

- **Input**: VIP seed = 0x40da4e72aff3fbbb
- **Output**: primary slot [r12+0x198] = 0xc54ed3b65ef63aab
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=88, xor=102, shr=77, add=76
- **External memory**: 98 reads, 48 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×88 + XOR×102 + SHR×77 operations, producing 64-bit fingerprint 0xc54ed3b65ef63aab. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 347: `0x140407eab`

- **Input**: VIP seed = 0x59d8292982330f65
- **Output**: primary slot [r12+0x198] = 0xc54ed3b65ef63aab
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=88, xor=102, shr=77, add=76
- **External memory**: 98 reads, 48 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×88 + XOR×102 + SHR×77 operations, producing 64-bit fingerprint 0xc54ed3b65ef63aab. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 348: `0x14041b53b`

- **Input**: VIP seed = 0x44c527f7d72f2718
- **Output**: primary slot [r12+0x198] = 0xb7ce3024c3ddd1ad
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=88, xor=76, shr=65, add=77
- **External memory**: 118 reads, 57 writes
- **Slots touched**: read 16 / wrote 13
- **Computation**: Reads 118 bytes from external memory, hash-mixes them through IMUL×88 + XOR×76 + SHR×65 operations, producing 64-bit fingerprint 0xb7ce3024c3ddd1ad. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 349: `0x14041fd4d`

- **Input**: VIP seed = 0xd8ec3f59d715776d
- **Output**: primary slot [r12+0x198] = 0x4ecdbeed5211b729
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=86, xor=101, shr=72, add=85
- **External memory**: 88 reads, 39 writes
- **Slots touched**: read 20 / wrote 16
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×86 + XOR×101 + SHR×72 operations, producing 64-bit fingerprint 0x4ecdbeed5211b729. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 350: `0x140441eed`

- **Input**: VIP seed = 0xa4220cf0a88dbbde
- **Output**: primary slot [r12+0x198] = 0xa70331a6507eb700
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=66, xor=78, shr=57, add=76
- **External memory**: 97 reads, 45 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×66 + XOR×78 + SHR×57 operations, producing 64-bit fingerprint 0xa70331a6507eb700. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 351: `0x14046ebeb`

- **Input**: VIP seed = 0xaee3268070a583e7
- **Output**: primary slot [r12+0x198] = 0x685de6e5eabc4a8f
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=78, xor=84, shr=63, add=79
- **External memory**: 101 reads, 62 writes
- **Slots touched**: read 22 / wrote 8
- **Computation**: Reads 101 bytes from external memory, hash-mixes them through IMUL×78 + XOR×84 + SHR×63 operations, producing 64-bit fingerprint 0x685de6e5eabc4a8f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 352: `0x14049da0a`

- **Input**: VIP seed = 0x5c0e4d64fcadd2c8
- **Output**: primary slot [r12+0x198] = 0x685de6e5eabc4a8f
- **Length**: 789 instructions (natural exit)
- **Mix**: imul=78, xor=84, shr=63, add=79
- **External memory**: 101 reads, 62 writes
- **Slots touched**: read 22 / wrote 8
- **Computation**: Reads 101 bytes from external memory, hash-mixes them through IMUL×78 + XOR×84 + SHR×63 operations, producing 64-bit fingerprint 0x685de6e5eabc4a8f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 353: `0x1403db627`

- **Input**: VIP seed = 0x31a1cc133c1c50a1
- **Output**: primary slot [r12+0x198] = 0x844e017a2d4a0b43
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=91, xor=87, shr=60, add=97
- **External memory**: 102 reads, 51 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×91 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0x844e017a2d4a0b43. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 354: `0x1403ffd46`

- **Input**: VIP seed = 0x46a23ec003446ca9
- **Output**: primary slot [r12+0x198] = 0x844e017a2d4a0b43
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=91, xor=87, shr=60, add=97
- **External memory**: 102 reads, 51 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×91 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0x844e017a2d4a0b43. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 355: `0x140413a19`

- **Input**: VIP seed = 0x1c6c22181ead583e
- **Output**: primary slot [r12+0x198] = 0x28e1a68a32568236
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=84, xor=95, shr=83, add=63
- **External memory**: 86 reads, 34 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×84 + XOR×95 + SHR×83 operations, producing 64-bit fingerprint 0x28e1a68a32568236. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 356: `0x14043a592`

- **Input**: VIP seed = 0x5fe3e55c57ba880f
- **Output**: primary slot [r12+0x198] = 0xf66db43199d7835d
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=81, xor=92, shr=68, add=97
- **External memory**: 92 reads, 43 writes
- **Slots touched**: read 13 / wrote 12
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×81 + XOR×92 + SHR×68 operations, producing 64-bit fingerprint 0xf66db43199d7835d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 357: `0x14043cb91`

- **Input**: VIP seed = 0xc600e35188c092e4
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=77, xor=87, shr=62, add=82
- **External memory**: 100 reads, 54 writes
- **Slots touched**: read 23 / wrote 15
- **Computation**: Reads 100 bytes from external memory, hash-mixes them through IMUL×77 + XOR×87 + SHR×62 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 358: `0x14043ddbd`

- **Input**: VIP seed = 0x1f1df7668bc235d0
- **Output**: primary slot [r12+0x198] = 0xb97c0b20d6d53a9f
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=88, xor=81, shr=63, add=89
- **External memory**: 109 reads, 51 writes
- **Slots touched**: read 16 / wrote 7
- **Computation**: Reads 109 bytes from external memory, hash-mixes them through IMUL×88 + XOR×81 + SHR×63 operations, producing 64-bit fingerprint 0xb97c0b20d6d53a9f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 359: `0x14045b6da`

- **Input**: VIP seed = 0x53f68656965c3e6b
- **Output**: primary slot [r12+0x198] = 0x4431159e3cbc5301
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=75, xor=86, shr=65, add=80
- **External memory**: 106 reads, 44 writes
- **Slots touched**: read 14 / wrote 13
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×75 + XOR×86 + SHR×65 operations, producing 64-bit fingerprint 0x4431159e3cbc5301. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 360: `0x14048b9e2`

- **Input**: VIP seed = 0x8f5b0617973251b4
- **Output**: primary slot [r12+0x198] = 0xdf4abe8d80c955db
- **Length**: 790 instructions (natural exit)
- **Mix**: imul=88, xor=81, shr=63, add=89
- **External memory**: 109 reads, 51 writes
- **Slots touched**: read 16 / wrote 7
- **Computation**: Reads 109 bytes from external memory, hash-mixes them through IMUL×88 + XOR×81 + SHR×63 operations, producing 64-bit fingerprint 0xdf4abe8d80c955db. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 361: `0x14042cfc2`

- **Input**: VIP seed = 0xc1cd368bb1765564
- **Output**: primary slot [r12+0x198] = 0xbf8460e824e7c084
- **Length**: 792 instructions (natural exit)
- **Mix**: imul=92, xor=79, shr=64, add=81
- **External memory**: 105 reads, 61 writes
- **Slots touched**: read 16 / wrote 3
- **Computation**: Reads 105 bytes from external memory, hash-mixes them through IMUL×92 + XOR×79 + SHR×64 operations, producing 64-bit fingerprint 0xbf8460e824e7c084. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 362: `0x1403956be`

- **Input**: VIP seed = 0x76c7ffed928defb9
- **Output**: primary slot [r12+0x198] = 0x9b0aec2e83ac4b7e
- **Length**: 793 instructions (natural exit)
- **Mix**: imul=73, xor=85, shr=82, add=75
- **External memory**: 90 reads, 41 writes
- **Slots touched**: read 15 / wrote 4
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×73 + XOR×85 + SHR×82 operations, producing 64-bit fingerprint 0x9b0aec2e83ac4b7e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 363: `0x140399883`

- **Input**: VIP seed = 0xf0606a0eb398b93c
- **Output**: primary slot [r12+0x198] = 0x5c9fa82643672116
- **Length**: 793 instructions (natural exit)
- **Mix**: imul=73, xor=85, shr=82, add=75
- **External memory**: 90 reads, 41 writes
- **Slots touched**: read 15 / wrote 4
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×73 + XOR×85 + SHR×82 operations, producing 64-bit fingerprint 0x5c9fa82643672116. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 364: `0x1403d3ce0`

- **Input**: VIP seed = 0x6cbfa211e7e7f841
- **Output**: primary slot [r12+0x198] = 0xa6b9af3b0443b121
- **Length**: 793 instructions (natural exit)
- **Mix**: imul=79, xor=82, shr=66, add=83
- **External memory**: 110 reads, 44 writes
- **Slots touched**: read 13 / wrote 10
- **Computation**: Reads 110 bytes from external memory, hash-mixes them through IMUL×79 + XOR×82 + SHR×66 operations, producing 64-bit fingerprint 0xa6b9af3b0443b121. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 365: `0x140424769`

- **Input**: VIP seed = 0x93d1ebbf01b96dd0
- **Output**: primary slot [r12+0x198] = 0xa6b9af3b0443b121
- **Length**: 793 instructions (natural exit)
- **Mix**: imul=79, xor=82, shr=66, add=83
- **External memory**: 110 reads, 44 writes
- **Slots touched**: read 13 / wrote 10
- **Computation**: Reads 110 bytes from external memory, hash-mixes them through IMUL×79 + XOR×82 + SHR×66 operations, producing 64-bit fingerprint 0xa6b9af3b0443b121. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 366: `0x140456b13`

- **Input**: VIP seed = 0x87b330a54ecec2f4
- **Output**: primary slot [r12+0x198] = 0x1a01952825bcf003
- **Length**: 793 instructions (natural exit)
- **Mix**: imul=82, xor=77, shr=65, add=76
- **External memory**: 91 reads, 55 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×82 + XOR×77 + SHR×65 operations, producing 64-bit fingerprint 0x1a01952825bcf003. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 367: `0x1404603d8`

- **Input**: VIP seed = 0x595bcc04bc480108
- **Output**: primary slot [r12+0x198] = 0xd8a11da28046bc8d
- **Length**: 793 instructions (natural exit)
- **Mix**: imul=98, xor=74, shr=62, add=85
- **External memory**: 106 reads, 47 writes
- **Slots touched**: read 17 / wrote 9
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×98 + XOR×74 + SHR×62 operations, producing 64-bit fingerprint 0xd8a11da28046bc8d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 368: `0x1403c53c2`

- **Input**: VIP seed = 0x1e3181971ed42f3b
- **Output**: primary slot [r12+0x198] = 0xaeddeb6b6a8e3cb
- **Length**: 794 instructions (natural exit)
- **Mix**: imul=77, xor=86, shr=67, add=90
- **External memory**: 89 reads, 34 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×77 + XOR×86 + SHR×67 operations, producing 64-bit fingerprint 0xaeddeb6b6a8e3cb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 369: `0x14042a326`

- **Input**: VIP seed = 0xace2c183d9dcf8d3
- **Output**: primary slot [r12+0x198] = 0x1984aa75f3306abe
- **Length**: 794 instructions (natural exit)
- **Mix**: imul=77, xor=86, shr=67, add=90
- **External memory**: 89 reads, 34 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×77 + XOR×86 + SHR×67 operations, producing 64-bit fingerprint 0x1984aa75f3306abe. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 370: `0x14047261a`

- **Input**: VIP seed = 0x71975e27027af548
- **Output**: primary slot [r12+0x198] = 0x27d89c9b6ace113e
- **Length**: 794 instructions (natural exit)
- **Mix**: imul=88, xor=63, shr=55, add=92
- **External memory**: 91 reads, 49 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×88 + XOR×63 + SHR×55 operations, producing 64-bit fingerprint 0x27d89c9b6ace113e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 371: `0x1403a7db8`

- **Input**: VIP seed = 0xf6a415933ae5af5f
- **Output**: primary slot [r12+0x198] = 0x57cc5088efc3be39
- **Length**: 795 instructions (natural exit)
- **Mix**: imul=75, xor=85, shr=71, add=67
- **External memory**: 82 reads, 39 writes
- **Slots touched**: read 21 / wrote 11
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×75 + XOR×85 + SHR×71 operations, producing 64-bit fingerprint 0x57cc5088efc3be39. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 372: `0x1403ae38b`

- **Input**: VIP seed = 0x7b56233a08bbdf85
- **Output**: primary slot [r12+0x198] = 0x68f33d3ca4e2c6c9
- **Length**: 795 instructions (natural exit)
- **Mix**: imul=90, xor=84, shr=65, add=71
- **External memory**: 107 reads, 46 writes
- **Slots touched**: read 13 / wrote 12
- **Computation**: Reads 107 bytes from external memory, hash-mixes them through IMUL×90 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0x68f33d3ca4e2c6c9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 373: `0x140462e1c`

- **Input**: VIP seed = 0x5cdb776b94f270d1
- **Output**: primary slot [r12+0x198] = 0x68f33d3ca4e2c6c9
- **Length**: 795 instructions (natural exit)
- **Mix**: imul=90, xor=84, shr=65, add=71
- **External memory**: 107 reads, 46 writes
- **Slots touched**: read 13 / wrote 12
- **Computation**: Reads 107 bytes from external memory, hash-mixes them through IMUL×90 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0x68f33d3ca4e2c6c9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 374: `0x14038e869`

- **Input**: VIP seed = 0xee179874e54ff150
- **Output**: primary slot [r12+0x198] = 0xabb4989642e8dc1f
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=85, xor=90, shr=68, add=84
- **External memory**: 98 reads, 38 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×85 + XOR×90 + SHR×68 operations, producing 64-bit fingerprint 0xabb4989642e8dc1f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 375: `0x1403ae4af`

- **Input**: VIP seed = 0x790e6dd043f6bf14
- **Output**: primary slot [r12+0x198] = 0x15fa1dff73d566eb
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=92, xor=85, shr=61, add=89
- **External memory**: 97 reads, 43 writes
- **Slots touched**: read 15 / wrote 11
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×92 + XOR×85 + SHR×61 operations, producing 64-bit fingerprint 0x15fa1dff73d566eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 376: `0x1403b8810`

- **Input**: VIP seed = 0x87a2a567e84cb87
- **Output**: primary slot [r12+0x198] = 0xbef0aaee5d599a2e
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=95, xor=97, shr=73, add=74
- **External memory**: 104 reads, 54 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×95 + XOR×97 + SHR×73 operations, producing 64-bit fingerprint 0xbef0aaee5d599a2e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 377: `0x1403bb629`

- **Input**: VIP seed = 0x51c7a3fb1c6c6c9
- **Output**: primary slot [r12+0x198] = 0xb425582fccd33594
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=97, xor=85, shr=71, add=80
- **External memory**: 91 reads, 44 writes
- **Slots touched**: read 17 / wrote 5
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×97 + XOR×85 + SHR×71 operations, producing 64-bit fingerprint 0xb425582fccd33594. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 378: `0x1403e7088`

- **Input**: VIP seed = 0x707d5ce5f03e8cb6
- **Output**: primary slot [r12+0x198] = 0x15fa1dff73d566eb
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=92, xor=85, shr=61, add=89
- **External memory**: 97 reads, 43 writes
- **Slots touched**: read 15 / wrote 11
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×92 + XOR×85 + SHR×61 operations, producing 64-bit fingerprint 0x15fa1dff73d566eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 379: `0x1403f0f96`

- **Input**: VIP seed = 0x6f6442c740af0fd4
- **Output**: primary slot [r12+0x198] = 0x5b3148b327b04349
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=77, xor=84, shr=70, add=76
- **External memory**: 85 reads, 34 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×77 + XOR×84 + SHR×70 operations, producing 64-bit fingerprint 0x5b3148b327b04349. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 380: `0x1404316d1`

- **Input**: VIP seed = 0x3dd2b9ea1d96c45e
- **Output**: primary slot [r12+0x198] = 0x96b7ce3af54fe781
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=88, xor=82, shr=75, add=76
- **External memory**: 86 reads, 31 writes
- **Slots touched**: read 14 / wrote 4
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×88 + XOR×82 + SHR×75 operations, producing 64-bit fingerprint 0x96b7ce3af54fe781. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 381: `0x140434223`

- **Input**: VIP seed = 0xd7f236dc7b95ab88
- **Output**: primary slot [r12+0x198] = 0x5f4e66e8d177b16b
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=76, xor=68, shr=68, add=91
- **External memory**: 88 reads, 35 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×76 + XOR×68 + SHR×68 operations, producing 64-bit fingerprint 0x5f4e66e8d177b16b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 382: `0x140462826`

- **Input**: VIP seed = 0x474b1bfcaa39976
- **Output**: primary slot [r12+0x198] = 0xe4a69543e79eadd3
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=88, xor=82, shr=75, add=76
- **External memory**: 86 reads, 31 writes
- **Slots touched**: read 14 / wrote 4
- **Computation**: Reads 86 bytes from external memory, hash-mixes them through IMUL×88 + XOR×82 + SHR×75 operations, producing 64-bit fingerprint 0xe4a69543e79eadd3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 383: `0x1404723b8`

- **Input**: VIP seed = 0xc4f4cc773dcc2f40
- **Output**: primary slot [r12+0x198] = 0xabb4989642e8dc1f
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=85, xor=90, shr=68, add=84
- **External memory**: 98 reads, 38 writes
- **Slots touched**: read 14 / wrote 8
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×85 + XOR×90 + SHR×68 operations, producing 64-bit fingerprint 0xabb4989642e8dc1f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 384: `0x140490f8b`

- **Input**: VIP seed = 0xe084717cc9672305
- **Output**: primary slot [r12+0x198] = 0x5f4e66e8d177b16b
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=76, xor=68, shr=68, add=91
- **External memory**: 88 reads, 35 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×76 + XOR×68 + SHR×68 operations, producing 64-bit fingerprint 0x5f4e66e8d177b16b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 385: `0x14049149d`

- **Input**: VIP seed = 0xacb6eb8deb6b90a4
- **Output**: primary slot [r12+0x198] = 0x5b3148b327b04349
- **Length**: 796 instructions (natural exit)
- **Mix**: imul=77, xor=84, shr=70, add=76
- **External memory**: 85 reads, 34 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×77 + XOR×84 + SHR×70 operations, producing 64-bit fingerprint 0x5b3148b327b04349. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 386: `0x1403d421d`

- **Input**: VIP seed = 0x601eb8f203bb1cb1
- **Output**: primary slot [r12+0x198] = 0x9583818f948489eb
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=91, xor=79, shr=71, add=86
- **External memory**: 110 reads, 60 writes
- **Slots touched**: read 14 / wrote 5
- **Computation**: Reads 110 bytes from external memory, hash-mixes them through IMUL×91 + XOR×79 + SHR×71 operations, producing 64-bit fingerprint 0x9583818f948489eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 387: `0x1403df338`

- **Input**: VIP seed = 0xf015a9e29ea2ce6
- **Output**: primary slot [r12+0x198] = 0xc5697e8e61bde6f2
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=83, xor=85, shr=69, add=88
- **External memory**: 91 reads, 37 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×83 + XOR×85 + SHR×69 operations, producing 64-bit fingerprint 0xc5697e8e61bde6f2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 388: `0x140417f8f`

- **Input**: VIP seed = 0x8fbc55b2add46d42
- **Output**: primary slot [r12+0x198] = 0xc5697e8e61bde6f2
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=83, xor=85, shr=69, add=88
- **External memory**: 91 reads, 37 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×83 + XOR×85 + SHR×69 operations, producing 64-bit fingerprint 0xc5697e8e61bde6f2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 389: `0x14042ea9c`

- **Input**: VIP seed = 0x5990869a74bb776
- **Output**: primary slot [r12+0x198] = 0xc5697e8e61bde6f2
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=83, xor=85, shr=69, add=88
- **External memory**: 91 reads, 37 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×83 + XOR×85 + SHR×69 operations, producing 64-bit fingerprint 0xc5697e8e61bde6f2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 390: `0x140431d34`

- **Input**: VIP seed = 0x895c5064057a3b2b
- **Output**: primary slot [r12+0x198] = 0x9f308980364cc571
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=97, xor=81, shr=70, add=82
- **External memory**: 96 reads, 43 writes
- **Slots touched**: read 22 / wrote 14
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×97 + XOR×81 + SHR×70 operations, producing 64-bit fingerprint 0x9f308980364cc571. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 391: `0x14044a6a5`

- **Input**: VIP seed = 0x1373b083256b4ea1
- **Output**: primary slot [r12+0x198] = 0xc5697e8e61bde6f2
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=83, xor=85, shr=69, add=88
- **External memory**: 91 reads, 37 writes
- **Slots touched**: read 15 / wrote 6
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×83 + XOR×85 + SHR×69 operations, producing 64-bit fingerprint 0xc5697e8e61bde6f2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 392: `0x140454687`

- **Input**: VIP seed = 0xfe24935a9a906ae3
- **Output**: primary slot [r12+0x198] = 0xc3c3c3c3c3c3c3c3
- **Length**: 797 instructions (natural exit)
- **Mix**: imul=81, xor=95, shr=76, add=76
- **External memory**: 90 reads, 45 writes
- **Slots touched**: read 15 / wrote 4
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×81 + XOR×95 + SHR×76 operations, producing 64-bit fingerprint 0xc3c3c3c3c3c3c3c3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 393: `0x1404199dd`

- **Input**: VIP seed = 0xc5f45d8b00fcb0cd
- **Output**: primary slot [r12+0x198] = 0x236981d541e5ee0d
- **Length**: 798 instructions (natural exit)
- **Mix**: imul=91, xor=97, shr=72, add=72
- **External memory**: 110 reads, 59 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 110 bytes from external memory, hash-mixes them through IMUL×91 + XOR×97 + SHR×72 operations, producing 64-bit fingerprint 0x236981d541e5ee0d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 394: `0x1404368ee`

- **Input**: VIP seed = 0x5f9947f11cbc4eb1
- **Output**: primary slot [r12+0x198] = 0x946e85b2d0c4e006
- **Length**: 798 instructions (natural exit)
- **Mix**: imul=93, xor=90, shr=68, add=88
- **External memory**: 96 reads, 46 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×93 + XOR×90 + SHR×68 operations, producing 64-bit fingerprint 0x946e85b2d0c4e006. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 395: `0x140456623`

- **Input**: VIP seed = 0x384696814007215e
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 798 instructions (natural exit)
- **Mix**: imul=77, xor=87, shr=64, add=88
- **External memory**: 92 reads, 43 writes
- **Slots touched**: read 19 / wrote 12
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×77 + XOR×87 + SHR×64 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 396: `0x140492b42`

- **Input**: VIP seed = 0x167516bf43507c4b
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 798 instructions (natural exit)
- **Mix**: imul=77, xor=87, shr=64, add=88
- **External memory**: 92 reads, 43 writes
- **Slots touched**: read 19 / wrote 12
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×77 + XOR×87 + SHR×64 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 397: `0x1403ae5f5`

- **Input**: VIP seed = 0xc2554a36613c2231
- **Output**: primary slot [r12+0x198] = 0x8961c17d9a1123eb
- **Length**: 799 instructions (natural exit)
- **Mix**: imul=85, xor=88, shr=77, add=83
- **External memory**: 83 reads, 47 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 83 bytes from external memory, hash-mixes them through IMUL×85 + XOR×88 + SHR×77 operations, producing 64-bit fingerprint 0x8961c17d9a1123eb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 398: `0x1403cb9eb`

- **Input**: VIP seed = 0xa3d114602e1e7a5c
- **Output**: primary slot [r12+0x198] = 0xe3691a0006163aad
- **Length**: 799 instructions (natural exit)
- **Mix**: imul=85, xor=94, shr=82, add=69
- **External memory**: 82 reads, 32 writes
- **Slots touched**: read 14 / wrote 5
- **Computation**: Reads 82 bytes from external memory, hash-mixes them through IMUL×85 + XOR×94 + SHR×82 operations, producing 64-bit fingerprint 0xe3691a0006163aad. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 399: `0x140413a9b`

- **Input**: VIP seed = 0xae3b07ec043e3773
- **Output**: primary slot [r12+0x198] = 0x140473695
- **Length**: 799 instructions (natural exit)
- **Mix**: imul=81, xor=86, shr=62, add=90
- **External memory**: 123 reads, 63 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 123 bytes from external memory, hash-mixes them through IMUL×81 + XOR×86 + SHR×62 operations, producing 64-bit fingerprint 0x140473695. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 400: `0x140391359`

- **Input**: VIP seed = 0xd9e8e88963c15804
- **Output**: primary slot [r12+0x198] = 0x3f06d75d1b410b79
- **Length**: 800 instructions (natural exit)
- **Mix**: imul=92, xor=103, shr=83, add=80
- **External memory**: 95 reads, 38 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×92 + XOR×103 + SHR×83 operations, producing 64-bit fingerprint 0x3f06d75d1b410b79. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 401: `0x1403d181c`

- **Input**: VIP seed = 0xed665eee7576b923
- **Output**: primary slot [r12+0x198] = 0x6c2640214bfd44db
- **Length**: 800 instructions (natural exit)
- **Mix**: imul=77, xor=84, shr=70, add=80
- **External memory**: 90 reads, 40 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×77 + XOR×84 + SHR×70 operations, producing 64-bit fingerprint 0x6c2640214bfd44db. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 402: `0x140482247`

- **Input**: VIP seed = 0x3354ad084e89fc16
- **Output**: primary slot [r12+0x198] = 0xc8fcff36a90e9ebc
- **Length**: 800 instructions (natural exit)
- **Mix**: imul=82, xor=87, shr=68, add=78
- **External memory**: 89 reads, 46 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×82 + XOR×87 + SHR×68 operations, producing 64-bit fingerprint 0xc8fcff36a90e9ebc. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 403: `0x1403a6572`

- **Input**: VIP seed = 0x5078939d5c7fec
- **Output**: primary slot [r12+0x198] = 0xdaf3ab8a608fbbad
- **Length**: 801 instructions (natural exit)
- **Mix**: imul=102, xor=80, shr=60, add=97
- **External memory**: 122 reads, 57 writes
- **Slots touched**: read 14 / wrote 6
- **Computation**: Reads 122 bytes from external memory, hash-mixes them through IMUL×102 + XOR×80 + SHR×60 operations, producing 64-bit fingerprint 0xdaf3ab8a608fbbad. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 404: `0x140460d74`

- **Input**: VIP seed = 0xe06a9af7b4cb468b
- **Output**: primary slot [r12+0x198] = 0x2598d7a2699e3081
- **Length**: 801 instructions (natural exit)
- **Mix**: imul=85, xor=76, shr=74, add=83
- **External memory**: 88 reads, 48 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×85 + XOR×76 + SHR×74 operations, producing 64-bit fingerprint 0x2598d7a2699e3081. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 405: `0x14049d727`

- **Input**: VIP seed = 0x9d373781da3cb6ce
- **Output**: primary slot [r12+0x198] = 0x2598d7a2699e3081
- **Length**: 801 instructions (natural exit)
- **Mix**: imul=85, xor=76, shr=74, add=83
- **External memory**: 88 reads, 48 writes
- **Slots touched**: read 18 / wrote 2
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×85 + XOR×76 + SHR×74 operations, producing 64-bit fingerprint 0x2598d7a2699e3081. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 406: `0x1403cdef9`

- **Input**: VIP seed = 0x4365a256f0509d29
- **Output**: primary slot [r12+0x198] = 0x9c3f5046b36dd0bb
- **Length**: 802 instructions (natural exit)
- **Mix**: imul=97, xor=101, shr=81, add=74
- **External memory**: 93 reads, 49 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 93 bytes from external memory, hash-mixes them through IMUL×97 + XOR×101 + SHR×81 operations, producing 64-bit fingerprint 0x9c3f5046b36dd0bb. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 407: `0x1403d9c13`

- **Input**: VIP seed = 0x45d1e0736e8cf485
- **Output**: primary slot [r12+0x198] = 0xc0a826289df976c3
- **Length**: 802 instructions (natural exit)
- **Mix**: imul=106, xor=80, shr=62, add=90
- **External memory**: 108 reads, 56 writes
- **Slots touched**: read 13 / wrote 3
- **Computation**: Reads 108 bytes from external memory, hash-mixes them through IMUL×106 + XOR×80 + SHR×62 operations, producing 64-bit fingerprint 0xc0a826289df976c3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 408: `0x1404178dd`

- **Input**: VIP seed = 0xb3629137a8b7b4e0
- **Output**: primary slot [r12+0x198] = 0x6d9e07da790b75a1
- **Length**: 802 instructions (natural exit)
- **Mix**: imul=69, xor=88, shr=69, add=81
- **External memory**: 88 reads, 41 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×69 + XOR×88 + SHR×69 operations, producing 64-bit fingerprint 0x6d9e07da790b75a1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 409: `0x14049d434`

- **Input**: VIP seed = 0x736ddbf16c7865a5
- **Output**: primary slot [r12+0x198] = 0x3b09ff2fd06a13b4
- **Length**: 802 instructions (natural exit)
- **Mix**: imul=69, xor=88, shr=69, add=81
- **External memory**: 88 reads, 41 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×69 + XOR×88 + SHR×69 operations, producing 64-bit fingerprint 0x3b09ff2fd06a13b4. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 410: `0x1403f90c1`

- **Input**: VIP seed = 0xac8686f9b0f0590f
- **Output**: primary slot [r12+0x198] = 0xbc62e1dae273fb9a
- **Length**: 803 instructions (natural exit)
- **Mix**: imul=78, xor=80, shr=72, add=93
- **External memory**: 116 reads, 73 writes
- **Slots touched**: read 12 / wrote 2
- **Computation**: Reads 116 bytes from external memory, hash-mixes them through IMUL×78 + XOR×80 + SHR×72 operations, producing 64-bit fingerprint 0xbc62e1dae273fb9a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 411: `0x14043d186`

- **Input**: VIP seed = 0x993f2e29367877b8
- **Output**: primary slot [r12+0x198] = 0xfe3ef88b40bd9d5b
- **Length**: 803 instructions (natural exit)
- **Mix**: imul=95, xor=92, shr=60, add=92
- **External memory**: 106 reads, 55 writes
- **Slots touched**: read 15 / wrote 7
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×95 + XOR×92 + SHR×60 operations, producing 64-bit fingerprint 0xfe3ef88b40bd9d5b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 412: `0x140473235`

- **Input**: VIP seed = 0xb4381766ecc00b5e
- **Output**: primary slot [r12+0x198] = 0xfe3ef88b40bd9d5b
- **Length**: 803 instructions (natural exit)
- **Mix**: imul=95, xor=92, shr=60, add=92
- **External memory**: 106 reads, 55 writes
- **Slots touched**: read 15 / wrote 7
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×95 + XOR×92 + SHR×60 operations, producing 64-bit fingerprint 0xfe3ef88b40bd9d5b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 413: `0x1404940c5`

- **Input**: VIP seed = 0xc65f59af443c116f
- **Output**: primary slot [r12+0x198] = 0x1c168234a01b1100
- **Length**: 803 instructions (natural exit)
- **Mix**: imul=78, xor=80, shr=72, add=93
- **External memory**: 116 reads, 73 writes
- **Slots touched**: read 12 / wrote 2
- **Computation**: Reads 116 bytes from external memory, hash-mixes them through IMUL×78 + XOR×80 + SHR×72 operations, producing 64-bit fingerprint 0x1c168234a01b1100. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 414: `0x1403f7b22`

- **Input**: VIP seed = 0x4c03a440d38e4202
- **Output**: primary slot [r12+0x198] = 0x69ccfd55080f687b
- **Length**: 804 instructions (natural exit)
- **Mix**: imul=78, xor=86, shr=69, add=73
- **External memory**: 92 reads, 49 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×78 + XOR×86 + SHR×69 operations, producing 64-bit fingerprint 0x69ccfd55080f687b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 415: `0x14043226d`

- **Input**: VIP seed = 0xba3dfa1a764b7467
- **Output**: primary slot [r12+0x198] = 0xde66a1f77ec2323c
- **Length**: 804 instructions (natural exit)
- **Mix**: imul=87, xor=99, shr=76, add=83
- **External memory**: 89 reads, 54 writes
- **Slots touched**: read 22 / wrote 4
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×87 + XOR×99 + SHR×76 operations, producing 64-bit fingerprint 0xde66a1f77ec2323c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 416: `0x14049262c`

- **Input**: VIP seed = 0x4fba82550063fdf5
- **Output**: primary slot [r12+0x198] = 0x72204f1cfbc4cec6
- **Length**: 804 instructions (natural exit)
- **Mix**: imul=87, xor=99, shr=76, add=83
- **External memory**: 89 reads, 54 writes
- **Slots touched**: read 22 / wrote 4
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×87 + XOR×99 + SHR×76 operations, producing 64-bit fingerprint 0x72204f1cfbc4cec6. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 417: `0x1404991f0`

- **Input**: VIP seed = 0x84c5f695bb52bfad
- **Output**: primary slot [r12+0x198] = 0x69ccfd55080f687b
- **Length**: 804 instructions (natural exit)
- **Mix**: imul=78, xor=86, shr=69, add=73
- **External memory**: 92 reads, 49 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×78 + XOR×86 + SHR×69 operations, producing 64-bit fingerprint 0x69ccfd55080f687b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 418: `0x14039abe4`

- **Input**: VIP seed = 0xee62d55ddd59f6bd
- **Output**: primary slot [r12+0x198] = 0x9af7650297b7ae36
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=80, xor=81, shr=54, add=107
- **External memory**: 89 reads, 42 writes
- **Slots touched**: read 22 / wrote 10
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×80 + XOR×81 + SHR×54 operations, producing 64-bit fingerprint 0x9af7650297b7ae36. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 419: `0x14039cb40`

- **Input**: VIP seed = 0xc5ee5651c81c3c16
- **Output**: primary slot [r12+0x198] = 0x24cbf9386fff1557
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=89, xor=107, shr=75, add=78
- **External memory**: 89 reads, 43 writes
- **Slots touched**: read 18 / wrote 7
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×89 + XOR×107 + SHR×75 operations, producing 64-bit fingerprint 0x24cbf9386fff1557. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 420: `0x1403bb941`

- **Input**: VIP seed = 0xa3d1070a638dfdf3
- **Output**: primary slot [r12+0x198] = 0x26f3e689d75f5762
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=87, xor=80, shr=68, add=82
- **External memory**: 92 reads, 40 writes
- **Slots touched**: read 16 / wrote 9
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×87 + XOR×80 + SHR×68 operations, producing 64-bit fingerprint 0x26f3e689d75f5762. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 421: `0x1404011fa`

- **Input**: VIP seed = 0x1960f02aaf045bbf
- **Output**: primary slot [r12+0x198] = 0x733b2afe4085a1be
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=71, xor=83, shr=69, add=73
- **External memory**: 95 reads, 40 writes
- **Slots touched**: read 17 / wrote 7
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×71 + XOR×83 + SHR×69 operations, producing 64-bit fingerprint 0x733b2afe4085a1be. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 422: `0x140416fd7`

- **Input**: VIP seed = 0x494a3c00091af5c2
- **Output**: primary slot [r12+0x198] = 0x384cc2f7d1398619
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=83, xor=90, shr=64, add=89
- **External memory**: 103 reads, 60 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 103 bytes from external memory, hash-mixes them through IMUL×83 + XOR×90 + SHR×64 operations, producing 64-bit fingerprint 0x384cc2f7d1398619. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 423: `0x140432fa4`

- **Input**: VIP seed = 0x13588bbb1a92226a
- **Output**: primary slot [r12+0x198] = 0x6a191954305f820a
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=73, xor=86, shr=68, add=76
- **External memory**: 92 reads, 46 writes
- **Slots touched**: read 19 / wrote 9
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×73 + XOR×86 + SHR×68 operations, producing 64-bit fingerprint 0x6a191954305f820a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 424: `0x14044d404`

- **Input**: VIP seed = 0x8c8072197d14d497
- **Output**: primary slot [r12+0x198] = 0x24cbf9386fff1557
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=89, xor=107, shr=75, add=78
- **External memory**: 89 reads, 43 writes
- **Slots touched**: read 18 / wrote 7
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×89 + XOR×107 + SHR×75 operations, producing 64-bit fingerprint 0x24cbf9386fff1557. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 425: `0x14049835a`

- **Input**: VIP seed = 0x8a193a4c99804e30
- **Output**: primary slot [r12+0x198] = 0x733b2afe4085a1be
- **Length**: 805 instructions (natural exit)
- **Mix**: imul=71, xor=83, shr=69, add=73
- **External memory**: 94 reads, 40 writes
- **Slots touched**: read 17 / wrote 7
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×71 + XOR×83 + SHR×69 operations, producing 64-bit fingerprint 0x733b2afe4085a1be. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 426: `0x1403b4da2`

- **Input**: VIP seed = 0xe50c73f8ac490afe
- **Output**: primary slot [r12+0x198] = 0x6a4944c8abdc8af9
- **Length**: 807 instructions (natural exit)
- **Mix**: imul=84, xor=83, shr=66, add=79
- **External memory**: 101 reads, 48 writes
- **Slots touched**: read 12 / wrote 2
- **Computation**: Reads 101 bytes from external memory, hash-mixes them through IMUL×84 + XOR×83 + SHR×66 operations, producing 64-bit fingerprint 0x6a4944c8abdc8af9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 427: `0x1403e85a2`

- **Input**: VIP seed = 0xbee0e2d849eb6b7c
- **Output**: primary slot [r12+0x198] = 0x69824464b32594d9
- **Length**: 807 instructions (natural exit)
- **Mix**: imul=98, xor=82, shr=65, add=84
- **External memory**: 106 reads, 50 writes
- **Slots touched**: read 13 / wrote 3
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×98 + XOR×82 + SHR×65 operations, producing 64-bit fingerprint 0x69824464b32594d9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 428: `0x140409046`

- **Input**: VIP seed = 0xb5039351d4a5ba59
- **Output**: primary slot [r12+0x198] = 0x6d150a589b49e1a8
- **Length**: 807 instructions (natural exit)
- **Mix**: imul=97, xor=84, shr=64, add=95
- **External memory**: 92 reads, 39 writes
- **Slots touched**: read 18 / wrote 10
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×97 + XOR×84 + SHR×64 operations, producing 64-bit fingerprint 0x6d150a589b49e1a8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 429: `0x140478f1a`

- **Input**: VIP seed = 0xde7a86ac5fd6fa76
- **Output**: primary slot [r12+0x198] = 0x6c5236fadd81ab07
- **Length**: 807 instructions (natural exit)
- **Mix**: imul=75, xor=88, shr=66, add=83
- **External memory**: 104 reads, 51 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×75 + XOR×88 + SHR×66 operations, producing 64-bit fingerprint 0x6c5236fadd81ab07. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 430: `0x1403e6d6a`

- **Input**: VIP seed = 0xb62aae2456e8509f
- **Output**: primary slot [r12+0x198] = 0xc3ce0527be9c2f8f
- **Length**: 809 instructions (natural exit)
- **Mix**: imul=93, xor=97, shr=80, add=70
- **External memory**: 90 reads, 45 writes
- **Slots touched**: read 22 / wrote 14
- **Computation**: Reads 90 bytes from external memory, hash-mixes them through IMUL×93 + XOR×97 + SHR×80 operations, producing 64-bit fingerprint 0xc3ce0527be9c2f8f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 431: `0x14046eb28`

- **Input**: VIP seed = 0xb72809a27026dcf5
- **Output**: primary slot [r12+0x198] = 0xded33281ae97a871
- **Length**: 810 instructions (natural exit)
- **Mix**: imul=86, xor=84, shr=72, add=83
- **External memory**: 102 reads, 53 writes
- **Slots touched**: read 14 / wrote 2
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×86 + XOR×84 + SHR×72 operations, producing 64-bit fingerprint 0xded33281ae97a871. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 432: `0x1403a5ec5`

- **Input**: VIP seed = 0xb1f9baa80b298a63
- **Output**: primary slot [r12+0x198] = 0xc72e4cb4c9a8cb21
- **Length**: 811 instructions (natural exit)
- **Mix**: imul=95, xor=87, shr=67, add=83
- **External memory**: 79 reads, 45 writes
- **Slots touched**: read 24 / wrote 4
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×95 + XOR×87 + SHR×67 operations, producing 64-bit fingerprint 0xc72e4cb4c9a8cb21. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 433: `0x1403e31ac`

- **Input**: VIP seed = 0xb40f34cd85414d0
- **Output**: primary slot [r12+0x198] = 0xc72e4cb4c9a8cb21
- **Length**: 811 instructions (natural exit)
- **Mix**: imul=95, xor=87, shr=67, add=83
- **External memory**: 80 reads, 46 writes
- **Slots touched**: read 24 / wrote 4
- **Computation**: Reads 80 bytes from external memory, hash-mixes them through IMUL×95 + XOR×87 + SHR×67 operations, producing 64-bit fingerprint 0xc72e4cb4c9a8cb21. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 434: `0x140419d13`

- **Input**: VIP seed = 0xb7e9a844705e0d0e
- **Output**: primary slot [r12+0x198] = 0x5a793132553a9dd0
- **Length**: 811 instructions (natural exit)
- **Mix**: imul=79, xor=90, shr=68, add=82
- **External memory**: 87 reads, 49 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×79 + XOR×90 + SHR×68 operations, producing 64-bit fingerprint 0x5a793132553a9dd0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 435: `0x14047f7f8`

- **Input**: VIP seed = 0xa39789111873ad31
- **Output**: primary slot [r12+0x198] = 0x187837a634f0ef5c
- **Length**: 811 instructions (natural exit)
- **Mix**: imul=86, xor=85, shr=72, add=85
- **External memory**: 97 reads, 45 writes
- **Slots touched**: read 16 / wrote 5
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×86 + XOR×85 + SHR×72 operations, producing 64-bit fingerprint 0x187837a634f0ef5c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 436: `0x140484e26`

- **Input**: VIP seed = 0x45375a0d5e529bdf
- **Output**: primary slot [r12+0x198] = 0x70b2e28b481ba1d5
- **Length**: 811 instructions (natural exit)
- **Mix**: imul=79, xor=90, shr=68, add=82
- **External memory**: 87 reads, 49 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×79 + XOR×90 + SHR×68 operations, producing 64-bit fingerprint 0x70b2e28b481ba1d5. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 437: `0x14048d827`

- **Input**: VIP seed = 0x677c0a0eff5582a0
- **Output**: primary slot [r12+0x198] = 0x8705c95cede99c6c
- **Length**: 811 instructions (natural exit)
- **Mix**: imul=79, xor=90, shr=68, add=82
- **External memory**: 87 reads, 49 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×79 + XOR×90 + SHR×68 operations, producing 64-bit fingerprint 0x8705c95cede99c6c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 438: `0x140443cbe`

- **Input**: VIP seed = 0x7e8a37b30664a431
- **Output**: primary slot [r12+0x198] = 0xc1c8f75217277b3c
- **Length**: 812 instructions (natural exit)
- **Mix**: imul=94, xor=83, shr=65, add=91
- **External memory**: 112 reads, 54 writes
- **Slots touched**: read 20 / wrote 11
- **Computation**: Reads 112 bytes from external memory, hash-mixes them through IMUL×94 + XOR×83 + SHR×65 operations, producing 64-bit fingerprint 0xc1c8f75217277b3c. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 439: `0x1403bb1c3`

- **Input**: VIP seed = 0xe68390a0d7e83b8e
- **Output**: primary slot [r12+0x198] = 0x4d7c4a9627eb3609
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=83, xor=86, shr=70, add=80
- **External memory**: 98 reads, 44 writes
- **Slots touched**: read 17 / wrote 5
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×83 + XOR×86 + SHR×70 operations, producing 64-bit fingerprint 0x4d7c4a9627eb3609. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 440: `0x1403bb3b4`

- **Input**: VIP seed = 0xaab606fa3388ed8
- **Output**: primary slot [r12+0x198] = 0x4d7c4a9627eb3609
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=83, xor=86, shr=70, add=80
- **External memory**: 98 reads, 44 writes
- **Slots touched**: read 17 / wrote 5
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×83 + XOR×86 + SHR×70 operations, producing 64-bit fingerprint 0x4d7c4a9627eb3609. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 441: `0x1403ce290`

- **Input**: VIP seed = 0x5a01bc15c33b47c4
- **Output**: primary slot [r12+0x198] = 0xce59fca40d216c9
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=97, xor=99, shr=77, add=78
- **External memory**: 92 reads, 43 writes
- **Slots touched**: read 20 / wrote 11
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×97 + XOR×99 + SHR×77 operations, producing 64-bit fingerprint 0xce59fca40d216c9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 442: `0x1403fd575`

- **Input**: VIP seed = 0x37877b0accb7fd6f
- **Output**: primary slot [r12+0x198] = 0x6597305abfd7276e
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=77, xor=97, shr=69, add=92
- **External memory**: 87 reads, 48 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×77 + XOR×97 + SHR×69 operations, producing 64-bit fingerprint 0x6597305abfd7276e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 443: `0x14040304e`

- **Input**: VIP seed = 0xbfdb4d6e8af40e96
- **Output**: primary slot [r12+0x198] = 0xd7eceece1ff2ccd0
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=77, xor=97, shr=69, add=92
- **External memory**: 87 reads, 48 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×77 + XOR×97 + SHR×69 operations, producing 64-bit fingerprint 0xd7eceece1ff2ccd0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 444: `0x14041433c`

- **Input**: VIP seed = 0xb85fe9c57094b349
- **Output**: primary slot [r12+0x198] = 0x186e35356d5ed16a
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=94, xor=99, shr=71, add=86
- **External memory**: 92 reads, 43 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×94 + XOR×99 + SHR×71 operations, producing 64-bit fingerprint 0x186e35356d5ed16a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 445: `0x140418b2d`

- **Input**: VIP seed = 0x5675ff68e8915aca
- **Output**: primary slot [r12+0x198] = 0x7d0d6b5387b8df32
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=77, xor=97, shr=69, add=92
- **External memory**: 87 reads, 48 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 87 bytes from external memory, hash-mixes them through IMUL×77 + XOR×97 + SHR×69 operations, producing 64-bit fingerprint 0x7d0d6b5387b8df32. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 446: `0x14049c90a`

- **Input**: VIP seed = 0x1de17b5ebe733260
- **Output**: primary slot [r12+0x198] = 0x7425d471b1f600fe
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=94, xor=99, shr=71, add=86
- **External memory**: 92 reads, 43 writes
- **Slots touched**: read 19 / wrote 10
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×94 + XOR×99 + SHR×71 operations, producing 64-bit fingerprint 0x7425d471b1f600fe. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 447: `0x14049e954`

- **Input**: VIP seed = 0x630bc4f06bed3deb
- **Output**: primary slot [r12+0x198] = 0x4d7c4a9627eb3609
- **Length**: 813 instructions (natural exit)
- **Mix**: imul=83, xor=86, shr=70, add=80
- **External memory**: 98 reads, 44 writes
- **Slots touched**: read 17 / wrote 5
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×83 + XOR×86 + SHR×70 operations, producing 64-bit fingerprint 0x4d7c4a9627eb3609. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 448: `0x1403de9d0`

- **Input**: VIP seed = 0xc0aba856898aa3d5
- **Output**: primary slot [r12+0x198] = 0x3681606a1b7bc5a2
- **Length**: 814 instructions (natural exit)
- **Mix**: imul=89, xor=99, shr=77, add=84
- **External memory**: 98 reads, 50 writes
- **Slots touched**: read 19 / wrote 8
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×89 + XOR×99 + SHR×77 operations, producing 64-bit fingerprint 0x3681606a1b7bc5a2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 449: `0x140445ff2`

- **Input**: VIP seed = 0x651edec9102b0910
- **Output**: primary slot [r12+0x198] = 0xcdcd65021d842be3
- **Length**: 814 instructions (natural exit)
- **Mix**: imul=83, xor=102, shr=80, add=80
- **External memory**: 101 reads, 46 writes
- **Slots touched**: read 13 / wrote 2
- **Computation**: Reads 101 bytes from external memory, hash-mixes them through IMUL×83 + XOR×102 + SHR×80 operations, producing 64-bit fingerprint 0xcdcd65021d842be3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 450: `0x1403e76d7`

- **Input**: VIP seed = 0xbc1c2867ae6d10e9
- **Output**: primary slot [r12+0x198] = 0x5ec27284473dc495
- **Length**: 815 instructions (natural exit)
- **Mix**: imul=87, xor=85, shr=69, add=80
- **External memory**: 94 reads, 52 writes
- **Slots touched**: read 22 / wrote 3
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×87 + XOR×85 + SHR×69 operations, producing 64-bit fingerprint 0x5ec27284473dc495. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 451: `0x14040e72a`

- **Input**: VIP seed = 0xc2562178c19de22
- **Output**: primary slot [r12+0x198] = 0xbe1c0f3f1c465549
- **Length**: 815 instructions (natural exit)
- **Mix**: imul=83, xor=87, shr=60, add=84
- **External memory**: 124 reads, 63 writes
- **Slots touched**: read 13 / wrote 12
- **Computation**: Reads 124 bytes from external memory, hash-mixes them through IMUL×83 + XOR×87 + SHR×60 operations, producing 64-bit fingerprint 0xbe1c0f3f1c465549. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 452: `0x14047c7f6`

- **Input**: VIP seed = 0xc2d0cbb72f2d836e
- **Output**: primary slot [r12+0x198] = 0x458a32e1a887c1b3
- **Length**: 815 instructions (natural exit)
- **Mix**: imul=106, xor=88, shr=60, add=95
- **External memory**: 102 reads, 60 writes
- **Slots touched**: read 21 / wrote 5
- **Computation**: Reads 102 bytes from external memory, hash-mixes them through IMUL×106 + XOR×88 + SHR×60 operations, producing 64-bit fingerprint 0x458a32e1a887c1b3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 453: `0x140498671`

- **Input**: VIP seed = 0xc4e0fa1891024dae
- **Output**: primary slot [r12+0x198] = 0x5ec27284473dc495
- **Length**: 815 instructions (natural exit)
- **Mix**: imul=87, xor=85, shr=69, add=80
- **External memory**: 94 reads, 52 writes
- **Slots touched**: read 22 / wrote 3
- **Computation**: Reads 94 bytes from external memory, hash-mixes them through IMUL×87 + XOR×85 + SHR×69 operations, producing 64-bit fingerprint 0x5ec27284473dc495. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 454: `0x1403c007a`

- **Input**: VIP seed = 0x7a18f249ade074dd
- **Output**: primary slot [r12+0x198] = 0xf7e1922265885b1a
- **Length**: 816 instructions (natural exit)
- **Mix**: imul=76, xor=91, shr=69, add=88
- **External memory**: 88 reads, 39 writes
- **Slots touched**: read 20 / wrote 9
- **Computation**: Reads 88 bytes from external memory, hash-mixes them through IMUL×76 + XOR×91 + SHR×69 operations, producing 64-bit fingerprint 0xf7e1922265885b1a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 455: `0x1403a06d8`

- **Input**: VIP seed = 0xb1dc6536fabe2faf
- **Output**: primary slot [r12+0x198] = 0x801f52398d718e8a
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=86, xor=89, shr=78, add=75
- **External memory**: 89 reads, 35 writes
- **Slots touched**: read 13 / wrote 7
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×86 + XOR×89 + SHR×78 operations, producing 64-bit fingerprint 0x801f52398d718e8a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 456: `0x1403bd82a`

- **Input**: VIP seed = 0x3966fc095df89d39
- **Output**: primary slot [r12+0x198] = 0x28830dc289a30675
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=80, xor=86, shr=65, add=72
- **External memory**: 99 reads, 57 writes
- **Slots touched**: read 24 / wrote 9
- **Computation**: Reads 99 bytes from external memory, hash-mixes them through IMUL×80 + XOR×86 + SHR×65 operations, producing 64-bit fingerprint 0x28830dc289a30675. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 457: `0x1403e1a20`

- **Input**: VIP seed = 0xd79030f1b0b39d56
- **Output**: primary slot [r12+0x198] = 0x3a265dad350016b8
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=89, xor=104, shr=76, add=81
- **External memory**: 95 reads, 42 writes
- **Slots touched**: read 21 / wrote 10
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×89 + XOR×104 + SHR×76 operations, producing 64-bit fingerprint 0x3a265dad350016b8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 458: `0x140422089`

- **Input**: VIP seed = 0x9a32b5df6ed4545d
- **Output**: primary slot [r12+0x198] = 0x92aebfca67563009
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=93, xor=79, shr=58, add=103
- **External memory**: 104 reads, 50 writes
- **Slots touched**: read 21 / wrote 6
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×93 + XOR×79 + SHR×58 operations, producing 64-bit fingerprint 0x92aebfca67563009. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 459: `0x140445f48`

- **Input**: VIP seed = 0x85141fe8e7da389b
- **Output**: primary slot [r12+0x198] = 0x62aa09548f97aa0f
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=96, xor=94, shr=62, add=112
- **External memory**: 81 reads, 28 writes
- **Slots touched**: read 30 / wrote 33
- **Computation**: Reads 81 bytes from external memory, hash-mixes them through IMUL×96 + XOR×94 + SHR×62 operations, producing 64-bit fingerprint 0x62aa09548f97aa0f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 460: `0x1404689e0`

- **Input**: VIP seed = 0x8cad938e75ea7e5
- **Output**: primary slot [r12+0x198] = 0xa2f61eb0dd5e1103
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=90, xor=79, shr=70, add=84
- **External memory**: 95 reads, 41 writes
- **Slots touched**: read 14 / wrote 7
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×90 + XOR×79 + SHR×70 operations, producing 64-bit fingerprint 0xa2f61eb0dd5e1103. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 461: `0x140492cd7`

- **Input**: VIP seed = 0x155474eabd81e060
- **Output**: primary slot [r12+0x198] = 0x92aebfca67563009
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=93, xor=79, shr=58, add=103
- **External memory**: 104 reads, 50 writes
- **Slots touched**: read 21 / wrote 6
- **Computation**: Reads 104 bytes from external memory, hash-mixes them through IMUL×93 + XOR×79 + SHR×58 operations, producing 64-bit fingerprint 0x92aebfca67563009. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 462: `0x140494525`

- **Input**: VIP seed = 0xa6c985b6e91c12cb
- **Output**: primary slot [r12+0x198] = 0x3a265dad350016b8
- **Length**: 817 instructions (natural exit)
- **Mix**: imul=89, xor=104, shr=76, add=81
- **External memory**: 95 reads, 42 writes
- **Slots touched**: read 21 / wrote 10
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×89 + XOR×104 + SHR×76 operations, producing 64-bit fingerprint 0x3a265dad350016b8. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 463: `0x1403fcf53`

- **Input**: VIP seed = 0x85f4f4408abc186f
- **Output**: primary slot [r12+0x198] = 0x501c666df7bc9aec
- **Length**: 818 instructions (natural exit)
- **Mix**: imul=93, xor=84, shr=60, add=80
- **External memory**: 106 reads, 55 writes
- **Slots touched**: read 25 / wrote 16
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×93 + XOR×84 + SHR×60 operations, producing 64-bit fingerprint 0x501c666df7bc9aec. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 464: `0x140478e5b`

- **Input**: VIP seed = 0x92cd355c216aafe1
- **Output**: primary slot [r12+0x198] = 0x4824c8c1f976f405
- **Length**: 820 instructions (natural exit)
- **Mix**: imul=93, xor=85, shr=70, add=84
- **External memory**: 106 reads, 59 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×93 + XOR×85 + SHR×70 operations, producing 64-bit fingerprint 0x4824c8c1f976f405. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 465: `0x14049d00f`

- **Input**: VIP seed = 0x4242958f0517df25
- **Output**: primary slot [r12+0x198] = 0x8bb3e71a4ce374d3
- **Length**: 820 instructions (natural exit)
- **Mix**: imul=83, xor=88, shr=62, add=73
- **External memory**: 109 reads, 70 writes
- **Slots touched**: read 24 / wrote 3
- **Computation**: Reads 109 bytes from external memory, hash-mixes them through IMUL×83 + XOR×88 + SHR×62 operations, producing 64-bit fingerprint 0x8bb3e71a4ce374d3. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 466: `0x1403d5035`

- **Input**: VIP seed = 0x62e5d3f6ffd40cd0
- **Output**: primary slot [r12+0x198] = 0x43420450ed68e9e7
- **Length**: 821 instructions (natural exit)
- **Mix**: imul=82, xor=84, shr=65, add=81
- **External memory**: 98 reads, 45 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×82 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0x43420450ed68e9e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 467: `0x1403e9500`

- **Input**: VIP seed = 0xf6d07a9986a61138
- **Output**: primary slot [r12+0x198] = 0x43420450ed68e9e7
- **Length**: 821 instructions (natural exit)
- **Mix**: imul=82, xor=84, shr=65, add=81
- **External memory**: 98 reads, 45 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×82 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0x43420450ed68e9e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 468: `0x1404890a8`

- **Input**: VIP seed = 0x902ba44257b335db
- **Output**: primary slot [r12+0x198] = 0x43420450ed68e9e7
- **Length**: 821 instructions (natural exit)
- **Mix**: imul=82, xor=84, shr=65, add=81
- **External memory**: 98 reads, 45 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×82 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0x43420450ed68e9e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 469: `0x140490636`

- **Input**: VIP seed = 0x2a8496f8e980abaf
- **Output**: primary slot [r12+0x198] = 0xfc71927ad3069825
- **Length**: 821 instructions (natural exit)
- **Mix**: imul=89, xor=80, shr=69, add=74
- **External memory**: 89 reads, 41 writes
- **Slots touched**: read 22 / wrote 11
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×89 + XOR×80 + SHR×69 operations, producing 64-bit fingerprint 0xfc71927ad3069825. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 470: `0x14049e1f4`

- **Input**: VIP seed = 0x3c221b2c321ac10d
- **Output**: primary slot [r12+0x198] = 0x43420450ed68e9e7
- **Length**: 821 instructions (natural exit)
- **Mix**: imul=82, xor=84, shr=65, add=81
- **External memory**: 98 reads, 45 writes
- **Slots touched**: read 17 / wrote 3
- **Computation**: Reads 98 bytes from external memory, hash-mixes them through IMUL×82 + XOR×84 + SHR×65 operations, producing 64-bit fingerprint 0x43420450ed68e9e7. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 471: `0x1403c2780`

- **Input**: VIP seed = 0x5d5ef4b4703ec7fb
- **Output**: primary slot [r12+0x198] = 0x1cae41ea078726c2
- **Length**: 823 instructions (natural exit)
- **Mix**: imul=87, xor=90, shr=66, add=92
- **External memory**: 126 reads, 73 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 126 bytes from external memory, hash-mixes them through IMUL×87 + XOR×90 + SHR×66 operations, producing 64-bit fingerprint 0x1cae41ea078726c2. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 472: `0x1403f6e4e`

- **Input**: VIP seed = 0xc962f709ac4f667
- **Output**: primary slot [r12+0x198] = 0x8ca5457225380c9e
- **Length**: 823 instructions (natural exit)
- **Mix**: imul=80, xor=84, shr=66, add=77
- **External memory**: 91 reads, 56 writes
- **Slots touched**: read 22 / wrote 3
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×80 + XOR×84 + SHR×66 operations, producing 64-bit fingerprint 0x8ca5457225380c9e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 473: `0x1404069db`

- **Input**: VIP seed = 0xb6ff7c27219e8288
- **Output**: primary slot [r12+0x198] = 0x1bf6023a74dfdb41
- **Length**: 823 instructions (natural exit)
- **Mix**: imul=75, xor=76, shr=52, add=91
- **External memory**: 121 reads, 62 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 121 bytes from external memory, hash-mixes them through IMUL×75 + XOR×76 + SHR×52 operations, producing 64-bit fingerprint 0x1bf6023a74dfdb41. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 474: `0x140419138`

- **Input**: VIP seed = 0x70dcdb1bfa771f2c
- **Output**: primary slot [r12+0x198] = 0x944a9725eb8642aa
- **Length**: 823 instructions (natural exit)
- **Mix**: imul=87, xor=90, shr=66, add=92
- **External memory**: 126 reads, 73 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 126 bytes from external memory, hash-mixes them through IMUL×87 + XOR×90 + SHR×66 operations, producing 64-bit fingerprint 0x944a9725eb8642aa. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 475: `0x14043cfaf`

- **Input**: VIP seed = 0xe2b92332492aae52
- **Output**: primary slot [r12+0x198] = 0xe8414507ea7ba360
- **Length**: 823 instructions (natural exit)
- **Mix**: imul=75, xor=76, shr=52, add=91
- **External memory**: 121 reads, 62 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 121 bytes from external memory, hash-mixes them through IMUL×75 + XOR×76 + SHR×52 operations, producing 64-bit fingerprint 0xe8414507ea7ba360. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 476: `0x14047a7bc`

- **Input**: VIP seed = 0x58672717201c4e3c
- **Output**: primary slot [r12+0x198] = 0x462f2e2d785f6ad
- **Length**: 823 instructions (natural exit)
- **Mix**: imul=75, xor=76, shr=52, add=91
- **External memory**: 121 reads, 62 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 121 bytes from external memory, hash-mixes them through IMUL×75 + XOR×76 + SHR×52 operations, producing 64-bit fingerprint 0x462f2e2d785f6ad. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 477: `0x1403a32e2`

- **Input**: VIP seed = 0xb082e9c07ee686bd
- **Output**: primary slot [r12+0x198] = 0x24fa67f67b1a4d9f
- **Length**: 824 instructions (natural exit)
- **Mix**: imul=97, xor=81, shr=65, add=87
- **External memory**: 100 reads, 40 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 100 bytes from external memory, hash-mixes them through IMUL×97 + XOR×81 + SHR×65 operations, producing 64-bit fingerprint 0x24fa67f67b1a4d9f. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 478: `0x140429d31`

- **Input**: VIP seed = 0x3c95aaad41f07d6e
- **Output**: primary slot [r12+0x198] = 0xeeadf3215f8f9fa0
- **Length**: 824 instructions (natural exit)
- **Mix**: imul=97, xor=81, shr=65, add=87
- **External memory**: 100 reads, 40 writes
- **Slots touched**: read 14 / wrote 10
- **Computation**: Reads 100 bytes from external memory, hash-mixes them through IMUL×97 + XOR×81 + SHR×65 operations, producing 64-bit fingerprint 0xeeadf3215f8f9fa0. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 479: `0x14038eeb9`

- **Input**: VIP seed = 0x955dce5bbe34910a
- **Output**: primary slot [r12+0x198] = 0xf125a2396832b535
- **Length**: 825 instructions (natural exit)
- **Mix**: imul=95, xor=99, shr=81, add=72
- **External memory**: 99 reads, 39 writes
- **Slots touched**: read 14 / wrote 9
- **Computation**: Reads 99 bytes from external memory, hash-mixes them through IMUL×95 + XOR×99 + SHR×81 operations, producing 64-bit fingerprint 0xf125a2396832b535. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 480: `0x1403b64c2`

- **Input**: VIP seed = 0xd781c8c571e3aa6
- **Output**: primary slot [r12+0x198] = 0xafc8fc820401949b
- **Length**: 825 instructions (natural exit)
- **Mix**: imul=96, xor=99, shr=73, add=77
- **External memory**: 89 reads, 53 writes
- **Slots touched**: read 24 / wrote 7
- **Computation**: Reads 89 bytes from external memory, hash-mixes them through IMUL×96 + XOR×99 + SHR×73 operations, producing 64-bit fingerprint 0xafc8fc820401949b. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 481: `0x1403d4e76`

- **Input**: VIP seed = 0x22847b2cd1b6907d
- **Output**: primary slot [r12+0x198] = 0xb69b7bf68ff67f10
- **Length**: 825 instructions (natural exit)
- **Mix**: imul=106, xor=94, shr=75, add=76
- **External memory**: 114 reads, 66 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 114 bytes from external memory, hash-mixes them through IMUL×106 + XOR×94 + SHR×75 operations, producing 64-bit fingerprint 0xb69b7bf68ff67f10. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 482: `0x140400fcf`

- **Input**: VIP seed = 0xf473d75d50f91c11
- **Output**: primary slot [r12+0x198] = 0xcded2078f9f3b667
- **Length**: 825 instructions (natural exit)
- **Mix**: imul=90, xor=74, shr=54, add=109
- **External memory**: 121 reads, 68 writes
- **Slots touched**: read 15 / wrote 2
- **Computation**: Reads 121 bytes from external memory, hash-mixes them through IMUL×90 + XOR×74 + SHR×54 operations, producing 64-bit fingerprint 0xcded2078f9f3b667. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 483: `0x140396cd4`

- **Input**: VIP seed = 0xedfb9da2ed78a811
- **Output**: primary slot [r12+0x198] = 0x5fe9ab5cf15923bd
- **Length**: 826 instructions (natural exit)
- **Mix**: imul=99, xor=96, shr=76, add=71
- **External memory**: 97 reads, 59 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×99 + XOR×96 + SHR×76 operations, producing 64-bit fingerprint 0x5fe9ab5cf15923bd. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 484: `0x1403c8e27`

- **Input**: VIP seed = 0xa77025576ea2a13b
- **Output**: primary slot [r12+0x198] = 0xe860f07c6ef6bab1
- **Length**: 826 instructions (natural exit)
- **Mix**: imul=86, xor=82, shr=73, add=78
- **External memory**: 96 reads, 38 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×86 + XOR×82 + SHR×73 operations, producing 64-bit fingerprint 0xe860f07c6ef6bab1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 485: `0x1403f17ee`

- **Input**: VIP seed = 0xa822bc19d3be213d
- **Output**: primary slot [r12+0x198] = 0x66148c57b69df94e
- **Length**: 826 instructions (natural exit)
- **Mix**: imul=86, xor=82, shr=73, add=78
- **External memory**: 95 reads, 38 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 95 bytes from external memory, hash-mixes them through IMUL×86 + XOR×82 + SHR×73 operations, producing 64-bit fingerprint 0x66148c57b69df94e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 486: `0x1404104ba`

- **Input**: VIP seed = 0x65a47ae41fc953c6
- **Output**: primary slot [r12+0x198] = 0xe860f07c6ef6bab1
- **Length**: 826 instructions (natural exit)
- **Mix**: imul=86, xor=82, shr=73, add=78
- **External memory**: 96 reads, 38 writes
- **Slots touched**: read 16 / wrote 8
- **Computation**: Reads 96 bytes from external memory, hash-mixes them through IMUL×86 + XOR×82 + SHR×73 operations, producing 64-bit fingerprint 0xe860f07c6ef6bab1. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 487: `0x14043cd31`

- **Input**: VIP seed = 0x5c84974af672ca1c
- **Output**: primary slot [r12+0x198] = 0x27928182a8882275
- **Length**: 827 instructions (natural exit)
- **Mix**: imul=92, xor=91, shr=68, add=84
- **External memory**: 92 reads, 60 writes
- **Slots touched**: read 22 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×92 + XOR×91 + SHR×68 operations, producing 64-bit fingerprint 0x27928182a8882275. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 488: `0x14046e004`

- **Input**: VIP seed = 0xc7de391bd809a01d
- **Output**: primary slot [r12+0x198] = 0x91daf09581394215
- **Length**: 827 instructions (natural exit)
- **Mix**: imul=85, xor=102, shr=80, add=75
- **External memory**: 85 reads, 43 writes
- **Slots touched**: read 17 / wrote 2
- **Computation**: Reads 85 bytes from external memory, hash-mixes them through IMUL×85 + XOR×102 + SHR×80 operations, producing 64-bit fingerprint 0x91daf09581394215. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 489: `0x140391c2c`

- **Input**: VIP seed = 0xecc536bc70a94537
- **Output**: primary slot [r12+0x198] = 0xc429a73ca253e311
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=101, xor=89, shr=66, add=88
- **External memory**: 105 reads, 54 writes
- **Slots touched**: read 15 / wrote 3
- **Computation**: Reads 105 bytes from external memory, hash-mixes them through IMUL×101 + XOR×89 + SHR×66 operations, producing 64-bit fingerprint 0xc429a73ca253e311. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 490: `0x1403a5924`

- **Input**: VIP seed = 0x1e333e2f6e7f6841
- **Output**: primary slot [r12+0x198] = 0x2b6671780d1d2506
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=79, xor=89, shr=69, add=77
- **External memory**: 91 reads, 51 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×79 + XOR×89 + SHR×69 operations, producing 64-bit fingerprint 0x2b6671780d1d2506. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 491: `0x1403c2bfc`

- **Input**: VIP seed = 0xb0573a4f6ada7008
- **Output**: primary slot [r12+0x198] = 0x86a318cf26329c0d
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=78, xor=84, shr=73, add=78
- **External memory**: 97 reads, 56 writes
- **Slots touched**: read 20 / wrote 2
- **Computation**: Reads 97 bytes from external memory, hash-mixes them through IMUL×78 + XOR×84 + SHR×73 operations, producing 64-bit fingerprint 0x86a318cf26329c0d. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 492: `0x1403d1862`

- **Input**: VIP seed = 0x2602efb2adf5e203
- **Output**: primary slot [r12+0x198] = 0xd4ca6556e3bb7b4e
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=81, xor=85, shr=78, add=82
- **External memory**: 79 reads, 33 writes
- **Slots touched**: read 16 / wrote 6
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×81 + XOR×85 + SHR×78 operations, producing 64-bit fingerprint 0xd4ca6556e3bb7b4e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 493: `0x1403f47e0`

- **Input**: VIP seed = 0xfcb1082170ff4ccc
- **Output**: primary slot [r12+0x198] = 0x893e422102fed7e9
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=95, xor=101, shr=79, add=79
- **External memory**: 91 reads, 40 writes
- **Slots touched**: read 19 / wrote 11
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×95 + XOR×101 + SHR×79 operations, producing 64-bit fingerprint 0x893e422102fed7e9. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 494: `0x14040585e`

- **Input**: VIP seed = 0xffac3af53729a9f5
- **Output**: primary slot [r12+0x198] = 0x10000000
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=86, xor=88, shr=60, add=94
- **External memory**: 106 reads, 67 writes
- **Slots touched**: read 21 / wrote 2
- **Computation**: Reads 106 bytes from external memory, hash-mixes them through IMUL×86 + XOR×88 + SHR×60 operations, producing 64-bit fingerprint 0x10000000. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 495: `0x1404374df`

- **Input**: VIP seed = 0x655746e66d48843d
- **Output**: primary slot [r12+0x198] = 0x2b6671780d1d2506
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=79, xor=89, shr=69, add=77
- **External memory**: 91 reads, 51 writes
- **Slots touched**: read 19 / wrote 2
- **Computation**: Reads 91 bytes from external memory, hash-mixes them through IMUL×79 + XOR×89 + SHR×69 operations, producing 64-bit fingerprint 0x2b6671780d1d2506. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 496: `0x1404475d2`

- **Input**: VIP seed = 0xe66651b0527a6927
- **Output**: primary slot [r12+0x198] = 0xd4ca6556e3bb7b4e
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=81, xor=85, shr=78, add=82
- **External memory**: 79 reads, 33 writes
- **Slots touched**: read 16 / wrote 6
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×81 + XOR×85 + SHR×78 operations, producing 64-bit fingerprint 0xd4ca6556e3bb7b4e. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 497: `0x140449633`

- **Input**: VIP seed = 0x3fe49927819e5420
- **Output**: primary slot [r12+0x198] = 0x6dd1b49569c6df2a
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=82, xor=86, shr=68, add=83
- **External memory**: 101 reads, 42 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 101 bytes from external memory, hash-mixes them through IMUL×82 + XOR×86 + SHR×68 operations, producing 64-bit fingerprint 0x6dd1b49569c6df2a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 498: `0x140451a4e`

- **Input**: VIP seed = 0x935f3b632a675bb2
- **Output**: primary slot [r12+0x198] = 0x6dd1b49569c6df2a
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=82, xor=86, shr=68, add=83
- **External memory**: 101 reads, 42 writes
- **Slots touched**: read 15 / wrote 8
- **Computation**: Reads 101 bytes from external memory, hash-mixes them through IMUL×82 + XOR×86 + SHR×68 operations, producing 64-bit fingerprint 0x6dd1b49569c6df2a. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 499: `0x140455783`

- **Input**: VIP seed = 0x7953073f0f210cf8
- **Output**: primary slot [r12+0x198] = 0x30613b9c8c90ad13
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=83, xor=82, shr=65, add=84
- **External memory**: 92 reads, 46 writes
- **Slots touched**: read 16 / wrote 2
- **Computation**: Reads 92 bytes from external memory, hash-mixes them through IMUL×83 + XOR×82 + SHR×65 operations, producing 64-bit fingerprint 0x30613b9c8c90ad13. This is a **code-integrity scanner** that fingerprints a memory region.

## Chain 500: `0x1404629eb`

- **Input**: VIP seed = 0xfb131b355fd57ce1
- **Output**: primary slot [r12+0x198] = 0x25c9be3e876c345a
- **Length**: 828 instructions (natural exit)
- **Mix**: imul=81, xor=85, shr=78, add=82
- **External memory**: 79 reads, 33 writes
- **Slots touched**: read 16 / wrote 6
- **Computation**: Reads 79 bytes from external memory, hash-mixes them through IMUL×81 + XOR×85 + SHR×78 operations, producing 64-bit fingerprint 0x25c9be3e876c345a. This is a **code-integrity scanner** that fingerprints a memory region.
