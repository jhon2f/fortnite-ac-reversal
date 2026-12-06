# EAC Devirt Chain Body Dedup — SHA-256 of normalized pseudocode

Generated: 2026-11-23 13:51:03

For every devirtualized chain, extracted the pseudocode block, normalized away per-chain noise (concrete VAs/constants → `<VA>`/`<CONST>`), and SHA-256'd the result.  Chains with identical hashes have **byte-literal-identical pseudocode after normalization** = true semantic duplicates.

## Summary

| binary | chains | unique body hashes | dedup ratio |
|---|---:|---:|---:|
| driver | 1993 | 1993 | 1.00x |
| bdll | 783 | 783 | 1.00x |
| adll | 585 | 322 | 1.82x |
| **TOTAL** | **3361** | **3098** | **1.08x** |

## driver — top-20 largest duplicate groups

| body SHA-256 (first 16) | member chains | sample VMENTER VAs |
|---|---:|---|
| `5cb4d658679b9340` | 1 | `0x14038d288` |
| `656a0e6e2891624a` | 1 | `0x14038d5d0` |
| `a63c84a4b70c7de0` | 1 | `0x14038d616` |
| `9ef2a47cf543dcce` | 1 | `0x14038d741` |
| `4c91251245853bb4` | 1 | `0x14038d787` |
| `4c6834f536336dc3` | 1 | `0x14038d80a` |
| `dc60b76650413e91` | 1 | `0x14038d918` |
| `1993e06e5c244b9a` | 1 | `0x14038d940` |
| `97b6f1ce4f61d1e6` | 1 | `0x14038da9e` |
| `295666b0f6af74d4` | 1 | `0x14038dada` |
| `ab81e937fb79a8e4` | 1 | `0x14038db57` |
| `5c4e560f28df320b` | 1 | `0x14038dbf6` |
| `9ac462eaba987402` | 1 | `0x14038dc32` |
| `07da8b4314c8cd97` | 1 | `0x14038dcec` |
| `2e1cc65f743b9382` | 1 | `0x14038dd37` |
| `0ef767bf7354e7be` | 1 | `0x14038ddb8` |
| `9e1808ed647bbd21` | 1 | `0x14038de22` |
| `286e198d79cf17b4` | 1 | `0x14038de5e` |
| `112b4a65f63dd1eb` | 1 | `0x14038de9a` |
| `c28f5f7485cf44f3` | 1 | `0x14038dfca` |

## bdll — top-20 largest duplicate groups

| body SHA-256 (first 16) | member chains | sample VMENTER VAs |
|---|---:|---|
| `0e4e5ff25d2ec53d` | 1 | `0x180390274` |
| `26720aebf9ca5ed0` | 1 | `0x180390532` |
| `aa665666d43cb153` | 1 | `0x1803905ff` |
| `8e018f9336c047de` | 1 | `0x180390643` |
| `eb3313c116708182` | 1 | `0x1803906db` |
| `db773a286e530033` | 1 | `0x180390718` |
| `d1ce5f25559d84e8` | 1 | `0x180390755` |
| `486e3b6d78ed2a84` | 1 | `0x180390792` |
| `26238229ed0945d7` | 1 | `0x1803907cf` |
| `2502152621717ee9` | 1 | `0x18039080d` |
| `c887ddd922790515` | 1 | `0x1803908db` |
| `9353bb76d8f6fed5` | 1 | `0x18039092d` |
| `01628778a287e233` | 1 | `0x18039095a` |
| `731c243183c067cb` | 1 | `0x180390997` |
| `1866bd54e39a4cdb` | 1 | `0x1803909bf` |
| `ccb3ffed2f5d8793` | 1 | `0x1803909fc` |
| `19bb815d39b44514` | 1 | `0x180390a95` |
| `261a05d805c16586` | 1 | `0x180390ad9` |
| `103c8253ebd9f081` | 1 | `0x180390b16` |
| `9f6a7e00dc706b02` | 1 | `0x180390cbb` |

## adll — top-20 largest duplicate groups

| body SHA-256 (first 16) | member chains | sample VMENTER VAs |
|---|---:|---|
| `e3b0c44298fc1c14` | 264 | `0x18221b0d3`, `0x18221b1de`, `0x18221b26c`, `0x18221b2db`, `0x18221b355`<br>_(…+259 more)_ |
| `e8478560887f039a` | 1 | `0x18221a125` |
| `5f5fe59bdb21edff` | 1 | `0x18221a313` |
| `418b44fd91cc534e` | 1 | `0x18221a355` |
| `3d2c7ae36104e172` | 1 | `0x18221a392` |
| `26475dc2e98c2d13` | 1 | `0x18221a3ba` |
| `8463614d6a5cfc1d` | 1 | `0x18221a3f7` |
| `f14ec92889c782d9` | 1 | `0x18221a439` |
| `4d6dc45a08e0adee` | 1 | `0x18221a466` |
| `7192e3deb57cfc0d` | 1 | `0x18221a4bd` |
| `ace077b3d4488315` | 1 | `0x18221a4ff` |
| `ddbb4710641c9f86` | 1 | `0x18221a561` |
| `e7f30ceece0f26df` | 1 | `0x18221a589` |
| `f940529b30ee04ba` | 1 | `0x18221a5e1` |
| `6c9a46d69ec7037b` | 1 | `0x18221a876` |
| `7ca71380dabb4911` | 1 | `0x18221a8b3` |
| `4556c44bc3ec3c19` | 1 | `0x18221a906` |
| `8d50c0a0be067240` | 1 | `0x18221a93d` |
| `6a350dd808d22672` | 1 | `0x18221a97a` |
| `c84dba10475194ff` | 1 | `0x18221a9ec` |

