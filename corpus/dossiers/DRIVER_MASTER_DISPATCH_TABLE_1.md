# Driver — Stage 69: full dump of master dispatch table #1

- binary:      `C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys`
- table VA:    `0x1403137f8` .. `0x140318228`
- span:        `0x4a30` bytes = 2374 qwords
- file offset: `0x3121f8` (.rdata)

## 1. Entry classification histogram

| class | count | pct |
|---|---:|---:|
| `NULL` | 0 | 0.00% |
| `INIMAGE_TEXT` | 0 | 0.00% |
| `INIMAGE_OTHER` | 0 | 0.00% |
| `RUNTIME` | 2374 | 100.00% |
| `UNMAPPED` | 0 | 0.00% |

### IN-IMAGE sub-breakdown

- `INIMAGE_TEXT` entries that are **pdata function entry points**: 0
- `INIMAGE_TEXT` entries that land **inside** a pdata fn body (non-entry): 0
- `INIMAGE_OTHER` entries land in sections: {}

### Stage 43 / 63 fmix64 wrapper cross-reference

- total fmix64 wrapper fns rediscovered: **782**
- table entries whose qword value is a fmix64-wrapper fn start: **0**

> Match means the slot already holds a *static* pointer to an API-resolver wrapper at image load time.  Any slot that is NULL or holds obfuscated data at static load will be written by the dyn-resolver (MmGetSystemRoutineAddress + fmix64 hash) during `DriverEntry`.

### Slot-user overlap (Stage 63 slot-VA set)

- Stage 63 flagged 1,758 of these 2,374 qwords as call sources used by fmix64 wrappers.  Static class of those slot values:
    * `RUNTIME`       : 1758
    * `NULL`          : 0
    * `INIMAGE_*`     : 0

## 2. 20 largest contiguous populated (non-NULL) regions

| rank | start idx | start VA | end VA | length | first-kind |
|---:|---:|---|---|---:|---|
| 1 | 0 | `0x1403137f8` | `0x140318220` | 2374 | `RUNTIME` |

## 3. 20 largest contiguous RUNTIME-populated runs (dyn-resolver targets)

| rank | start idx | start VA | end VA | length |
|---:|---:|---|---|---:|
| 1 | 0 | `0x1403137f8` | `0x140318220` | 2374 |

## 4. All IN-IMAGE .text function-entry qwords (0 slots)

_None.  No raw qword in the table is a static pointer to a native .text function entry point — every pointer slot is either NULL or will be populated at `DriverEntry` by the fmix64-hash dyn-resolver._

## 5. All IN-IMAGE non-.text qwords (0 slots)

_None._

## 6. First 64 qwords of table (verbatim dump)

```
  idx    0  0x1403137f8 *  = 9d425dc3f997a9af  [RUNTIME]
  idx    1  0x140313800 *  = 540a93c084094a9a  [RUNTIME]
  idx    2  0x140313808 *  = c255d0635949f668  [RUNTIME]
  idx    3  0x140313810    = 1ee010400d7a141a  [RUNTIME]
  idx    4  0x140313818    = 823c44ac0f3acc49  [RUNTIME]
  idx    5  0x140313820 *  = 17fe7b5cd5e2e6a8  [RUNTIME]
  idx    6  0x140313828 *  = 19cc12a159c5fd71  [RUNTIME]
  idx    7  0x140313830 *  = b867c708a0ed8e38  [RUNTIME]
  idx    8  0x140313838 *  = c25f5d21f5c07b0c  [RUNTIME]
  idx    9  0x140313840 *  = e27f2ce79ca35bfb  [RUNTIME]
  idx   10  0x140313848 *  = d63f1d3d9a4767c0  [RUNTIME]
  idx   11  0x140313850 *  = fba8265cb757da8c  [RUNTIME]
  idx   12  0x140313858 *  = 82d64af29ae07098  [RUNTIME]
  idx   13  0x140313860 *  = b3e274fc5c9ac365  [RUNTIME]
  idx   14  0x140313868 *  = 4019a0b45d3e8655  [RUNTIME]
  idx   15  0x140313870 *  = 9fca60b5ea9513df  [RUNTIME]
  idx   16  0x140313878 *  = aedc2df39871e26f  [RUNTIME]
  idx   17  0x140313880    = e8a403385f26c6db  [RUNTIME]
  idx   18  0x140313888 *  = fee83dfd9bb34f64  [RUNTIME]
  idx   19  0x140313890 *  = feb51267c87231df  [RUNTIME]
  idx   20  0x140313898 *  = ae16c8fe30793108  [RUNTIME]
  idx   21  0x1403138a0 *  = ef29dd6cbddc0678  [RUNTIME]
  idx   22  0x1403138a8 *  = 900d979bcce0e8ab  [RUNTIME]
  idx   23  0x1403138b0 *  = c23adf5e497775e0  [RUNTIME]
  idx   24  0x1403138b8 *  = e84a0e0b6b75e44f  [RUNTIME]
  idx   25  0x1403138c0 *  = e5c864f92812c288  [RUNTIME]
  idx   26  0x1403138c8 *  = 0c6da91471a63244  [RUNTIME]
  idx   27  0x1403138d0 *  = 911bd88273eee9ca  [RUNTIME]
  idx   28  0x1403138d8 *  = a984b3817a0619d8  [RUNTIME]
  idx   29  0x1403138e0 *  = 9cb8d66fb0bfdd19  [RUNTIME]
  idx   30  0x1403138e8 *  = 0b8a926d97eae8ba  [RUNTIME]
  idx   31  0x1403138f0 *  = 37e9d5fe84990856  [RUNTIME]
  idx   32  0x1403138f8    = 1d99369d0eec0a71  [RUNTIME]
  idx   33  0x140313900 *  = 03dcbf78dd450bb3  [RUNTIME]
  idx   34  0x140313908 *  = 7779c0c806cdd9b0  [RUNTIME]
  idx   35  0x140313910 *  = d1c139e0c37660be  [RUNTIME]
  idx   36  0x140313918 *  = 38318903516f13a5  [RUNTIME]
  idx   37  0x140313920    = 3082e00ea441a4af  [RUNTIME]
  idx   38  0x140313928 *  = 2a307c6ad18536e4  [RUNTIME]
  idx   39  0x140313930 *  = d1b222b441616548  [RUNTIME]
  idx   40  0x140313938 *  = a8156501d193455a  [RUNTIME]
  idx   41  0x140313940 *  = 05ffc43ff4109ac4  [RUNTIME]
  idx   42  0x140313948 *  = 906cfa9e6f226152  [RUNTIME]
  idx   43  0x140313950 *  = 4b185d6abce051dd  [RUNTIME]
  idx   44  0x140313958 *  = c5ade90c693359b7  [RUNTIME]
  idx   45  0x140313960 *  = d30a3bfacc78f822  [RUNTIME]
  idx   46  0x140313968 *  = 1a9a831dc20ee968  [RUNTIME]
  idx   47  0x140313970 *  = 42606eb39f498df5  [RUNTIME]
  idx   48  0x140313978 *  = c709b9474a4c1ecf  [RUNTIME]
  idx   49  0x140313980 *  = 2d152d06c78d4e86  [RUNTIME]
  idx   50  0x140313988 *  = 56fb579db94c25dc  [RUNTIME]
  idx   51  0x140313990 *  = f84827c41023bfbd  [RUNTIME]
  idx   52  0x140313998    = 27c7176a82721a3e  [RUNTIME]
  idx   53  0x1403139a0    = 7d5feccb3907685c  [RUNTIME]
  idx   54  0x1403139a8 *  = 42724c70f78ca286  [RUNTIME]
  idx   55  0x1403139b0 *  = 157204feb1a129cd  [RUNTIME]
  idx   56  0x1403139b8    = a315f55f35feed69  [RUNTIME]
  idx   57  0x1403139c0 *  = 15c96569a6c82daf  [RUNTIME]
  idx   58  0x1403139c8 *  = d47aad2d1ba6e597  [RUNTIME]
  idx   59  0x1403139d0 *  = ab57e9b2a9dfea97  [RUNTIME]
  idx   60  0x1403139d8 *  = 35ba2d58a9ee130b  [RUNTIME]
  idx   61  0x1403139e0 *  = effe145f7b6c3c37  [RUNTIME]
  idx   62  0x1403139e8 *  = d016613e4aff3557  [RUNTIME]
  idx   63  0x1403139f0 *  = e83c58a39f1eb24b  [RUNTIME]
```

## 7. Last 32 qwords of table (verbatim dump)

```
  idx 2342  0x140318128 *  = 155035d145cfe0bd  [RUNTIME]
  idx 2343  0x140318130 *  = cdfb86ba38bd9af6  [RUNTIME]
  idx 2344  0x140318138 *  = 4f924d401696cdd9  [RUNTIME]
  idx 2345  0x140318140 *  = d00887348f188a0b  [RUNTIME]
  idx 2346  0x140318148 *  = b23214703668d4e3  [RUNTIME]
  idx 2347  0x140318150 *  = b53a7da2f1d4d201  [RUNTIME]
  idx 2348  0x140318158 *  = 179e802de818d697  [RUNTIME]
  idx 2349  0x140318160 *  = 5af149cdce0df46b  [RUNTIME]
  idx 2350  0x140318168 *  = 82419503ac969aaa  [RUNTIME]
  idx 2351  0x140318170 *  = ec2445c13a987344  [RUNTIME]
  idx 2352  0x140318178 *  = 0d4d495e671c9f65  [RUNTIME]
  idx 2353  0x140318180    = 68ffb0b9a1f01436  [RUNTIME]
  idx 2354  0x140318188 *  = e2851d2cef5ad5bc  [RUNTIME]
  idx 2355  0x140318190 *  = 83f2583a102bb968  [RUNTIME]
  idx 2356  0x140318198 *  = 52b7dfeb0484b96b  [RUNTIME]
  idx 2357  0x1403181a0 *  = eb8c831c40016f2a  [RUNTIME]
  idx 2358  0x1403181a8 *  = f46c91c5ce6974d5  [RUNTIME]
  idx 2359  0x1403181b0 *  = a7d2ead56aa4fa4f  [RUNTIME]
  idx 2360  0x1403181b8    = ceefe003b93e9baf  [RUNTIME]
  idx 2361  0x1403181c0 *  = 3132963282edbb4f  [RUNTIME]
  idx 2362  0x1403181c8 *  = c807c9645589488f  [RUNTIME]
  idx 2363  0x1403181d0 *  = 5b4992015fc186b7  [RUNTIME]
  idx 2364  0x1403181d8 *  = 1a53ddb0c2eb2962  [RUNTIME]
  idx 2365  0x1403181e0    = c99ccd52df4283e8  [RUNTIME]
  idx 2366  0x1403181e8    = 3b678eb1bb752447  [RUNTIME]
  idx 2367  0x1403181f0    = 7b92bb8fa7855567  [RUNTIME]
  idx 2368  0x1403181f8    = c199431ecd9dabed  [RUNTIME]
  idx 2369  0x140318200    = ca37b0f988aa2754  [RUNTIME]
  idx 2370  0x140318208    = 35dab8196c1a5dfc  [RUNTIME]
  idx 2371  0x140318210    = 27ca8474c6e87ae5  [RUNTIME]
  idx 2372  0x140318218 *  = 41af855197fb7e81  [RUNTIME]
  idx 2373  0x140318220 *  = 15b95835636b3423  [RUNTIME]
```

## 8. Verdict / table role

Table is a block of **obfuscated / runtime-populated slots**. At static image-load time it contains no direct pointers to driver code.  Each non-NULL qword is either an encrypted pointer blob or a pre-computed fmix64 API-name hash; the slot will be overwritten by the dyn-resolver (`MmGetSystemRoutineAddress` + fmix64) during `DriverEntry`.
