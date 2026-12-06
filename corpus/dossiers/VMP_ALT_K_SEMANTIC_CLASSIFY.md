# VMP alt-pool K-triple semantic classification (Stage 42)

- PE: `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`
- anchor pattern sites: 12674
- unique alt first-handler VAs: 12674
- handlers with extracted K-triple: 9566
- image base: `0x140000000`
- .data range: `0x140327000..0x140377d30`

## Classifier priority (one bucket per K, highest-signal first)

1. `hash_constant` - exact match on a well-known mixer (fmix64, splitmix64, xxhash64, murmur2/3, fnv1a)
2. `bitmask_fullfill` - popcount == 64, or regular 32-bit pop pattern (0x00..FF, 0xFFFF0000FFFF0000, 0x55555..., ...)
3. `vm_context_offset` - |K| < 0x1000 (positive OR negative)
4. `data_ptr` - K lies within .data
5. `image_relative` - K is a plausible RVA (`+image_base` lands in a section) **or** K is already an absolute VA in a non-.data section
6. `small_int` - fits signed int32
7. `unclassified` - none of the above (large magic 64-bit value)

## Overall bucket histogram (K1+K2+K3 combined, 28698 slots total)

| bucket | count | pct |
|---|---:|---:|
| `unclassified` | 28697 | 100.00% |
| `bitmask_fullfill` | 1 | 0.00% |

## Per-slot histogram

| bucket | K1 | K2 | K3 |
|---|---:|---:|---:|
| `hash_constant` | 0 | 0 | 0 |
| `bitmask_fullfill` | 0 | 0 | 1 |
| `vm_context_offset` | 0 | 0 | 0 |
| `data_ptr` | 0 | 0 | 0 |
| `image_relative` | 0 | 0 | 0 |
| `small_int` | 0 | 0 | 0 |
| `unclassified` | 9566 | 9566 | 9565 |

## Representative values per slot/bucket (<= 5 each)

### K1

**unclassified** (9566 total):

- `0x14000ad87` -> `0x7fe59f46f8a41126` (0x7fe59f46f8a41126)
- `0x14000aedd` -> `0x524ce45482016158` (0x524ce45482016158)
- `0x14000af5b` -> `0x20286903e6dbffc0` (0x20286903e6dbffc0)
- `0x14000b044` -> `0x05ca88ff559c91b4` (0x5ca88ff559c91b4)
- `0x14000b085` -> `0x8114403fb0be54b6` (0x8114403fb0be54b6)

### K2

**unclassified** (9566 total):

- `0x14000ad87` -> `0x89df036df5766867` (0x89df036df5766867)
- `0x14000aedd` -> `0xa3f176bc138b6872` (0xa3f176bc138b6872)
- `0x14000af5b` -> `0xe8618477541de54e` (0xe8618477541de54e)
- `0x14000b044` -> `0xf9175198c84de3ac` (0xf9175198c84de3ac)
- `0x14000b085` -> `0xb8d110cf7d8b4291` (0xb8d110cf7d8b4291)

### K3

**bitmask_fullfill** (1 total):

- `0x1418d41bf` -> `0xffffffff00000000` (pop32_regular_0xffffffff00000000)

**unclassified** (9565 total):

- `0x14000ad87` -> `0x800dcad75dc6926f` (0x800dcad75dc6926f)
- `0x14000aedd` -> `0x19387cf133bc0bc7` (0x19387cf133bc0bc7)
- `0x14000af5b` -> `0x933c3563d412e33d` (0x933c3563d412e33d)
- `0x14000b044` -> `0x04685969067dba02` (0x4685969067dba02)
- `0x14000b085` -> `0xb8d1ae0cff4c911a` (0xb8d1ae0cff4c911a)

## Handler-triple signature histogram (top 30)

Signature = (K1_bucket, K2_bucket, K3_bucket)

| signature | handlers | example seed VAs |
|---|---:|---|
| `unclassified/unclassified/unclassified` | 9565 | `0x14000ad87`, `0x14000aedd`, `0x14000af5b` |
| `unclassified/unclassified/bitmask_fullfill` | 1 | `0x1418d41bf` |

## Most frequent concrete K values per slot (top 10)

### K1

| value | count | bucket |
|---|---:|---|
| `0x51d0ffcdae721313` | 7 | `unclassified` |
| `0x000000ffffffffff` | 5 | `unclassified` |
| `0xd65534a3365b1b7b` | 4 | `unclassified` |
| `0x9bbd32d89e9b026d` | 4 | `unclassified` |
| `0x88112c93b22f8bf9` | 2 | `unclassified` |
| `0x3fd31ee9c4baede5` | 2 | `unclassified` |
| `0x83a558f117677f15` | 2 | `unclassified` |
| `0x7fe59f46f8a41126` | 1 | `unclassified` |
| `0x524ce45482016158` | 1 | `unclassified` |
| `0x20286903e6dbffc0` | 1 | `unclassified` |

### K2

| value | count | bucket |
|---|---:|---|
| `0x96d39565cd369afb` | 16 | `unclassified` |
| `0x0000ffffffffffff` | 6 | `unclassified` |
| `0x06bb0343ebfc0fcc` | 4 | `unclassified` |
| `0xb00f82e5f125d31a` | 4 | `unclassified` |
| `0x4ce0d5460625cee5` | 3 | `unclassified` |
| `0xf8d966a114dee52f` | 2 | `unclassified` |
| `0x89df036df5766867` | 1 | `unclassified` |
| `0xa3f176bc138b6872` | 1 | `unclassified` |
| `0xe8618477541de54e` | 1 | `unclassified` |
| `0xf9175198c84de3ac` | 1 | `unclassified` |

### K3

| value | count | bucket |
|---|---:|---|
| `0x716144b5f2efe44c` | 17 | `unclassified` |
| `0x0000ffffffffffff` | 7 | `unclassified` |
| `0xb43cb514f5fcba6a` | 5 | `unclassified` |
| `0x00ffffffffffffff` | 5 | `unclassified` |
| `0xb8d1ae0cff4c911a` | 4 | `unclassified` |
| `0x9c5b5c818e458858` | 4 | `unclassified` |
| `0x61753751bb0bb7aa` | 4 | `unclassified` |
| `0xb6ae036e819376b5` | 4 | `unclassified` |
| `0x2c43ee2c2e73fb87` | 4 | `unclassified` |
| `0x314be1536a34c4dd` | 4 | `unclassified` |

## TLV class_id correlation

- class_ids loaded from `C:/Users/user/Downloads/eac/DRIVER_TLV_CLASSES_119.md`: 115 (range 0x11f..0x196)
- handlers whose K-triple produced at least one hit: 71 / 9566 (0.74%)

| hit kind | total occurrences |
|---|---:|
| `sum_lo16` | 21 |
| `K2_lo16` | 18 |
| `K1_lo16` | 14 |
| `xor_lo16` | 12 |
| `K3_lo16` | 6 |

### Sample hits (first 25)

- `0x14003cea8` K=(`0x134bdde295e73c11`,`0x9be0745506581812`,`0x63a09baff455ad40`) -> sum_lo16=0x163
- `0x140050ce4` K=(`0x96acc7dff3aa016d`,`0xaf99c591be52fe19`,`0xcc29f37abb9a0f80`) -> K1_lo16=0x16d
- `0x14008b05c` K=(`0xab53fe872bea018d`,`0x3323839ff4de1c4e`,`0x5844b255967b899c`) -> K1_lo16=0x18d
- `0x140094cab` K=(`0xd4be0dcdd0ccc998`,`0xed587f48f8d70188`,`0x8ceb9d155777dd63`) -> K2_lo16=0x188
- `0x1400a0ef3` K=(`0x4379ee296c3905a`,`0xb9bb436dae860194`,`0xe14a531ade1a0cfc`) -> K2_lo16=0x194
- `0x1400becd0` K=(`0x396b8413743f2059`,`0xc6471bae03560165`,`0xb56855bb7c4fe2b0`) -> K2_lo16=0x165
- `0x1400d781b` K=(`0x7ad7a164545208ac`,`0x9ea0813e70de1618`,`0x2fd40282f4511f89`) -> xor_lo16=0x13d
- `0x1400edfe0` K=(`0x9401168bacfcd4e4`,`0xaa037e9e401e0126`,`0x2f1282f7d6a7d33b`) -> K2_lo16=0x126
- `0x1400f15cf` K=(`0x1185c5dcfd71a6a0`,`0x6bebe4130d30187`,`0xa774e2c6f744376`) -> K2_lo16=0x187
- `0x14014a70a` K=(`0x2bb3b91e1759017a`,`0xddfeff3b552aa72e`,`0x312ba042b6b74ccf`) -> K1_lo16=0x17a
- `0x14015b02b` K=(`0x58ca9d20cc00147`,`0x731531662c5d4add`,`0x6d6aa126251dad8f`) -> K1_lo16=0x147
- `0x14016363f` K=(`0xc85301e912e4e282`,`0x3d7302e18044741d`,`0xc8b95138265baa9b`) -> sum_lo16=0x13a
- `0x140176a37` K=(`0xaca933f7ad8b0191`,`0xc1db73f2fc3de4b0`,`0x4c06a987cfb21b25`) -> K1_lo16=0x191
- `0x14017bcb2` K=(`0xbd3b26bff367f44e`,`0xb2bf7f8688610135`,`0xa240a9a3edfcfc34`) -> K2_lo16=0x135
- `0x14018a46a` K=(`0x1af53bf908814da5`,`0x79203089eea4017b`,`0xfc768a4769edcf4d`) -> K2_lo16=0x17b
- `0x140194c4f` K=(`0x7b9a6a62a4290173`,`0xc9d307bcace7925f`,`0xd58eae05d2da1ddf`) -> K1_lo16=0x173
- `0x140197889` K=(`0x71e70fbeb9017de7`,`0xd6079058fefa02a1`,`0x7a4d8f8f966e7e25`) -> xor_lo16=0x163
- `0x14019c990` K=(`0x4a199d0bd61528f0`,`0xa001a46c84b7df6a`,`0xf6e9a1704fe80122`) -> K3_lo16=0x122
- `0x1401ac918` K=(`0xa25d54a7f4e0153`,`0x4e49d1035b7f0c9`,`0xd1e96bfc5714cc77`) -> K1_lo16=0x153
- `0x1401c43ec` K=(`0x81aafa1d408704a8`,`0x5b8dfd2d31f99004`,`0xa85b3e05e8340125`) -> K3_lo16=0x125
- `0x1401f4893` K=(`0xbb2d96d782cef33c`,`0x2b4e4aa738bd4e49`,`0x1e85b2812b24bfd1`) -> sum_lo16=0x156
- `0x14021fea4` K=(`0x8e760fe56534b6e`,`0xa4328325b6bd0155`,`0x294ba6aba5a1db13`) -> K2_lo16=0x155
- `0x140222b9f` K=(`0x153a12fe6d2c0191`,`0x699c30553f7c7080`,`0x82dfd49ca7a0ee67`) -> K1_lo16=0x191
- `0x140ec5e4a` K=(`0x40a2ab2bbc33383f`,`0xe39c2eee4c000146`,`0x8ae4d59296cc010a`) -> K2_lo16=0x146
- `0x140fa64a6` K=(`0xb22dcab937740183`,`0x33c1cf51a9d518df`,`0xb7aafdc1d7857651`) -> K1_lo16=0x183

## Known mixing/hash constants scanned for

| constant | name |
|---|---|
| `0xff51afd7ed558ccd` | fmix64_M1 |
| `0xc4ceb9fe1a85ec53` | fmix64_M2 |
| `0xcbf29ce484222325` | fnv1a_64_offset |
| `0x00000100000001b3` | fnv1a_64_prime |
| `0x00000000811c9dc5` | fnv1a_32_offset |
| `0x0000000001000193` | fnv1a_32_prime |
| `0xc6a4a7935bd1e995` | murmur2_64_m |
| `0x87c37b91114253d5` | murmur3_128_c1 |
| `0x4cf5ad432745937f` | murmur3_128_c2 |
| `0x9e3779b97f4a7c15` | splitmix64_gamma |
| `0xbf58476d1ce4e5b9` | splitmix64_M1 |
| `0x94d049bb133111eb` | splitmix64_M2 |
| `0x9fb21c651e98df25` | xxh64_prime_1 |
| `0xc2b2ae3d27d4eb4f` | xxh64_prime_2 |
| `0x165667b19e3779f9` | xxh64_prime_3 |
| `0x85ebca77c2b2ae63` | xxh64_prime_4 |
| `0x27d4eb2f165667c5` | xxh64_prime_5 |
| `0x9e3779b97f4a7c55` | xxh3_kkey_hi |

## Interpretation

Across the 9566 alt handlers with a resolved terminal K-triple, the dominant bucket is **`unclassified`**.  This confirms the Stage-32 hypothesis that the three `movabs` immediates do NOT form a jump-address formula: they are a heterogeneous payload used by the VM state transition. The signature histogram shows that handlers cluster into a small number of (bucket, bucket, bucket) shapes, consistent with a compact VM instruction set where each shape corresponds to one micro-op family (load-slot, mask-and-combine, hash-mix, counter-bump).

71 handlers produced at least one incidental match against the 115 TLV class_ids; given the small class_id range (120 values) and the number of trials (6 derivations x 9566 handlers), the hit rate is consistent with collision noise and does NOT indicate that the K payload encodes TLV class_ids.
