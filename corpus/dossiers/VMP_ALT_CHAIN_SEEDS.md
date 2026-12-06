# EAC driver — alt-dispatcher chain walker (Stage 8)

- Target dispatcher: `0x14038d2b0`
- E8-rel32 call sites found: 2865
- FF15 indirect call sites found: 0
- Total call sites analysed: 2865
- Post-call `and rsp,-0x10; sub rsp,8; jmp rel32` pattern match: 2865/2865 (100.00%)
- Unique first-handler VAs (via post-call JMP): 2865

## Backward RAX-write classification (0x100 B window)

This tests the hypothesis that the alt VIP comes from caller RAX at VMENTER time. Classification of the latest RAX write preceding each call:

| Resolution method | Count | %-of-sites |
|---|---:|---:|
| `symbolic` | 2061 | 71.94% |
| `mov_mem` | 802 | 27.99% |
| `live_on_entry` | 2 | 0.07% |

## First-handler resolution via post-call JMP (ground truth)

Every alt VMENTER is uniformly followed by `and rsp,-0x10; sub rsp,8; jmp <first_handler>` — the JMP target is the true alt-chain entry. This resolves the first-handler VA independently of RAX.

| Metric | Value |
|---|---:|
| Call sites with ground-truth first handler | 2865 |
| Unique first-handler VAs | 2865 |
| First handler VA present in primary-pool key set (`primary_handler_full_keys.json`) | 0 |
| First handler VA starts with primary template signature `49 8b 04 24` | 1 |
| First handler VA present in VMP-LONG classified list | 0 |
| First handlers from which (K1,K2,K3) could be extracted | 0 |

## Sample alt chains (first 20 clean seeds)

Each row: VMENTER site → alt first handler → its local (K1,K2,K3).
A '3-hop graph walk' is architecturally not possible from static K-material alone: the primary K-formula `next = (K3 + K1 + VIP + dispatcher_base)` is only correct when VIP and dispatcher_base are known at that handler instance — both are dynamic. Confirmed by Stage 7 (0/64 sampled alt first handlers appeared in the primary K-table). The K-table for the alt pool is **non-uniform**.

| site_va | first_handler | in_primary_pool | K1 | K2 | K3 |
|---|---|:---:|---|---|---|

## Honest status of what remains unresolved

- Backward RAX analysis yielded: `imm64`/`imm32` resolved = 0, `lea_rip`/`lea_other` = 0, `mov_*_mem` = 802, `symbolic` = 2061, `live_on_entry` = 2.

- The task hypothesis that **the alt VIP comes from caller RAX at call time** is **not supported by the evidence**. Immediate-constant RAX writes within the 0x100 B backward window resolve only 0/2865 sites. The remainder are either symbolic (RAX derived from memory or registers) or `live_on_entry`.

- The correct resolution path is the **post-call JMP target**, which is universal across all 2,865 sites and gives the ground-truth first handler VA directly.

- The claim in `ALT_DISPATCHER_FULL_ANALYSIS.md` that the alt-chain initial VIP is set by `sub_0x14038d3bb` *inside* the alt dispatcher body is consistent with the empirical finding here: no inline seed, no caller-RAX pattern — the seed is produced after dispatch entry.

- Of 2865 unique first-handler VAs, 0 appear in the primary-pool key set, 1 start with the primary template signature `49 8b 04 24` (confirming they are handler entries), and 0 yielded a (K1,K2,K3) triple. Alt-only handlers are therefore 2865 / 2865 (100.0%).

## Full seed catalog (all 2,865 call sites)

| site_va | first_handler | post_jmp_ok | backward_method | writer_insn | in_primary_pool | in_long_list | K1 | K2 | K3 |
|---|---|:---:|---|---|:---:|:---:|---|---|---|
| `0x14038d4d7` | `0x1400af751` | yes | `mov_mem` | `mov rax, qword ptr [rsp + 0xf0]` | no | no | — | — | — |
| `0x14038d58a` | `0x14000af30` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14038d6ba` | `0x14173956b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x1a0]` | no | no | — | — | — |
| `0x14038d8ae` | `0x1400605f3` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14038d8e1` | `0x14002199f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14038d984` | `0x141d155ff` | yes | `symbolic` | `movabs rax, 0xc16b54338d570354` | no | no | — | — | — |
| `0x14038dc8b` | `0x14000e5b0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14038ddfc` | `0x14018c508` | yes | `symbolic` | `movabs rax, 0xe742702d67566a1e` | no | no | — | — | — |
| `0x14038dee3` | `0x141eafbf1` | yes | `symbolic` | `movabs rax, 0xf239bda45db861da` | no | no | — | — | — |
| `0x14038df25` | `0x14108945e` | yes | `symbolic` | `movabs rax, 0xf239bda45db861da` | no | no | — | — | — |
| `0x14038e00e` | `0x142688947` | yes | `symbolic` | `movabs rax, 0xbc0b98e4ba037e87` | no | no | — | — | — |
| `0x14038e273` | `0x1400a15e2` | yes | `symbolic` | `movabs rax, 0xec004ada69f861dc` | no | no | — | — | — |
| `0x14038e35b` | `0x141e5ae6e` | yes | `symbolic` | `movabs rax, 0x59624c1fc1f3c511` | no | no | — | — | — |
| `0x14038e415` | `0x141a27299` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14038e57e` | `0x1400af2f6` | yes | `symbolic` | `movabs rax, 0x829b135fed2ba080` | no | no | — | — | — |
| `0x14038e653` | `0x14000f5a0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14038e7f1` | `0x14000ffe5` | yes | `symbolic` | `movabs rax, 0x9fd3bdf34d1faf6` | no | no | — | — | — |
| `0x14038e8fd` | `0x140f8805b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14038ec25` | `0x141021834` | yes | `symbolic` | `movabs rax, 0x73c18e85642c30e6` | no | no | — | — | — |
| `0x14038ecc1` | `0x142909a59` | yes | `symbolic` | `movabs rax, 0x4b81afc05b07351` | no | no | — | — | — |
| `0x14038edd1` | `0x1413323f2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14038edff` | `0x141e0dcb0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14038ee93` | `0x140ebc26d` | yes | `symbolic` | `movabs rax, 0x2182145c2584fb56` | no | no | — | — | — |
| `0x14038f4a7` | `0x14122adf7` | yes | `symbolic` | `movabs rax, 0x8cb4e25d5a8d15e7` | no | no | — | — | — |
| `0x14038f5d9` | `0x141826403` | yes | `symbolic` | `movabs rax, 0x846ca857c686b916` | no | no | — | — | — |
| `0x14038f6b3` | `0x1428be94f` | yes | `symbolic` | `movabs rax, 0xd800908da1d1fe34` | no | no | — | — | — |
| `0x14038f831` | `0x14014f71a` | yes | `symbolic` | `movabs rax, 0x5c3c41d0126e26ab` | no | no | — | — | — |
| `0x14038f97b` | `0x141d74f5b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14038fc5a` | `0x141d23791` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403904c6` | `0x1401be1bc` | yes | `symbolic` | `movabs rax, 0x70926963c3098cb3` | no | no | — | — | — |
| `0x140390596` | `0x141e043c6` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403905ee` | `0x14011075c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403906ad` | `0x140012a0b` | yes | `symbolic` | `movabs rax, 0x1171dcd6963948c5` | no | no | — | — | — |
| `0x140390bbe` | `0x1401be886` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039120a` | `0x141366c7b` | yes | `symbolic` | `movabs rax, 0xaff3bec3b4b1736` | no | no | — | — | — |
| `0x1403912e8` | `0x142bbd35f` | yes | `symbolic` | `movabs rax, 0x8f9a4fbd6081da65` | no | no | — | — | — |
| `0x140391471` | `0x1401be399` | yes | `symbolic` | `movabs rax, 0xbc63fc34dd78d8e2` | no | no | — | — | — |
| `0x1403916e7` | `0x1421ff69a` | yes | `symbolic` | `movabs rax, 0x73e43e9ec9846f6b` | no | no | — | — | — |
| `0x1403919c8` | `0x140014f90` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140391a37` | `0x1400156ed` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140391e0a` | `0x1410a60ed` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140392207` | `0x140114728` | yes | `symbolic` | `movabs rax, 0x9ca564f59a336741` | no | no | — | — | — |
| `0x14039236b` | `0x14106eb63` | yes | `symbolic` | `movabs rax, 0xb1031c45253127b9` | no | no | — | — | — |
| `0x140392591` | `0x140f0147f` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140392a51` | `0x1415a8de8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140392b62` | `0x141cab87e` | yes | `symbolic` | `movabs rax, 0x92bd9c1426adda0` | no | no | — | — | — |
| `0x140392dc0` | `0x141d23687` | yes | `symbolic` | `movabs rax, 0x4385fcdc14e66d3e` | no | no | — | — | — |
| `0x140392e6d` | `0x14001875b` | yes | `symbolic` | `movabs rax, 0x48f1b9409ef6b67e` | no | no | — | — | — |
| `0x140393451` | `0x1421c0d01` | yes | `symbolic` | `movabs rax, 0x8418706778b975df` | no | no | — | — | — |
| `0x1403934d4` | `0x14150d34d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403935c5` | `0x141bfa739` | yes | `symbolic` | `movabs rax, 0xab9b10723cb0dd5d` | no | no | — | — | — |
| `0x1403935f3` | `0x142814f41` | yes | `symbolic` | `movabs rax, 0xab9b10723cb0dd5d` | no | no | — | — | — |
| `0x140393740` | `0x142b31db9` | yes | `symbolic` | `movabs rax, 0xcf3b5ae535a5e102` | no | no | — | — | — |
| `0x1403938ac` | `0x142945d6c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140393ac1` | `0x140019396` | yes | `symbolic` | `movabs rax, 0x1afe4521aa9c7ef8` | no | no | — | — | — |
| `0x140393dcd` | `0x142b53623` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039422a` | `0x14192fdcf` | yes | `symbolic` | `movabs rax, 0xf0d305a15f9d4da` | no | no | — | — | — |
| `0x1403945d3` | `0x140198f90` | yes | `symbolic` | `movabs rax, 0xada923d4eb7d86ca` | no | no | — | — | — |
| `0x1403946d7` | `0x141f50d1a` | yes | `symbolic` | `movabs rax, 0x182a9dc64198cd27` | no | no | — | — | — |
| `0x140394aac` | `0x1411c97b6` | yes | `symbolic` | `movabs rax, 0x8e4f9ea4dd367743` | no | no | — | — | — |
| `0x140394ae4` | `0x1424fed7b` | yes | `symbolic` | `movabs rax, 0x8e4f9ea4dd367743` | no | no | — | — | — |
| `0x140394b58` | `0x14000b245` | yes | `symbolic` | `movabs rax, 0xc3597b63c7ec61bd` | no | no | — | — | — |
| `0x140394d79` | `0x14005c070` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140394f93` | `0x14267dafd` | yes | `symbolic` | `movabs rax, 0x415c359058e8ee5` | no | no | — | — | — |
| `0x14039557c` | `0x1401d85cd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140395698` | `0x141feb1d5` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140395707` | `0x142533f6a` | yes | `symbolic` | `movabs rax, 0x76c7ffed928defb9` | no | no | — | — | — |
| `0x140395735` | `0x14232c0c2` | yes | `symbolic` | `movabs rax, 0x76c7ffed928defb9` | no | no | — | — | — |
| `0x140395759` | `0x1400263af` | yes | `symbolic` | `movabs rax, 0x76c7ffed928defb9` | no | no | — | — | — |
| `0x140395787` | `0x142485da8` | yes | `symbolic` | `movabs rax, 0x76c7ffed928defb9` | no | no | — | — | — |
| `0x140395aaf` | `0x141d69377` | yes | `symbolic` | `movabs rax, 0x286ac46c283cf0b8` | no | no | — | — | — |
| `0x140395bde` | `0x14107fef0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140395c1d` | `0x141c8e777` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140395c50` | `0x14003aa86` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140395c7e` | `0x14287edc2` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x1403960cb` | `0x14003b3bd` | yes | `symbolic` | `movabs rax, 0x54348183403c8869` | no | no | — | — | — |
| `0x14039640c` | `0x14203b66f` | yes | `symbolic` | `movabs rax, 0xda5dbfd5e2f495ff` | no | no | — | — | — |
| `0x14039647b` | `0x141c309b3` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403964ea` | `0x1424be054` | yes | `symbolic` | `movabs rax, 0xed0012aa61e8ff47` | no | no | — | — | — |
| `0x1403965ba` | `0x142077c7c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039663d` | `0x140049614` | yes | `symbolic` | `movabs rax, 0xd9644c585db8345e` | no | no | — | — | — |
| `0x140396670` | `0x1423d3f54` | yes | `symbolic` | `movabs rax, 0xd9644c585db8345e` | no | no | — | — | — |
| `0x14039697e` | `0x14123aca8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140396d94` | `0x141adb882` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140396e12` | `0x142724c85` | yes | `symbolic` | `movabs rax, 0x8fcf9b900e1859ae` | no | no | — | — | — |
| `0x140396eb7` | `0x142930b30` | yes | `symbolic` | `movabs rax, 0xe9b836a48f9d3d8` | no | no | — | — | — |
| `0x140396ee5` | `0x1423dbc8a` | yes | `symbolic` | `movabs rax, 0xe9b836a48f9d3d8` | no | no | — | — | — |
| `0x140396f22` | `0x14185ac81` | yes | `symbolic` | `movabs rax, 0xe9b836a48f9d3d8` | no | no | — | — | — |
| `0x140396f91` | `0x141f86cde` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140397005` | `0x141151b20` | yes | `symbolic` | `movabs rax, 0x2bee9b5009adce3b` | no | no | — | — | — |
| `0x140397317` | `0x14004569c` | yes | `symbolic` | `movabs rax, 0xf8fc26a9db502ac1` | no | no | — | — | — |
| `0x14039744e` | `0x1400e7103` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039747c` | `0x1401859ab` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403974b4` | `0x1414f6a5a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140397646` | `0x140138ada` | yes | `symbolic` | `movabs rax, 0xa843cf9d0c505910` | no | no | — | — | — |
| `0x1403976da` | `0x14130d100` | yes | `symbolic` | `movabs rax, 0xae2d6f2afeeb4a74` | no | no | — | — | — |
| `0x14039799f` | `0x14003a5de` | yes | `symbolic` | `movabs rax, 0xcbb4a2f225f2fbe4` | no | no | — | — | — |
| `0x1403979b9` | `0x140049b0b` | yes | `symbolic` | `movabs rax, 0xcbb4a2f225f2fbe4` | no | no | — | — | — |
| `0x140397a69` | `0x141e4b11e` | yes | `mov_mem` | `mov rax, qword ptr gs:[rax]` | no | no | — | — | — |
| `0x140397ab5` | `0x1400d7b2a` | yes | `mov_mem` | `mov rax, qword ptr gs:[rax]` | no | no | — | — | — |
| `0x140397c0d` | `0x1400b01f0` | yes | `symbolic` | `movabs rax, 0x5a40252013c4f146` | no | no | — | — | — |
| `0x140397e88` | `0x142690aa8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140397fae` | `0x1400576b4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039818e` | `0x1412eefae` | yes | `symbolic` | `movabs rax, 0xa9f494ee47291fb5` | no | no | — | — | — |
| `0x14039825c` | `0x141fa3c8b` | yes | `symbolic` | `movabs rax, 0x41f6c7666d7c29f5` | no | no | — | — | — |
| `0x1403983ef` | `0x140057b30` | yes | `symbolic` | `movabs rax, 0x721e90e7e75cce6b` | no | no | — | — | — |
| `0x14039842e` | `0x141e1022e` | yes | `symbolic` | `movabs rax, 0x721e90e7e75cce6b` | no | no | — | — | — |
| `0x1403985ac` | `0x1400585ad` | yes | `symbolic` | `movabs rax, 0x50e9a47a79440c91` | no | no | — | — | — |
| `0x1403986f7` | `0x1401836eb` | yes | `symbolic` | `movabs rax, 0xbd9e299134cf8a15` | no | no | — | — | — |
| `0x140398a4c` | `0x14005bac8` | yes | `symbolic` | `movabs rax, 0xb3c6cbf722ba01c0` | no | no | — | — | — |
| `0x140398dc7` | `0x1400c1771` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140398dff` | `0x140f2827b` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140398ecf` | `0x14005c42d` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140398f02` | `0x141940203` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140398fd7` | `0x142483544` | yes | `symbolic` | `movabs rax, 0xae09e6ba088ef035` | no | no | — | — | — |
| `0x140398ff6` | `0x14005d7a5` | yes | `symbolic` | `movabs rax, 0xae09e6ba088ef035` | no | no | — | — | — |
| `0x1403990ba` | `0x1400dbb5f` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14039922a` | `0x1420cd2e4` | yes | `symbolic` | `movabs rax, 0x9d9b06581f1bc02` | no | no | — | — | — |
| `0x140399369` | `0x141cefd37` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403993e6` | `0x14253dc06` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140399523` | `0x14010aaf6` | yes | `symbolic` | `movabs rax, 0x9f8ee7e130e1b87e` | no | no | — | — | — |
| `0x140399cbb` | `0x141c72036` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140399d25` | `0x1401cdd8f` | yes | `symbolic` | `movabs rax, 0x21502b53b42528f4` | no | no | — | — | — |
| `0x140399d99` | `0x1400611b7` | yes | `symbolic` | `movabs rax, 0xad8f3671f614cf14` | no | no | — | — | — |
| `0x140399df4` | `0x140068aa5` | yes | `symbolic` | `movabs rax, 0xd2e4dc0b0c748726` | no | no | — | — | — |
| `0x140399e3b` | `0x14170675f` | yes | `symbolic` | `movabs rax, 0xd2e4dc0b0c748726` | no | no | — | — | — |
| `0x140399ecd` | `0x1418f5f26` | yes | `symbolic` | `movabs rax, 0xf48bd7cd197f03ca` | no | no | — | — | — |
| `0x14039a1ed` | `0x142259f66` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039a32a` | `0x140fa0ec1` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039a42f` | `0x1427e23fe` | yes | `symbolic` | `movabs rax, 0x4a8db914d110c571` | no | no | — | — | — |
| `0x14039a76b` | `0x14006c9d1` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14039aa99` | `0x141251e66` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039aac7` | `0x1419909c9` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039aaff` | `0x140076b4b` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039ab32` | `0x14010ee6e` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039ac69` | `0x14219b4b0` | yes | `symbolic` | `movabs rax, 0x536de11082e4e278` | no | no | — | — | — |
| `0x14039acef` | `0x1426cafc5` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14039adba` | `0x141811d59` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039ade8` | `0x1429fdd6b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039b017` | `0x140efff4e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039b15f` | `0x1401c8a8d` | yes | `symbolic` | `movabs rax, 0x8fce18057f5f74a8` | no | no | — | — | — |
| `0x14039b532` | `0x1400d8a42` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14039b65a` | `0x141569ac0` | yes | `symbolic` | `movabs rax, 0xfcf7e056ae662e76` | no | no | — | — | — |
| `0x14039b6ce` | `0x140174ffd` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14039b92f` | `0x140051cc5` | yes | `symbolic` | `movabs rax, 0x843ec416596ff1a6` | no | no | — | — | — |
| `0x14039b9a8` | `0x140181a61` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039b9e0` | `0x1426a7183` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039bdd7` | `0x14295cf8a` | yes | `symbolic` | `movabs rax, 0xe3941ad6e8aaadf8` | no | no | — | — | — |
| `0x14039bec8` | `0x140089a46` | yes | `symbolic` | `movabs rax, 0xd26eafc04293e079` | no | no | — | — | — |
| `0x14039bf8f` | `0x1418d41bf` | yes | `symbolic` | `movabs rax, 0x207a6e51bbb0da73` | no | no | — | — | — |
| `0x14039bfd6` | `0x14136e016` | yes | `symbolic` | `movabs rax, 0x207a6e51bbb0da73` | no | no | — | — | — |
| `0x14039c09f` | `0x14007d8fe` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14039c1f9` | `0x140061e74` | yes | `symbolic` | `movabs rax, 0x850b99b0b8ef89fa` | no | no | — | — | — |
| `0x14039c424` | `0x1401bdffb` | yes | `symbolic` | `movabs rax, 0xf945706366341b09` | no | no | — | — | — |
| `0x14039c679` | `0x1402478e1` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14039c749` | `0x1400d7ed0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14039c77c` | `0x140079aba` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14039c8a7` | `0x1400158ee` | yes | `symbolic` | `movabs rax, 0xd8d88c090c4490a` | no | no | — | — | — |
| `0x14039cc9d` | `0x140235472` | yes | `symbolic` | `movabs rax, 0x7c9e9b6ff3ccc06` | no | no | — | — | — |
| `0x14039ce26` | `0x1425ce175` | yes | `symbolic` | `movabs rax, 0x8699a0b0e4e1aae9` | no | no | — | — | — |
| `0x14039ce9a` | `0x1400beb1f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039cf3b` | `0x14007eaf3` | yes | `symbolic` | `movabs rax, 0xb1265927a5271bc1` | no | no | — | — | — |
| `0x14039d015` | `0x1401104bb` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039d1c4` | `0x1400a5a01` | yes | `symbolic` | `movabs rax, 0x4e60efbe9a02430` | no | no | — | — | — |
| `0x14039d23d` | `0x14267da68` | yes | `symbolic` | `movabs rax, 0x5fae2ae5dee2534c` | no | no | — | — | — |
| `0x14039d26b` | `0x142160de4` | yes | `symbolic` | `movabs rax, 0x5fae2ae5dee2534c` | no | no | — | — | — |
| `0x14039d29e` | `0x141cb3054` | yes | `symbolic` | `movabs rax, 0x5fae2ae5dee2534c` | no | no | — | — | — |
| `0x14039d633` | `0x1427c1b90` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14039d807` | `0x14267daa3` | yes | `symbolic` | `movabs rax, 0x84c9cc6e1d64bdb7` | no | no | — | — | — |
| `0x14039da03` | `0x14023ea9b` | yes | `symbolic` | `movabs rax, 0xbdb4554346e5a736` | no | no | — | — | — |
| `0x14039da77` | `0x140045814` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039dfe3` | `0x1424f31fe` | yes | `symbolic` | `movabs rax, 0x6007065e8a4d7ed5` | no | no | — | — | — |
| `0x14039e020` | `0x14005fa36` | yes | `symbolic` | `movabs rax, 0x6007065e8a4d7ed5` | no | no | — | — | — |
| `0x14039e0ad` | `0x14242b4e7` | yes | `symbolic` | `movabs rax, 0x5f002274287632b2` | no | no | — | — | — |
| `0x14039e1df` | `0x1421a3d2d` | yes | `symbolic` | `movabs rax, 0x3ddf8c6e853ddc2d` | no | no | — | — | — |
| `0x14039e221` | `0x141e62162` | yes | `symbolic` | `movabs rax, 0x3ddf8c6e853ddc2d` | no | no | — | — | — |
| `0x14039e5a6` | `0x141441479` | yes | `symbolic` | `movabs rax, 0xdca53fbdfedd6f91` | no | no | — | — | — |
| `0x14039e7d8` | `0x141fa2591` | yes | `symbolic` | `movabs rax, 0x4e1ade886b5c94f2` | no | no | — | — | — |
| `0x14039e84c` | `0x14289aea7` | yes | `symbolic` | `movabs rax, 0xfc91e213d904d1ea` | no | no | — | — | — |
| `0x14039e8d4` | `0x141fa5627` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14039e9ba` | `0x1401718d2` | yes | `symbolic` | `movabs rax, 0x72d927516dd088f9` | no | no | — | — | — |
| `0x14039e9ed` | `0x142421593` | yes | `symbolic` | `movabs rax, 0x72d927516dd088f9` | no | no | — | — | — |
| `0x14039ea75` | `0x14023ffef` | yes | `symbolic` | `movabs rax, 0x2622b87d635311dc` | no | no | — | — | — |
| `0x14039eb16` | `0x14136a45e` | yes | `symbolic` | `movabs rax, 0x73fc20d623a032d2` | no | no | — | — | — |
| `0x14039eb44` | `0x1400852d3` | yes | `symbolic` | `movabs rax, 0x73fc20d623a032d2` | no | no | — | — | — |
| `0x14039eb7c` | `0x141646ac8` | yes | `symbolic` | `movabs rax, 0x73fc20d623a032d2` | no | no | — | — | — |
| `0x14039ee0b` | `0x14005e694` | yes | `symbolic` | `movabs rax, 0x3182a5a29de81a4d` | no | no | — | — | — |
| `0x14039ef5b` | `0x1416fef7c` | yes | `symbolic` | `movabs rax, 0xe82b8b843d02a8bd` | no | no | — | — | — |
| `0x14039efe3` | `0x1401dde2a` | yes | `symbolic` | `movabs rax, 0x5d557539dedf470c` | no | no | — | — | — |
| `0x14039f221` | `0x141f58c0f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039f259` | `0x14210381d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14039f3ed` | `0x142a63ce0` | yes | `symbolic` | `movabs rax, 0xa5a744081933d2f0` | no | no | — | — | — |
| `0x14039f44a` | `0x14153a801` | yes | `symbolic` | `movabs rax, 0xa5a744081933d2f0` | no | no | — | — | — |
| `0x14039f740` | `0x141e6ed42` | yes | `symbolic` | `movabs rax, 0xc02a1aa7122e02be` | no | no | — | — | — |
| `0x14039f81b` | `0x14008199d` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14039fc0c` | `0x14123ac1a` | yes | `symbolic` | `movabs rax, 0x6acb19cf789397ae` | no | no | — | — | — |
| `0x14039fca7` | `0x1401ae1f6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14039fefd` | `0x1417b584a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14039ffb9` | `0x14204cda4` | yes | `symbolic` | `movabs rax, 0xb852205a5898ee33` | no | no | — | — | — |
| `0x1403a0297` | `0x14005d7da` | yes | `symbolic` | `movabs rax, 0xbc34df060241ddad` | no | no | — | — | — |
| `0x1403a03aa` | `0x14168c214` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xe8]` | no | no | — | — | — |
| `0x1403a0428` | `0x141aa2245` | yes | `symbolic` | `movabs rax, 0x1836a0b042d22624` | no | no | — | — | — |
| `0x1403a08c6` | `0x1419bff80` | yes | `symbolic` | `movabs rax, 0x39ec305e64e8625f` | no | no | — | — | — |
| `0x1403a0d4c` | `0x1402476dd` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403a1060` | `0x14112761a` | yes | `symbolic` | `movabs rax, 0xbb02ff95e2f575b7` | no | no | — | — | — |
| `0x1403a1367` | `0x142351a9a` | yes | `symbolic` | `movabs rax, 0x7347ac726255df7e` | no | no | — | — | — |
| `0x1403a1548` | `0x1400ec780` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403a16d3` | `0x1400b7531` | yes | `symbolic` | `movabs rax, 0x77f6d0615163f0a4` | no | no | — | — | — |
| `0x1403a1701` | `0x14020c6b9` | yes | `symbolic` | `movabs rax, 0x77f6d0615163f0a4` | no | no | — | — | — |
| `0x1403a18e4` | `0x14203b647` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xa0]` | no | no | — | — | — |
| `0x1403a1a6f` | `0x14019fb57` | yes | `symbolic` | `movabs rax, 0xe6d475170d1a64f` | no | no | — | — | — |
| `0x1403a1c7b` | `0x140045932` | yes | `symbolic` | `movabs rax, 0x246b231129973fa7` | no | no | — | — | — |
| `0x1403a1de7` | `0x1429f92f7` | yes | `symbolic` | `movabs rax, 0x674d501722991e85` | no | no | — | — | — |
| `0x1403a1e29` | `0x1422f8a14` | yes | `symbolic` | `movabs rax, 0x674d501722991e85` | no | no | — | — | — |
| `0x1403a1efc` | `0x1427adbae` | yes | `symbolic` | `movabs rax, 0x809fd495710d692b` | no | no | — | — | — |
| `0x1403a1fde` | `0x141c82e45` | yes | `symbolic` | `movabs rax, 0x52bbddd4c2bb53df` | no | no | — | — | — |
| `0x1403a2270` | `0x140ed0bf7` | yes | `symbolic` | `movabs rax, 0xd031d6bf1bf78a64` | no | no | — | — | — |
| `0x1403a22ee` | `0x14014ec07` | yes | `symbolic` | `movabs rax, 0x65d4be104d14e2c8` | no | no | — | — | — |
| `0x1403a24a1` | `0x1412f942f` | yes | `symbolic` | `movabs rax, 0xa6c868a426b577cc` | no | no | — | — | — |
| `0x1403a2556` | `0x141956268` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403a28b8` | `0x140115c08` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403a2a72` | `0x14293b997` | yes | `symbolic` | `movabs rax, 0x388e32bcc576e724` | no | no | — | — | — |
| `0x1403a2b0e` | `0x140093e0b` | yes | `symbolic` | `movabs rax, 0x38861b9e5fbc6aa6` | no | no | — | — | — |
| `0x1403a2ee6` | `0x141367eda` | yes | `symbolic` | `movabs rax, 0x7314025a0adf2e2c` | no | no | — | — | — |
| `0x1403a2f48` | `0x1402480e9` | yes | `symbolic` | `movabs rax, 0x7314025a0adf2e2c` | no | no | — | — | — |
| `0x1403a3157` | `0x14222ed45` | yes | `symbolic` | `movabs rax, 0xff56d6bad6d756e8` | no | no | — | — | — |
| `0x1403a327b` | `0x141d7e1bf` | yes | `symbolic` | `movabs rax, 0x664385915ed52b05` | no | no | — | — | — |
| `0x1403a35f1` | `0x141140791` | yes | `symbolic` | `movabs rax, 0xe3d1f683fd73bfa8` | no | no | — | — | — |
| `0x1403a361f` | `0x14221be97` | yes | `symbolic` | `movabs rax, 0xe3d1f683fd73bfa8` | no | no | — | — | — |
| `0x1403a364d` | `0x1401a8b23` | yes | `symbolic` | `movabs rax, 0xe3d1f683fd73bfa8` | no | no | — | — | — |
| `0x1403a3702` | `0x1426e48c9` | yes | `symbolic` | `movabs rax, 0x9ac461c28a55dc7b` | no | no | — | — | — |
| `0x1403a38a8` | `0x1400d766c` | yes | `symbolic` | `rdmsr ` | no | no | — | — | — |
| `0x1403a38d6` | `0x142ae7830` | yes | `symbolic` | `rdmsr ` | no | no | — | — | — |
| `0x1403a3a32` | `0x14001618f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403a3e4d` | `0x14291d9d6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x19c]` | no | no | — | — | — |
| `0x1403a3e7b` | `0x141c647fe` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x19c]` | no | no | — | — | — |
| `0x1403a4020` | `0x14010b2cb` | yes | `symbolic` | `movabs rax, 0x219ae248c5c4a081` | no | no | — | — | — |
| `0x1403a41a4` | `0x141e10179` | yes | `symbolic` | `movabs rax, 0x508e1b92727519e5` | no | no | — | — | — |
| `0x1403a41c3` | `0x1400a3cfc` | yes | `symbolic` | `movabs rax, 0x508e1b92727519e5` | no | no | — | — | — |
| `0x1403a41f1` | `0x14268f75c` | yes | `symbolic` | `movabs rax, 0x508e1b92727519e5` | no | no | — | — | — |
| `0x1403a4328` | `0x1416321e1` | yes | `symbolic` | `movabs rax, 0x2704b1a27a6376a` | no | no | — | — | — |
| `0x1403a435b` | `0x14011a566` | yes | `symbolic` | `movabs rax, 0x2704b1a27a6376a` | no | no | — | — | — |
| `0x1403a4456` | `0x1423f1a31` | yes | `symbolic` | `movabs rax, 0x9f3e80c4516e7647` | no | no | — | — | — |
| `0x1403a44c5` | `0x142916dc7` | yes | `symbolic` | `movabs rax, 0xdcb463b2fed8fa7e` | no | no | — | — | — |
| `0x1403a4950` | `0x14010a1f9` | yes | `symbolic` | `movabs rax, 0xe620180d9841ad02` | no | no | — | — | — |
| `0x1403a4c65` | `0x140eadb6d` | yes | `symbolic` | `movabs rax, 0x99070ae1b75cce05` | no | no | — | — | — |
| `0x1403a4c98` | `0x14276260b` | yes | `symbolic` | `movabs rax, 0x99070ae1b75cce05` | no | no | — | — | — |
| `0x1403a4d16` | `0x1400c3e2e` | yes | `symbolic` | `movabs rax, 0x62eaf73a7bcf7307` | no | no | — | — | — |
| `0x1403a4d9e` | `0x1417c1447` | yes | `symbolic` | `movabs rax, 0x7bbae10a928bd522` | no | no | — | — | — |
| `0x1403a5094` | `0x142574920` | yes | `symbolic` | `movabs rax, 0x9bb5967e8d1a86f3` | no | no | — | — | — |
| `0x1403a562a` | `0x1401dda5c` | yes | `symbolic` | `movabs rax, 0x898cb79d97dc9ebe` | no | no | — | — | — |
| `0x1403a57b1` | `0x140222006` | yes | `symbolic` | `movabs rax, 0x463ea37167f76186` | no | no | — | — | — |
| `0x1403a582f` | `0x142832084` | yes | `symbolic` | `movabs rax, 0xb3d69acc3e77769d` | no | no | — | — | — |
| `0x1403a5867` | `0x14111ffba` | yes | `symbolic` | `movabs rax, 0xb3d69acc3e77769d` | no | no | — | — | — |
| `0x1403a58bd` | `0x1400aea34` | yes | `symbolic` | `movabs rax, 0xb2a018206f0d46df` | no | no | — | — | — |
| `0x1403a59ee` | `0x1419aa249` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403a5a08` | `0x1400af43d` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403a5b4e` | `0x1425f290e` | yes | `symbolic` | `movabs rax, 0x55c1ebe5e19ebfdb` | no | no | — | — | — |
| `0x1403a5bcc` | `0x141d01d7a` | yes | `symbolic` | `movabs rax, 0x25150f128f3a8b4e` | no | no | — | — | — |
| `0x1403a5c2c` | `0x1400b04c1` | yes | `symbolic` | `movabs rax, 0xcbb621b58c3e979a` | no | no | — | — | — |
| `0x1403a5db7` | `0x14016be94` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403a5e23` | `0x1400b059a` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403a5fb8` | `0x1429cc933` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403a5fd2` | `0x1400b0665` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403a6087` | `0x1400b0767` | yes | `symbolic` | `movabs rax, 0xe79dc3d88c927c4f` | no | no | — | — | — |
| `0x1403a60f1` | `0x14231439c` | yes | `symbolic` | `movabs rax, 0xe42c703963b188fd` | no | no | — | — | — |
| `0x1403a633d` | `0x1424ed98f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403a6467` | `0x142b6badd` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403a67d5` | `0x141a04bd5` | yes | `symbolic` | `movabs rax, 0xee38952ab470afa5` | no | no | — | — | — |
| `0x1403a69fd` | `0x14169fcd1` | yes | `symbolic` | `movabs rax, 0x36efba28ebb670db` | no | no | — | — | — |
| `0x1403a6c73` | `0x141093e65` | yes | `symbolic` | `movabs rax, 0x16f0921280debf41` | no | no | — | — | — |
| `0x1403a6ee1` | `0x14003bbad` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403a73ac` | `0x1400b9506` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403a7681` | `0x1400b5ca3` | yes | `symbolic` | `movabs rax, 0xbfea52fee46922e5` | no | no | — | — | — |
| `0x1403a7fd9` | `0x142b814db` | yes | `symbolic` | `movabs rax, 0x1788fc2edcdaaef8` | no | no | — | — | — |
| `0x1403a800c` | `0x14019fedb` | yes | `symbolic` | `movabs rax, 0x1788fc2edcdaaef8` | no | no | — | — | — |
| `0x1403a80c1` | `0x1429fdc90` | yes | `symbolic` | `movabs rax, 0xf78763ce13aafeba` | no | no | — | — | — |
| `0x1403a80fe` | `0x1414239c8` | yes | `symbolic` | `movabs rax, 0xf78763ce13aafeba` | no | no | — | — | — |
| `0x1403a81c5` | `0x1400428ec` | yes | `symbolic` | `movabs rax, 0x5b4c890a7925239b` | no | no | — | — | — |
| `0x1403a8325` | `0x1400b7734` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403a84cf` | `0x1428e5492` | yes | `symbolic` | `movabs rax, 0x4d18b5f044d1336f` | no | no | — | — | — |
| `0x1403a8585` | `0x141282f74` | yes | `symbolic` | `movabs rax, 0xd4316b909acdfb4d` | no | no | — | — | — |
| `0x1403a8670` | `0x1400b938c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403a88b9` | `0x14003b5cd` | yes | `symbolic` | `movabs rax, 0xf49cfb876ee8909a` | no | no | — | — | — |
| `0x1403a8aa1` | `0x1401beca2` | yes | `symbolic` | `movabs rax, 0x11141bbddd810116` | no | no | — | — | — |
| `0x1403a8c80` | `0x1420fadc3` | yes | `live_on_entry` | `—` | no | no | — | — | — |
| `0x1403a90a5` | `0x1414e735a` | yes | `symbolic` | `movabs rax, 0x2d060725a50ea283` | no | no | — | — | — |
| `0x1403a923b` | `0x14009c222` | yes | `symbolic` | `movabs rax, 0x774a0a2532067e63` | no | no | — | — | — |
| `0x1403a95dd` | `0x14155e25c` | yes | `symbolic` | `movabs rax, 0x21aa0451bb469f42` | no | no | — | — | — |
| `0x1403a964c` | `0x140019bb0` | yes | `symbolic` | `movabs rax, 0x33a18ee46e90c1a3` | no | no | — | — | — |
| `0x1403a9ed1` | `0x142068ff2` | yes | `symbolic` | `movabs rax, 0xfd9316311edcd257` | no | no | — | — | — |
| `0x1403a9fbd` | `0x142a592d8` | yes | `symbolic` | `movabs rax, 0x994fdc8edbcd76cb` | no | no | — | — | — |
| `0x1403aa0a8` | `0x142604814` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403aa337` | `0x1401d0493` | yes | `symbolic` | `movabs rax, 0xb6bc881991a1fd1f` | no | no | — | — | — |
| `0x1403aa3a1` | `0x1400c1f08` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403aa654` | `0x1400befce` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403aa96e` | `0x14023ac87` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403aab2c` | `0x14258c14f` | yes | `symbolic` | `movabs rax, 0x4f7dd0eb5291f58f` | no | no | — | — | — |
| `0x1403aac3d` | `0x141180a7d` | yes | `symbolic` | `movabs rax, 0x42ea105b7754ee05` | no | no | — | — | — |
| `0x1403aaf62` | `0x140214e7b` | yes | `symbolic` | `movabs rax, 0x196639103cb6848c` | no | no | — | — | — |
| `0x1403ab0ab` | `0x142719d10` | yes | `symbolic` | `movabs rax, 0x78322f9724277c5` | no | no | — | — | — |
| `0x1403ab124` | `0x1400b9525` | yes | `symbolic` | `movabs rax, 0x4cb113177df903c7` | no | no | — | — | — |
| `0x1403ab1cf` | `0x140132a11` | yes | `symbolic` | `movabs rax, 0x1af2d3ebd23d23f3` | no | no | — | — | — |
| `0x1403ab786` | `0x1400c5f10` | yes | `symbolic` | `movabs rax, 0xdab1c207b05af4e7` | no | no | — | — | — |
| `0x1403ab7a0` | `0x1400c72be` | yes | `symbolic` | `movabs rax, 0xdab1c207b05af4e7` | no | no | — | — | — |
| `0x1403ab7ba` | `0x1400cc41d` | yes | `symbolic` | `movabs rax, 0xdab1c207b05af4e7` | no | no | — | — | — |
| `0x1403ab952` | `0x141cdd86f` | yes | `symbolic` | `movabs rax, 0x904193506c1b6c0` | no | no | — | — | — |
| `0x1403abb19` | `0x14207d720` | yes | `symbolic` | `movabs rax, 0x71453e07866dd201` | no | no | — | — | — |
| `0x1403abbb0` | `0x140212eab` | yes | `symbolic` | `movabs rax, 0xed62edb6426c30dc` | no | no | — | — | — |
| `0x1403abc65` | `0x141abe5d4` | yes | `symbolic` | `movabs rax, 0x26e2cb06a0ffc245` | no | no | — | — | — |
| `0x1403abf8b` | `0x1401856a8` | yes | `symbolic` | `movabs rax, 0x4eb4677acdbd6271` | no | no | — | — | — |
| `0x1403ac010` | `0x141f47eba` | yes | `symbolic` | `movabs rax, 0x77e16e57f5af7fee` | no | no | — | — | — |
| `0x1403ac054` | `0x14197a406` | yes | `symbolic` | `movabs rax, 0x77e16e57f5af7fee` | no | no | — | — | — |
| `0x1403ac3be` | `0x14010d6a5` | yes | `symbolic` | `movabs rax, 0x3129d58374213dcf` | no | no | — | — | — |
| `0x1403ac400` | `0x1401e300a` | yes | `symbolic` | `movabs rax, 0x3129d58374213dcf` | no | no | — | — | — |
| `0x1403ac456` | `0x14118cb53` | yes | `symbolic` | `movabs rax, 0x3129d58374213dcf` | no | no | — | — | — |
| `0x1403ac547` | `0x140112be9` | yes | `symbolic` | `movabs rax, 0xb7403eb39a4b3e2d` | no | no | — | — | — |
| `0x1403ac575` | `0x141990a86` | yes | `symbolic` | `movabs rax, 0xb7403eb39a4b3e2d` | no | no | — | — | — |
| `0x1403ac6d1` | `0x140076045` | yes | `symbolic` | `movabs rax, 0x5c1252188896d66d` | no | no | — | — | — |
| `0x1403ac8b6` | `0x141aa7f04` | yes | `symbolic` | `movabs rax, 0x9200f3844b9c019d` | no | no | — | — | — |
| `0x1403ac980` | `0x1428e6796` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403aca26` | `0x142664fba` | yes | `symbolic` | `movabs rax, 0xb9fb4be801111a52` | no | no | — | — | — |
| `0x1403aca59` | `0x141ab6599` | yes | `symbolic` | `movabs rax, 0xb9fb4be801111a52` | no | no | — | — | — |
| `0x1403accef` | `0x141adf8a1` | yes | `symbolic` | `movabs rax, 0xd9a5a4f3e7789c5a` | no | no | — | — | — |
| `0x1403acda7` | `0x140197c31` | yes | `symbolic` | `movabs rax, 0x21334af8fbd219d` | no | no | — | — | — |
| `0x1403acec0` | `0x1416a4acf` | yes | `symbolic` | `movabs rax, 0x9cff32ece3b14f13` | no | no | — | — | — |
| `0x1403ad0ca` | `0x140fcc972` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ad0ee` | `0x1400cf58d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ad29c` | `0x1414d978b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ad39b` | `0x1421a41cd` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403ad69c` | `0x14130bc6c` | yes | `symbolic` | `movabs rax, 0x84a2628eeeee1b31` | no | no | — | — | — |
| `0x1403ad70b` | `0x140172130` | yes | `symbolic` | `movabs rax, 0x9e4128a23820e0c7` | no | no | — | — | — |
| `0x1403ad761` | `0x1400cfb50` | yes | `symbolic` | `movabs rax, 0x91b2562281e8dfa5` | no | no | — | — | — |
| `0x1403ad816` | `0x141507ec2` | yes | `symbolic` | `movabs rax, 0xec010dae3688f94e` | no | no | — | — | — |
| `0x1403ad97c` | `0x142ad6221` | yes | `symbolic` | `movabs rax, 0x78b680de722131e2` | no | no | — | — | — |
| `0x1403adc4b` | `0x142752869` | yes | `symbolic` | `movabs rax, 0xf2e38a550e7ba0be` | no | no | — | — | — |
| `0x1403add78` | `0x1400d247a` | yes | `symbolic` | `movabs rax, 0x28b5ee0a9e7ecae` | no | no | — | — | — |
| `0x1403ade9f` | `0x1425d4ec0` | yes | `symbolic` | `movabs rax, 0x7762d2b0f6bd2c7e` | no | no | — | — | — |
| `0x1403adecd` | `0x1400377d9` | yes | `symbolic` | `movabs rax, 0x7762d2b0f6bd2c7e` | no | no | — | — | — |
| `0x1403adfa1` | `0x141634ffb` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403ae06d` | `0x14277aa1e` | yes | `symbolic` | `movabs rax, 0x69d6150723b91cbf` | no | no | — | — | — |
| `0x1403ae0f6` | `0x1427525ea` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403ae921` | `0x141460701` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403aecb8` | `0x1421be74a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403aecd2` | `0x1400d9010` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403aeff7` | `0x142ac69c8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403af369` | `0x1400da228` | yes | `symbolic` | `movabs rax, 0x125f0eead371ff05` | no | no | — | — | — |
| `0x1403af3ee` | `0x1400dc0ec` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403af480` | `0x1429707c4` | yes | `symbolic` | `movabs rax, 0x503fc1b44fa33a39` | no | no | — | — | — |
| `0x1403af564` | `0x1401944fa` | yes | `symbolic` | `movabs rax, 0x6b98d8393941624d` | no | no | — | — | — |
| `0x1403af7b8` | `0x140180277` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403af9c1` | `0x142bb6ebb` | yes | `symbolic` | `movabs rax, 0x95caedb830757563` | no | no | — | — | — |
| `0x1403affb3` | `0x14004dcc0` | yes | `symbolic` | `movabs rax, 0xff3811ac12474f81` | no | no | — | — | — |
| `0x1403b0068` | `0x142994e9f` | yes | `symbolic` | `movabs rax, 0xc32ba3e0dc484c1b` | no | no | — | — | — |
| `0x1403b0215` | `0x14112b73f` | yes | `symbolic` | `movabs rax, 0x427bc38cd5252cd5` | no | no | — | — | — |
| `0x1403b04dc` | `0x1423a81c3` | yes | `symbolic` | `movabs rax, 0xeaed1cb28ffbfe43` | no | no | — | — | — |
| `0x1403b050f` | `0x1400df799` | yes | `symbolic` | `movabs rax, 0xeaed1cb28ffbfe43` | no | no | — | — | — |
| `0x1403b0592` | `0x14265ac87` | yes | `symbolic` | `movabs rax, 0xa5021cccbe15e18` | no | no | — | — | — |
| `0x1403b06a1` | `0x1424b64e7` | yes | `symbolic` | `movabs rax, 0x3ad8bcf48208ff00` | no | no | — | — | — |
| `0x1403b0a4a` | `0x1400477e0` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1403b0aff` | `0x14162cd8c` | yes | `symbolic` | `movabs rax, 0x9cbdc8fd2b970757` | no | no | — | — | — |
| `0x1403b0b66` | `0x1400cc67e` | yes | `symbolic` | `movabs rax, 0x30ad80bf740aaca6` | no | no | — | — | — |
| `0x1403b0d1c` | `0x140063685` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b1091` | `0x14102d6b4` | yes | `symbolic` | `movabs rax, 0x47afa847761dba24` | no | no | — | — | — |
| `0x1403b139d` | `0x14114063d` | yes | `symbolic` | `movabs rax, 0x2b5eca1c7f9a43be` | no | no | — | — | — |
| `0x1403b14b8` | `0x14222c1be` | yes | `symbolic` | `movabs rax, 0x94756dfd7a1987a9` | no | no | — | — | — |
| `0x1403b1531` | `0x1401afd82` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b156e` | `0x14273371e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b1687` | `0x141443d00` | yes | `symbolic` | `movabs rax, 0x2db58da996783e75` | no | no | — | — | — |
| `0x1403b16c4` | `0x14005dbaf` | yes | `symbolic` | `movabs rax, 0x2db58da996783e75` | no | no | — | — | — |
| `0x1403b16f7` | `0x1427033f3` | yes | `symbolic` | `movabs rax, 0x2db58da996783e75` | no | no | — | — | — |
| `0x1403b172a` | `0x14015eff3` | yes | `symbolic` | `movabs rax, 0x2db58da996783e75` | no | no | — | — | — |
| `0x1403b1794` | `0x14020bede` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403b17c7` | `0x142abda5f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403b1c8f` | `0x1402288ce` | yes | `symbolic` | `movabs rax, 0xe7eecd7d3f4ce95` | no | no | — | — | — |
| `0x1403b1d39` | `0x140095044` | yes | `symbolic` | `movabs rax, 0x92d8ea4b023e3a86` | no | no | — | — | — |
| `0x1403b1eea` | `0x140179dfc` | yes | `symbolic` | `movabs rax, 0x77dbc8ffffbc8e36` | no | no | — | — | — |
| `0x1403b1f5e` | `0x140163b24` | yes | `symbolic` | `movabs rax, 0x6f9c6b9aac7b9012` | no | no | — | — | — |
| `0x1403b209d` | `0x14223e279` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403b2457` | `0x1429a7945` | yes | `symbolic` | `movabs rax, 0x235ee82385654c70` | no | no | — | — | — |
| `0x1403b250b` | `0x1400e9ff8` | yes | `symbolic` | `movabs rax, 0x1bfe6f12d0b247e5` | no | no | — | — | — |
| `0x1403b260c` | `0x1416a4be0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b27d0` | `0x1411130cf` | yes | `symbolic` | `movabs rax, 0xf45851a2a749e838` | no | no | — | — | — |
| `0x1403b287d` | `0x140145f6f` | yes | `symbolic` | `movabs rax, 0x99b6a8ab469e7766` | no | no | — | — | — |
| `0x1403b2bb1` | `0x14168b0a6` | yes | `symbolic` | `movabs rax, 0xf69f3beb48ddd937` | no | no | — | — | — |
| `0x1403b2d8b` | `0x141406fb4` | yes | `symbolic` | `movabs rax, 0x8bd1c4f1c3072c1c` | no | no | — | — | — |
| `0x1403b2dfa` | `0x1416f8613` | yes | `symbolic` | `movabs rax, 0xd6c2f767948810fc` | no | no | — | — | — |
| `0x1403b2e2d` | `0x14230c018` | yes | `symbolic` | `movabs rax, 0xd6c2f767948810fc` | no | no | — | — | — |
| `0x1403b2efd` | `0x140f8daea` | yes | `symbolic` | `movabs rax, 0x2e893329c551bab5` | no | no | — | — | — |
| `0x1403b3098` | `0x14016ef60` | yes | `symbolic` | `movabs rax, 0x87715106595e5d8c` | no | no | — | — | — |
| `0x1403b3410` | `0x14231c564` | yes | `symbolic` | `movabs rax, 0xd664e81064de32ef` | no | no | — | — | — |
| `0x1403b348e` | `0x14016bdcf` | yes | `symbolic` | `movabs rax, 0x19d3f5d7754b1cb2` | no | no | — | — | — |
| `0x1403b350c` | `0x1425fa3ef` | yes | `symbolic` | `movabs rax, 0x9bb67e5494f79f3a` | no | no | — | — | — |
| `0x1403b3839` | `0x14123c3f3` | yes | `symbolic` | `movabs rax, 0xdd929dbcb4ca97c6` | no | no | — | — | — |
| `0x1403b393e` | `0x141fcf2e9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b3deb` | `0x141fc2d59` | yes | `symbolic` | `movabs rax, 0xe94b7d36550b945b` | no | no | — | — | — |
| `0x1403b3ec5` | `0x140021cae` | yes | `symbolic` | `movabs rax, 0x41f9ac78454e7a41` | no | no | — | — | — |
| `0x1403b401f` | `0x142353126` | yes | `symbolic` | `movabs rax, 0xe1e4a1e0f415f1da` | no | no | — | — | — |
| `0x1403b46e0` | `0x1400f55cb` | yes | `symbolic` | `movabs rax, 0xecc0d41420292876` | no | no | — | — | — |
| `0x1403b4722` | `0x1417445a9` | yes | `symbolic` | `movabs rax, 0xecc0d41420292876` | no | no | — | — | — |
| `0x1403b4770` | `0x1414d3626` | yes | `symbolic` | `and al, 8` | no | no | — | — | — |
| `0x1403b48c9` | `0x14013185f` | yes | `symbolic` | `movabs rax, 0x241aea4801a38d2f` | no | no | — | — | — |
| `0x1403b4aad` | `0x1429ad095` | yes | `symbolic` | `movabs rax, 0x62fe14121a8b5e6` | no | no | — | — | — |
| `0x1403b4d7c` | `0x14011304c` | yes | `symbolic` | `movabs rax, 0x21b60083fe3ce4c2` | no | no | — | — | — |
| `0x1403b4e13` | `0x1400f8903` | yes | `symbolic` | `movabs rax, 0x5bad68ba86774035` | no | no | — | — | — |
| `0x1403b5240` | `0x141edc787` | yes | `symbolic` | `movabs rax, 0x6ef3acdec6fff154` | no | no | — | — | — |
| `0x1403b53ee` | `0x1429a149c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403b5463` | `0x14135b59d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403b57dc` | `0x1425f4b72` | yes | `symbolic` | `movabs rax, 0xe4b6d2d71eca0849` | no | no | — | — | — |
| `0x1403b5c2a` | `0x14018548e` | yes | `symbolic` | `movabs rax, 0xf61e741984e57830` | no | no | — | — | — |
| `0x1403b5c62` | `0x141ebadb3` | yes | `symbolic` | `movabs rax, 0xf61e741984e57830` | no | no | — | — | — |
| `0x1403b5c90` | `0x141a507e8` | yes | `symbolic` | `movabs rax, 0xf61e741984e57830` | no | no | — | — | — |
| `0x1403b5e16` | `0x141c30aad` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403b5e4e` | `0x14253a1e2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403b5f03` | `0x141ee8602` | yes | `symbolic` | `movabs rax, 0x12d11476f6cf8c39` | no | no | — | — | — |
| `0x1403b5fd3` | `0x142296303` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403b6105` | `0x140162b58` | yes | `symbolic` | `movabs rax, 0xf6221886bc9e3f85` | no | no | — | — | — |
| `0x1403b62ab` | `0x1427dde5e` | yes | `symbolic` | `movabs rax, 0xcd645a6652d47c64` | no | no | — | — | — |
| `0x1403b6350` | `0x14011b505` | yes | `symbolic` | `movabs rax, 0xa6ba4b6015ff3914` | no | no | — | — | — |
| `0x1403b648d` | `0x1424f7933` | yes | `symbolic` | `movabs rax, 0x5335bad4b01255cf` | no | no | — | — | — |
| `0x1403b672c` | `0x1400bdbc5` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b68fa` | `0x1419e6c4c` | yes | `symbolic` | `movabs rax, 0xbee5974a58e848a1` | no | no | — | — | — |
| `0x1403b69b4` | `0x14016758a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403b6a0a` | `0x1401d8b68` | yes | `symbolic` | `movabs rax, 0x9e59176377a731c7` | no | no | — | — | — |
| `0x1403b6e01` | `0x14271bc34` | yes | `symbolic` | `movabs rax, 0x4c50ce5266afc89e` | no | no | — | — | — |
| `0x1403b7051` | `0x140110be3` | yes | `symbolic` | `movabs rax, 0x9a9a996abb4f6026` | no | no | — | — | — |
| `0x1403b70f3` | `0x14140861b` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403b7130` | `0x141cc1da4` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403b7219` | `0x14233f71d` | yes | `symbolic` | `movabs rax, 0xeb1479f14410f49e` | no | no | — | — | — |
| `0x1403b725b` | `0x1401d8e94` | yes | `symbolic` | `movabs rax, 0xeb1479f14410f49e` | no | no | — | — | — |
| `0x1403b730c` | `0x1411cb752` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403b7524` | `0x1422522ad` | yes | `symbolic` | `movabs rax, 0xd9cca201b0ed8cb` | no | no | — | — | — |
| `0x1403b7675` | `0x14158d273` | yes | `symbolic` | `movabs rax, 0x9aaf4dc3283c5fd0` | no | no | — | — | — |
| `0x1403b7931` | `0x1400b75c9` | yes | `symbolic` | `movabs rax, 0xfc4a7a6a5a6f5df0` | no | no | — | — | — |
| `0x1403b7b6a` | `0x141572707` | yes | `symbolic` | `movabs rax, 0x72e28ccbabe1e724` | no | no | — | — | — |
| `0x1403b7c9c` | `0x142456797` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403b804a` | `0x142325385` | yes | `symbolic` | `movabs rax, 0x68d786b4b7dce5da` | no | no | — | — | — |
| `0x1403b8348` | `0x1413f7df3` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403b8cb3` | `0x141361fd5` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b8e46` | `0x140113544` | yes | `symbolic` | `movabs rax, 0xbe7b07af0ff1276a` | no | no | — | — | — |
| `0x1403b8ebd` | `0x141a55ca4` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403b8fae` | `0x142771fbd` | yes | `symbolic` | `movabs rax, 0x568194b9bf04cace` | no | no | — | — | — |
| `0x1403b8feb` | `0x142a7946d` | yes | `symbolic` | `movabs rax, 0x568194b9bf04cace` | no | no | — | — | — |
| `0x1403b905f` | `0x14009b7cb` | yes | `symbolic` | `movabs rax, 0xe90073165d8792d5` | no | no | — | — | — |
| `0x1403b935c` | `0x1414237c4` | yes | `symbolic` | `movabs rax, 0xdb494462a7a3dac6` | no | no | — | — | — |
| `0x1403b9524` | `0x141cfb2ac` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403b96e0` | `0x141df6a0c` | yes | `symbolic` | `movabs rax, 0x8a2080d5eb35202e` | no | no | — | — | — |
| `0x1403b973b` | `0x1400575d5` | yes | `symbolic` | `movabs rax, 0x8a2080d5eb35202e` | no | no | — | — | — |
| `0x1403b988d` | `0x14010ef72` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403b98ca` | `0x141ff5197` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403b9a66` | `0x142b6a0ba` | yes | `symbolic` | `movabs rax, 0x5210d58d52c894ca` | no | no | — | — | — |
| `0x1403b9abc` | `0x1429bfea4` | yes | `symbolic` | `movabs rax, 0x434fd870dd98157f` | no | no | — | — | — |
| `0x1403b9c36` | `0x14023704b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403b9e09` | `0x1417eaa6d` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403ba0ed` | `0x1415d15e4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ba245` | `0x1401dd8db` | yes | `symbolic` | `movabs rax, 0x93e93ec773f4ab32` | no | no | — | — | — |
| `0x1403ba384` | `0x1425214d7` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403ba41e` | `0x142261fb5` | yes | `symbolic` | `movabs rax, 0x1d11572e29973993` | no | no | — | — | — |
| `0x1403ba5a4` | `0x14191a23f` | yes | `symbolic` | `movabs rax, 0x3d5e52799c9da55e` | no | no | — | — | — |
| `0x1403ba79a` | `0x1426c9a18` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403babe1` | `0x1424dd295` | yes | `symbolic` | `movabs rax, 0xfb1729a7d8346346` | no | no | — | — | — |
| `0x1403bac4b` | `0x141692430` | yes | `symbolic` | `movabs rax, 0x9858d75a56c3d915` | no | no | — | — | — |
| `0x1403bac65` | `0x140115f96` | yes | `symbolic` | `movabs rax, 0x9858d75a56c3d915` | no | no | — | — | — |
| `0x1403badeb` | `0x142bb812a` | yes | `symbolic` | `movabs rax, 0x3bbfaab76db16329` | no | no | — | — | — |
| `0x1403bb799` | `0x142388574` | yes | `symbolic` | `movabs rax, 0xec87c7ff9a64f1a6` | no | no | — | — | — |
| `0x1403bbaa7` | `0x1422fe82f` | yes | `symbolic` | `movabs rax, 0x5cfec861b846f158` | no | no | — | — | — |
| `0x1403bbb16` | `0x142438700` | yes | `symbolic` | `movabs rax, 0x52daa6870fbf6395` | no | no | — | — | — |
| `0x1403bbccb` | `0x1428c99fb` | yes | `symbolic` | `movabs rax, 0x4594dc5e1ed0f651` | no | no | — | — | — |
| `0x1403bbf60` | `0x1423ee0ff` | yes | `symbolic` | `movabs rax, 0x50873554cfa9cf52` | no | no | — | — | — |
| `0x1403bbfe6` | `0x1401dd424` | yes | `symbolic` | `movabs rax, 0x50873554cfa9cf52` | no | no | — | — | — |
| `0x1403bc014` | `0x140200534` | yes | `symbolic` | `test eax, 0x873554cf` | no | no | — | — | — |
| `0x1403bc123` | `0x14019c650` | yes | `symbolic` | `movabs rax, 0x4b3a211e60be233a` | no | no | — | — | — |
| `0x1403bc2a5` | `0x14219c6ea` | yes | `symbolic` | `movabs rax, 0x91cb22fb78e1e16f` | no | no | — | — | — |
| `0x1403bc2d8` | `0x1429c905b` | yes | `symbolic` | `movabs rax, 0x91cb22fb78e1e16f` | no | no | — | — | — |
| `0x1403bc391` | `0x14125f394` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403bc43f` | `0x14114bcbb` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x1403bc4b3` | `0x140247358` | yes | `symbolic` | `movabs rax, 0xdee83aea8ef0cad4` | no | no | — | — | — |
| `0x1403bc5a8` | `0x1401be42a` | yes | `symbolic` | `movabs rax, 0xb9f4ce11a82fd47` | no | no | — | — | — |
| `0x1403bc5c7` | `0x140130b20` | yes | `symbolic` | `movabs rax, 0xb9f4ce11a82fd47` | no | no | — | — | — |
| `0x1403bc675` | `0x141ce92ee` | yes | `symbolic` | `movabs rax, 0x6d661688b2334187` | no | no | — | — | — |
| `0x1403bc74c` | `0x1426285d2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403bc77f` | `0x141d0aa40` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403bc8fc` | `0x142518ce6` | yes | `symbolic` | `movabs rax, 0x36cc6f0b1977a01b` | no | no | — | — | — |
| `0x1403bc92a` | `0x1400456d5` | yes | `symbolic` | `movabs rax, 0x36cc6f0b1977a01b` | no | no | — | — | — |
| `0x1403bc95d` | `0x142bd41bc` | yes | `symbolic` | `movabs rax, 0x36cc6f0b1977a01b` | no | no | — | — | — |
| `0x1403bca1e` | `0x142bc44c1` | yes | `symbolic` | `movabs rax, 0xcb16d9c0d11619c9` | no | no | — | — | — |
| `0x1403bcb43` | `0x1419901b2` | yes | `symbolic` | `movabs rax, 0x54d4d7f823a15744` | no | no | — | — | — |
| `0x1403bcbc1` | `0x14003cf0d` | yes | `symbolic` | `movabs rax, 0x3409e1042fece876` | no | no | — | — | — |
| `0x1403bd1c3` | `0x1416e2a4f` | yes | `symbolic` | `movabs rax, 0x405b484afe5828eb` | no | no | — | — | — |
| `0x1403bd1f6` | `0x14146ed1e` | yes | `symbolic` | `movabs rax, 0x405b484afe5828eb` | no | no | — | — | — |
| `0x1403bd2e0` | `0x140173146` | yes | `symbolic` | `movabs rax, 0x1e973448986a18b8` | no | no | — | — | — |
| `0x1403bd621` | `0x1401f5b7a` | yes | `symbolic` | `movabs rax, 0xee13cbe07a1784af` | no | no | — | — | — |
| `0x1403bd6b5` | `0x141263b30` | yes | `symbolic` | `movabs rax, 0xd5bc66ca738b3c5f` | no | no | — | — | — |
| `0x1403bd8a0` | `0x141319249` | yes | `symbolic` | `movabs rax, 0x3966fc095df89d39` | no | no | — | — | — |
| `0x1403bd90e` | `0x140137875` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403bd9b9` | `0x1417a2f98` | yes | `symbolic` | `movabs rax, 0x6592bdc8565eeef2` | no | no | — | — | — |
| `0x1403bdcea` | `0x14209d9ef` | yes | `symbolic` | `movabs rax, 0x838d8f87bfe5856` | no | no | — | — | — |
| `0x1403bddba` | `0x141bbc46a` | yes | `symbolic` | `movabs rax, 0x5ed1489da8292ee8` | no | no | — | — | — |
| `0x1403bdf5e` | `0x1400c1d1b` | yes | `symbolic` | `movabs rax, 0x69502d283bcb298b` | no | no | — | — | — |
| `0x1403be05e` | `0x1400df9fc` | yes | `symbolic` | `movabs rax, 0x347568303da43380` | no | no | — | — | — |
| `0x1403be1ab` | `0x141e35e8b` | yes | `symbolic` | `movabs rax, 0xd84ae92054f20cc8` | no | no | — | — | — |
| `0x1403be292` | `0x140133c72` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403be2c0` | `0x141515f18` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403be372` | `0x1428ec7e8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403be3a5` | `0x14016f71f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403be42e` | `0x14020ffbe` | yes | `symbolic` | `movabs rax, 0xe69ae795a8890901` | no | no | — | — | — |
| `0x1403be65a` | `0x141b40d81` | yes | `symbolic` | `movabs rax, 0x6f02e6298091c8a0` | no | no | — | — | — |
| `0x1403be6ce` | `0x141fd1730` | yes | `symbolic` | `movabs rax, 0x941b6cf78c69a069` | no | no | — | — | — |
| `0x1403be7fb` | `0x1401ff417` | yes | `symbolic` | `movabs rax, 0x6dfe606d9513bf65` | no | no | — | — | — |
| `0x1403be8a8` | `0x140174477` | yes | `symbolic` | `movabs rax, 0x74c242889fa84d86` | no | no | — | — | — |
| `0x1403be9ea` | `0x140192d29` | yes | `symbolic` | `movabs rax, 0x5bf3bc7066fbc0a8` | no | no | — | — | — |
| `0x1403bea63` | `0x142141629` | yes | `symbolic` | `movabs rax, 0xe405b0abce824fa8` | no | no | — | — | — |
| `0x1403bec39` | `0x140134519` | yes | `symbolic` | `movabs rax, 0xdb92db6951a0c5a7` | no | no | — | — | — |
| `0x1403befd6` | `0x1425c8e70` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403bf327` | `0x140f65b41` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403bf39b` | `0x14020ba2c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403bf4c5` | `0x140086936` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403bf804` | `0x142081040` | yes | `symbolic` | `movabs rax, 0x1e6e0c221a78f06` | no | no | — | — | — |
| `0x1403bf8fa` | `0x14186f604` | yes | `symbolic` | `movabs rax, 0xea1b3fffcd6eb473` | no | no | — | — | — |
| `0x1403bfa45` | `0x14014cff3` | yes | `symbolic` | `movabs rax, 0xea75e3f45a861935` | no | no | — | — | — |
| `0x1403bfb15` | `0x1412eb816` | yes | `symbolic` | `movabs rax, 0x60c85782c12abfeb` | no | no | — | — | — |
| `0x1403bfe05` | `0x142735b92` | yes | `symbolic` | `movabs rax, 0x66376e84211dd725` | no | no | — | — | — |
| `0x1403c04b0` | `0x140112c67` | yes | `symbolic` | `movabs rax, 0xbd6097d85ac153ae` | no | no | — | — | — |
| `0x1403c053d` | `0x1427fab2b` | yes | `symbolic` | `movabs rax, 0xd79bb2a7c21aef75` | no | no | — | — | — |
| `0x1403c05b6` | `0x1417c5a58` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c062f` | `0x142744407` | yes | `symbolic` | `movabs rax, 0xb76d01411e81ce6a` | no | no | — | — | — |
| `0x1403c083a` | `0x1401634d8` | yes | `symbolic` | `movabs rax, 0x69208c54bc654722` | no | no | — | — | — |
| `0x1403c08a9` | `0x1422b1ea8` | yes | `symbolic` | `movabs rax, 0x6fa1de23a384aa42` | no | no | — | — | — |
| `0x1403c0a15` | `0x141fec203` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403c0aab` | `0x141da8e40` | yes | `symbolic` | `movabs rax, 0x44a9464e932f43e9` | no | no | — | — | — |
| `0x1403c0af3` | `0x1401c2708` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x158]` | no | no | — | — | — |
| `0x1403c0ea8` | `0x141b67b59` | yes | `symbolic` | `movabs rax, 0x52b25ffbee9c696d` | no | no | — | — | — |
| `0x1403c1089` | `0x14015dd15` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403c11a0` | `0x140172149` | yes | `symbolic` | `movabs rax, 0x938521e0cc267968` | no | no | — | — | — |
| `0x1403c1271` | `0x141a7c4b1` | yes | `symbolic` | `movabs rax, 0xeef3964aeb9128e` | no | no | — | — | — |
| `0x1403c12db` | `0x14018a551` | yes | `symbolic` | `movabs rax, 0x9219407a69625cff` | no | no | — | — | — |
| `0x1403c1602` | `0x1427fd1d8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403c18af` | `0x142729b51` | yes | `symbolic` | `movabs rax, 0x3b4462e3092021e7` | no | no | — | — | — |
| `0x1403c1b57` | `0x14165a2c7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403c204c` | `0x14015dd8b` | yes | `symbolic` | `movabs rax, 0x25cc7dc691d2201f` | no | no | — | — | — |
| `0x1403c2160` | `0x141327a46` | yes | `symbolic` | `movabs rax, 0x30dee1a5ed551726` | no | no | — | — | — |
| `0x1403c2445` | `0x1425f1d7b` | yes | `symbolic` | `movabs rax, 0xd299b5eb7e9faa21` | no | no | — | — | — |
| `0x1403c274b` | `0x140174530` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403c2913` | `0x1414be626` | yes | `symbolic` | `movabs rax, 0x2da740fef930d1ae` | no | no | — | — | — |
| `0x1403c2941` | `0x140221ed0` | yes | `symbolic` | `movabs rax, 0x2da740fef930d1ae` | no | no | — | — | — |
| `0x1403c2b9a` | `0x1410a0b40` | yes | `symbolic` | `movabs rax, 0x1c09b8cb42201d8e` | no | no | — | — | — |
| `0x1403c2c86` | `0x1401d9252` | yes | `symbolic` | `movabs rax, 0x5363ff6d9552a117` | no | no | — | — | — |
| `0x1403c2dfd` | `0x1400e0162` | yes | `symbolic` | `movabs rax, 0xae2916d2279b845b` | no | no | — | — | — |
| `0x1403c2e99` | `0x140165c30` | yes | `symbolic` | `movabs rax, 0x9fe71a8b454cb6ae` | no | no | — | — | — |
| `0x1403c2f6d` | `0x1420a604d` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403c2fe8` | `0x1401d82fe` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403c30a7` | `0x14198f19e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c3199` | `0x1401674ae` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403c3230` | `0x14237e360` | yes | `symbolic` | `movabs rax, 0x67f25d86ba56f203` | no | no | — | — | — |
| `0x1403c325e` | `0x141a0450a` | yes | `symbolic` | `movabs rax, 0x67f25d86ba56f203` | no | no | — | — | — |
| `0x1403c32d1` | `0x1416f7225` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c3304` | `0x140247d33` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c349a` | `0x142752628` | yes | `symbolic` | `movabs rax, 0x13928ffda9c443af` | no | no | — | — | — |
| `0x1403c34c8` | `0x141a0371e` | yes | `symbolic` | `movabs rax, 0x13928ffda9c443af` | no | no | — | — | — |
| `0x1403c351e` | `0x140189ab0` | yes | `symbolic` | `movabs rax, 0xe1367eeca0d975d2` | no | no | — | — | — |
| `0x1403c38aa` | `0x142b6c80a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xe8]` | no | no | — | — | — |
| `0x1403c3b76` | `0x140179de8` | yes | `symbolic` | `movabs rax, 0xacad8e9dfe20f1f3` | no | no | — | — | — |
| `0x1403c3ba9` | `0x14011308e` | yes | `symbolic` | `movabs rax, 0xacad8e9dfe20f1f3` | no | no | — | — | — |
| `0x1403c3bdc` | `0x1423a81a5` | yes | `symbolic` | `movabs rax, 0xacad8e9dfe20f1f3` | no | no | — | — | — |
| `0x1403c3c41` | `0x14016752b` | yes | `symbolic` | `movabs rax, 0xe2c2de31b5566974` | no | no | — | — | — |
| `0x1403c400a` | `0x14214a875` | yes | `symbolic` | `movabs rax, 0x5b18f98ff04b20fa` | no | no | — | — | — |
| `0x1403c4079` | `0x1418430db` | yes | `symbolic` | `movabs rax, 0x46c9a0b91c714b5` | no | no | — | — | — |
| `0x1403c428e` | `0x1418e861b` | yes | `symbolic` | `movabs rax, 0x4f77a884366945` | no | no | — | — | — |
| `0x1403c4311` | `0x141a30982` | yes | `symbolic` | `movabs rax, 0x4cd631bbd4f64b8a` | no | no | — | — | — |
| `0x1403c43ee` | `0x141e8809e` | yes | `symbolic` | `movabs rax, 0xea8e58f459193c0a` | no | no | — | — | — |
| `0x1403c4682` | `0x1400c6faf` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c469c` | `0x14016a296` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c49b3` | `0x14014a629` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c4b4b` | `0x140247207` | yes | `symbolic` | `movabs rax, 0xaab3f8778c7300c4` | no | no | — | — | — |
| `0x1403c4e0f` | `0x14016bbfd` | yes | `symbolic` | `movabs rax, 0x99086a048cee0e97` | no | no | — | — | — |
| `0x1403c4e7e` | `0x1412dc877` | yes | `symbolic` | `movabs rax, 0xd8f34cec90e16a06` | no | no | — | — | — |
| `0x1403c5184` | `0x141383aa9` | yes | `symbolic` | `movabs rax, 0x9f9c1854ef0b9295` | no | no | — | — | — |
| `0x1403c5324` | `0x141c26376` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403c56e8` | `0x14016bda4` | yes | `symbolic` | `movabs rax, 0x12f292f95f797f98` | no | no | — | — | — |
| `0x1403c5be4` | `0x142161559` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403c5dfd` | `0x14114e7da` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403c5efd` | `0x140eeb73b` | yes | `symbolic` | `movabs rax, 0xb29325066be1f483` | no | no | — | — | — |
| `0x1403c613f` | `0x141da5bb5` | yes | `symbolic` | `movabs rax, 0xa52211f49ae79168` | no | no | — | — | — |
| `0x1403c6289` | `0x140218cab` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403c682c` | `0x14153b509` | yes | `symbolic` | `movabs rax, 0x4557a3f64956a63c` | no | no | — | — | — |
| `0x1403c6bd6` | `0x14016cfa4` | yes | `symbolic` | `movabs rax, 0x68ce2b210daedf89` | no | no | — | — | — |
| `0x1403c6d7d` | `0x141bd0524` | yes | `symbolic` | `movabs rax, 0x859d1639c89b1dbe` | no | no | — | — | — |
| `0x1403c6e5f` | `0x142624b00` | yes | `symbolic` | `movabs rax, 0x910662fc8d2cb1ae` | no | no | — | — | — |
| `0x1403c70c8` | `0x142532385` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c7242` | `0x140133a21` | yes | `symbolic` | `movabs rax, 0x30572ed34f48907f` | no | no | — | — | — |
| `0x1403c734d` | `0x14016ef28` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403c73c1` | `0x14293272e` | yes | `symbolic` | `movabs rax, 0xa3184c75d1fb0152` | no | no | — | — | — |
| `0x1403c74df` | `0x142a2a12c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403c7784` | `0x1400499b3` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403c7802` | `0x14008cd08` | yes | `symbolic` | `movabs rax, 0x4b96b882150998a4` | no | no | — | — | — |
| `0x1403c794a` | `0x1424671dc` | yes | `symbolic` | `movabs rax, 0x2aac5b0737fc1c15` | no | no | — | — | — |
| `0x1403c7b84` | `0x1411e8e43` | yes | `symbolic` | `movabs rax, 0x17162c098af10fbc` | no | no | — | — | — |
| `0x1403c7d38` | `0x14226e332` | yes | `symbolic` | `movabs rax, 0x84ef0ab4c511d72` | no | no | — | — | — |
| `0x1403c7f96` | `0x14256b783` | yes | `symbolic` | `movabs rax, 0x369dcc39f7cdd741` | no | no | — | — | — |
| `0x1403c80cc` | `0x1401d2f6c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403c8136` | `0x1427e9791` | yes | `symbolic` | `movabs rax, 0x3bcedb249412dc7e` | no | no | — | — | — |
| `0x1403c81f0` | `0x141603425` | yes | `symbolic` | `movabs rax, 0xd47d0ca643c7bac4` | no | no | — | — | — |
| `0x1403c849b` | `0x14232c273` | yes | `symbolic` | `movabs rax, 0x5464d119be002806` | no | no | — | — | — |
| `0x1403c84c9` | `0x140021718` | yes | `symbolic` | `movabs rax, 0x5464d119be002806` | no | no | — | — | — |
| `0x1403c8813` | `0x1418264a8` | yes | `symbolic` | `movabs rax, 0xed7060d5641919bd` | no | no | — | — | — |
| `0x1403c887a` | `0x14283f884` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403c8934` | `0x1401826ee` | yes | `symbolic` | `movabs rax, 0xa146916ac5001194` | no | no | — | — | — |
| `0x1403c8a54` | `0x141389784` | yes | `symbolic` | `movabs rax, 0xd2cbe8b35c9a21e8` | no | no | — | — | — |
| `0x1403c8b3d` | `0x142715085` | yes | `symbolic` | `movabs rax, 0x9be1d61191ee6e9e` | no | no | — | — | — |
| `0x1403c8b70` | `0x14008376c` | yes | `symbolic` | `movabs rax, 0x9be1d61191ee6e9e` | no | no | — | — | — |
| `0x1403c8eac` | `0x140179637` | yes | `symbolic` | `movabs rax, 0xe45dd5560b84a217` | no | no | — | — | — |
| `0x1403c8f25` | `0x1427fad84` | yes | `symbolic` | `movabs rax, 0x542bb68e8cee2b73` | no | no | — | — | — |
| `0x1403c8fcb` | `0x14019ad05` | yes | `symbolic` | `movabs rax, 0xde86ae99f5137bbd` | no | no | — | — | — |
| `0x1403c9439` | `0x142352fbe` | yes | `symbolic` | `movabs rax, 0x7f22f57c17692d81` | no | no | — | — | — |
| `0x1403c953e` | `0x14228d486` | yes | `symbolic` | `movabs rax, 0x130896b0b95967e8` | no | no | — | — | — |
| `0x1403c97fc` | `0x1402113fc` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403c98ed` | `0x14220cd85` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403c998e` | `0x14224a8a6` | yes | `symbolic` | `movabs rax, 0x93abcd45eb8b1a10` | no | no | — | — | — |
| `0x1403c9a91` | `0x140136067` | yes | `symbolic` | `movabs rax, 0xd4baec148a8a352f` | no | no | — | — | — |
| `0x1403c9ad3` | `0x140164fbe` | yes | `symbolic` | `movabs rax, 0xd4baec148a8a352f` | no | no | — | — | — |
| `0x1403c9ef0` | `0x14006c5a9` | yes | `symbolic` | `movabs rax, 0x57bb2acdd61def08` | no | no | — | — | — |
| `0x1403c9f73` | `0x140047e7d` | yes | `symbolic` | `movabs rax, 0xc1a9652c8b360fc7` | no | no | — | — | — |
| `0x1403c9fab` | `0x1400df421` | yes | `symbolic` | `movabs rax, 0xc1a9652c8b360fc7` | no | no | — | — | — |
| `0x1403ca539` | `0x1400130f7` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ca874` | `0x142b691fc` | yes | `symbolic` | `movabs rax, 0x2c77f68e51da7671` | no | no | — | — | — |
| `0x1403caaa8` | `0x141040a12` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cae0a` | `0x1401718a7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403caf5c` | `0x14149ae97` | yes | `symbolic` | `movabs rax, 0x710942f787d59157` | no | no | — | — | — |
| `0x1403cb0bb` | `0x1426924c1` | yes | `symbolic` | `cvttss2si eax, xmm0` | no | no | — | — | — |
| `0x1403cb1f2` | `0x142aca9ab` | yes | `symbolic` | `movabs rax, 0xb062dadcc17690d8` | no | no | — | — | — |
| `0x1403cb25d` | `0x1401f51b9` | yes | `symbolic` | `xchg dword ptr [rbx], eax` | no | no | — | — | — |
| `0x1403cb376` | `0x14282c6d0` | yes | `symbolic` | `movabs rax, 0xcf3030001b048229` | no | no | — | — | — |
| `0x1403cb3bd` | `0x140171542` | yes | `symbolic` | `movabs rax, 0xcf3030001b048229` | no | no | — | — | — |
| `0x1403cb51b` | `0x1401721fd` | yes | `symbolic` | `movabs rax, 0xc8de976d20686b63` | no | no | — | — | — |
| `0x1403cb646` | `0x1420e034e` | yes | `symbolic` | `movabs rax, 0x72db8210806e3495` | no | no | — | — | — |
| `0x1403cb6f9` | `0x14187f10f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403cb855` | `0x142c224a3` | yes | `symbolic` | `movabs rax, 0x1b5b96308bc8cf64` | no | no | — | — | — |
| `0x1403cb883` | `0x1422ef08d` | yes | `symbolic` | `movabs rax, 0x1b5b96308bc8cf64` | no | no | — | — | — |
| `0x1403cba34` | `0x14269a6cb` | yes | `symbolic` | `movabs rax, 0xa3d114602e1e7a5c` | no | no | — | — | — |
| `0x1403cba8f` | `0x140174a64` | yes | `symbolic` | `movabs rax, 0x4bbd87f043295f54` | no | no | — | — | — |
| `0x1403cbafc` | `0x140174f3f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403cbb70` | `0x1425379ae` | yes | `symbolic` | `movabs rax, 0x405d3e9b674da433` | no | no | — | — | — |
| `0x1403cbe7b` | `0x142b5bf3e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cc07f` | `0x1400428d6` | yes | `symbolic` | `movabs rax, 0xd27eb21c48db0d96` | no | no | — | — | — |
| `0x1403cc503` | `0x142878e6c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cc536` | `0x14007922b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cc6d9` | `0x14003ecc7` | yes | `symbolic` | `movabs rax, 0x85179c59c48c365e` | no | no | — | — | — |
| `0x1403cc754` | `0x140175573` | yes | `symbolic` | `movabs rax, 0x977190b8e7d06d70` | no | no | — | — | — |
| `0x1403cc9aa` | `0x14254b1a7` | yes | `symbolic` | `movabs rax, 0x2ec40cdcd3e7c99b` | no | no | — | — | — |
| `0x1403cc9d8` | `0x141eb3a14` | yes | `symbolic` | `movabs rax, 0x2ec40cdcd3e7c99b` | no | no | — | — | — |
| `0x1403ccdc7` | `0x141c30992` | yes | `symbolic` | `movabs rax, 0x8b62a4e5ff48ac8f` | no | no | — | — | — |
| `0x1403cce49` | `0x1412b50f2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403cced4` | `0x141c9c1fb` | yes | `symbolic` | `and al, 0x98` | no | no | — | — | — |
| `0x1403cd039` | `0x1422f2e26` | yes | `symbolic` | `movabs rax, 0xc0ddfe203affa9ff` | no | no | — | — | — |
| `0x1403cd0ac` | `0x140080e8b` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403cd1e0` | `0x142257348` | yes | `symbolic` | `movabs rax, 0xf24258a70c98ddbd` | no | no | — | — | — |
| `0x1403cd2f7` | `0x142715035` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403cd3cf` | `0x140176491` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403cd484` | `0x1401c55e2` | yes | `symbolic` | `movabs rax, 0x4e6dc56e3ba19874` | no | no | — | — | — |
| `0x1403cd659` | `0x142540c37` | yes | `symbolic` | `movabs rax, 0xc93659b351d77235` | no | no | — | — | — |
| `0x1403cdc94` | `0x1402125f8` | yes | `symbolic` | `movabs rax, 0x681f233c4b99f946` | no | no | — | — | — |
| `0x1403ce05c` | `0x14296f18d` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403ce1ac` | `0x1415fc892` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403ce31a` | `0x141a1c002` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403ce7f5` | `0x142b53715` | yes | `symbolic` | `movabs rax, 0x13ec7a1a4782257d` | no | no | — | — | — |
| `0x1403ce823` | `0x14115c88b` | yes | `symbolic` | `movabs rax, 0x13ec7a1a4782257d` | no | no | — | — | — |
| `0x1403ceb0a` | `0x14197e83c` | yes | `symbolic` | `movabs rax, 0x9648654b99140f65` | no | no | — | — | — |
| `0x1403cec32` | `0x142050c19` | yes | `symbolic` | `movabs rax, 0xde52f8695a8508cb` | no | no | — | — | — |
| `0x1403ced3f` | `0x142132510` | yes | `symbolic` | `movabs rax, 0xe0b091b791003ee2` | no | no | — | — | — |
| `0x1403ceda3` | `0x1402315d2` | yes | `symbolic` | `movabs rax, 0xe0b091b791003ee2` | no | no | — | — | — |
| `0x1403cee1e` | `0x14182a5a7` | yes | `symbolic` | `movabs rax, 0x8eb26ae00bbdf1d0` | no | no | — | — | — |
| `0x1403cee74` | `0x1415e5728` | yes | `symbolic` | `movabs rax, 0xff18e2cf2cc39e57` | no | no | — | — | — |
| `0x1403ceed4` | `0x1401795fb` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cf096` | `0x141ccb7b8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cf111` | `0x140179adc` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cf202` | `0x1414a390f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403cf348` | `0x14270e58a` | yes | `symbolic` | `movabs rax, 0xc613966e2d1b8c26` | no | no | — | — | — |
| `0x1403cf42c` | `0x141127813` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cf6f0` | `0x1400bf56b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cfa57` | `0x141051a2f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403cfba7` | `0x14017b895` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403cfcde` | `0x142b50496` | yes | `symbolic` | `movabs rax, 0xcc76afa9a5ec61ea` | no | no | — | — | — |
| `0x1403cfd89` | `0x14142b991` | yes | `symbolic` | `movabs rax, 0x6034c9e975da81fd` | no | no | — | — | — |
| `0x1403cfe3e` | `0x141ee86b7` | yes | `symbolic` | `movabs rax, 0x2bcd52b533ca5389` | no | no | — | — | — |
| `0x1403cfedc` | `0x141565560` | yes | `symbolic` | `movabs rax, 0x30c9a5feb76c798a` | no | no | — | — | — |
| `0x1403d002f` | `0x14198dbcc` | yes | `symbolic` | `movabs rax, 0xb1b78a4951881d` | no | no | — | — | — |
| `0x1403d00dc` | `0x1414db4e9` | yes | `symbolic` | `movabs rax, 0x9fff3ddc6c7d53ee` | no | no | — | — | — |
| `0x1403d01de` | `0x142ae1bbe` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403d035b` | `0x1401e1fda` | yes | `symbolic` | `movabs rax, 0x951b59081d000ba4` | no | no | — | — | — |
| `0x1403d063e` | `0x14004da2b` | yes | `symbolic` | `movabs rax, 0xfbdd88dccc573447` | no | no | — | — | — |
| `0x1403d07be` | `0x142904655` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403d0872` | `0x14008326e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d09c7` | `0x141e911e6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d0ba0` | `0x140180d1c` | yes | `symbolic` | `movabs rax, 0x7626bb3f9bc6b4e2` | no | no | — | — | — |
| `0x1403d0c2a` | `0x14008b2d8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d0d9a` | `0x140163aca` | yes | `symbolic` | `movabs rax, 0x6c75907d7fbcace4` | no | no | — | — | — |
| `0x1403d0dcd` | `0x1424948c7` | yes | `symbolic` | `movabs rax, 0x6c75907d7fbcace4` | no | no | — | — | — |
| `0x1403d0f0f` | `0x14007758e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d15bb` | `0x140038124` | yes | `symbolic` | `movabs rax, 0x4d2a4cec6adcaa5c` | no | no | — | — | — |
| `0x1403d1634` | `0x141beaf36` | yes | `symbolic` | `movabs rax, 0x21f0e6b1c54e2996` | no | no | — | — | — |
| `0x1403d1f7b` | `0x1410922b5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d207e` | `0x140237eb0` | yes | `symbolic` | `movabs rax, 0xac1f7eac1f3c5e8c` | no | no | — | — | — |
| `0x1403d21db` | `0x140132d4d` | yes | `symbolic` | `movabs rax, 0x567e244ea47a9465` | no | no | — | — | — |
| `0x1403d23d6` | `0x142a2e3e3` | yes | `symbolic` | `movabs rax, 0x309ccaf0b3b4a72e` | no | no | — | — | — |
| `0x1403d27a2` | `0x140195ab4` | yes | `symbolic` | `movabs rax, 0x56962850d7ec7da3` | no | no | — | — | — |
| `0x1403d2839` | `0x1400a777d` | yes | `symbolic` | `movabs rax, 0xcce861d76d8e8132` | no | no | — | — | — |
| `0x1403d296d` | `0x140f639e4` | yes | `symbolic` | `movabs rax, 0xdc38e541843bd225` | no | no | — | — | — |
| `0x1403d2987` | `0x140181fef` | yes | `symbolic` | `movabs rax, 0xdc38e541843bd225` | no | no | — | — | — |
| `0x1403d29b5` | `0x140232e4d` | yes | `symbolic` | `movabs rax, 0xdc38e541843bd225` | no | no | — | — | — |
| `0x1403d2af0` | `0x141c6da3e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d2d76` | `0x140182859` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d2f93` | `0x1400191d3` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d305e` | `0x14006612d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403d31d9` | `0x1400185e3` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403d32d4` | `0x140185c53` | yes | `symbolic` | `movabs rax, 0x3831bdb0e12d74ea` | no | no | — | — | — |
| `0x1403d3641` | `0x1401c4eb5` | yes | `symbolic` | `movabs rax, 0x5a44f9a5ce13e37d` | no | no | — | — | — |
| `0x1403d387c` | `0x1401885e6` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d38aa` | `0x1401fde0d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d3c0d` | `0x1401fdf9d` | yes | `symbolic` | `movabs rax, 0x51b3a20aa85f43de` | no | no | — | — | — |
| `0x1403d3d6f` | `0x14113b091` | yes | `symbolic` | `movabs rax, 0xc3c2d138137c4f74` | no | no | — | — | — |
| `0x1403d3f31` | `0x1401d6352` | yes | `symbolic` | `movabs rax, 0xcdd370e765de71b6` | no | no | — | — | — |
| `0x1403d436a` | `0x1401f583c` | yes | `symbolic` | `movabs rax, 0x95eed5c6b95df801` | no | no | — | — | — |
| `0x1403d43d9` | `0x140092840` | yes | `symbolic` | `movabs rax, 0xacc9939c10ad8d32` | no | no | — | — | — |
| `0x1403d44f0` | `0x140131ec6` | yes | `symbolic` | `movabs rax, 0x6cdd26259be16666` | no | no | — | — | — |
| `0x1403d4692` | `0x1414be6b8` | yes | `symbolic` | `movabs rax, 0x858cf133fa37be30` | no | no | — | — | — |
| `0x1403d46fc` | `0x1418e9ce1` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d47ca` | `0x14019ab47` | yes | `symbolic` | `movabs rax, 0xbdd67b95174d943f` | no | no | — | — | — |
| `0x1403d4932` | `0x142b35e79` | yes | `symbolic` | `movabs rax, 0xf34e0a9380c76156` | no | no | — | — | — |
| `0x1403d4bd9` | `0x142289999` | yes | `symbolic` | `movabs rax, 0x3afe0bdf1997a7b5` | no | no | — | — | — |
| `0x1403d4c57` | `0x1414693e3` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d4c85` | `0x1410d12f8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d4d24` | `0x1427e7f8f` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403d520d` | `0x140fef62c` | yes | `symbolic` | `movabs rax, 0x3a668c08e69a75b2` | no | no | — | — | — |
| `0x1403d55b7` | `0x14259a0b2` | yes | `symbolic` | `movabs rax, 0x57e9ada436fd02ea` | no | no | — | — | — |
| `0x1403d584a` | `0x140042a9e` | yes | `symbolic` | `movabs rax, 0xe5b22e4d1d41c070` | no | no | — | — | — |
| `0x1403d5889` | `0x14172499e` | yes | `symbolic` | `movabs rax, 0xe5b22e4d1d41c070` | no | no | — | — | — |
| `0x1403d59ca` | `0x141d40b43` | yes | `symbolic` | `movabs rax, 0x94d1f7e1b7a42b39` | no | no | — | — | — |
| `0x1403d5a48` | `0x1400f0688` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d5a76` | `0x141c0dd4d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d5ac4` | `0x1427a5c1c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d5ce5` | `0x142391c59` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d5e57` | `0x140191d84` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d5f3e` | `0x141f771bd` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403d60a7` | `0x1400b0246` | yes | `symbolic` | `movabs rax, 0x5d36cbbb3f30a32c` | no | no | — | — | — |
| `0x1403d60e4` | `0x1429a51f6` | yes | `symbolic` | `movabs rax, 0x5d36cbbb3f30a32c` | no | no | — | — | — |
| `0x1403d6353` | `0x142c132e5` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d6885` | `0x1429ff2e9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d6980` | `0x1401cb12b` | yes | `symbolic` | `movabs rax, 0x74d2c8473813d179` | no | no | — | — | — |
| `0x1403d69ee` | `0x1424aea3b` | yes | `symbolic` | `movabs rax, 0x74d2c8473813d179` | no | no | — | — | — |
| `0x1403d6bfe` | `0x140192a2e` | yes | `symbolic` | `movabs rax, 0xb3e84315ea8b1374` | no | no | — | — | — |
| `0x1403d6c31` | `0x1401d8cfd` | yes | `symbolic` | `movabs rax, 0xb3e84315ea8b1374` | no | no | — | — | — |
| `0x1403d6d97` | `0x142725b5e` | yes | `symbolic` | `movabs rax, 0xbc8111bde9fec987` | no | no | — | — | — |
| `0x1403d6efa` | `0x14248a9a4` | yes | `symbolic` | `movabs rax, 0x8f0ea0731447c5a` | no | no | — | — | — |
| `0x1403d6f32` | `0x142943fa7` | yes | `symbolic` | `movabs rax, 0x8f0ea0731447c5a` | no | no | — | — | — |
| `0x1403d7048` | `0x1416ca8f4` | yes | `symbolic` | `movabs rax, 0x784a1933dedc06f1` | no | no | — | — | — |
| `0x1403d7212` | `0x142358d2a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d72c7` | `0x1420eddae` | yes | `symbolic` | `movabs rax, 0x7fb9a9f5eee0e41` | no | no | — | — | — |
| `0x1403d7350` | `0x141d3361a` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403d73cc` | `0x140012fa4` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403d7486` | `0x1429f5291` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403d7568` | `0x14170509f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403d786e` | `0x1401cab8c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d789c` | `0x142bbd208` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403d7a5a` | `0x140192f93` | yes | `symbolic` | `movabs rax, 0xf6427eba0fa8b88` | no | no | — | — | — |
| `0x1403d7efd` | `0x14261960b` | yes | `symbolic` | `movabs rax, 0x652e87691c616568` | no | no | — | — | — |
| `0x1403d813a` | `0x1401762c2` | yes | `symbolic` | `movabs rax, 0x5e810ec488e170d9` | no | no | — | — | — |
| `0x1403d8168` | `0x14015b349` | yes | `symbolic` | `movabs rax, 0x5e810ec488e170d9` | no | no | — | — | — |
| `0x1403d81eb` | `0x140146203` | yes | `symbolic` | `movabs rax, 0x410741b91361dc25` | no | no | — | — | — |
| `0x1403d83b0` | `0x14275951a` | yes | `symbolic` | `movabs rax, 0x29967d75cd56a90d` | no | no | — | — | — |
| `0x1403d88c2` | `0x141b7c9fa` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x194]` | no | no | — | — | — |
| `0x1403d8dba` | `0x14017ab16` | yes | `symbolic` | `movabs rax, 0xbec9afd92b5c92f3` | no | no | — | — | — |
| `0x1403d8f4c` | `0x1421d0d17` | yes | `symbolic` | `movabs rax, 0x95a6ba51bfdb666b` | no | no | — | — | — |
| `0x1403d9155` | `0x141f2beb9` | yes | `symbolic` | `movabs rax, 0xd758886cf0dceba` | no | no | — | — | — |
| `0x1403d9291` | `0x14019505d` | yes | `symbolic` | `movabs rax, 0x6b5bcf552d215a2f` | no | no | — | — | — |
| `0x1403d93a7` | `0x1417ff921` | yes | `symbolic` | `movabs rax, 0x9ab5f3f9ddb33118` | no | no | — | — | — |
| `0x1403d95ba` | `0x140eca90d` | yes | `symbolic` | `movabs rax, 0xf11121f43127ed88` | no | no | — | — | — |
| `0x1403d973b` | `0x141a3554d` | yes | `symbolic` | `movabs rax, 0xc20d7a1b5a8c2a69` | no | no | — | — | — |
| `0x1403d97e6` | `0x1413192da` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x120]` | no | no | — | — | — |
| `0x1403d9846` | `0x140197e19` | yes | `symbolic` | `movabs rax, 0xf4648880b9e04396` | no | no | — | — | — |
| `0x1403d9b11` | `0x140063830` | yes | `symbolic` | `movabs rax, 0xb0c941434624dd95` | no | no | — | — | — |
| `0x1403d9c57` | `0x142b60b7b` | yes | `symbolic` | `movabs rax, 0x45d1e0736e8cf485` | no | no | — | — | — |
| `0x1403d9e27` | `0x140166414` | yes | `symbolic` | `movabs rax, 0x2c0eee52b6516f22` | no | no | — | — | — |
| `0x1403d9e5a` | `0x1416268f1` | yes | `symbolic` | `movabs rax, 0x2c0eee52b6516f22` | no | no | — | — | — |
| `0x1403d9fd2` | `0x141cb6004` | yes | `symbolic` | `movabs rax, 0xc14de3ed42a1e436` | no | no | — | — | — |
| `0x1403da433` | `0x14000eea7` | yes | `symbolic` | `movabs rax, 0xefdd9f763b8c9174` | no | no | — | — | — |
| `0x1403da5e4` | `0x1421ff679` | yes | `symbolic` | `movabs rax, 0x36be707d580a3adc` | no | no | — | — | — |
| `0x1403da7e3` | `0x14008316b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403da852` | `0x141351433` | yes | `symbolic` | `movabs rax, 0x9a576d76a657c48f` | no | no | — | — | — |
| `0x1403dab23` | `0x141f62fe5` | yes | `symbolic` | `movabs rax, 0x1826c4e5c28f0cdb` | no | no | — | — | — |
| `0x1403dabba` | `0x14019f315` | yes | `symbolic` | `movabs rax, 0xe05ebc0ec5543d80` | no | no | — | — | — |
| `0x1403dac6d` | `0x14020d9b3` | yes | `mov_mem` | `mov rax, qword ptr gs:[rax]` | no | no | — | — | — |
| `0x1403dad40` | `0x14019fd22` | yes | `symbolic` | `movabs rax, 0x725aafcc3099581d` | no | no | — | — | — |
| `0x1403daf66` | `0x1429773c3` | yes | `symbolic` | `movabs rax, 0xde50e95dcb27f8b` | no | no | — | — | — |
| `0x1403dafd0` | `0x1400b73c3` | yes | `symbolic` | `movabs rax, 0x2c6162f1749bbb8f` | no | no | — | — | — |
| `0x1403db1d0` | `0x14243a91d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403db4fd` | `0x1412e0385` | yes | `symbolic` | `movabs rax, 0x5acdb7181d4e0f08` | no | no | — | — | — |
| `0x1403db582` | `0x1426dac5b` | yes | `symbolic` | `movabs rax, 0xa9df0084bed79fe2` | no | no | — | — | — |
| `0x1403db677` | `0x14208c0af` | yes | `symbolic` | `movabs rax, 0x31a1cc133c1c50a1` | no | no | — | — | — |
| `0x1403db96a` | `0x14011a8f1` | yes | `symbolic` | `movabs rax, 0x138a2a8e25b30bf2` | no | no | — | — | — |
| `0x1403dbb9d` | `0x1401a58fa` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403dbbcb` | `0x140013088` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403dbbf9` | `0x14293a107` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403dbc81` | `0x14016b67a` | yes | `symbolic` | `movabs rax, 0xfa7b53ff35492f09` | no | no | — | — | — |
| `0x1403dbdfb` | `0x142105ccc` | yes | `symbolic` | `movabs rax, 0xa139cb0a172f2da8` | no | no | — | — | — |
| `0x1403dbfe1` | `0x141771e8b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403dc106` | `0x1422ef09c` | yes | `symbolic` | `movabs rax, 0xd31e4daf31a95f14` | no | no | — | — | — |
| `0x1403dc235` | `0x1400f3911` | yes | `symbolic` | `movabs rax, 0xcfcc6cec73cdc970` | no | no | — | — | — |
| `0x1403dc4c3` | `0x1401aaaa4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403dc823` | `0x140148d7a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403dc9f8` | `0x141abc1cc` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403dca26` | `0x141fefdf2` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403dca9e` | `0x14019277e` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403dcbb4` | `0x14219c748` | yes | `symbolic` | `movabs rax, 0x4748cfb49c643dc2` | no | no | — | — | — |
| `0x1403dcf80` | `0x1422a4f4f` | yes | `symbolic` | `movabs rax, 0xf63077756049b496` | no | no | — | — | — |
| `0x1403dcfb8` | `0x141a2a9f9` | yes | `symbolic` | `movabs rax, 0xf63077756049b496` | no | no | — | — | — |
| `0x1403dcfe6` | `0x141499847` | yes | `symbolic` | `movabs rax, 0xf63077756049b496` | no | no | — | — | — |
| `0x1403dd1f9` | `0x1427fd106` | yes | `symbolic` | `movabs rax, 0x5a7b8fa5033cb742` | no | no | — | — | — |
| `0x1403dd273` | `0x1427adb37` | yes | `symbolic` | `movabs rax, 0x9e278b33e327ee24` | no | no | — | — | — |
| `0x1403dd2b0` | `0x140109a56` | yes | `symbolic` | `movabs rax, 0x9e278b33e327ee24` | no | no | — | — | — |
| `0x1403dd36c` | `0x141fddc81` | yes | `symbolic` | `movabs rax, 0x18d9375226c16933` | no | no | — | — | — |
| `0x1403dd3bf` | `0x1419b817e` | yes | `symbolic` | `movabs rax, 0x18d9375226c16933` | no | no | — | — | — |
| `0x1403dd42e` | `0x142816d77` | yes | `symbolic` | `movabs rax, 0x1ee1d666d494fcf5` | no | no | — | — | — |
| `0x1403dd461` | `0x1400d7488` | yes | `symbolic` | `movabs rax, 0x1ee1d666d494fcf5` | no | no | — | — | — |
| `0x1403dd626` | `0x140222dac` | yes | `symbolic` | `movabs rax, 0xcb800e83db55122e` | no | no | — | — | — |
| `0x1403dda17` | `0x142b77fa9` | yes | `symbolic` | `movabs rax, 0x9de410b95a42d12c` | no | no | — | — | — |
| `0x1403ddd43` | `0x1401b5c00` | yes | `symbolic` | `movabs rax, 0xac02a83519968c0f` | no | no | — | — | — |
| `0x1403ddee3` | `0x14280d156` | yes | `symbolic` | `movabs rax, 0x19ee656521622ac1` | no | no | — | — | — |
| `0x1403ddf68` | `0x140109f9b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403de031` | `0x1400b079f` | yes | `symbolic` | `movabs rax, 0x8861daa7575b06ac` | no | no | — | — | — |
| `0x1403de1ee` | `0x1428bd19c` | yes | `symbolic` | `movabs rax, 0x2c3ffbe4df90ce67` | no | no | — | — | — |
| `0x1403de34e` | `0x14019ae82` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403de41d` | `0x1401b6fe6` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1403de527` | `0x1424c2ca8` | yes | `symbolic` | `movabs rax, 0x6d5d2ec7ed3038d9` | no | no | — | — | — |
| `0x1403de609` | `0x141a8bcef` | yes | `symbolic` | `movabs rax, 0xa660cc1b1c79012e` | no | no | — | — | — |
| `0x1403de840` | `0x141599628` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403de869` | `0x1401b711b` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403de883` | `0x1401be830` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403deb60` | `0x14022379b` | yes | `symbolic` | `movabs rax, 0xfb177f621bcb34d6` | no | no | — | — | — |
| `0x1403debd9` | `0x1429157c2` | yes | `symbolic` | `movabs rax, 0x345e6927f00763a2` | no | no | — | — | — |
| `0x1403def65` | `0x142594d89` | yes | `symbolic` | `movabs rax, 0x99e688d63d4b8169` | no | no | — | — | — |
| `0x1403def93` | `0x140083f68` | yes | `symbolic` | `movabs rax, 0x99e688d63d4b8169` | no | no | — | — | — |
| `0x1403df11c` | `0x142035794` | yes | `symbolic` | `movabs rax, 0x64a7794628e8c5b3` | no | no | — | — | — |
| `0x1403df29e` | `0x142a20605` | yes | `symbolic` | `movabs rax, 0x9444797b8bcd74ee` | no | no | — | — | — |
| `0x1403df2e5` | `0x141710323` | yes | `symbolic` | `movabs rax, 0x9444797b8bcd74ee` | no | no | — | — | — |
| `0x1403df37c` | `0x1414f354c` | yes | `symbolic` | `movabs rax, 0xf015a9e29ea2ce6` | no | no | — | — | — |
| `0x1403df6bb` | `0x1400939ed` | yes | `symbolic` | `movabs rax, 0x7167a0cfbb629e3f` | no | no | — | — | — |
| `0x1403df6f3` | `0x1427ddf52` | yes | `symbolic` | `movabs rax, 0x7167a0cfbb629e3f` | no | no | — | — | — |
| `0x1403df9eb` | `0x141868751` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403dfbbe` | `0x141b5fe6b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403dfc69` | `0x141af5826` | yes | `symbolic` | `movabs rax, 0x1e1d8a491415c140` | no | no | — | — | — |
| `0x1403dfd44` | `0x1401c48ef` | yes | `symbolic` | `movabs rax, 0x462938d8c9b348df` | no | no | — | — | — |
| `0x1403dfe03` | `0x141b6f9f2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403dfedf` | `0x14024749a` | yes | `symbolic` | `movabs rax, 0xf0f6c7a8a851c975` | no | no | — | — | — |
| `0x1403e0173` | `0x142abf006` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e01dd` | `0x142174a6a` | yes | `symbolic` | `movabs rax, 0xf1dbf86ba1bca0c9` | no | no | — | — | — |
| `0x1403e05ee` | `0x1400ae0c9` | yes | `symbolic` | `movabs rax, 0x97ec61fe4e3d78ab` | no | no | — | — | — |
| `0x1403e060d` | `0x1401cadef` | yes | `symbolic` | `movabs rax, 0x97ec61fe4e3d78ab` | no | no | — | — | — |
| `0x1403e064a` | `0x14010d3e6` | yes | `symbolic` | `movabs rax, 0x97ec61fe4e3d78ab` | no | no | — | — | — |
| `0x1403e0678` | `0x140015a6c` | yes | `symbolic` | `movabs rax, 0x97ec61fe4e3d78ab` | no | no | — | — | — |
| `0x1403e07cb` | `0x142b24844` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e0812` | `0x140f48d6d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e094f` | `0x142c0fddc` | yes | `symbolic` | `movabs rax, 0xfb0482bec25f7c1f` | no | no | — | — | — |
| `0x1403e0cbc` | `0x14113a238` | yes | `symbolic` | `movabs rax, 0x764765f39ec7ed0a` | no | no | — | — | — |
| `0x1403e0cea` | `0x142067940` | yes | `symbolic` | `movabs rax, 0x764765f39ec7ed0a` | no | no | — | — | — |
| `0x1403e11f4` | `0x14021afa2` | yes | `symbolic` | `movabs rax, 0xdc2744021e1a0701` | no | no | — | — | — |
| `0x1403e1227` | `0x141325faf` | yes | `symbolic` | `movabs rax, 0xdc2744021e1a0701` | no | no | — | — | — |
| `0x1403e14f8` | `0x141e2351a` | yes | `symbolic` | `movabs rax, 0x40db1cf675e0a74e` | no | no | — | — | — |
| `0x1403e18d4` | `0x141d2a6d1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e1902` | `0x1414db3e1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e19a7` | `0x14211a203` | yes | `symbolic` | `movabs rax, 0xdf9de534f783dec5` | no | no | — | — | — |
| `0x1403e1b72` | `0x1401d5c57` | yes | `symbolic` | `movabs rax, 0x4eb1a1af9df742b1` | no | no | — | — | — |
| `0x1403e1c42` | `0x142a1c091` | yes | `symbolic` | `movabs rax, 0xd4cfaeda72c0ee1f` | no | no | — | — | — |
| `0x1403e1d69` | `0x142be82eb` | yes | `symbolic` | `movabs rax, 0xee73d0ffa9c73106` | no | no | — | — | — |
| `0x1403e20a1` | `0x141b21afb` | yes | `symbolic` | `movabs rax, 0x3044f672422228ff` | no | no | — | — | — |
| `0x1403e2160` | `0x14016f1eb` | yes | `symbolic` | `movabs rax, 0x1e6fe21abfa66156` | no | no | — | — | — |
| `0x1403e2357` | `0x1424f355e` | yes | `symbolic` | `movabs rax, 0x83f50c15bd968ae3` | no | no | — | — | — |
| `0x1403e2473` | `0x141e71e9a` | yes | `symbolic` | `movabs rax, 0xce566ba800624fdf` | no | no | — | — | — |
| `0x1403e2574` | `0x1401d8dee` | yes | `symbolic` | `movabs rax, 0x9e61a1fbbcbb0c7c` | no | no | — | — | — |
| `0x1403e2e10` | `0x141674c7e` | yes | `symbolic` | `movabs rax, 0x617f96aa4abf6af3` | no | no | — | — | — |
| `0x1403e2e3e` | `0x1427a5ba7` | yes | `symbolic` | `movabs rax, 0x617f96aa4abf6af3` | no | no | — | — | — |
| `0x1403e2e6c` | `0x1402110be` | yes | `symbolic` | `movabs rax, 0x617f96aa4abf6af3` | no | no | — | — | — |
| `0x1403e2f87` | `0x141aaca3d` | yes | `symbolic` | `movabs rax, 0x91325acdf35f58f6` | no | no | — | — | — |
| `0x1403e305a` | `0x1401dd828` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e30a3` | `0x1416ca940` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1403e322c` | `0x1402222b8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e32af` | `0x142598107` | yes | `symbolic` | `movabs rax, 0x32cb355fc65b95b2` | no | no | — | — | — |
| `0x1403e35a0` | `0x1429ff2f8` | yes | `symbolic` | `movabs rax, 0x2eb3db2bd91f15e5` | no | no | — | — | — |
| `0x1403e35d3` | `0x1429af058` | yes | `symbolic` | `movabs rax, 0x2eb3db2bd91f15e5` | no | no | — | — | — |
| `0x1403e39a6` | `0x1401a9cdd` | yes | `symbolic` | `movabs rax, 0x86760fb950714c52` | no | no | — | — | — |
| `0x1403e3a8a` | `0x1429ee522` | yes | `symbolic` | `movabs rax, 0xf29b6933492df0ee` | no | no | — | — | — |
| `0x1403e3c2c` | `0x1410bb017` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403e4156` | `0x141f2bff2` | yes | `symbolic` | `cpuid ` | no | no | — | — | — |
| `0x1403e41d7` | `0x141a4be04` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403e4205` | `0x1401fed70` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403e4554` | `0x141fa2656` | yes | `symbolic` | `movabs rax, 0xa867754ec1607f13` | no | no | — | — | — |
| `0x1403e464f` | `0x1401de103` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403e4704` | `0x1401dfb08` | yes | `symbolic` | `movabs rax, 0x15d63a44282c34ed` | no | no | — | — | — |
| `0x1403e49a4` | `0x141a11019` | yes | `symbolic` | `movabs rax, 0x61bc15c69fbf6e44` | no | no | — | — | — |
| `0x1403e4a4f` | `0x14108927e` | yes | `symbolic` | `movabs rax, 0x19c2eb56144b2c03` | no | no | — | — | — |
| `0x1403e4a9b` | `0x140178ee4` | yes | `symbolic` | `movabs rax, 0x19c2eb56144b2c03` | no | no | — | — | — |
| `0x1403e4b96` | `0x14020be75` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e4c66` | `0x14100a957` | yes | `symbolic` | `movabs rax, 0x77ed3e13ec242193` | no | no | — | — | — |
| `0x1403e4dae` | `0x1401b951e` | yes | `symbolic` | `movabs rax, 0x76a636ff08b56caf` | no | no | — | — | — |
| `0x1403e4e95` | `0x1401d931e` | yes | `symbolic` | `movabs rax, 0x49885f97b655bb13` | no | no | — | — | — |
| `0x1403e4f9d` | `0x1418e9d8c` | yes | `symbolic` | `movabs rax, 0x483a308e2d141f99` | no | no | — | — | — |
| `0x1403e50cf` | `0x141799d2e` | yes | `symbolic` | `movabs rax, 0xdb24e4f010d5b37e` | no | no | — | — | — |
| `0x1403e514d` | `0x14000b70f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403e517b` | `0x1428b4875` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403e52df` | `0x1401e325c` | yes | `symbolic` | `movabs rax, 0xabae79ac839b457c` | no | no | — | — | — |
| `0x1403e53de` | `0x1416d46a5` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e540c` | `0x141e91400` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e57d1` | `0x140ec9d01` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e57ff` | `0x140223e89` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e582d` | `0x141251d2d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e585b` | `0x1400e54e9` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x1403e5b94` | `0x1418ab9b6` | yes | `symbolic` | `movabs rax, 0xe431882f7a0ab9c7` | no | no | — | — | — |
| `0x1403e5cf8` | `0x1401f54ca` | yes | `symbolic` | `movabs rax, 0x7f3cb3dafb372b58` | no | no | — | — | — |
| `0x1403e6058` | `0x141e90f4b` | yes | `symbolic` | `movabs rax, 0x9477d26eb109e55` | no | no | — | — | — |
| `0x1403e632f` | `0x141f1a446` | yes | `symbolic` | `movabs rax, 0xadce73d5988be30` | no | no | — | — | — |
| `0x1403e6426` | `0x1400ae304` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1403e64af` | `0x1401f60b3` | yes | `symbolic` | `movabs rax, 0xe199a8fc5d03476f` | no | no | — | — | — |
| `0x1403e64ec` | `0x140223ae1` | yes | `symbolic` | `movabs rax, 0xe199a8fc5d03476f` | no | no | — | — | — |
| `0x1403e656c` | `0x1427015ea` | yes | `symbolic` | `movabs rax, 0xd7d7a234fb02e6bf` | no | no | — | — | — |
| `0x1403e6869` | `0x14008b521` | yes | `symbolic` | `movabs rax, 0x8f58d0dea5743167` | no | no | — | — | — |
| `0x1403e68e2` | `0x141f630a7` | yes | `symbolic` | `movabs rax, 0xce5d90e1f39f36d7` | no | no | — | — | — |
| `0x1403e6aed` | `0x1401fed45` | yes | `symbolic` | `movabs rax, 0x1db91e5711122c26` | no | no | — | — | — |
| `0x1403e6eb2` | `0x14014980d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403e70b8` | `0x1401ffbe7` | yes | `symbolic` | `movabs rax, 0x707d5ce5f03e8cb6` | no | no | — | — | — |
| `0x1403e73e7` | `0x140f53b76` | yes | `symbolic` | `movabs rax, 0x3c9ba97efdfc5fbe` | no | no | — | — | — |
| `0x1403e741f` | `0x14263f815` | yes | `symbolic` | `movabs rax, 0x3c9ba97efdfc5fbe` | no | no | — | — | — |
| `0x1403e7489` | `0x1428e292b` | yes | `symbolic` | `movabs rax, 0xd037784e5af43c4c` | no | no | — | — | — |
| `0x1403e7502` | `0x141181d70` | yes | `symbolic` | `movabs rax, 0x80b298df61daf079` | no | no | — | — | — |
| `0x1403e7558` | `0x1401ffedd` | yes | `symbolic` | `movabs rax, 0xfc2d8e3cdd0e544f` | no | no | — | — | — |
| `0x1403e767f` | `0x14020c683` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e77bc` | `0x142951fcf` | yes | `symbolic` | `movabs rax, 0xd87b6cf591c6fe73` | no | no | — | — | — |
| `0x1403e78d0` | `0x1400f1783` | yes | `symbolic` | `movabs rax, 0x2d020f2d07feb9af` | no | no | — | — | — |
| `0x1403e7949` | `0x14007ff5a` | yes | `symbolic` | `movabs rax, 0x697ac35847543e96` | no | no | — | — | — |
| `0x1403e7a3d` | `0x14274b062` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e7a6b` | `0x1401ad092` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e7c9e` | `0x140240048` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403e7ec6` | `0x14014f976` | yes | `symbolic` | `movabs rax, 0x70467402228b5342` | no | no | — | — | — |
| `0x1403e7f4a` | `0x1416b6028` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403e80c1` | `0x142b53996` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403e80ef` | `0x141a606d0` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403e8393` | `0x141e35f0a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e83da` | `0x14017fa79` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e83f4` | `0x1402116df` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e857c` | `0x1400601a7` | yes | `symbolic` | `movabs rax, 0xbb2831707d09c61c` | no | no | — | — | — |
| `0x1403e8811` | `0x1400f1726` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403e8894` | `0x1401e2d98` | yes | `symbolic` | `movabs rax, 0xaa450ead8bbc82b2` | no | no | — | — | — |
| `0x1403e8a57` | `0x1423e7315` | yes | `symbolic` | `movabs rax, 0x38ef4b63f3be592a` | no | no | — | — | — |
| `0x1403e8add` | `0x141c7fca5` | yes | `symbolic` | `and al, 8` | no | no | — | — | — |
| `0x1403e8b1a` | `0x141a671f6` | yes | `live_on_entry` | `—` | no | no | — | — | — |
| `0x1403e8cec` | `0x1413ef041` | yes | `symbolic` | `movabs rax, 0xd322a9305c9e9f63` | no | no | — | — | — |
| `0x1403e8fe6` | `0x142b8d87b` | yes | `symbolic` | `movabs rax, 0xaa603bbf325fd937` | no | no | — | — | — |
| `0x1403e9148` | `0x1401d330c` | yes | `symbolic` | `movabs rax, 0xf9953da7de140369` | no | no | — | — | — |
| `0x1403e9250` | `0x140219523` | yes | `symbolic` | `movabs rax, 0x6e39fcd30e264b98` | no | no | — | — | — |
| `0x1403e97b6` | `0x141092121` | yes | `symbolic` | `movabs rax, 0xe81ecd2b38999773` | no | no | — | — | — |
| `0x1403e9c7f` | `0x141bca7ce` | yes | `symbolic` | `movabs rax, 0x3cd5b283d0311893` | no | no | — | — | — |
| `0x1403e9f33` | `0x14022a28a` | yes | `symbolic` | `movabs rax, 0xd1ecd33c8cfe0b4` | no | no | — | — | — |
| `0x1403ea00d` | `0x1428c5b74` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403ea255` | `0x141e2ca74` | yes | `symbolic` | `movabs rax, 0x730152529e5557fe` | no | no | — | — | — |
| `0x1403ea30f` | `0x141c18b72` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ea365` | `0x1411b0675` | yes | `symbolic` | `movabs rax, 0xbcd03df6f38361f` | no | no | — | — | — |
| `0x1403ea393` | `0x1422f6813` | yes | `symbolic` | `movabs rax, 0xbcd03df6f38361f` | no | no | — | — | — |
| `0x1403ea3f2` | `0x14015a758` | yes | `symbolic` | `xchg qword ptr [rbx], rax` | no | no | — | — | — |
| `0x1403ea625` | `0x141362074` | yes | `symbolic` | `movabs rax, 0xd0a5e2e67df09b4` | no | no | — | — | — |
| `0x1403ea6df` | `0x1402000f1` | yes | `symbolic` | `movabs rax, 0xf1cfd29f64a37698` | no | no | — | — | — |
| `0x1403ea898` | `0x140eb1801` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403eac76` | `0x14212f888` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403eacd3` | `0x14295f1d0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403eade2` | `0x1416f8695` | yes | `symbolic` | `movabs rax, 0xefa9a82e8082675e` | no | no | — | — | — |
| `0x1403eb112` | `0x140089877` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403eb282` | `0x142135307` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403eb2b0` | `0x14011432d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403eb3c6` | `0x1412abf8d` | yes | `symbolic` | `movabs rax, 0xe6b74a37b830c56e` | no | no | — | — | — |
| `0x1403eb3f9` | `0x1401b6c46` | yes | `symbolic` | `movabs rax, 0xe6b74a37b830c56e` | no | no | — | — | — |
| `0x1403eb463` | `0x14004a61d` | yes | `symbolic` | `movabs rax, 0x4871d694c7448695` | no | no | — | — | — |
| `0x1403eb6c5` | `0x142556a53` | yes | `symbolic` | `movabs rax, 0x19fdc28eba1e0ef9` | no | no | — | — | — |
| `0x1403eb843` | `0x142313fb0` | yes | `symbolic` | `movabs rax, 0x8a45608cbaef66cf` | no | no | — | — | — |
| `0x1403eb8b2` | `0x141869e80` | yes | `symbolic` | `movabs rax, 0x3d56cfc1132f77ef` | no | no | — | — | — |
| `0x1403ec015` | `0x1400deed0` | yes | `symbolic` | `movabs rax, 0x127b54fd13ec0173` | no | no | — | — | — |
| `0x1403ec0b6` | `0x140fe3da7` | yes | `symbolic` | `movabs rax, 0xd357f58bd0dbe1e4` | no | no | — | — | — |
| `0x1403ec1e7` | `0x1420a067e` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403ec35b` | `0x1401d5b36` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ec589` | `0x140136aab` | yes | `symbolic` | `movabs rax, 0x44a705565c8c947b` | no | no | — | — | — |
| `0x1403ec675` | `0x1427df036` | yes | `symbolic` | `movabs rax, 0x86591544e29056e7` | no | no | — | — | — |
| `0x1403ec6a3` | `0x142c0ce88` | yes | `symbolic` | `movabs rax, 0x86591544e29056e7` | no | no | — | — | — |
| `0x1403ec6d6` | `0x14010b040` | yes | `symbolic` | `movabs rax, 0x86591544e29056e7` | no | no | — | — | — |
| `0x1403ec74f` | `0x142724ba8` | yes | `symbolic` | `movabs rax, 0x9f563c0d07c05520` | no | no | — | — | — |
| `0x1403ec85b` | `0x140015294` | yes | `symbolic` | `movabs rax, 0x7b37a7404dbc46d4` | no | no | — | — | — |
| `0x1403ec984` | `0x1416a680f` | yes | `symbolic` | `movabs rax, 0x7dd22a3cb8a57bd7` | no | no | — | — | — |
| `0x1403ec9b2` | `0x14173bde7` | yes | `symbolic` | `movabs rax, 0x7dd22a3cb8a57bd7` | no | no | — | — | — |
| `0x1403eca1c` | `0x14021fee5` | yes | `symbolic` | `movabs rax, 0x364a3c67ad08ad6a` | no | no | — | — | — |
| `0x1403eca4a` | `0x1422898dd` | yes | `symbolic` | `movabs rax, 0x364a3c67ad08ad6a` | no | no | — | — | — |
| `0x1403ecab9` | `0x14283645c` | yes | `symbolic` | `movabs rax, 0x2ef76e7e192505ef` | no | no | — | — | — |
| `0x1403ecca9` | `0x14020cb21` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403ecd18` | `0x140080e18` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403ece27` | `0x1401b2b26` | yes | `symbolic` | `movabs rax, 0x50feadcfd14bb486` | no | no | — | — | — |
| `0x1403ed2f0` | `0x1401c25ab` | yes | `symbolic` | `movabs rax, 0xbd497fda94408846` | no | no | — | — | — |
| `0x1403ed409` | `0x141a04816` | yes | `symbolic` | `movabs rax, 0xfca9e72b6981d12c` | no | no | — | — | — |
| `0x1403ed44b` | `0x141fa3d38` | yes | `symbolic` | `movabs rax, 0xfca9e72b6981d12c` | no | no | — | — | — |
| `0x1403ed59a` | `0x142693fc5` | yes | `symbolic` | `xchg qword ptr [rbx], rax` | no | no | — | — | — |
| `0x1403ed6da` | `0x141df7ae5` | yes | `symbolic` | `movabs rax, 0x115a00addcbceb5c` | no | no | — | — | — |
| `0x1403ed8b0` | `0x1402239e7` | yes | `symbolic` | `movabs rax, 0x34e6bcc5ccea3169` | no | no | — | — | — |
| `0x1403eda75` | `0x1410267ad` | yes | `symbolic` | `movabs rax, 0xcc229e0bf2a6dde6` | no | no | — | — | — |
| `0x1403edaf3` | `0x1416d0c88` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403edbfe` | `0x1400158d5` | yes | `symbolic` | `movabs rax, 0x2c383db69666572c` | no | no | — | — | — |
| `0x1403edc31` | `0x14174ad59` | yes | `symbolic` | `movabs rax, 0x2c383db69666572c` | no | no | — | — | — |
| `0x1403edca5` | `0x141a620ce` | yes | `symbolic` | `movabs rax, 0x25753ad71ecb8026` | no | no | — | — | — |
| `0x1403eddf3` | `0x1402275a0` | yes | `symbolic` | `movabs rax, 0xb63ceaa3e7119c3a` | no | no | — | — | — |
| `0x1403ede21` | `0x142b97e9d` | yes | `symbolic` | `movabs rax, 0xb63ceaa3e7119c3a` | no | no | — | — | — |
| `0x1403edf3a` | `0x141f6b992` | yes | `symbolic` | `movabs rax, 0xa4cfa3e0f0c71f0f` | no | no | — | — | — |
| `0x1403ee1f6` | `0x141fa9956` | yes | `symbolic` | `movabs rax, 0x312738eb4ff7b74a` | no | no | — | — | — |
| `0x1403ee274` | `0x1412a91ba` | yes | `symbolic` | `movabs rax, 0xcadc107188b5911f` | no | no | — | — | — |
| `0x1403ee592` | `0x1428190a2` | yes | `symbolic` | `movabs rax, 0x32b0cac6e112926a` | no | no | — | — | — |
| `0x1403ee5c5` | `0x142693e47` | yes | `symbolic` | `movabs rax, 0x32b0cac6e112926a` | no | no | — | — | — |
| `0x1403ee62f` | `0x1400d79e2` | yes | `symbolic` | `movabs rax, 0x224c6a06060bdfe5` | no | no | — | — | — |
| `0x1403ee662` | `0x1400eaf7e` | yes | `symbolic` | `movabs rax, 0x224c6a06060bdfe5` | no | no | — | — | — |
| `0x1403ee6ef` | `0x141052f91` | yes | `symbolic` | `movabs rax, 0x950bc99eef492ecb` | no | no | — | — | — |
| `0x1403ee7d6` | `0x142be828a` | yes | `symbolic` | `movabs rax, 0xad2b73615dba46e8` | no | no | — | — | — |
| `0x1403ee8b7` | `0x142772386` | yes | `symbolic` | `movabs rax, 0x36c0f991465dcdb` | no | no | — | — | — |
| `0x1403ee994` | `0x14114600f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403eea62` | `0x140162dc4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403eebe1` | `0x14265ad22` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403eed3b` | `0x14152c065` | yes | `symbolic` | `movabs rax, 0x64d29aa943b3aeed` | no | no | — | — | — |
| `0x1403eed73` | `0x1401828d5` | yes | `symbolic` | `movabs rax, 0x64d29aa943b3aeed` | no | no | — | — | — |
| `0x1403eee34` | `0x141a04907` | yes | `symbolic` | `movabs rax, 0xfee24608fe38ac1e` | no | no | — | — | — |
| `0x1403ef16b` | `0x140231593` | yes | `symbolic` | `movabs rax, 0x35e1ca9657f1b818` | no | no | — | — | — |
| `0x1403ef2da` | `0x140131215` | yes | `symbolic` | `movabs rax, 0x1d048710c887e5d0` | no | no | — | — | — |
| `0x1403ef453` | `0x1420f7fb4` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403ef694` | `0x142075ec1` | yes | `symbolic` | `movabs rax, 0x295cc394732927f4` | no | no | — | — | — |
| `0x1403ef6c2` | `0x142822e82` | yes | `symbolic` | `movabs rax, 0x295cc394732927f4` | no | no | — | — | — |
| `0x1403ef6f5` | `0x1400d2831` | yes | `symbolic` | `movabs rax, 0x295cc394732927f4` | no | no | — | — | — |
| `0x1403ef85b` | `0x1410306f2` | yes | `symbolic` | `movabs rax, 0x71db9a73549dd0cc` | no | no | — | — | — |
| `0x1403ef8d4` | `0x14113aeb7` | yes | `symbolic` | `movabs rax, 0x63229b6defbf0b61` | no | no | — | — | — |
| `0x1403efa1a` | `0x141a3ca9d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403efcdc` | `0x1401a0489` | yes | `symbolic` | `movabs rax, 0x5da815a04ee37d38` | no | no | — | — | — |
| `0x1403efeae` | `0x142210e91` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403efef0` | `0x142522c06` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403f0150` | `0x14017fb29` | yes | `symbolic` | `movabs rax, 0xe5111918f54094a4` | no | no | — | — | — |
| `0x1403f0216` | `0x142626dde` | yes | `symbolic` | `movabs rax, 0x1790fe43349e9c21` | no | no | — | — | — |
| `0x1403f0307` | `0x14023561f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f033a` | `0x140060298` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f0354` | `0x140236c26` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f0543` | `0x142ae1b5d` | yes | `symbolic` | `movabs rax, 0x63b1476c581f51a9` | no | no | — | — | — |
| `0x1403f0605` | `0x141417226` | yes | `symbolic` | `movabs rax, 0xa37ba12cd591286c` | no | no | — | — | — |
| `0x1403f06ab` | `0x140109809` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f08a0` | `0x1400634bd` | yes | `symbolic` | `movabs rax, 0x4bf82decc2329bf7` | no | no | — | — | — |
| `0x1403f0a3f` | `0x1421c8686` | yes | `symbolic` | `movabs rax, 0x3445fc1b72f0f36` | no | no | — | — | — |
| `0x1403f0ae4` | `0x142461b16` | yes | `symbolic` | `movabs rax, 0xa968776241bac0b9` | no | no | — | — | — |
| `0x1403f0caa` | `0x14253da57` | yes | `symbolic` | `movabs rax, 0x76d0f54f5f667997` | no | no | — | — | — |
| `0x1403f0ce2` | `0x1421b4212` | yes | `symbolic` | `movabs rax, 0x76d0f54f5f667997` | no | no | — | — | — |
| `0x1403f0d06` | `0x140238df1` | yes | `symbolic` | `movabs rax, 0x76d0f54f5f667997` | no | no | — | — | — |
| `0x1403f0f25` | `0x14272b04d` | yes | `symbolic` | `movabs rax, 0xee8d03ea1fc3285f` | no | no | — | — | — |
| `0x1403f1068` | `0x14014f7f6` | yes | `symbolic` | `movabs rax, 0x179af4802bd3a0ea` | no | no | — | — | — |
| `0x1403f116c` | `0x1400b81fe` | yes | `symbolic` | `movabs rax, 0x517178227674ac58` | no | no | — | — | — |
| `0x1403f119a` | `0x14000ee88` | yes | `symbolic` | `movabs rax, 0x517178227674ac58` | no | no | — | — | — |
| `0x1403f1387` | `0x14023be5b` | yes | `symbolic` | `movabs rax, 0x853c50f3ac396407` | no | no | — | — | — |
| `0x1403f13f6` | `0x141894f6b` | yes | `symbolic` | `movabs rax, 0x98e7d3d15a7c0b97` | no | no | — | — | — |
| `0x1403f15eb` | `0x14021f450` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403f1707` | `0x14147c3bc` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403f1787` | `0x141deb98c` | yes | `symbolic` | `movabs rax, 0x7d29830041ba0ee3` | no | no | — | — | — |
| `0x1403f1d83` | `0x1424a0a5d` | yes | `symbolic` | `movabs rax, 0x15eae3a3092855c3` | no | no | — | — | — |
| `0x1403f1dcf` | `0x142651e7b` | yes | `symbolic` | `movabs rax, 0x15eae3a3092855c3` | no | no | — | — | — |
| `0x1403f1ea6` | `0x1416351e0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403f1ec5` | `0x140247031` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403f1efd` | `0x1412b7cbf` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403f2066` | `0x14232aa6d` | yes | `symbolic` | `movabs rax, 0x3b75d998f9934496` | no | no | — | — | — |
| `0x1403f2605` | `0x140076fdd` | yes | `symbolic` | `movabs rax, 0xa23e867f496e01c4` | no | no | — | — | — |
| `0x1403f26d0` | `0x141f8586a` | yes | `symbolic` | `movabs rax, 0x1b0e77da8fc8094d` | no | no | — | — | — |
| `0x1403f2744` | `0x142822e32` | yes | `symbolic` | `movabs rax, 0x3cc9d2c5eec627d` | no | no | — | — | — |
| `0x1403f2772` | `0x1400953a5` | yes | `symbolic` | `movabs rax, 0x3cc9d2c5eec627d` | no | no | — | — | — |
| `0x1403f2882` | `0x1428d9bc4` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f28b0` | `0x1425aea41` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f28e3` | `0x141e7af0b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f2998` | `0x1423f13e7` | yes | `symbolic` | `movabs rax, 0x45f1449940184333` | no | no | — | — | — |
| `0x1403f2a89` | `0x1420e8dd1` | yes | `symbolic` | `movabs rax, 0x23344b2415c21dc7` | no | no | — | — | — |
| `0x1403f2c71` | `0x14019aa28` | yes | `symbolic` | `movabs rax, 0x9b9cacb6c57f60e1` | no | no | — | — | — |
| `0x1403f2ca9` | `0x1400f35c9` | yes | `symbolic` | `movabs rax, 0x9b9cacb6c57f60e1` | no | no | — | — | — |
| `0x1403f2ddf` | `0x140214fd6` | yes | `symbolic` | `movabs rax, 0xfb3472b526e4cfa1` | no | no | — | — | — |
| `0x1403f2e12` | `0x1401bd67f` | yes | `symbolic` | `movabs rax, 0xfb3472b526e4cfa1` | no | no | — | — | — |
| `0x1403f2fe1` | `0x141f748d7` | yes | `symbolic` | `movabs rax, 0xa1a571d8533254b1` | no | no | — | — | — |
| `0x1403f33a0` | `0x14014e0d0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f3464` | `0x14165e60f` | yes | `symbolic` | `movabs rax, 0xda08f4c8e26c62dc` | no | no | — | — | — |
| `0x1403f3483` | `0x1402472c2` | yes | `symbolic` | `movabs rax, 0xda08f4c8e26c62dc` | no | no | — | — | — |
| `0x1403f34b6` | `0x142bd11f8` | yes | `symbolic` | `movabs rax, 0xda08f4c8e26c62dc` | no | no | — | — | — |
| `0x1403f3726` | `0x1400aed60` | yes | `symbolic` | `movabs rax, 0xf4e6fd0cd1d4ce0f` | no | no | — | — | — |
| `0x1403f38ed` | `0x1401d5139` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f3b31` | `0x141ab6057` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403f3bb8` | `0x142a7bda6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x30]` | no | no | — | — | — |
| `0x1403f3bf0` | `0x1401a96ad` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x30]` | no | no | — | — | — |
| `0x1403f3e6b` | `0x141282dea` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403f3ff2` | `0x1401f80f0` | yes | `symbolic` | `movabs rax, 0x6c9612bdc238c8f` | no | no | — | — | — |
| `0x1403f40af` | `0x1420f3300` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1403f41e7` | `0x14016a037` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f4384` | `0x14173bce3` | yes | `symbolic` | `xchg qword ptr [rbx], rax` | no | no | — | — | — |
| `0x1403f45a9` | `0x140228c91` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403f4829` | `0x1424197c8` | yes | `symbolic` | `movabs rax, 0xfcb1082170ff4ccc` | no | no | — | — | — |
| `0x1403f48cf` | `0x141a10f7e` | yes | `symbolic` | `movabs rax, 0xaeb9c3b271ac1d4a` | no | no | — | — | — |
| `0x1403f494d` | `0x14023bb3c` | yes | `symbolic` | `movabs rax, 0xe05f288d4dfde10f` | no | no | — | — | — |
| `0x1403f49b7` | `0x14162de88` | yes | `symbolic` | `movabs rax, 0x3f9a47443766e314` | no | no | — | — | — |
| `0x1403f4b0e` | `0x14024732d` | yes | `symbolic` | `movabs rax, 0x9294071355be80fa` | no | no | — | — | — |
| `0x1403f4d5a` | `0x141caebae` | yes | `symbolic` | `movabs rax, 0x6fe86b2429f413f2` | no | no | — | — | — |
| `0x1403f54aa` | `0x141180a30` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f5573` | `0x14178a42e` | yes | `symbolic` | `movabs rax, 0x15f8346f5a1812fd` | no | no | — | — | — |
| `0x1403f5723` | `0x1402473c8` | yes | `symbolic` | `mov rax, dr7` | no | no | — | — | — |
| `0x1403f57b6` | `0x142a883c0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403f57e4` | `0x1400887db` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403f5926` | `0x1424670d6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403f5a4f` | `0x1401e2b8c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f5a87` | `0x141c82d5e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f5afb` | `0x140193421` | yes | `symbolic` | `movabs rax, 0xe668f7564e867aa` | no | no | — | — | — |
| `0x1403f5bec` | `0x141158120` | yes | `symbolic` | `movabs rax, 0x8acc2d294f7eb0f6` | no | no | — | — | — |
| `0x1403f5d5e` | `0x14023731b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f5d9d` | `0x141aaa4ac` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f5dd0` | `0x1429ea63f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f608e` | `0x1402474f5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f6383` | `0x14287294c` | yes | `symbolic` | `movabs rax, 0x3bf65abdbfcb4163` | no | no | — | — | — |
| `0x1403f63d8` | `0x1402475ec` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403f64ce` | `0x14024766a` | yes | `symbolic` | `movabs rax, 0x39e924f21d0e137` | no | no | — | — | — |
| `0x1403f6576` | `0x141326092` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f6785` | `0x1416af21d` | yes | `symbolic` | `movabs rax, 0x769fddc1eef90ec6` | no | no | — | — | — |
| `0x1403f6885` | `0x1417dcfd5` | yes | `symbolic` | `movabs rax, 0x5da5f5ad01aaefdc` | no | no | — | — | — |
| `0x1403f6908` | `0x14021671d` | yes | `symbolic` | `movabs rax, 0x1032d37605531c81` | no | no | — | — | — |
| `0x1403f6936` | `0x141ef9e4f` | yes | `symbolic` | `movabs rax, 0x1032d37605531c81` | no | no | — | — | — |
| `0x1403f6c36` | `0x1429d91b8` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403f6fa5` | `0x142acab1c` | yes | `symbolic` | `movabs rax, 0xc597941a6771495d` | no | no | — | — | — |
| `0x1403f705f` | `0x142c10cdb` | yes | `symbolic` | `movabs rax, 0xb02710ae19b553f1` | no | no | — | — | — |
| `0x1403f719a` | `0x141b352e3` | yes | `symbolic` | `movabs rax, 0x60748b883130074c` | no | no | — | — | — |
| `0x1403f737b` | `0x14106ecb1` | yes | `symbolic` | `movabs rax, 0x61222dcb96752055` | no | no | — | — | — |
| `0x1403f79c0` | `0x142b054b9` | yes | `symbolic` | `movabs rax, 0xc50e09bfef71fcf0` | no | no | — | — | — |
| `0x1403f7a52` | `0x14267f886` | yes | `symbolic` | `movabs rax, 0xf2a21c085b7ac49a` | no | no | — | — | — |
| `0x1403f7c9e` | `0x1401742e9` | yes | `symbolic` | `movabs rax, 0x1ba62cb6bf9887b5` | no | no | — | — | — |
| `0x1403f7dda` | `0x142b6918a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f7e08` | `0x14242a06d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f7eb3` | `0x140079984` | yes | `symbolic` | `movabs rax, 0x861db06c65b22daf` | no | no | — | — | — |
| `0x1403f7f43` | `0x1415cfbcd` | yes | `mov_mem` | `mov ax, word ptr [rax]` | no | no | — | — | — |
| `0x1403f7fc9` | `0x1420b291b` | yes | `mov_mem` | `mov ax, word ptr [rax]` | no | no | — | — | — |
| `0x1403f806f` | `0x142a899a0` | yes | `symbolic` | `movabs rax, 0xa52098efcea246a5` | no | no | — | — | — |
| `0x1403f82ad` | `0x14198f0a1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f8382` | `0x1400df537` | yes | `symbolic` | `movabs rax, 0xe0fc466df1fce5b9` | no | no | — | — | — |
| `0x1403f85fc` | `0x141a1127f` | yes | `symbolic` | `movabs rax, 0xf556eee2d16d42a1` | no | no | — | — | — |
| `0x1403f8935` | `0x141cb4b59` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f89f9` | `0x14258c1fb` | yes | `symbolic` | `movabs rax, 0xd73b60135a8c76d` | no | no | — | — | — |
| `0x1403f8b26` | `0x14132613f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403f8ba9` | `0x1416d2103` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f8d66` | `0x1400d7f1c` | yes | `symbolic` | `movabs rax, 0x96e4cdebda9cc28b` | no | no | — | — | — |
| `0x1403f8ec7` | `0x14212770c` | yes | `symbolic` | `movabs rax, 0x6f76bdc6e7127ce6` | no | no | — | — | — |
| `0x1403f8f04` | `0x14204e94c` | yes | `symbolic` | `movabs rax, 0x6f76bdc6e7127ce6` | no | no | — | — | — |
| `0x1403f9027` | `0x1401770a7` | yes | `symbolic` | `movabs rax, 0xd40dcd801741447a` | no | no | — | — | — |
| `0x1403f909b` | `0x1423dabb0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403f93a2` | `0x142608ed2` | yes | `symbolic` | `movabs rax, 0xe4740f3ce3a219ec` | no | no | — | — | — |
| `0x1403f9602` | `0x1418d42ef` | yes | `symbolic` | `movabs rax, 0xe042dd9b70b7d6aa` | no | no | — | — | — |
| `0x1403f98a9` | `0x141d40bf0` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403f9acf` | `0x14022199f` | yes | `symbolic` | `movabs rax, 0xbae239a67b3f801` | no | no | — | — | — |
| `0x1403f9b4d` | `0x142b4f35b` | yes | `symbolic` | `movabs rax, 0x47ad99911dde18d9` | no | no | — | — | — |
| `0x1403f9cae` | `0x142257443` | yes | `symbolic` | `movabs rax, 0x78e9a1663b8ce171` | no | no | — | — | — |
| `0x1403f9f46` | `0x1421aaa5a` | yes | `symbolic` | `movabs rax, 0x3015e59b3a61b88d` | no | no | — | — | — |
| `0x1403f9fb0` | `0x142b32e11` | yes | `symbolic` | `movabs rax, 0xc1160683777a3edf` | no | no | — | — | — |
| `0x1403fa08d` | `0x1400c42ac` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403fa0bb` | `0x140021efb` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403fa0fd` | `0x1402477d3` | yes | `symbolic` | `movabs rax, 0x9893c2bfe7dbfc3b` | no | no | — | — | — |
| `0x1403fa153` | `0x14005a9bf` | yes | `symbolic` | `movabs rax, 0xc1863f078c13e195` | no | no | — | — | — |
| `0x1403fa203` | `0x141d1de89` | yes | `symbolic` | `movabs rax, 0x3ac2196feea85910` | no | no | — | — | — |
| `0x1403fa2e7` | `0x142b17a52` | yes | `symbolic` | `movabs rax, 0x44bd9b8a3896e5cc` | no | no | — | — | — |
| `0x1403fa3f0` | `0x1427da392` | yes | `symbolic` | `movabs rax, 0xa86d54bb982ba89a` | no | no | — | — | — |
| `0x1403fa513` | `0x140247805` | yes | `symbolic` | `movabs rax, 0xd8e3f45670283cec` | no | no | — | — | — |
| `0x1403fa546` | `0x1401bece9` | yes | `symbolic` | `movabs rax, 0xd8e3f45670283cec` | no | no | — | — | — |
| `0x1403fa5aa` | `0x14024791b` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403fa66e` | `0x14020bada` | yes | `symbolic` | `movabs rax, 0x8fb32c03559f06d0` | no | no | — | — | — |
| `0x1403fa6dc` | `0x1400a77d7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403faabf` | `0x1411a7706` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403fad1f` | `0x141894e6a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1403faf34` | `0x141725bbd` | yes | `symbolic` | `movabs rax, 0x55158b25d16e91e2` | no | no | — | — | — |
| `0x1403fb103` | `0x1400e0628` | yes | `symbolic` | `movabs rax, 0x9d4a172e371d0255` | no | no | — | — | — |
| `0x1403fb172` | `0x14017a490` | yes | `symbolic` | `movabs rax, 0xfa70041be8dd78ef` | no | no | — | — | — |
| `0x1403fb3cd` | `0x140247cdb` | yes | `symbolic` | `movabs rax, 0x5f58abcc97f5590` | no | no | — | — | — |
| `0x1403fb6e2` | `0x14223f852` | yes | `symbolic` | `movabs rax, 0x7b221a096419df85` | no | no | — | — | — |
| `0x1403fb8a8` | `0x1411ec961` | yes | `symbolic` | `movabs rax, 0xb8539205c9f82c4` | no | no | — | — | — |
| `0x1403fb91c` | `0x1400d52ba` | yes | `symbolic` | `movabs rax, 0xb998e4305ec913a0` | no | no | — | — | — |
| `0x1403fb9a6` | `0x1402479c5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403fb9d9` | `0x14009b998` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403fbb6d` | `0x140247acb` | yes | `symbolic` | `movabs rax, 0x4146d16918e4d6f` | no | no | — | — | — |
| `0x1403fbbaf` | `0x141361d17` | yes | `symbolic` | `movabs rax, 0x4146d16918e4d6f` | no | no | — | — | — |
| `0x1403fbeb3` | `0x14289185b` | yes | `symbolic` | `movabs rax, 0x41ced0d86cbb3ba4` | no | no | — | — | — |
| `0x1403fbf86` | `0x140194550` | yes | `symbolic` | `movabs rax, 0x48a8a20f14717755` | no | no | — | — | — |
| `0x1403fc04a` | `0x14021b17e` | yes | `symbolic` | `movabs rax, 0xa5025e379b7c05ce` | no | no | — | — | — |
| `0x1403fc109` | `0x141336770` | yes | `symbolic` | `movabs rax, 0x6656d55145ae815` | no | no | — | — | — |
| `0x1403fc285` | `0x14005f52c` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403fc416` | `0x1428e7cdc` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403fc779` | `0x1429c79c0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403fc9e2` | `0x14281c6be` | yes | `symbolic` | `movabs rax, 0x5dc15af555bc970a` | no | no | — | — | — |
| `0x1403fcaee` | `0x141b10e8c` | yes | `symbolic` | `movabs rax, 0xe9444bff1ff5ae4f` | no | no | — | — | — |
| `0x1403fcb49` | `0x1423e7293` | yes | `symbolic` | `movabs rax, 0xdf77a81980e5ff84` | no | no | — | — | — |
| `0x1403fcd1d` | `0x140247ca6` | yes | `symbolic` | `movabs rax, 0x9ba45a274dee74ec` | no | no | — | — | — |
| `0x1403fd01e` | `0x14018c67b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403fd33c` | `0x140fb6755` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x1403fd4af` | `0x1414d4f2f` | yes | `symbolic` | `movabs rax, 0x3eae4416425b9bed` | no | no | — | — | — |
| `0x1403fd722` | `0x14021f397` | yes | `symbolic` | `movabs rax, 0xe1bb1da95be797ec` | no | no | — | — | — |
| `0x1403fd7e8` | `0x141a44d64` | yes | `symbolic` | `movabs rax, 0x6723445335c77427` | no | no | — | — | — |
| `0x1403fd8ac` | `0x142bbe704` | yes | `symbolic` | `movabs rax, 0xa54dbc99cba1469` | no | no | — | — | — |
| `0x1403fda39` | `0x141850473` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403fdac6` | `0x14018f613` | yes | `symbolic` | `movabs rax, 0x1d09e092741d9d0e` | no | no | — | — | — |
| `0x1403fdb99` | `0x14016e6cd` | yes | `symbolic` | `movabs rax, 0x31951860f710c749` | no | no | — | — | — |
| `0x1403fdbc7` | `0x14121539e` | yes | `symbolic` | `movabs rax, 0x31951860f710c749` | no | no | — | — | — |
| `0x1403fdd03` | `0x141fd19de` | yes | `symbolic` | `movabs rax, 0x6b3880f905144030` | no | no | — | — | — |
| `0x1403fdda9` | `0x14016bed4` | yes | `symbolic` | `movabs rax, 0xa48447013e7f1542` | no | no | — | — | — |
| `0x1403fdf83` | `0x14010a5af` | yes | `symbolic` | `movabs rax, 0x31095364f35ae3f8` | no | no | — | — | — |
| `0x1403fdfd4` | `0x141a2720c` | yes | `symbolic` | `movabs rax, 0x31095364f35ae3f8` | no | no | — | — | — |
| `0x1403fe108` | `0x140247e1f` | yes | `symbolic` | `movabs rax, 0x3b597d4186f6518c` | no | no | — | — | — |
| `0x1403fe1c7` | `0x14219dc82` | yes | `symbolic` | `movabs rax, 0xc5413e89a90320d6` | no | no | — | — | — |
| `0x1403fe20f` | `0x141fcdb55` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403fe24c` | `0x142b75b57` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403fe27a` | `0x14021b0f0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1403fe508` | `0x140167611` | yes | `symbolic` | `movabs rax, 0xc4d896636d3c60ad` | no | no | — | — | — |
| `0x1403fe5db` | `0x140094e33` | yes | `symbolic` | `movabs rax, 0xb50fd37fb018935b` | no | no | — | — | — |
| `0x1403fe96a` | `0x142537b1b` | yes | `symbolic` | `movabs rax, 0x7029df9c4f6de20e` | no | no | — | — | — |
| `0x1403fe998` | `0x142653539` | yes | `symbolic` | `movabs rax, 0x7029df9c4f6de20e` | no | no | — | — | — |
| `0x1403fea16` | `0x1411e61a7` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1403feaa6` | `0x14005ff14` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1403fed66` | `0x1426c005e` | yes | `symbolic` | `movabs rax, 0x29bbab3b6ddeadfa` | no | no | — | — | — |
| `0x1403feea5` | `0x140247ea8` | yes | `symbolic` | `movabs rax, 0xd797db0bf51f2602` | no | no | — | — | — |
| `0x1403ff040` | `0x14197b8df` | yes | `symbolic` | `movabs rax, 0x3fa58554d0498d21` | no | no | — | — | — |
| `0x1403ff316` | `0x14103065f` | yes | `symbolic` | `movabs rax, 0x9e5f4e6b5857b88c` | no | no | — | — | — |
| `0x1403ff44c` | `0x14295f22c` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x1403ff567` | `0x1401675eb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403ff59f` | `0x1428422ac` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1403ff5ff` | `0x140189a5f` | yes | `symbolic` | `movabs rax, 0xafec67879e0da6d2` | no | no | — | — | — |
| `0x1403ff809` | `0x140065807` | yes | `symbolic` | `movabs rax, 0x105311f19642884e` | no | no | — | — | — |
| `0x1403ff98f` | `0x1400be550` | yes | `symbolic` | `movabs rax, 0x4648f4236c0aba8f` | no | no | — | — | — |
| `0x1403ffad9` | `0x1418e9d49` | yes | `symbolic` | `movabs rax, 0x736ca354632222f7` | no | no | — | — | — |
| `0x1403ffb51` | `0x1401ae03a` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1403ffcd0` | `0x142966d2f` | yes | `symbolic` | `movabs rax, 0x922f79a6dc35274e` | no | no | — | — | — |
| `0x1403fff4e` | `0x142314298` | yes | `symbolic` | `movabs rax, 0x49537ca1606f52ed` | no | no | — | — | — |
| `0x1404002bd` | `0x1401c4762` | yes | `symbolic` | `movabs rax, 0x60b573fcd57977d6` | no | no | — | — | — |
| `0x140400397` | `0x14240e7b0` | yes | `symbolic` | `movabs rax, 0x8c8a9498522a2948` | no | no | — | — | — |
| `0x1404007dc` | `0x1425c7251` | yes | `symbolic` | `movabs rax, 0xac835986470dc955` | no | no | — | — | — |
| `0x140400db8` | `0x14220cbf5` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140400e6a` | `0x141be507f` | yes | `symbolic` | `movabs rax, 0xf61e521d65984bce` | no | no | — | — | — |
| `0x140400f45` | `0x141706431` | yes | `symbolic` | `movabs rax, 0xb7d03496ecca1883` | no | no | — | — | — |
| `0x140401411` | `0x142a7d984` | yes | `symbolic` | `movabs rax, 0x66a8aa6c39c481ac` | no | no | — | — | — |
| `0x1404014ff` | `0x142367e1a` | yes | `symbolic` | `movabs rax, 0x6055aea7334494a6` | no | no | — | — | — |
| `0x14040157d` | `0x142644fee` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140401644` | `0x141caa021` | yes | `symbolic` | `movabs rax, 0x58afbf113b752145` | no | no | — | — | — |
| `0x140401b2d` | `0x141fc2d9b` | yes | `symbolic` | `movabs rax, 0x8a77c0f07912dcef` | no | no | — | — | — |
| `0x140401eb4` | `0x1424e41cc` | yes | `symbolic` | `movabs rax, 0xdfd7d4cc9f238864` | no | no | — | — | — |
| `0x140401fd6` | `0x1427e25c6` | yes | `symbolic` | `movabs rax, 0xaa8eb4713f85cd60` | no | no | — | — | — |
| `0x140402563` | `0x14143af0b` | yes | `symbolic` | `movabs rax, 0x36d39a93e79744e3` | no | no | — | — | — |
| `0x1404025a7` | `0x1424e4069` | yes | `symbolic` | `movabs rax, 0x36d39a93e79744e3` | no | no | — | — | — |
| `0x140402639` | `0x141c83dd8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140402742` | `0x14021a6c3` | yes | `symbolic` | `movabs rax, 0xa1b5f43fbd62774b` | no | no | — | — | — |
| `0x140402770` | `0x14220cd04` | yes | `symbolic` | `movabs rax, 0xa1b5f43fbd62774b` | no | no | — | — | — |
| `0x1404027a3` | `0x1427c9ad1` | yes | `symbolic` | `movabs rax, 0xa1b5f43fbd62774b` | no | no | — | — | — |
| `0x140402d66` | `0x14188adc8` | yes | `symbolic` | `movabs rax, 0x45b5c8223ca6df0d` | no | no | — | — | — |
| `0x140402eba` | `0x1428ee32b` | yes | `symbolic` | `movabs rax, 0xf148ac3864342cff` | no | no | — | — | — |
| `0x140402f1f` | `0x1414593e1` | yes | `symbolic` | `movabs rax, 0x749658573eb49cc9` | no | no | — | — | — |
| `0x1404031e9` | `0x14000eabb` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404032a3` | `0x142365fd6` | yes | `symbolic` | `movabs rax, 0x41c783dd5f1e76fd` | no | no | — | — | — |
| `0x14040338a` | `0x14004b3f4` | yes | `symbolic` | `movabs rax, 0xca7cab025e962a9` | no | no | — | — | — |
| `0x140403469` | `0x1418e6c92` | yes | `symbolic` | `movabs rax, 0x413a630626ec751c` | no | no | — | — | — |
| `0x1404038e9` | `0x1423eae34` | yes | `symbolic` | `movabs rax, 0x9a43bc2a2fcf423b` | no | no | — | — | — |
| `0x140403921` | `0x14009b346` | yes | `symbolic` | `movabs rax, 0x9a43bc2a2fcf423b` | no | no | — | — | — |
| `0x140403b7f` | `0x14146ec8e` | yes | `symbolic` | `movabs rax, 0xed1adcd38c095f57` | no | no | — | — | — |
| `0x140403ba8` | `0x14146eda7` | yes | `symbolic` | `movabs rax, 0xed1adcd38c095f57` | no | no | — | — | — |
| `0x140403cfe` | `0x142b585b2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040427e` | `0x140238ceb` | yes | `symbolic` | `rdmsr ` | no | no | — | — | — |
| `0x1404042ac` | `0x142a7bd56` | yes | `symbolic` | `rdmsr ` | no | no | — | — | — |
| `0x1404043fb` | `0x14014f060` | yes | `symbolic` | `movabs rax, 0x537785e167fe7368` | no | no | — | — | — |
| `0x1404044a4` | `0x141487c14` | yes | `symbolic` | `movabs rax, 0xe7f197eeb4463f06` | no | no | — | — | — |
| `0x140404532` | `0x1414e6de7` | yes | `symbolic` | `movabs rax, 0xe0af6ca38811a003` | no | no | — | — | — |
| `0x140404731` | `0x142bd1188` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14040477d` | `0x1401dd669` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140404c31` | `0x141d0e735` | yes | `symbolic` | `movabs rax, 0xd036f485b20b7e5a` | no | no | — | — | — |
| `0x140404efd` | `0x14125c57c` | yes | `symbolic` | `movabs rax, 0x5c6db8e60e4a6fc3` | no | no | — | — | — |
| `0x140404fde` | `0x140180fcf` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14040539f` | `0x1414a5a71` | yes | `symbolic` | `movabs rax, 0xf75d21ede4d8d3e5` | no | no | — | — | — |
| `0x1404053fa` | `0x1414a5add` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404057eb` | `0x14011b3da` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140405a6e` | `0x14223d556` | yes | `symbolic` | `movabs rax, 0xe3056f7566c217b5` | no | no | — | — | — |
| `0x140405b72` | `0x14156ffb0` | yes | `symbolic` | `movabs rax, 0xa583ecc620dfc0d7` | no | no | — | — | — |
| `0x140405cb7` | `0x1414b3e1b` | yes | `symbolic` | `movabs rax, 0x9c253d4986b836f8` | no | no | — | — | — |
| `0x140405ea3` | `0x1416ff059` | yes | `symbolic` | `movabs rax, 0xee808124a6b127c7` | no | no | — | — | — |
| `0x14040610c` | `0x141fe4d7d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xa0]` | no | no | — | — | — |
| `0x14040614e` | `0x1401b6802` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xa0]` | no | no | — | — | — |
| `0x140406240` | `0x14020c883` | yes | `symbolic` | `movabs rax, 0x455a4a5de72a9036` | no | no | — | — | — |
| `0x14040675e` | `0x1414cd8ff` | yes | `symbolic` | `movabs rax, 0x959ac730753aa2a9` | no | no | — | — | — |
| `0x140406791` | `0x141c49691` | yes | `symbolic` | `movabs rax, 0x959ac730753aa2a9` | no | no | — | — | — |
| `0x1404067c4` | `0x1402277c3` | yes | `symbolic` | `movabs rax, 0x959ac730753aa2a9` | no | no | — | — | — |
| `0x1404068f5` | `0x141e4ca3c` | yes | `symbolic` | `movabs rax, 0x42c1eced6ed2df39` | no | no | — | — | — |
| `0x140406bcf` | `0x141d8481e` | yes | `symbolic` | `movabs rax, 0xe391417283df0720` | no | no | — | — | — |
| `0x140406fbf` | `0x1412b639e` | yes | `symbolic` | `movabs rax, 0xae2cc4af93ac399f` | no | no | — | — | — |
| `0x140407065` | `0x1401792d4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404070d9` | `0x141fc2df6` | yes | `symbolic` | `movabs rax, 0x89e12078faa79618` | no | no | — | — | — |
| `0x140407198` | `0x1427e98cd` | yes | `symbolic` | `movabs rax, 0x507ea67d3593a71b` | no | no | — | — | — |
| `0x140407324` | `0x1414e57a4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140407352` | `0x1421a812c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404073f0` | `0x1414e58c8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14040747e` | `0x1401d57b5` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x14040764b` | `0x1414e87cf` | yes | `symbolic` | `movabs rax, 0x70bd71e0755809dd` | no | no | — | — | — |
| `0x14040778e` | `0x1414e9e77` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404077bc` | `0x1401c44c1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404078c1` | `0x142304cb8` | yes | `symbolic` | `movabs rax, 0xaa7b789d015bafc9` | no | no | — | — | — |
| `0x140407bbe` | `0x1401a633f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140407cc0` | `0x1410634ac` | yes | `mov_mem` | `mov ax, word ptr [rax]` | no | no | — | — | — |
| `0x140407e85` | `0x141b7cc2f` | yes | `symbolic` | `movabs rax, 0xa2000dc46d965209` | no | no | — | — | — |
| `0x140407fee` | `0x1414ef38e` | yes | `symbolic` | `movabs rax, 0x7187b0e75b205308` | no | no | — | — | — |
| `0x140408144` | `0x1401a768f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404082e0` | `0x142a781e5` | yes | `symbolic` | `movabs rax, 0x62278fd97f9bcd1f` | no | no | — | — | — |
| `0x1404083e3` | `0x1400971f1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140408452` | `0x14271809a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404088e7` | `0x1413fd718` | yes | `symbolic` | `movabs rax, 0xa36f8b35f7c9f2f` | no | no | — | — | — |
| `0x140408915` | `0x141edc62d` | yes | `symbolic` | `movabs rax, 0xa36f8b35f7c9f2f` | no | no | — | — | — |
| `0x140408aba` | `0x1400d71af` | yes | `symbolic` | `movabs rax, 0x1a13da3ab46a4867` | no | no | — | — | — |
| `0x140408e6f` | `0x14268e0d3` | yes | `symbolic` | `movabs rax, 0x37dadd617d47ba49` | no | no | — | — | — |
| `0x140409199` | `0x14150e19a` | yes | `symbolic` | `movabs rax, 0x4431048729fc93ef` | no | no | — | — | — |
| `0x1404091c7` | `0x1429cb3fd` | yes | `symbolic` | `movabs rax, 0x4431048729fc93ef` | no | no | — | — | — |
| `0x1404094d7` | `0x1414f0393` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1404095c8` | `0x14001892a` | yes | `symbolic` | `movabs rax, 0x1f6ccf77767f817f` | no | no | — | — | — |
| `0x140409605` | `0x142bf1557` | yes | `symbolic` | `movabs rax, 0x1f6ccf77767f817f` | no | no | — | — | — |
| `0x140409984` | `0x141ede9e5` | yes | `symbolic` | `movabs rax, 0x17a5c71f8e31b4ab` | no | no | — | — | — |
| `0x140409a9d` | `0x14009bc4c` | yes | `symbolic` | `movabs rax, 0x456b64fef5bc1e71` | no | no | — | — | — |
| `0x140409d0f` | `0x1429dc9ac` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140409e19` | `0x1400102d9` | yes | `symbolic` | `movabs rax, 0xa54bc9c6fb8497fb` | no | no | — | — | — |
| `0x14040a264` | `0x1416a36b5` | yes | `symbolic` | `movabs rax, 0x63a34a56d6f555b9` | no | no | — | — | — |
| `0x14040a4b3` | `0x142271a48` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040a4e6` | `0x14015a52e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040a528` | `0x14005d5fc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040a690` | `0x142a81c0a` | yes | `symbolic` | `movabs rax, 0xbb0010535386d644` | no | no | — | — | — |
| `0x14040a876` | `0x1422ef381` | yes | `symbolic` | `movabs rax, 0x75c1c997187166bc` | no | no | — | — | — |
| `0x14040aad2` | `0x14022775f` | yes | `symbolic` | `movabs rax, 0x1252f8d54a2b8698` | no | no | — | — | — |
| `0x14040ac8d` | `0x142bd1fd7` | yes | `symbolic` | `movabs rax, 0xe1a2ee73cf26687f` | no | no | — | — | — |
| `0x14040ad26` | `0x1429e0993` | yes | `symbolic` | `movabs rax, 0xa4e98b834b529bd2` | no | no | — | — | — |
| `0x14040ae14` | `0x14109823d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040ae4c` | `0x14173bc9c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040af01` | `0x140183268` | yes | `symbolic` | `movabs rax, 0x5631b337714a1c87` | no | no | — | — | — |
| `0x14040af39` | `0x14271b1a4` | yes | `symbolic` | `movabs rax, 0x5631b337714a1c87` | no | no | — | — | — |
| `0x14040afee` | `0x141cc3e87` | yes | `symbolic` | `movabs rax, 0x2bbc809054c007c3` | no | no | — | — | — |
| `0x14040b08a` | `0x1401e12b9` | yes | `symbolic` | `movabs rax, 0x5a70b4aaa9c5547b` | no | no | — | — | — |
| `0x14040b656` | `0x140092902` | yes | `symbolic` | `movabs rax, 0x7588b8b4365f7a50` | no | no | — | — | — |
| `0x14040b793` | `0x140076ad8` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14040b9b0` | `0x141a7058c` | yes | `symbolic` | `movabs rax, 0x2efef5771b43147e` | no | no | — | — | — |
| `0x14040ba97` | `0x1411c6045` | yes | `symbolic` | `movabs rax, 0x8966928bf758bee7` | no | no | — | — | — |
| `0x14040bc5f` | `0x1427b8253` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14040bc8d` | `0x142609e8a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14040be43` | `0x141978d97` | yes | `symbolic` | `movabs rax, 0x6ebd2229f4dbd48c` | no | no | — | — | — |
| `0x14040bf90` | `0x142693e56` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040c0e2` | `0x1401c2ab9` | yes | `symbolic` | `movabs rax, 0x997d7a5164863193` | no | no | — | — | — |
| `0x14040c31d` | `0x140222b58` | yes | `symbolic` | `movabs rax, 0x4952c4d6394bed61` | no | no | — | — | — |
| `0x14040c3fd` | `0x1421b08a6` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040c4ac` | `0x141df467e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040c6b7` | `0x141590521` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040caed` | `0x1401bf073` | yes | `symbolic` | `movabs rax, 0x73b7ce536f444539` | no | no | — | — | — |
| `0x14040cba7` | `0x14143bf5f` | yes | `symbolic` | `movabs rax, 0xfc1e93294740838a` | no | no | — | — | — |
| `0x14040ccfc` | `0x1400d55e3` | yes | `symbolic` | `movabs rax, 0x1a14cced4f45c3ec` | no | no | — | — | — |
| `0x14040ce88` | `0x1417c5897` | yes | `symbolic` | `movabs rax, 0x22f3534d200d7437` | no | no | — | — | — |
| `0x14040cec0` | `0x1411ad142` | yes | `symbolic` | `movabs rax, 0x22f3534d200d7437` | no | no | — | — | — |
| `0x14040cf9f` | `0x1400f39bb` | yes | `symbolic` | `movabs rax, 0x35d13686e990d34b` | no | no | — | — | — |
| `0x14040d00e` | `0x14018dedf` | yes | `symbolic` | `movabs rax, 0x76ea1d2bc1e21339` | no | no | — | — | — |
| `0x14040d20c` | `0x14294081b` | yes | `symbolic` | `movabs rax, 0x55fa97cc8c8b702c` | no | no | — | — | — |
| `0x14040d358` | `0x141c31850` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040d66c` | `0x140f70bcf` | yes | `symbolic` | `movabs rax, 0xad03087825ac6aaf` | no | no | — | — | — |
| `0x14040d7bb` | `0x14004af5d` | yes | `symbolic` | `movabs rax, 0x82d103316c05c37e` | no | no | — | — | — |
| `0x14040db4b` | `0x142b93a20` | yes | `symbolic` | `movabs rax, 0x613605e5323253c8` | no | no | — | — | — |
| `0x14040dbba` | `0x140247da1` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14040dcfa` | `0x142326d33` | yes | `symbolic` | `movabs rax, 0xb0b556f8278c9653` | no | no | — | — | — |
| `0x14040dd78` | `0x142b536cb` | yes | `symbolic` | `movabs rax, 0x3e6a1b7dd7600e00` | no | no | — | — | — |
| `0x14040df1f` | `0x14239c388` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040e16e` | `0x14016fc29` | yes | `symbolic` | `movabs rax, 0xcae75520486ac1d5` | no | no | — | — | — |
| `0x14040e4eb` | `0x14157770f` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14040e836` | `0x141923447` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14040e9b7` | `0x14020dde5` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040ec63` | `0x1401950d2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14040ece1` | `0x141470988` | yes | `symbolic` | `movabs rax, 0x1672dd06ad89f0cc` | no | no | — | — | — |
| `0x14040ee58` | `0x1414d5fd0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040ee95` | `0x141afd34b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040ef51` | `0x141623d6a` | yes | `symbolic` | `movabs rax, 0x27187bbb7c284e23` | no | no | — | — | — |
| `0x14040ef84` | `0x140079a09` | yes | `symbolic` | `movabs rax, 0x27187bbb7c284e23` | no | no | — | — | — |
| `0x14040f06a` | `0x140133904` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040f486` | `0x141d53331` | yes | `symbolic` | `movabs rax, 0xba29fe4029799f2e` | no | no | — | — | — |
| `0x14040f5af` | `0x140221fe8` | yes | `symbolic` | `movabs rax, 0xc76e1ab312b649d6` | no | no | — | — | — |
| `0x14040f69a` | `0x141735b76` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14040f755` | `0x1423b6238` | yes | `symbolic` | `movabs rax, 0x2f89c2b3164c20a7` | no | no | — | — | — |
| `0x14040f84a` | `0x141eba85e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040fab3` | `0x1424496ba` | yes | `symbolic` | `movabs rax, 0xb488d88ab6ed75eb` | no | no | — | — | — |
| `0x14040fc47` | `0x1410d885d` | yes | `symbolic` | `movabs rax, 0x2c94df5a29767e0f` | no | no | — | — | — |
| `0x14040fc89` | `0x1400f425a` | yes | `symbolic` | `movabs rax, 0x2c94df5a29767e0f` | no | no | — | — | — |
| `0x14040fdf8` | `0x1401e2c17` | yes | `symbolic` | `movabs rax, 0x358ddcb5c818a27e` | no | no | — | — | — |
| `0x14040ff0c` | `0x141e4d862` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14040ffe0` | `0x14023acd4` | yes | `symbolic` | `movabs rax, 0xe4211e20824f5b61` | no | no | — | — | — |
| `0x14041005b` | `0x14010d7f2` | yes | `symbolic` | `movabs rax, 0x4634b2d4fd8a8c59` | no | no | — | — | — |
| `0x1404100fc` | `0x141651961` | yes | `symbolic` | `movabs rax, 0xe60493197962b23e` | no | no | — | — | — |
| `0x1404101e1` | `0x14165321c` | yes | `symbolic` | `movabs rax, 0x44904309d50fd2a6` | no | no | — | — | — |
| `0x14041021e` | `0x141e35e30` | yes | `symbolic` | `movabs rax, 0x44904309d50fd2a6` | no | no | — | — | — |
| `0x14041039d` | `0x14192339b` | yes | `symbolic` | `movabs rax, 0xba240642041e1cdb` | no | no | — | — | — |
| `0x14041063b` | `0x140097614` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140410808` | `0x14211f360` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14041083b` | `0x141dc3424` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140410965` | `0x14024727c` | yes | `symbolic` | `movabs rax, 0xb66ff162d9967127` | no | no | — | — | — |
| `0x140410abb` | `0x14226885f` | yes | `symbolic` | `movabs rax, 0xddc55725149280f` | no | no | — | — | — |
| `0x140410b75` | `0x14016eee1` | yes | `symbolic` | `movabs rax, 0x8bb25c26ed73b81f` | no | no | — | — | — |
| `0x140410cb6` | `0x1410f19cc` | yes | `symbolic` | `movabs rax, 0x6b3482d7caa44d7d` | no | no | — | — | — |
| `0x140410d02` | `0x1401d5944` | yes | `symbolic` | `movabs rax, 0x6b3482d7caa44d7d` | no | no | — | — | — |
| `0x14041121e` | `0x1400a7614` | yes | `symbolic` | `movabs rax, 0x542a7a6d07cbdf5b` | no | no | — | — | — |
| `0x1404114f7` | `0x141dbc24e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404118a5` | `0x1402296d1` | yes | `symbolic` | `movabs rax, 0x95eb9d3a2a26cb27` | no | no | — | — | — |
| `0x140411aa8` | `0x1425bf776` | yes | `symbolic` | `movabs rax, 0xa7a526712e3b5c56` | no | no | — | — | — |
| `0x140411afe` | `0x14169e412` | yes | `symbolic` | `movabs rax, 0x195c4d45665f20b8` | no | no | — | — | — |
| `0x140411bfb` | `0x14247d189` | yes | `symbolic` | `movabs rax, 0xda6e042a03b8ae51` | no | no | — | — | — |
| `0x140411d35` | `0x14280b60d` | yes | `symbolic` | `movabs rax, 0x22306f9637d67644` | no | no | — | — | — |
| `0x140411ed2` | `0x141eef889` | yes | `symbolic` | `movabs rax, 0xd34544de1296d287` | no | no | — | — | — |
| `0x140411f3c` | `0x1423a6b08` | yes | `symbolic` | `movabs rax, 0xd3bae79e19d9ce9e` | no | no | — | — | — |
| `0x140411f6a` | `0x14008d48e` | yes | `symbolic` | `movabs rax, 0xd3bae79e19d9ce9e` | no | no | — | — | — |
| `0x140412323` | `0x1400f319f` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140412351` | `0x141dc322b` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14041241a` | `0x141175d3b` | yes | `symbolic` | `movabs rax, 0x6684484ee2ceadb0` | no | no | — | — | — |
| `0x14041244d` | `0x140115019` | yes | `symbolic` | `movabs rax, 0x6684484ee2ceadb0` | no | no | — | — | — |
| `0x140412630` | `0x1400612d3` | yes | `symbolic` | `movabs rax, 0xc01ad9801d5a2474` | no | no | — | — | — |
| `0x140412a3a` | `0x1400f2ff6` | yes | `symbolic` | `movabs rax, 0x223b00f850f28aa5` | no | no | — | — | — |
| `0x140412e75` | `0x142286035` | yes | `symbolic` | `movabs rax, 0x561caa09908f87aa` | no | no | — | — | — |
| `0x1404133d8` | `0x14004b060` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404135d3` | `0x142386d9e` | yes | `symbolic` | `movabs rax, 0xb371e697ae34494b` | no | no | — | — | — |
| `0x140413601` | `0x14004dda7` | yes | `symbolic` | `movabs rax, 0xb371e697ae34494b` | no | no | — | — | — |
| `0x1404137e3` | `0x14176ae83` | yes | `symbolic` | `movabs rax, 0xe08a7a6b92c6a76f` | no | no | — | — | — |
| `0x140413baa` | `0x140018406` | yes | `symbolic` | `movabs rax, 0xde5b430c26934f90` | no | no | — | — | — |
| `0x140413d09` | `0x142148441` | yes | `symbolic` | `movabs rax, 0x74e5e110fc2de622` | no | no | — | — | — |
| `0x140413f50` | `0x140fef3ba` | yes | `symbolic` | `movabs rax, 0xa98eefddd6597432` | no | no | — | — | — |
| `0x140414099` | `0x141e52833` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404141e2` | `0x1416e8f21` | yes | `symbolic` | `movabs rax, 0xe36d6dbf165805d7` | no | no | — | — | — |
| `0x1404142f8` | `0x1427865bc` | yes | `symbolic` | `movabs rax, 0x25f4fc61f542743b` | no | no | — | — | — |
| `0x140414595` | `0x14291d8a8` | yes | `symbolic` | `movabs rax, 0xa7be6e5be1bf1170` | no | no | — | — | — |
| `0x140414861` | `0x141d1e04a` | yes | `symbolic` | `movabs rax, 0x29e8e72ce8526803` | no | no | — | — | — |
| `0x140414957` | `0x142a63e5d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140414b01` | `0x1418abd70` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x118]` | no | no | — | — | — |
| `0x140414df0` | `0x1416ddf50` | yes | `symbolic` | `movabs rax, 0x8527c3542511c0d9` | no | no | — | — | — |
| `0x140414e0a` | `0x141706689` | yes | `symbolic` | `movabs rax, 0x8527c3542511c0d9` | no | no | — | — | — |
| `0x140414f08` | `0x1425d009c` | yes | `symbolic` | `movabs rax, 0x2f118eb11fda236e` | no | no | — | — | — |
| `0x14041530d` | `0x141709623` | yes | `symbolic` | `movabs rax, 0xd79216be561d0666` | no | no | — | — | — |
| `0x140415710` | `0x1425e2330` | yes | `symbolic` | `movabs rax, 0xb5611fa53d39f1e3` | no | no | — | — | — |
| `0x140415b1c` | `0x14014076d` | yes | `symbolic` | `movabs rax, 0x790ecada67a2c6d1` | no | no | — | — | — |
| `0x140415bc7` | `0x141712209` | yes | `symbolic` | `movabs rax, 0x2a8077123cf1e508` | no | no | — | — | — |
| `0x140415c78` | `0x142be7068` | yes | `symbolic` | `movabs rax, 0x901cd7dab25424c4` | no | no | — | — | — |
| `0x140416068` | `0x14015a2ca` | yes | `symbolic` | `movabs rax, 0x77f463b6f5207093` | no | no | — | — | — |
| `0x14041614c` | `0x1428be769` | yes | `symbolic` | `movabs rax, 0xcba2b703275c8f7c` | no | no | — | — | — |
| `0x140416361` | `0x1418fc1e5` | yes | `symbolic` | `movabs rax, 0x4a3dd895b5ebc8f4` | no | no | — | — | — |
| `0x140416668` | `0x140f539e2` | yes | `symbolic` | `movabs rax, 0xa4eec005b211bff0` | no | no | — | — | — |
| `0x140416763` | `0x14003b2dc` | yes | `symbolic` | `movabs rax, 0x68bcd708cee17687` | no | no | — | — | — |
| `0x1404167e1` | `0x141066dc2` | yes | `symbolic` | `movabs rax, 0x5acdebf799bf6f9a` | no | no | — | — | — |
| `0x140416901` | `0x141816763` | yes | `symbolic` | `movabs rax, 0x7f03f2fe20762fae` | no | no | — | — | — |
| `0x140416b74` | `0x141282d64` | yes | `symbolic` | `xchg qword ptr [rbx], rax` | no | no | — | — | — |
| `0x140416cdf` | `0x1400d6d96` | yes | `symbolic` | `movabs rax, 0x45198ec3ddf1dae6` | no | no | — | — | — |
| `0x140416d49` | `0x1428c4069` | yes | `symbolic` | `movabs rax, 0xc11e153cee146f09` | no | no | — | — | — |
| `0x140416df8` | `0x141aa0956` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140416e64` | `0x14173a6bd` | yes | `symbolic` | `movabs rax, 0x59477865517200f0` | no | no | — | — | — |
| `0x140416e9c` | `0x142c200c2` | yes | `symbolic` | `movabs rax, 0x59477865517200f0` | no | no | — | — | — |
| `0x140416f0b` | `0x14141f9d3` | yes | `symbolic` | `movabs rax, 0x9076542704e19f4b` | no | no | — | — | — |
| `0x140416fb1` | `0x141623a1c` | yes | `symbolic` | `movabs rax, 0xb1327d02078d9f61` | no | no | — | — | — |
| `0x14041729b` | `0x1401ce777` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14041768d` | `0x1417446f1` | yes | `symbolic` | `movabs rax, 0x438a4901b12dde09` | no | no | — | — | — |
| `0x140417944` | `0x1412192cc` | yes | `symbolic` | `movabs rax, 0xb3629137a8b7b4e0` | no | no | — | — | — |
| `0x140417b58` | `0x1401e00a1` | yes | `symbolic` | `movabs rax, 0xe0f8031ca6fa33f` | no | no | — | — | — |
| `0x1404181d7` | `0x1418c6408` | yes | `symbolic` | `movabs rax, 0x69cabe0bea4eb1e7` | no | no | — | — | — |
| `0x140418255` | `0x1400d24ab` | yes | `symbolic` | `movabs rax, 0x27135facd394da7` | no | no | — | — | — |
| `0x14041851e` | `0x141d6ea52` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404185d3` | `0x1401a0d9e` | yes | `symbolic` | `movabs rax, 0x48fe2a6f341f8809` | no | no | — | — | — |
| `0x1404189d5` | `0x141e52882` | yes | `symbolic` | `movabs rax, 0xbedb20ca30bce8cb` | no | no | — | — | — |
| `0x140418c76` | `0x14158a3a1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140418fa5` | `0x141934754` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404191fe` | `0x141588c42` | yes | `symbolic` | `movabs rax, 0xc3acea74ed0bc050` | no | no | — | — | — |
| `0x1404194e0` | `0x140fa299b` | yes | `symbolic` | `movabs rax, 0xb498247505f6d40a` | no | no | — | — | — |
| `0x140419559` | `0x141474d80` | yes | `symbolic` | `movabs rax, 0x22f90441c0b9b575` | no | no | — | — | — |
| `0x1404196bf` | `0x1428c5bec` | yes | `symbolic` | `movabs rax, 0x97c9a80dbaf95df6` | no | no | — | — | — |
| `0x140419738` | `0x142c1345a` | yes | `symbolic` | `movabs rax, 0x8a5fee5403a3a210` | no | no | — | — | — |
| `0x1404198f1` | `0x1400521d6` | yes | `symbolic` | `movabs rax, 0xbf2855bec73ae87b` | no | no | — | — | — |
| `0x14041991a` | `0x1417a2f6d` | yes | `symbolic` | `movabs rax, 0xbf2855bec73ae87b` | no | no | — | — | — |
| `0x140419a26` | `0x141c26437` | yes | `symbolic` | `movabs rax, 0xc5f45d8b00fcb0cd` | no | no | — | — | — |
| `0x140419d66` | `0x140084bb1` | yes | `symbolic` | `movabs rax, 0xb7e9a844705e0d0e` | no | no | — | — | — |
| `0x140419dc8` | `0x14275dd3d` | yes | `symbolic` | `movabs rax, 0xb7e9a844705e0d0e` | no | no | — | — | — |
| `0x140419fb6` | `0x141dd4386` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140419fe4` | `0x141a373af` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14041a128` | `0x141f72ba9` | yes | `symbolic` | `mov rax, cr3` | no | no | — | — | — |
| `0x14041a59e` | `0x140079b67` | yes | `symbolic` | `movabs rax, 0xd21b3eb71b592dfc` | no | no | — | — | — |
| `0x14041a643` | `0x140226b82` | yes | `symbolic` | `movabs rax, 0x7a75516326f7c349` | no | no | — | — | — |
| `0x14041a676` | `0x1417a43f6` | yes | `symbolic` | `movabs rax, 0x7a75516326f7c349` | no | no | — | — | — |
| `0x14041a965` | `0x14157f947` | yes | `symbolic` | `movabs rax, 0xc21d9c6bad5663b6` | no | no | — | — | — |
| `0x14041ad3b` | `0x14107a874` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041af84` | `0x1417dcf05` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041aff3` | `0x140ef507c` | yes | `symbolic` | `movabs rax, 0xc96fd1540d0e54ff` | no | no | — | — | — |
| `0x14041b026` | `0x14196376e` | yes | `symbolic` | `movabs rax, 0xc96fd1540d0e54ff` | no | no | — | — | — |
| `0x14041b0f3` | `0x140199072` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14041b162` | `0x140184a86` | yes | `symbolic` | `movabs rax, 0x3fa059a3ead17838` | no | no | — | — | — |
| `0x14041b278` | `0x141d92f09` | yes | `symbolic` | `movabs rax, 0x92431f67248a718a` | no | no | — | — | — |
| `0x14041b2b0` | `0x141a38452` | yes | `symbolic` | `movabs rax, 0x92431f67248a718a` | no | no | — | — | — |
| `0x14041b2de` | `0x1429f5089` | yes | `symbolic` | `movabs rax, 0x92431f67248a718a` | no | no | — | — | — |
| `0x14041b731` | `0x140109b03` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x118]` | no | no | — | — | — |
| `0x14041b7a0` | `0x141c264bd` | yes | `symbolic` | `movabs rax, 0xc13a5e83eaaeb958` | no | no | — | — | — |
| `0x14041b995` | `0x141d37b03` | yes | `symbolic` | `movabs rax, 0x27b9d18bb2f80628` | no | no | — | — | — |
| `0x14041b9d7` | `0x141d2617a` | yes | `symbolic` | `movabs rax, 0x27b9d18bb2f80628` | no | no | — | — | — |
| `0x14041ba5a` | `0x1426e7258` | yes | `symbolic` | `movabs rax, 0x5e212e8e6319d5ab` | no | no | — | — | — |
| `0x14041bb82` | `0x140075ab8` | yes | `symbolic` | `movabs rax, 0x6310c905278378ec` | no | no | — | — | — |
| `0x14041bbba` | `0x1420e0442` | yes | `symbolic` | `movabs rax, 0x6310c905278378ec` | no | no | — | — | — |
| `0x14041bc74` | `0x1428fc87b` | yes | `symbolic` | `movabs rax, 0x4be092396fe5681e` | no | no | — | — | — |
| `0x14041be9b` | `0x141b62c90` | yes | `symbolic` | `movabs rax, 0xfa51af5457cc2f` | no | no | — | — | — |
| `0x14041c022` | `0x1423e0649` | yes | `symbolic` | `movabs rax, 0xbe70e7c732843009` | no | no | — | — | — |
| `0x14041c0ee` | `0x1401bd91d` | yes | `symbolic` | `movabs rax, 0x8c9ef8e192629749` | no | no | — | — | — |
| `0x14041c11c` | `0x1413dec57` | yes | `symbolic` | `movabs rax, 0x8c9ef8e192629749` | no | no | — | — | — |
| `0x14041c24b` | `0x14170e16f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041c54d` | `0x14006670a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14041c5fd` | `0x141bba1f1` | yes | `symbolic` | `movabs rax, 0x6705fe2927e3164` | no | no | — | — | — |
| `0x14041c6ad` | `0x14003a577` | yes | `symbolic` | `movabs rax, 0xbb56545c9e3290c6` | no | no | — | — | — |
| `0x14041ca83` | `0x140194cd1` | yes | `symbolic` | `movabs rax, 0xbf8713b3471c3721` | no | no | — | — | — |
| `0x14041ce57` | `0x1413b0194` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041cf14` | `0x14258641a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041cfb5` | `0x141183d2d` | yes | `symbolic` | `movabs rax, 0xbf8fbb46aeba3de8` | no | no | — | — | — |
| `0x14041d024` | `0x141833927` | yes | `symbolic` | `movabs rax, 0xaabddf1e8a33b17e` | no | no | — | — | — |
| `0x14041d057` | `0x14013405a` | yes | `symbolic` | `movabs rax, 0xaabddf1e8a33b17e` | no | no | — | — | — |
| `0x14041d11b` | `0x1429ff22d` | yes | `symbolic` | `movabs rax, 0x37f4586c2c49f79` | no | no | — | — | — |
| `0x14041d149` | `0x141a15daa` | yes | `symbolic` | `movabs rax, 0x37f4586c2c49f79` | no | no | — | — | — |
| `0x14041d307` | `0x14225203e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14041d335` | `0x140222677` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14041d3ae` | `0x1400106ff` | yes | `symbolic` | `movabs rax, 0x9a5883ba5540a3f6` | no | no | — | — | — |
| `0x14041d60e` | `0x140037f4d` | yes | `symbolic` | `movabs rax, 0x6ef8e133739613e0` | no | no | — | — | — |
| `0x14041d6be` | `0x1400a1c12` | yes | `symbolic` | `movabs rax, 0x49093cc2159a1951` | no | no | — | — | — |
| `0x14041d6e7` | `0x141844ce0` | yes | `symbolic` | `movabs rax, 0x49093cc2159a1951` | no | no | — | — | — |
| `0x14041db53` | `0x1423812bc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14041dbbd` | `0x142945a58` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041dbeb` | `0x14009bd5f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041de31` | `0x141eb3a05` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14041e068` | `0x141854ceb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14041e0a0` | `0x1411f7af1` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14041e150` | `0x1401de64d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14041e1bf` | `0x141d1f38f` | yes | `symbolic` | `movabs rax, 0x116aad93156ac6f0` | no | no | — | — | — |
| `0x14041e479` | `0x141b4f973` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14041e5bc` | `0x142765449` | yes | `symbolic` | `movabs rax, 0xd7c5a4d02f666c95` | no | no | — | — | — |
| `0x14041e6cd` | `0x142647159` | yes | `symbolic` | `movabs rax, 0xcb12fb50bbec5ecb` | no | no | — | — | — |
| `0x14041e872` | `0x1400100d9` | yes | `symbolic` | `movabs rax, 0x5eeb06a3b4876ac2` | no | no | — | — | — |
| `0x14041eb25` | `0x14195a159` | yes | `symbolic` | `movabs rax, 0xf6985be7628da408` | no | no | — | — | — |
| `0x14041eb53` | `0x140145ca8` | yes | `symbolic` | `movabs rax, 0xf6985be7628da408` | no | no | — | — | — |
| `0x14041ebab` | `0x1411df651` | yes | `symbolic` | `movabs rax, 0xf6985be7628da408` | no | no | — | — | — |
| `0x14041ebde` | `0x141828afe` | yes | `symbolic` | `movabs rax, 0xf6985be7628da408` | no | no | — | — | — |
| `0x14041ecb5` | `0x141861b52` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14041ee69` | `0x142873e82` | yes | `symbolic` | `movabs rax, 0xd4b688e25d7d0d7d` | no | no | — | — | — |
| `0x14041f18f` | `0x140195a33` | yes | `symbolic` | `movabs rax, 0xc0e67e7afae62dd0` | no | no | — | — | — |
| `0x14041f1c2` | `0x14152bfb6` | yes | `symbolic` | `movabs rax, 0xc0e67e7afae62dd0` | no | no | — | — | — |
| `0x14041f2e2` | `0x14102694f` | yes | `symbolic` | `movabs rax, 0xef2d23f8ecbb91e9` | no | no | — | — | — |
| `0x14041f36a` | `0x141ce91a7` | yes | `symbolic` | `movabs rax, 0xa5627d3d64343c51` | no | no | — | — | — |
| `0x14041f4f6` | `0x142b571d8` | yes | `symbolic` | `movabs rax, 0x847243894e0e2507` | no | no | — | — | — |
| `0x14041f52e` | `0x1417708ca` | yes | `symbolic` | `movabs rax, 0x847243894e0e2507` | no | no | — | — | — |
| `0x14041f827` | `0x1416921cd` | yes | `symbolic` | `movabs rax, 0x86f9a3be8448b587` | no | no | — | — | — |
| `0x14041fa8e` | `0x14188b1d6` | yes | `symbolic` | `movabs rax, 0x85b3791fb6c75e24` | no | no | — | — | — |
| `0x14041fb3a` | `0x14187f28e` | yes | `symbolic` | `movabs rax, 0xce442f4625ec997f` | no | no | — | — | — |
| `0x14041fbab` | `0x1423934d1` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14041fde6` | `0x142971ee2` | yes | `symbolic` | `movabs rax, 0x2ad06a56233dab67` | no | no | — | — | — |
| `0x14041fe14` | `0x1412a14d0` | yes | `symbolic` | `movabs rax, 0x2ad06a56233dab67` | no | no | — | — | — |
| `0x140420073` | `0x142775809` | yes | `symbolic` | `movabs rax, 0x55390928566b5bd6` | no | no | — | — | — |
| `0x1404202f2` | `0x140131412` | yes | `symbolic` | `movabs rax, 0x2519e6a52b15225f` | no | no | — | — | — |
| `0x14042044d` | `0x14189ddb2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042064c` | `0x14133bd71` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404206cf` | `0x1401ad72d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404208eb` | `0x1429d7e47` | yes | `symbolic` | `movabs rax, 0xc8a3c67b4cb30576` | no | no | — | — | — |
| `0x140420dc9` | `0x1413a04c9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140420dfc` | `0x142967133` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140420f64` | `0x14295ef71` | yes | `symbolic` | `movabs rax, 0x23cd15b3253ef66` | no | no | — | — | — |
| `0x1404210e6` | `0x1422fac73` | yes | `symbolic` | `movabs rax, 0xd45a9bf88a1615b6` | no | no | — | — | — |
| `0x140421155` | `0x1418c6647` | yes | `symbolic` | `movabs rax, 0xdf0483b20083ef10` | no | no | — | — | — |
| `0x140421219` | `0x140174bbe` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404216b9` | `0x140131c28` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140421a26` | `0x142593bb0` | yes | `symbolic` | `movabs rax, 0x7f5104d64cdd80d3` | no | no | — | — | — |
| `0x140421b08` | `0x14205c922` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140421b47` | `0x140075ccd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140421c08` | `0x141e51650` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140421d02` | `0x1401d4888` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140421eac` | `0x140221f58` | yes | `symbolic` | `movabs rax, 0x74563096ba16f8c7` | no | no | — | — | — |
| `0x140421f25` | `0x142b375a4` | yes | `symbolic` | `movabs rax, 0x1d8d61d95dbf2ba3` | no | no | — | — | — |
| `0x140421fe1` | `0x1421aeab3` | yes | `symbolic` | `movabs rax, 0xc438ff0a3babd054` | no | no | — | — | — |
| `0x140422190` | `0x141e3c5b1` | yes | `symbolic` | `movabs rax, 0x39e1a6ba82699e3c` | no | no | — | — | — |
| `0x1404222f5` | `0x140162a00` | yes | `symbolic` | `movabs rax, 0xcaec436d77757208` | no | no | — | — | — |
| `0x14042239b` | `0x1418f8973` | yes | `symbolic` | `movabs rax, 0x188513760f1a40be` | no | no | — | — | — |
| `0x1404223ec` | `0x1410930aa` | yes | `symbolic` | `movabs rax, 0x188513760f1a40be` | no | no | — | — | — |
| `0x14042242b` | `0x14006d95b` | yes | `symbolic` | `movabs rax, 0x188513760f1a40be` | no | no | — | — | — |
| `0x1404224e0` | `0x1417120c8` | yes | `symbolic` | `movabs rax, 0x3174cd225d6208f5` | no | no | — | — | — |
| `0x14042251d` | `0x140196fbe` | yes | `symbolic` | `movabs rax, 0x3174cd225d6208f5` | no | no | — | — | — |
| `0x1404225f9` | `0x1400ee052` | yes | `symbolic` | `movabs rax, 0xc00796476a155d8d` | no | no | — | — | — |
| `0x14042298d` | `0x1427ed750` | yes | `symbolic` | `movabs rax, 0x4c98c012435090cb` | no | no | — | — | — |
| `0x140422ab3` | `0x140171f34` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140422ae1` | `0x1411acfe9` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140422b8c` | `0x142812ad6` | yes | `symbolic` | `movabs rax, 0xdb0de0a70643427a` | no | no | — | — | — |
| `0x140422c1e` | `0x1423f2a3a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140422dbb` | `0x1422e89f0` | yes | `symbolic` | `movabs rax, 0x5b9f62701e5172b4` | no | no | — | — | — |
| `0x140423042` | `0x14288abfd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404231d4` | `0x141e83aa8` | yes | `symbolic` | `movabs rax, 0x8ccf5afa12235a40` | no | no | — | — | — |
| `0x1404233b9` | `0x1400e5e9a` | yes | `symbolic` | `movabs rax, 0xe189d5b9e3c3cc8c` | no | no | — | — | — |
| `0x14042347d` | `0x141aa206b` | yes | `symbolic` | `movabs rax, 0xb61da4d5629f1974` | no | no | — | — | — |
| `0x1404239af` | `0x140fa9891` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404239e7` | `0x141cc9b3d` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140423a1f` | `0x1400bfd0e` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x140423b35` | `0x1416ee060` | yes | `symbolic` | `movabs rax, 0x6a641cfde3ce7bda` | no | no | — | — | — |
| `0x140423b68` | `0x14016cc6f` | yes | `symbolic` | `movabs rax, 0x6a641cfde3ce7bda` | no | no | — | — | — |
| `0x140423c46` | `0x1400436aa` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140423cb0` | `0x140eaf21d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140423e31` | `0x14019223e` | yes | `symbolic` | `movabs rax, 0x3e35dacd639470c2` | no | no | — | — | — |
| `0x1404241a3` | `0x1420f3273` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14042435d` | `0x14126518d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140424390` | `0x14007802e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404243fa` | `0x140247d62` | yes | `symbolic` | `movabs rax, 0x684ce5f47c69fd25` | no | no | — | — | — |
| `0x14042445a` | `0x14007c087` | yes | `symbolic` | `movabs rax, 0x543a89baf25d6de6` | no | no | — | — | — |
| `0x140424492` | `0x1401e1485` | yes | `symbolic` | `movabs rax, 0x543a89baf25d6de6` | no | no | — | — | — |
| `0x1404247ee` | `0x1424b6493` | yes | `symbolic` | `movabs rax, 0x79fbbfe45ae6bb49` | no | no | — | — | — |
| `0x140424af2` | `0x14016bc28` | yes | `symbolic` | `movabs rax, 0xf7558ec1c8a37eb8` | no | no | — | — | — |
| `0x140424c35` | `0x1400a1a13` | yes | `symbolic` | `movabs rax, 0xcc57497308a76c70` | no | no | — | — | — |
| `0x140424ec0` | `0x1421a7d50` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140424feb` | `0x1401d8e29` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14042505a` | `0x14270aaca` | yes | `symbolic` | `movabs rax, 0xc29e827cf8f17380` | no | no | — | — | — |
| `0x140425105` | `0x14020c55c` | yes | `symbolic` | `movabs rax, 0x236ae6b9690afb1b` | no | no | — | — | — |
| `0x1404251a3` | `0x141d92f18` | yes | `symbolic` | `movabs rax, 0xa371d67a78082f7b` | no | no | — | — | — |
| `0x1404254a7` | `0x1413129f3` | yes | `symbolic` | `movabs rax, 0x3aa33ff9a01ac6cd` | no | no | — | — | — |
| `0x140425630` | `0x14196826f` | yes | `symbolic` | `movabs rax, 0xb8730562e501eb1b` | no | no | — | — | — |
| `0x140425849` | `0x1421dd226` | yes | `symbolic` | `movabs rax, 0x82e326fdd5ded4f2` | no | no | — | — | — |
| `0x1404258c2` | `0x142808d1c` | yes | `symbolic` | `movabs rax, 0x81aa2cc656ca9a18` | no | no | — | — | — |
| `0x140425cc3` | `0x1425c734e` | yes | `symbolic` | `movabs rax, 0x967c65e06bb0cb0a` | no | no | — | — | — |
| `0x140425e8c` | `0x14141e69e` | yes | `symbolic` | `movabs rax, 0x5badd4fc49e26653` | no | no | — | — | — |
| `0x140426280` | `0x1400ae3bb` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404264a9` | `0x1401953cc` | yes | `symbolic` | `movabs rax, 0x82159e201abc7532` | no | no | — | — | — |
| `0x14042658c` | `0x1417fef2d` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14042660e` | `0x1415db3be` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14042691d` | `0x141d40af7` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140426955` | `0x142a63d66` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140426b6b` | `0x141990d21` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140426cd6` | `0x14001318f` | yes | `symbolic` | `movabs rax, 0xf463f2ed278f125a` | no | no | — | — | — |
| `0x140426d04` | `0x14010ab8b` | yes | `symbolic` | `movabs rax, 0xf463f2ed278f125a` | no | no | — | — | — |
| `0x140426d1e` | `0x141993446` | yes | `symbolic` | `movabs rax, 0xf463f2ed278f125a` | no | no | — | — | — |
| `0x140426fd9` | `0x1401a1052` | yes | `symbolic` | `movabs rax, 0x50d8633799534f71` | no | no | — | — | — |
| `0x140427034` | `0x1419a3c1a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140427175` | `0x142989ba8` | yes | `symbolic` | `movabs rax, 0x4448f1e955122b7c` | no | no | — | — | — |
| `0x1404271a3` | `0x14017adc5` | yes | `symbolic` | `movabs rax, 0x4448f1e955122b7c` | no | no | — | — | — |
| `0x1404271fe` | `0x1419a67c4` | yes | `symbolic` | `movabs rax, 0x9f32da53d244b171` | no | no | — | — | — |
| `0x1404272ae` | `0x142052128` | yes | `symbolic` | `movabs rax, 0xda9b8afe4de2e084` | no | no | — | — | — |
| `0x140427442` | `0x140171956` | yes | `symbolic` | `movabs rax, 0x615501241390d16b` | no | no | — | — | — |
| `0x1404275a0` | `0x141d73dfb` | yes | `symbolic` | `movabs rax, 0x34bedca3314717b0` | no | no | — | — | — |
| `0x14042776e` | `0x1428390ee` | yes | `symbolic` | `movabs rax, 0x2387f439d4c3abd` | no | no | — | — | — |
| `0x1404279e8` | `0x141d833e1` | yes | `symbolic` | `movabs rax, 0xf4ae11ef636cbb9c` | no | no | — | — | — |
| `0x140427b4c` | `0x1419bff55` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140427ef1` | `0x1419c5db9` | yes | `symbolic` | `movabs rax, 0xa5c36395410864e6` | no | no | — | — | — |
| `0x140427ff3` | `0x1419c6049` | yes | `symbolic` | `movabs rax, 0xe294f6ee0eadd783` | no | no | — | — | — |
| `0x140428111` | `0x1418f88ce` | yes | `symbolic` | `movabs rax, 0x7ec9b1904b60bffe` | no | no | — | — | — |
| `0x140428185` | `0x14011b057` | yes | `symbolic` | `movabs rax, 0x812b15a5b8fc4cdb` | no | no | — | — | — |
| `0x140428212` | `0x14010c94d` | yes | `symbolic` | `movabs rax, 0x57bc81495aeea1d3` | no | no | — | — | — |
| `0x14042828b` | `0x1401dee8d` | yes | `symbolic` | `movabs rax, 0x32f9c48d0db87dca` | no | no | — | — | — |
| `0x140428377` | `0x140228538` | yes | `symbolic` | `movabs rax, 0xb6b73ef4672c0263` | no | no | — | — | — |
| `0x1404286ee` | `0x1426e5ce0` | yes | `symbolic` | `movabs rax, 0x62c4210633d680eb` | no | no | — | — | — |
| `0x140428744` | `0x142614576` | yes | `symbolic` | `movabs rax, 0x898e5fbc1fd65d9e` | no | no | — | — | — |
| `0x1404288f7` | `0x140014fc0` | yes | `symbolic` | `movabs rax, 0x6fb896fcb99be4a1` | no | no | — | — | — |
| `0x140428a1f` | `0x142366269` | yes | `symbolic` | `movabs rax, 0x184e9aac2c5f4b34` | no | no | — | — | — |
| `0x140428b1a` | `0x140198e85` | yes | `symbolic` | `movabs rax, 0xe262eddcd66fc9f7` | no | no | — | — | — |
| `0x1404290f2` | `0x1419fffcf` | yes | `symbolic` | `movabs rax, 0x50b7e4cd878d2c5d` | no | no | — | — | — |
| `0x14042919d` | `0x142165988` | yes | `symbolic` | `movabs rax, 0x386c2cae060d7cdf` | no | no | — | — | — |
| `0x1404293dd` | `0x14214a936` | yes | `symbolic` | `movabs rax, 0x1a5b44b7360f5412` | no | no | — | — | — |
| `0x14042952d` | `0x142669ddd` | yes | `symbolic` | `movabs rax, 0xef65a76b3fcba92d` | no | no | — | — | — |
| `0x1404296b3` | `0x141deba20` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140429968` | `0x1426cc367` | yes | `symbolic` | `movabs rax, 0xe9504798aea71b2b` | no | no | — | — | — |
| `0x140429ad8` | `0x141a11254` | yes | `symbolic` | `movabs rax, 0x6204f989d095427c` | no | no | — | — | — |
| `0x14042a1b4` | `0x141a17331` | yes | `symbolic` | `movabs rax, 0xbb4169857bf0479b` | no | no | — | — | — |
| `0x14042a247` | `0x14211f3ca` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14042a6c0` | `0x1426b8910` | yes | `symbolic` | `movabs rax, 0x3bcaae661f5ba26a` | no | no | — | — | — |
| `0x14042a930` | `0x1418e208b` | yes | `symbolic` | `movabs rax, 0x613dca1ec934e8e1` | no | no | — | — | — |
| `0x14042aaa6` | `0x14151718c` | yes | `symbolic` | `movabs rax, 0x11ae48afc7a4421e` | no | no | — | — | — |
| `0x14042afc5` | `0x14017044d` | yes | `symbolic` | `movabs rax, 0xa941a17d7487648a` | no | no | — | — | — |
| `0x14042b0df` | `0x141634fb3` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14042b13c` | `0x141a37485` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042b24c` | `0x141854adc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14042b43c` | `0x1420f351c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14042b4b5` | `0x142a2e501` | yes | `symbolic` | `movabs rax, 0x66bd874f49778a1a` | no | no | — | — | — |
| `0x14042b55b` | `0x142a2e51c` | yes | `symbolic` | `movabs rax, 0xff1a694b7eafa33b` | no | no | — | — | — |
| `0x14042b58e` | `0x14262db6c` | yes | `symbolic` | `movabs rax, 0xff1a694b7eafa33b` | no | no | — | — | — |
| `0x14042b636` | `0x1400974d6` | yes | `symbolic` | `movabs rax, 0xcc6d4f59a2221ae1` | no | no | — | — | — |
| `0x14042b673` | `0x140227012` | yes | `symbolic` | `movabs rax, 0xcc6d4f59a2221ae1` | no | no | — | — | — |
| `0x14042b74b` | `0x1401c468c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14042b8f5` | `0x14229a669` | yes | `symbolic` | `movabs rax, 0x5a7b296e6ab9b36` | no | no | — | — | — |
| `0x14042ba8d` | `0x141a4ceca` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042bafc` | `0x141036620` | yes | `symbolic` | `movabs rax, 0xb3f3320914dece21` | no | no | — | — | — |
| `0x14042bf1f` | `0x14282db54` | yes | `symbolic` | `movabs rax, 0x4a4689fe727dc8d0` | no | no | — | — | — |
| `0x14042c04c` | `0x141661582` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14042c13d` | `0x1411c5dd2` | yes | `symbolic` | `movabs rax, 0xfc0a809b1a0ad389` | no | no | — | — | — |
| `0x14042c31b` | `0x14277a6aa` | yes | `symbolic` | `movabs rax, 0xb9004e46f3eb999c` | no | no | — | — | — |
| `0x14042c48b` | `0x141c41856` | yes | `symbolic` | `movabs rax, 0xfdf0485a32a65c5a` | no | no | — | — | — |
| `0x14042c5b8` | `0x1421aaa2f` | yes | `symbolic` | `movabs rax, 0x41228899cb7b082c` | no | no | — | — | — |
| `0x14042c6fa` | `0x1429d7f66` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14042c732` | `0x141cb4e24` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14042c7bb` | `0x14169bb74` | yes | `symbolic` | `mov rax, dr7` | no | no | — | — | — |
| `0x14042cac5` | `0x14017550c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042cb25` | `0x141a7295e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14042cdd2` | `0x141a7c486` | yes | `symbolic` | `movabs rax, 0x377d392173bda258` | no | no | — | — | — |
| `0x14042cf9c` | `0x1417002a8` | yes | `symbolic` | `movabs rax, 0x484e731bb8a19772` | no | no | — | — | — |
| `0x14042d189` | `0x14010d0af` | yes | `symbolic` | `movabs rax, 0xb99781a7236a8e29` | no | no | — | — | — |
| `0x14042d279` | `0x1421ac8c5` | yes | `symbolic` | `movabs rax, 0xe2d67dc445a0ee12` | no | no | — | — | — |
| `0x14042d58f` | `0x141a55d15` | yes | `symbolic` | `movabs rax, 0x234143159f002a19` | no | no | — | — | — |
| `0x14042d767` | `0x1423f2b1e` | yes | `symbolic` | `movabs rax, 0x9123fd62ec1c47b3` | no | no | — | — | — |
| `0x14042d7f4` | `0x140167556` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042d9b6` | `0x1429fdbcf` | yes | `symbolic` | `movabs rax, 0x394ff8718034eba3` | no | no | — | — | — |
| `0x14042daa7` | `0x141c82cf6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14042dc6e` | `0x14003d24c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042de1f` | `0x14022722e` | yes | `symbolic` | `movabs rax, 0xd6716ced490db0a8` | no | no | — | — | — |
| `0x14042de93` | `0x14014f19c` | yes | `symbolic` | `movabs rax, 0xc3c8ca10332c9543` | no | no | — | — | — |
| `0x14042dfb6` | `0x141aa56ff` | yes | `symbolic` | `movabs rax, 0xca9c44fbb23f1ebd` | no | no | — | — | — |
| `0x14042e0e4` | `0x14271512e` | yes | `symbolic` | `movabs rax, 0x89b757478ada957` | no | no | — | — | — |
| `0x14042e31f` | `0x1429db43b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042e580` | `0x1424fdaa9` | yes | `symbolic` | `movabs rax, 0x794b5f64d018a270` | no | no | — | — | — |
| `0x14042e682` | `0x141ab3124` | yes | `symbolic` | `movabs rax, 0xaa1aa8cd4b71abbd` | no | no | — | — | — |
| `0x14042e7f7` | `0x1401762dd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042eb85` | `0x142865a93` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14042ec19` | `0x140fd126d` | yes | `symbolic` | `movabs rax, 0x82247697fb4b6384` | no | no | — | — | — |
| `0x14042ef8c` | `0x141abe6a1` | yes | `symbolic` | `movabs rax, 0x903606e1b4dd7d49` | no | no | — | — | — |
| `0x14042f0fe` | `0x14168c308` | yes | `symbolic` | `movabs rax, 0x53cc272d9d068415` | no | no | — | — | — |
| `0x14042f290` | `0x140197d1f` | yes | `symbolic` | `movabs rax, 0xb02c63a0093834ab` | no | no | — | — | — |
| `0x14042f61c` | `0x141ee8666` | yes | `symbolic` | `movabs rax, 0xa2f64db462a81d67` | no | no | — | — | — |
| `0x14042f672` | `0x14185ce42` | yes | `symbolic` | `movabs rax, 0x12fde02ff756d078` | no | no | — | — | — |
| `0x14042f6aa` | `0x1401b5585` | yes | `symbolic` | `movabs rax, 0x12fde02ff756d078` | no | no | — | — | — |
| `0x14042fa30` | `0x142159523` | yes | `symbolic` | `movabs rax, 0x94d6ad41dc50da3` | no | no | — | — | — |
| `0x14042fa63` | `0x1415139fd` | yes | `symbolic` | `movabs rax, 0x94d6ad41dc50da3` | no | no | — | — | — |
| `0x14042fd85` | `0x14008523c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14042fdb3` | `0x14006079a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404302a4` | `0x141511989` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404304a2` | `0x1422f89b2` | yes | `symbolic` | `movabs rax, 0xb46ab1508e1bd1fd` | no | no | — | — | — |
| `0x140430534` | `0x141b0702c` | yes | `symbolic` | `movabs rax, 0xe324089656fe2838` | no | no | — | — | — |
| `0x140430648` | `0x140ff6d93` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14043070c` | `0x14288d237` | yes | `symbolic` | `movabs rax, 0x71e7e00a3148b6a1` | no | no | — | — | — |
| `0x1404307bc` | `0x140042f21` | yes | `symbolic` | `movabs rax, 0xedaf37a620ce149c` | no | no | — | — | — |
| `0x140430930` | `0x1412a5366` | yes | `symbolic` | `movabs rax, 0xde3cfef67f5bdb87` | no | no | — | — | — |
| `0x140430bb9` | `0x1412b626d` | yes | `symbolic` | `movabs rax, 0x261d75f2f274e9da` | no | no | — | — | — |
| `0x140430c32` | `0x1401717d9` | yes | `symbolic` | `movabs rax, 0x30f547759ade0a5d` | no | no | — | — | — |
| `0x140430d1e` | `0x1416baedb` | yes | `symbolic` | `movabs rax, 0xd7eccc3f260a4dd4` | no | no | — | — | — |
| `0x140430e3b` | `0x1421ed6f7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140431000` | `0x14001eeb8` | yes | `symbolic` | `movabs rax, 0x6925538243cacdbf` | no | no | — | — | — |
| `0x1404310d5` | `0x14163510a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140431144` | `0x140f0f7ff` | yes | `symbolic` | `movabs rax, 0x41400e774ae28f0b` | no | no | — | — | — |
| `0x1404311b8` | `0x1400e9c32` | yes | `symbolic` | `movabs rax, 0x31f289a99edb7177` | no | no | — | — | — |
| `0x1404314de` | `0x141b32119` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140431771` | `0x140168417` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140431a2b` | `0x141fb4a17` | yes | `symbolic` | `movabs rax, 0xe8e02150bfa6f1c2` | no | no | — | — | — |
| `0x140431b22` | `0x14125f345` | yes | `symbolic` | `movabs rax, 0x4da0c5707a8c382f` | no | no | — | — | — |
| `0x140431bff` | `0x1427d7783` | yes | `symbolic` | `movabs rax, 0xd8bc2bce83e600b1` | no | no | — | — | — |
| `0x140431c96` | `0x141b44da0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140431dc8` | `0x142638ada` | yes | `symbolic` | `movabs rax, 0x34141d3d541bf015` | no | no | — | — | — |
| `0x140431fd7` | `0x1400d4b19` | yes | `symbolic` | `movabs rax, 0x66510bf921a5258` | no | no | — | — | — |
| `0x14043210e` | `0x1401e2185` | yes | `symbolic` | `movabs rax, 0x8acff08327dea155` | no | no | — | — | — |
| `0x140432191` | `0x141501fcf` | yes | `symbolic` | `movabs rax, 0x4045df8c1c15c272` | no | no | — | — | — |
| `0x140432790` | `0x1400f08e5` | yes | `symbolic` | `movabs rax, 0xe72abc472f757564` | no | no | — | — | — |
| `0x140432a56` | `0x1425d5f7d` | yes | `symbolic` | `movabs rax, 0xb1084bf81caad7e9` | no | no | — | — | — |
| `0x140432a84` | `0x141c5b312` | yes | `symbolic` | `movabs rax, 0xb1084bf81caad7e9` | no | no | — | — | — |
| `0x140432aee` | `0x1424053cf` | yes | `symbolic` | `movabs rax, 0x9aba0da869f415b6` | no | no | — | — | — |
| `0x140432c1b` | `0x1401dde0b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140432e09` | `0x141adfb21` | yes | `symbolic` | `movabs rax, 0x5b586ba381a4f5c6` | no | no | — | — | — |
| `0x140432e37` | `0x14114773d` | yes | `symbolic` | `movabs rax, 0x5b586ba381a4f5c6` | no | no | — | — | — |
| `0x140432ebe` | `0x14178a489` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x140432eec` | `0x14125a4de` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x140432f24` | `0x1400f50f9` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x140433044` | `0x1401afeb2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404331bc` | `0x14021678e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404332cd` | `0x14261dbf0` | yes | `symbolic` | `movabs rax, 0x229ed5e1a88c3f37` | no | no | — | — | — |
| `0x140433852` | `0x141b823d1` | yes | `symbolic` | `movabs rax, 0x8686ba577ae3b6a8` | no | no | — | — | — |
| `0x140433bbe` | `0x14011261b` | yes | `symbolic` | `movabs rax, 0x8e44457e9204b21` | no | no | — | — | — |
| `0x140433bec` | `0x1429bd5d1` | yes | `symbolic` | `movabs rax, 0x8e44457e9204b21` | no | no | — | — | — |
| `0x140433ec9` | `0x142687030` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140433f6f` | `0x1414d601b` | yes | `symbolic` | `movabs rax, 0xdc8c467ddf99ab74` | no | no | — | — | — |
| `0x140433fb6` | `0x14005ad35` | yes | `symbolic` | `movabs rax, 0xdc8c467ddf99ab74` | no | no | — | — | — |
| `0x1404340bb` | `0x1400507f3` | yes | `symbolic` | `movabs rax, 0x3901947525d87d3` | no | no | — | — | — |
| `0x1404341e3` | `0x1419c2b57` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404341fd` | `0x141ba05fc` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14043439f` | `0x14157f9fb` | yes | `symbolic` | `movabs rax, 0x3033c94f00e22d42` | no | no | — | — | — |
| `0x1404343cd` | `0x141c498e0` | yes | `symbolic` | `movabs rax, 0x3033c94f00e22d42` | no | no | — | — | — |
| `0x1404344cf` | `0x1401bd7ed` | yes | `symbolic` | `movabs rax, 0x522e0e7d6d725af7` | no | no | — | — | — |
| `0x1404346e2` | `0x1413bb6b0` | yes | `symbolic` | `movabs rax, 0xeafc5c2798630e47` | no | no | — | — | — |
| `0x140434864` | `0x1429df695` | yes | `symbolic` | `movabs rax, 0x206c5df9e7812566` | no | no | — | — | — |
| `0x14043499f` | `0x140077364` | yes | `symbolic` | `movabs rax, 0xa5cf0909de6c8ba9` | no | no | — | — | — |
| `0x1404349e6` | `0x140fd550c` | yes | `symbolic` | `movabs rax, 0xa5cf0909de6c8ba9` | no | no | — | — | — |
| `0x140434b5d` | `0x14016d67a` | yes | `symbolic` | `movabs rax, 0xcdb2614931f3cc80` | no | no | — | — | — |
| `0x140434ca5` | `0x14011158d` | yes | `symbolic` | `movabs rax, 0x4befda09cd5eb5d9` | no | no | — | — | — |
| `0x14043524a` | `0x142073e85` | yes | `symbolic` | `movabs rax, 0x86f45c5f4fc12b37` | no | no | — | — | — |
| `0x14043568d` | `0x14108df9e` | yes | `symbolic` | `movabs rax, 0x2bae8f232a66b485` | no | no | — | — | — |
| `0x140435776` | `0x1428d86eb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140435a7d` | `0x1401d30e5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140435bb3` | `0x14005ac7a` | yes | `symbolic` | `movabs rax, 0xc8f507d55b4bf149` | no | no | — | — | — |
| `0x140435c2f` | `0x142b9fa34` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140435c99` | `0x14005ef09` | yes | `symbolic` | `movabs rax, 0x724a4daad8b79ef0` | no | no | — | — | — |
| `0x140435e25` | `0x141beb16a` | yes | `symbolic` | `movabs rax, 0x6a08534c15b469b3` | no | no | — | — | — |
| `0x140436063` | `0x14155f476` | yes | `symbolic` | `movabs rax, 0xbb03b92ada94ecfd` | no | no | — | — | — |
| `0x14043623c` | `0x141abe603` | yes | `symbolic` | `xchg byte ptr [rbx], al` | no | no | — | — | — |
| `0x1404363a9` | `0x142139e54` | yes | `symbolic` | `movabs rax, 0x9fd6439668635a0e` | no | no | — | — | — |
| `0x1404366aa` | `0x141bfb73e` | yes | `symbolic` | `movabs rax, 0x2ac9e21751d936c8` | no | no | — | — | — |
| `0x140436a80` | `0x1423e70d0` | yes | `symbolic` | `movabs rax, 0xdc6f659657ffd7cb` | no | no | — | — | — |
| `0x140437112` | `0x140180bef` | yes | `symbolic` | `movabs rax, 0x17db9c130f0bca43` | no | no | — | — | — |
| `0x14043722a` | `0x14016fa42` | yes | `symbolic` | `movabs rax, 0xe7881ce0540704d6` | no | no | — | — | — |
| `0x1404373f6` | `0x141c1f444` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140437523` | `0x141a341df` | yes | `symbolic` | `movabs rax, 0x655746e66d48843d` | no | no | — | — | — |
| `0x140437592` | `0x14263b1b0` | yes | `symbolic` | `movabs rax, 0x53df41f93b586196` | no | no | — | — | — |
| `0x14043765e` | `0x141c8d7ba` | yes | `symbolic` | `movabs rax, 0x300ce692151ac944` | no | no | — | — | — |
| `0x14043789f` | `0x141c2640c` | yes | `symbolic` | `movabs rax, 0x447c3f404de96a81` | no | no | — | — | — |
| `0x140437f02` | `0x1400a676b` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1404381c2` | `0x141c47fc7` | yes | `symbolic` | `movabs rax, 0x526db243ba7a42e2` | no | no | — | — | — |
| `0x1404382f1` | `0x14195b8b2` | yes | `symbolic` | `movabs rax, 0x46b0d3a1473aee60` | no | no | — | — | — |
| `0x140438388` | `0x141c499af` | yes | `symbolic` | `movabs rax, 0xc8197aff1494eaf1` | no | no | — | — | — |
| `0x140438591` | `0x142501a2b` | yes | `symbolic` | `movabs rax, 0xb12d41c68faa4354` | no | no | — | — | — |
| `0x1404386f4` | `0x141bf377d` | yes | `symbolic` | `movabs rax, 0x905c96d477e4c0ef` | no | no | — | — | — |
| `0x1404388c3` | `0x1428a0302` | yes | `symbolic` | `movabs rax, 0x52a0f717a58b4965` | no | no | — | — | — |
| `0x1404388f6` | `0x142691851` | yes | `symbolic` | `movabs rax, 0x52a0f717a58b4965` | no | no | — | — | — |
| `0x140438c3c` | `0x141c69913` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140438e0e` | `0x1401de073` | yes | `symbolic` | `movabs rax, 0x3d3deefbc74b9c04` | no | no | — | — | — |
| `0x140438ea4` | `0x141e0434c` | yes | `symbolic` | `movabs rax, 0xa4f42da0fa84df54` | no | no | — | — | — |
| `0x140438edc` | `0x1424cfa47` | yes | `symbolic` | `movabs rax, 0xa4f42da0fa84df54` | no | no | — | — | — |
| `0x140438f4f` | `0x142999a8f` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140439130` | `0x14224efee` | yes | `symbolic` | `movabs rax, 0x8e144032ce3fdd25` | no | no | — | — | — |
| `0x1404391bb` | `0x1401d2dad` | yes | `symbolic` | `movabs rax, 0x8e144032ce3fdd25` | no | no | — | — | — |
| `0x14043935f` | `0x1411278a7` | yes | `symbolic` | `movabs rax, 0xe81d0859eca0de70` | no | no | — | — | — |
| `0x14043945a` | `0x140085278` | yes | `symbolic` | `movabs rax, 0xb0cbe0a362145365` | no | no | — | — | — |
| `0x1404398a9` | `0x1426ce158` | yes | `symbolic` | `movabs rax, 0x5ae24cab14d68840` | no | no | — | — | — |
| `0x1404398ff` | `0x141c81ff0` | yes | `symbolic` | `movabs rax, 0x8dda9aed38f27295` | no | no | — | — | — |
| `0x140439d1f` | `0x141df69a8` | yes | `symbolic` | `movabs rax, 0x3c08a388f96e6010` | no | no | — | — | — |
| `0x140439ded` | `0x142bf71ac` | yes | `symbolic` | `movabs rax, 0x2c93f50bb20b496` | no | no | — | — | — |
| `0x14043a1d4` | `0x141c90eba` | yes | `symbolic` | `movabs rax, 0x264cb6a7524cbb2c` | no | no | — | — | — |
| `0x14043a2fe` | `0x1428f7b49` | yes | `symbolic` | `movabs rax, 0xaccd4c4c64f91fd4` | no | no | — | — | — |
| `0x14043a40c` | `0x1414e87fa` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14043a531` | `0x141c91ddc` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14043a701` | `0x14119ef7b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14043a77a` | `0x1401fd9b3` | yes | `symbolic` | `movabs rax, 0xff166e67dfb8e0cc` | no | no | — | — | — |
| `0x14043a82e` | `0x1410f1506` | yes | `symbolic` | `movabs rax, 0xcd1322b7e276a689` | no | no | — | — | — |
| `0x14043a99f` | `0x142a5e998` | yes | `symbolic` | `movabs rax, 0x935ac8bec4e362f1` | no | no | — | — | — |
| `0x14043ac9d` | `0x141635165` | yes | `symbolic` | `movabs rax, 0xe252eeb87663d958` | no | no | — | — | — |
| `0x14043ad1b` | `0x14122af15` | yes | `symbolic` | `movabs rax, 0xc5fecdee8777cafb` | no | no | — | — | — |
| `0x14043af76` | `0x1418a73b3` | yes | `symbolic` | `movabs rax, 0x4c7739b2a29361a7` | no | no | — | — | — |
| `0x14043affb` | `0x1426c9b06` | yes | `symbolic` | `movabs rax, 0xe398da7bf1903699` | no | no | — | — | — |
| `0x14043b191` | `0x14222eb53` | yes | `symbolic` | `movabs rax, 0x1875bb4d01ba9120` | no | no | — | — | — |
| `0x14043b2d7` | `0x141faf465` | yes | `symbolic` | `movabs rax, 0x8b91980f6368e766` | no | no | — | — | — |
| `0x14043b54f` | `0x1412b916e` | yes | `symbolic` | `movabs rax, 0xb47f4f403a7add5` | no | no | — | — | — |
| `0x14043b591` | `0x141f68158` | yes | `symbolic` | `movabs rax, 0xb47f4f403a7add5` | no | no | — | — | — |
| `0x14043b5bf` | `0x142a54326` | yes | `symbolic` | `movabs rax, 0xb47f4f403a7add5` | no | no | — | — | — |
| `0x14043b815` | `0x141274b44` | yes | `symbolic` | `movabs rax, 0xf1d9ca47b6318468` | no | no | — | — | — |
| `0x14043b9af` | `0x14277aab4` | yes | `symbolic` | `movabs rax, 0xb2521ea6431e34` | no | no | — | — | — |
| `0x14043ba64` | `0x14010f67f` | yes | `symbolic` | `movabs rax, 0x6a30c8ca9f669203` | no | no | — | — | — |
| `0x14043bb8e` | `0x14017a12c` | yes | `symbolic` | `movabs rax, 0x99661192a20ef3e` | no | no | — | — | — |
| `0x14043bce8` | `0x140079386` | yes | `symbolic` | `movabs rax, 0xa23309e7ba558b99` | no | no | — | — | — |
| `0x14043bdc0` | `0x1423d05cd` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14043c059` | `0x140232b1d` | yes | `symbolic` | `movabs rax, 0xab2e6d1579f06095` | no | no | — | — | — |
| `0x14043c2e7` | `0x140175040` | yes | `symbolic` | `movabs rax, 0xda301a606a205f2b` | no | no | — | — | — |
| `0x14043c788` | `0x141d07e43` | yes | `symbolic` | `movabs rax, 0xccb6b0d8323edd27` | no | no | — | — | — |
| `0x14043cab6` | `0x1401132aa` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14043cae9` | `0x1401a95d7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14043cbee` | `0x14017a8e7` | yes | `symbolic` | `movabs rax, 0xc600e35188c092e4` | no | no | — | — | — |
| `0x14043cd90` | `0x14181660e` | yes | `symbolic` | `movabs rax, 0x5c84974af672ca1c` | no | no | — | — | — |
| `0x14043d04d` | `0x1401d4975` | yes | `symbolic` | `movabs rax, 0x6e2c4d2e0a4fd9af` | no | no | — | — | — |
| `0x14043d0f0` | `0x141e8db63` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14043d1fc` | `0x1413d1e16` | yes | `symbolic` | `movabs rax, 0x2a575ae9fc9fede9` | no | no | — | — | — |
| `0x14043d2ca` | `0x141c820fd` | yes | `symbolic` | `movabs rax, 0xbe7e97d05a1d64ca` | no | no | — | — | — |
| `0x14043d45b` | `0x14019abe0` | yes | `symbolic` | `movabs rax, 0x3b2ef86aefd3e7bd` | no | no | — | — | — |
| `0x14043d5f1` | `0x14231a2fb` | yes | `symbolic` | `movabs rax, 0x3e4c659101c63fa4` | no | no | — | — | — |
| `0x14043da17` | `0x141d2a519` | yes | `symbolic` | `movabs rax, 0x314d0b5802b2adc0` | no | no | — | — | — |
| `0x14043dc02` | `0x1417cd6af` | yes | `symbolic` | `movabs rax, 0xb08d6f030a6763d1` | no | no | — | — | — |
| `0x14043dc3a` | `0x142179873` | yes | `symbolic` | `movabs rax, 0xb08d6f030a6763d1` | no | no | — | — | — |
| `0x14043dd92` | `0x1414e6fac` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14043e01d` | `0x14020dd8e` | yes | `symbolic` | `movabs rax, 0x49ac64be23c1858b` | no | no | — | — | — |
| `0x14043e1ba` | `0x140165c1c` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14043e493` | `0x140f24805` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14043e661` | `0x141d4d70a` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14043e6d1` | `0x14000baaa` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14043e8ff` | `0x14004b5ce` | yes | `symbolic` | `movabs rax, 0xbb6306b1363f73fc` | no | no | — | — | — |
| `0x14043efeb` | `0x14005f2ba` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14043f069` | `0x140212f45` | yes | `symbolic` | `movabs rax, 0x831af23783b3455e` | no | no | — | — | — |
| `0x14043f26f` | `0x140112833` | yes | `symbolic` | `movabs rax, 0x95d5874ada2efbd9` | no | no | — | — | — |
| `0x14043f289` | `0x141d738a3` | yes | `symbolic` | `movabs rax, 0x95d5874ada2efbd9` | no | no | — | — | — |
| `0x14043f421` | `0x1417dfc92` | yes | `symbolic` | `movabs rax, 0x44c8ecc2d9f5ff5e` | no | no | — | — | — |
| `0x14043f490` | `0x142189919` | yes | `symbolic` | `movabs rax, 0x19afac71b6dad211` | no | no | — | — | — |
| `0x14043f590` | `0x1400d218f` | yes | `symbolic` | `movabs rax, 0x38e35d018eb609b1` | no | no | — | — | — |
| `0x14043f672` | `0x141d775e0` | yes | `symbolic` | `movabs rax, 0xe81ba7715e62137e` | no | no | — | — | — |
| `0x14043f735` | `0x14014ee80` | yes | `symbolic` | `movabs rax, 0x5aa08742a5fb41c4` | no | no | — | — | — |
| `0x14043f7ef` | `0x141a09f9b` | yes | `symbolic` | `movabs rax, 0xdc5fe9423c45b810` | no | no | — | — | — |
| `0x14043f9cb` | `0x141d847f3` | yes | `symbolic` | `movabs rax, 0xcebdacf2d320c281` | no | no | — | — | — |
| `0x14043fa12` | `0x142598181` | yes | `symbolic` | `movabs rax, 0xcebdacf2d320c281` | no | no | — | — | — |
| `0x14043fbea` | `0x14003aee9` | yes | `symbolic` | `movabs rax, 0xff8085ac13559c60` | no | no | — | — | — |
| `0x14043fc7c` | `0x14113b55f` | yes | `symbolic` | `movabs rax, 0xed8a4ea16136728b` | no | no | — | — | — |
| `0x14043ff8e` | `0x1400f3343` | yes | `symbolic` | `movabs rax, 0x2f7a55426550bdf2` | no | no | — | — | — |
| `0x14044003b` | `0x1428c407e` | yes | `symbolic` | `movabs rax, 0xcde75de15e634331` | no | no | — | — | — |
| `0x140440106` | `0x142160e3a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xe8]` | no | no | — | — | — |
| `0x140440170` | `0x140178ed0` | yes | `symbolic` | `movabs rax, 0x9a88149c6a04adc6` | no | no | — | — | — |
| `0x140440295` | `0x140226d86` | yes | `symbolic` | `movabs rax, 0x12ebc4bc9da01e73` | no | no | — | — | — |
| `0x1404404f4` | `0x1420ba823` | yes | `symbolic` | `movabs rax, 0x6e17a3ac1882b34e` | no | no | — | — | — |
| `0x140440685` | `0x141db5c1a` | yes | `symbolic` | `movabs rax, 0x86e477eca4678e49` | no | no | — | — | — |
| `0x140440715` | `0x14253db2c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140440862` | `0x140191910` | yes | `symbolic` | `movabs rax, 0x4713d7a0e1014eb6` | no | no | — | — | — |
| `0x14044087c` | `0x141dba8ef` | yes | `symbolic` | `movabs rax, 0x4713d7a0e1014eb6` | no | no | — | — | — |
| `0x1404408aa` | `0x14158b942` | yes | `symbolic` | `movabs rax, 0x4713d7a0e1014eb6` | no | no | — | — | — |
| `0x1404408f1` | `0x14295b026` | yes | `symbolic` | `movabs rax, 0x4713d7a0e1014eb6` | no | no | — | — | — |
| `0x1404412bc` | `0x141dd6c9b` | yes | `symbolic` | `movabs rax, 0x3674d18c5e26af07` | no | no | — | — | — |
| `0x1404412ef` | `0x141fdecac` | yes | `symbolic` | `movabs rax, 0x3674d18c5e26af07` | no | no | — | — | — |
| `0x14044136d` | `0x141dde4b3` | yes | `symbolic` | `movabs rax, 0x64b3f4651fc3ae9c` | no | no | — | — | — |
| `0x1404415ae` | `0x140080f03` | yes | `symbolic` | `movabs rax, 0x752f85c83517bdf7` | no | no | — | — | — |
| `0x1404415dc` | `0x1400d49e2` | yes | `symbolic` | `movabs rax, 0x752f85c83517bdf7` | no | no | — | — | — |
| `0x14044160f` | `0x1421416ec` | yes | `symbolic` | `movabs rax, 0x752f85c83517bdf7` | no | no | — | — | — |
| `0x140441ad5` | `0x14005fada` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x168]` | no | no | — | — | — |
| `0x140441c3a` | `0x141dfeaf8` | yes | `symbolic` | `xchg byte ptr [rbx], al` | no | no | — | — | — |
| `0x140441d37` | `0x141e0450e` | yes | `symbolic` | `movabs rax, 0x413b2c5429b032f9` | no | no | — | — | — |
| `0x140441f45` | `0x142b7459d` | yes | `symbolic` | `movabs rax, 0xa4220cf0a88dbbde` | no | no | — | — | — |
| `0x14044209b` | `0x141a9cf43` | yes | `symbolic` | `movabs rax, 0x87c7c559f6d5beb1` | no | no | — | — | — |
| `0x140442330` | `0x1428ca87d` | yes | `symbolic` | `movabs rax, 0xb83bf22987e5d6d7` | no | no | — | — | — |
| `0x14044239a` | `0x142526243` | yes | `symbolic` | `movabs rax, 0xd0eb9194d8daf1e6` | no | no | — | — | — |
| `0x1404424a4` | `0x14237e3b9` | yes | `symbolic` | `movabs rax, 0xf2880198b5e7a4b0` | no | no | — | — | — |
| `0x1404424be` | `0x141e1817d` | yes | `symbolic` | `movabs rax, 0xf2880198b5e7a4b0` | no | no | — | — | — |
| `0x1404424ec` | `0x1401dcec3` | yes | `symbolic` | `movabs rax, 0xf2880198b5e7a4b0` | no | no | — | — | — |
| `0x14044251a` | `0x1417395ba` | yes | `symbolic` | `movabs rax, 0xf2880198b5e7a4b0` | no | no | — | — | — |
| `0x14044255c` | `0x1400f3114` | yes | `symbolic` | `and al, 0x48` | no | no | — | — | — |
| `0x140442594` | `0x1418b4ada` | yes | `symbolic` | `and al, 8` | no | no | — | — | — |
| `0x140442689` | `0x1429af0a0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140442d86` | `0x1422cfddd` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140442f0f` | `0x1421c57e6` | yes | `symbolic` | `movabs rax, 0x8210dea526b1801a` | no | no | — | — | — |
| `0x140443105` | `0x1400ade3d` | yes | `symbolic` | `movabs rax, 0xcf42080dcd9d48e1` | no | no | — | — | — |
| `0x1404433ff` | `0x1401639ed` | yes | `symbolic` | `movabs rax, 0x3de6c2e4ed32b02f` | no | no | — | — | — |
| `0x140443432` | `0x1416924a8` | yes | `symbolic` | `movabs rax, 0x3de6c2e4ed32b02f` | no | no | — | — | — |
| `0x140443532` | `0x1400a9897` | yes | `symbolic` | `movabs rax, 0xb5c36ba24b76fe8` | no | no | — | — | — |
| `0x140443d75` | `0x141e5e6cd` | yes | `symbolic` | `movabs rax, 0xe9cf96c29ffdaffe` | no | no | — | — | — |
| `0x140444393` | `0x141aec23f` | yes | `symbolic` | `movabs rax, 0xf81f636ac4bff7b` | no | no | — | — | — |
| `0x140444402` | `0x140132856` | yes | `symbolic` | `movabs rax, 0x586ad51c359324f3` | no | no | — | — | — |
| `0x140444531` | `0x1414a85ac` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044455f` | `0x14009c0da` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044458d` | `0x14287033d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044466f` | `0x1400d707b` | yes | `symbolic` | `movabs rax, 0xe9d025e1d2d547d9` | no | no | — | — | — |
| `0x1404447f1` | `0x1423847fd` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140444826` | `0x141e741d2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404449b3` | `0x1421c584a` | yes | `symbolic` | `movabs rax, 0x67fb30f1c1ce6a3f` | no | no | — | — | — |
| `0x140444a90` | `0x1422e3550` | yes | `symbolic` | `movabs rax, 0x102c259f112203fe` | no | no | — | — | — |
| `0x140444dde` | `0x1420ab5a7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140444e0c` | `0x1418c2954` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140444e85` | `0x141be4f4a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140444f3f` | `0x141e8bf4d` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14044509e` | `0x14220f70d` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404450e2` | `0x141dc0ab9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140445115` | `0x14229babc` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x14044528c` | `0x140112e14` | yes | `symbolic` | `movabs rax, 0x3557c5699a3c8f6d` | no | no | — | — | — |
| `0x1404452f6` | `0x1415227cb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404453ad` | `0x14267f9c5` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404454ad` | `0x140110b4d` | yes | `symbolic` | `movabs rax, 0x9a3b98745b266382` | no | no | — | — | — |
| `0x1404455e4` | `0x141af4750` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044569a` | `0x1401d2ff4` | yes | `symbolic` | `movabs rax, 0x2f15f03f68cdef5c` | no | no | — | — | — |
| `0x140445791` | `0x1425dc781` | yes | `symbolic` | `movabs rax, 0x21227687da982710` | no | no | — | — | — |
| `0x140445837` | `0x14001e1a2` | yes | `symbolic` | `movabs rax, 0x808fec4a65c524df` | no | no | — | — | — |
| `0x1404458ba` | `0x141eaaf0f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404458e8` | `0x1415f644a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140445916` | `0x142675893` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140445ba1` | `0x1400497bc` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404462b3` | `0x14112f9c1` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404462e1` | `0x140016c4a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140446388` | `0x141010e68` | yes | `symbolic` | `movabs rax, 0x6d05423c5173755e` | no | no | — | — | — |
| `0x14044678f` | `0x14182088c` | yes | `symbolic` | `movabs rax, 0xf87a1607b9c8c585` | no | no | — | — | — |
| `0x14044682d` | `0x14140c9e7` | yes | `symbolic` | `movabs rax, 0x83536266271be126` | no | no | — | — | — |
| `0x1404469db` | `0x141ed2830` | yes | `symbolic` | `movabs rax, 0xd5ed0b269652bb76` | no | no | — | — | — |
| `0x140446af6` | `0x14203b530` | yes | `symbolic` | `movabs rax, 0x96f952659419a573` | no | no | — | — | — |
| `0x140446cf3` | `0x1402294bc` | yes | `symbolic` | `movabs rax, 0xeb94ecfbee4b1e64` | no | no | — | — | — |
| `0x140446dc4` | `0x1415b1369` | yes | `symbolic` | `movabs rax, 0x70de8b5247478025` | no | no | — | — | — |
| `0x14044738c` | `0x140ed2f03` | yes | `symbolic` | `movabs rax, 0xb2297fdabd9d99fa` | no | no | — | — | — |
| `0x140447455` | `0x141f7772f` | yes | `symbolic` | `movabs rax, 0x5daf72c8307f705c` | no | no | — | — | — |
| `0x1404474a2` | `0x1412248c7` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x1404475a2` | `0x141e7c448` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x1404477b2` | `0x142670707` | yes | `symbolic` | `movabs rax, 0x8d54a43970b2eb3e` | no | no | — | — | — |
| `0x1404478bc` | `0x142068ed3` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140447937` | `0x14014d325` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140447a7d` | `0x1402220ff` | yes | `symbolic` | `movabs rax, 0x1c653423288bb198` | no | no | — | — | — |
| `0x140447be4` | `0x14130d217` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140447dd0` | `0x140194e0a` | yes | `symbolic` | `movabs rax, 0x31c7e50c3ebc4e4d` | no | no | — | — | — |
| `0x140447ed2` | `0x142a17853` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140447f0a` | `0x14005c332` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140447f7e` | `0x141854b83` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044820d` | `0x141f0ce97` | yes | `symbolic` | `movabs rax, 0xeb2ae1fd3119f144` | no | no | — | — | — |
| `0x14044829c` | `0x142866e47` | yes | `symbolic` | `movabs rax, 0x93c415ec1dd08b98` | no | no | — | — | — |
| `0x1404482ca` | `0x142c0cc38` | yes | `symbolic` | `movabs rax, 0x93c415ec1dd08b98` | no | no | — | — | — |
| `0x140448389` | `0x14295d0c9` | yes | `symbolic` | `and al, 8` | no | no | — | — | — |
| `0x1404483c1` | `0x14201c77a` | yes | `symbolic` | `in al, 0xf0` | no | no | — | — | — |
| `0x1404484a3` | `0x14001520c` | yes | `symbolic` | `movabs rax, 0x8a57788080fe9c50` | no | no | — | — | — |
| `0x14044864f` | `0x14109ab69` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140448a7a` | `0x140ef9466` | yes | `symbolic` | `movabs rax, 0x5d85c245b6c0b222` | no | no | — | — | — |
| `0x140448c69` | `0x1410e3c29` | yes | `symbolic` | `movabs rax, 0x1dc9fbea74056335` | no | no | — | — | — |
| `0x140448d9d` | `0x14016632a` | yes | `symbolic` | `movabs rax, 0x5757c6a600d52f5c` | no | no | — | — | — |
| `0x140448e63` | `0x1413931d7` | yes | `symbolic` | `movabs rax, 0x45579363b6377974` | no | no | — | — | — |
| `0x140449044` | `0x141f44a01` | yes | `symbolic` | `movabs rax, 0x786c1c8c4a5f1c1` | no | no | — | — | — |
| `0x14044915b` | `0x14117be71` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14044937b` | `0x140084b01` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404493b8` | `0x14022486f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404494ff` | `0x141f4fa88` | yes | `symbolic` | `movabs rax, 0x28653f956705a4fb` | no | no | — | — | — |
| `0x1404496ec` | `0x14203902a` | yes | `symbolic` | `movabs rax, 0x28ee932c513bb68e` | no | no | — | — | — |
| `0x140449779` | `0x141f59bf2` | yes | `symbolic` | `movabs rax, 0xc633b719dd911ce5` | no | no | — | — | — |
| `0x14044993c` | `0x14253263c` | yes | `symbolic` | `movabs rax, 0xbd9154e17b29cb2e` | no | no | — | — | — |
| `0x1404499b0` | `0x14005f00e` | yes | `symbolic` | `movabs rax, 0x4d12758ce7240034` | no | no | — | — | — |
| `0x140449b32` | `0x141692079` | yes | `symbolic` | `movabs rax, 0xa740d3b588d52257` | no | no | — | — | — |
| `0x140449c65` | `0x14001651c` | yes | `mov_mem` | `mov ax, word ptr [rax]` | no | no | — | — | — |
| `0x140449e1a` | `0x140210270` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140449f4e` | `0x14003c42b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14044a363` | `0x14267065b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14044a48c` | `0x1417dcf71` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044a62e` | `0x140110c1b` | yes | `symbolic` | `movabs rax, 0xe6a0be52a4c58e3b` | no | no | — | — | — |
| `0x14044a666` | `0x140176b71` | yes | `symbolic` | `movabs rax, 0xe6a0be52a4c58e3b` | no | no | — | — | — |
| `0x14044a7d5` | `0x1401e2bb4` | yes | `symbolic` | `movabs rax, 0x4791d2292af713e7` | no | no | — | — | — |
| `0x14044aa6f` | `0x142b4dfcf` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044ae65` | `0x1415d3454` | yes | `symbolic` | `movabs rax, 0x7486bdb3a0d24bba` | no | no | — | — | — |
| `0x14044b13e` | `0x1410f4a23` | yes | `symbolic` | `movabs rax, 0xb68d18697d2a0178` | no | no | — | — | — |
| `0x14044b176` | `0x14237a2d3` | yes | `symbolic` | `movabs rax, 0xb68d18697d2a0178` | no | no | — | — | — |
| `0x14044b6cc` | `0x141f9d5bf` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14044b80c` | `0x140176ab9` | yes | `symbolic` | `movabs rax, 0x87564383582c9c5b` | no | no | — | — | — |
| `0x14044b9ac` | `0x141daba12` | yes | `symbolic` | `movabs rax, 0xa136ef76e3817e1e` | no | no | — | — | — |
| `0x14044bb15` | `0x140021623` | yes | `symbolic` | `movabs rax, 0x38164041816a6c44` | no | no | — | — | — |
| `0x14044c152` | `0x1400b7257` | yes | `symbolic` | `movabs rax, 0xddd4f1599cbdb8fd` | no | no | — | — | — |
| `0x14044c35d` | `0x1421da064` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14044c425` | `0x141cfb4b9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044c97b` | `0x14003dfb7` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044cb04` | `0x141b9e36b` | yes | `symbolic` | `movabs rax, 0x611fb4e3755b4154` | no | no | — | — | — |
| `0x14044cb8c` | `0x1417064d5` | yes | `symbolic` | `movabs rax, 0xc17b4f28edbfb814` | no | no | — | — | — |
| `0x14044cd14` | `0x141051a80` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044ce46` | `0x142b537c0` | yes | `symbolic` | `movabs rax, 0x4c8799c8d50e31b4` | no | no | — | — | — |
| `0x14044d7f0` | `0x1400a1feb` | yes | `symbolic` | `movabs rax, 0x30ab29890dfff149` | no | no | — | — | — |
| `0x14044d909` | `0x142b15678` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14044da96` | `0x1420df681` | yes | `symbolic` | `movabs rax, 0x805a59f9e75ecac3` | no | no | — | — | — |
| `0x14044db39` | `0x1418ff82b` | yes | `symbolic` | `movabs rax, 0x8be65861cab731df` | no | no | — | — | — |
| `0x14044dc2e` | `0x1422277b3` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14044dd65` | `0x14200e791` | yes | `symbolic` | `cpuid ` | no | no | — | — | — |
| `0x14044de38` | `0x140fcc9bc` | yes | `symbolic` | `movabs rax, 0x16ce5a102ebbc93c` | no | no | — | — | — |
| `0x14044de6b` | `0x14010a79b` | yes | `symbolic` | `movabs rax, 0x16ce5a102ebbc93c` | no | no | — | — | — |
| `0x14044e260` | `0x141798c96` | yes | `symbolic` | `movabs rax, 0xd37ead2bb01e5a8e` | no | no | — | — | — |
| `0x14044e31a` | `0x1420283fb` | yes | `symbolic` | `movabs rax, 0x3bc865623e72dc3f` | no | no | — | — | — |
| `0x14044e352` | `0x1425ce067` | yes | `symbolic` | `movabs rax, 0x3bc865623e72dc3f` | no | no | — | — | — |
| `0x14044e411` | `0x141497b8c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14044e745` | `0x14021614f` | yes | `symbolic` | `movabs rax, 0x750301cdd6d8a85d` | no | no | — | — | — |
| `0x14044e84a` | `0x1426d6b88` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14044e878` | `0x141511be9` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14044e928` | `0x140224782` | yes | `symbolic` | `movabs rax, 0xcbd57c2ddcba6c5` | no | no | — | — | — |
| `0x14044e97b` | `0x142adb40f` | yes | `symbolic` | `movabs rax, 0xcbd57c2ddcba6c5` | no | no | — | — | — |
| `0x14044eadf` | `0x142a14ae7` | yes | `symbolic` | `movabs rax, 0x6c7036a6092c9348` | no | no | — | — | — |
| `0x14044eb0d` | `0x1400ea8d3` | yes | `symbolic` | `movabs rax, 0x6c7036a6092c9348` | no | no | — | — | — |
| `0x14044eb7c` | `0x14023e0a7` | yes | `symbolic` | `movabs rax, 0xfa9ff36dd9d1ec0c` | no | no | — | — | — |
| `0x14044ec32` | `0x14145f04c` | yes | `symbolic` | `movabs rax, 0xec62cc51363debf4` | no | no | — | — | — |
| `0x14044f019` | `0x1413839d8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14044f1fc` | `0x141982c60` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044f22f` | `0x140047923` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044f26c` | `0x1401e2ca2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14044f333` | `0x142055937` | yes | `symbolic` | `movabs rax, 0xc6b5e51c595e99bb` | no | no | — | — | — |
| `0x14044fa20` | `0x14011a87f` | yes | `symbolic` | `movabs rax, 0x686b65f948e7bfbc` | no | no | — | — | — |
| `0x14044fb07` | `0x14015763c` | yes | `symbolic` | `movabs rax, 0x6ce30a5171556626` | no | no | — | — | — |
| `0x140450171` | `0x142076048` | yes | `symbolic` | `movabs rax, 0xf823b76a458dcd36` | no | no | — | — | — |
| `0x14045029e` | `0x140162f8b` | yes | `symbolic` | `movabs rax, 0xa322083c02ac3270` | no | no | — | — | — |
| `0x140450cc7` | `0x142084a27` | yes | `symbolic` | `movabs rax, 0x444e7bcde803253b` | no | no | — | — | — |
| `0x140451021` | `0x141668b45` | yes | `symbolic` | `movabs rax, 0x47e3f80c34077452` | no | no | — | — | — |
| `0x1404512a1` | `0x1421a401f` | yes | `symbolic` | `movabs rax, 0xc9891f0f1ccca7bd` | no | no | — | — | — |
| `0x1404513d3` | `0x1400d162b` | yes | `symbolic` | `movabs rax, 0xd1b2962528687b14` | no | no | — | — | — |
| `0x140451809` | `0x141ebab17` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140451985` | `0x1427627d7` | yes | `symbolic` | `movabs rax, 0xa9f119220b3425cb` | no | no | — | — | — |
| `0x140451a12` | `0x14258acbf` | yes | `symbolic` | `movabs rax, 0xecb7aa0cac05f99` | no | no | — | — | — |
| `0x140451d1e` | `0x1400f24f0` | yes | `symbolic` | `movabs rax, 0xc6eb13b7f1f9902d` | no | no | — | — | — |
| `0x140452051` | `0x14104ffe5` | yes | `symbolic` | `movabs rax, 0x5a9229c853480b43` | no | no | — | — | — |
| `0x140452175` | `0x14016bf54` | yes | `symbolic` | `movabs rax, 0xc135b675f36187e2` | no | no | — | — | — |
| `0x140452776` | `0x14143c44f` | yes | `symbolic` | `movabs rax, 0x28d3893d5b77a203` | no | no | — | — | — |
| `0x14045297f` | `0x1401de3bb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140452a29` | `0x1424a629a` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x140452c6a` | `0x141692205` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140452cb1` | `0x141502044` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140452e1d` | `0x14000f234` | yes | `symbolic` | `movabs rax, 0xb013b1339fac5bc` | no | no | — | — | — |
| `0x140452ea6` | `0x1412d56ee` | yes | `symbolic` | `movabs rax, 0x5f1a6172bf03da87` | no | no | — | — | — |
| `0x14045302a` | `0x1420e8c5e` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140453049` | `0x1420e8d05` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14045314e` | `0x1420e8de0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140453278` | `0x1401b71c0` | yes | `symbolic` | `movabs rax, 0xd80a9844438eac1e` | no | no | — | — | — |
| `0x1404533d5` | `0x141cfc762` | yes | `symbolic` | `movabs rax, 0x1c23f41299332bb8` | no | no | — | — | — |
| `0x140453620` | `0x1400e9dc3` | yes | `symbolic` | `movabs rax, 0x2eb563fbd19c0caf` | no | no | — | — | — |
| `0x14045376f` | `0x1411e5fa2` | yes | `symbolic` | `movabs rax, 0x5169425928a74688` | no | no | — | — | — |
| `0x1404537a7` | `0x1413b9efd` | yes | `symbolic` | `movabs rax, 0x5169425928a74688` | no | no | — | — | — |
| `0x14045386b` | `0x1428200a7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x168]` | no | no | — | — | — |
| `0x140453925` | `0x1419def65` | yes | `symbolic` | `movabs rax, 0x55b6b7175b5b3908` | no | no | — | — | — |
| `0x140453caf` | `0x1421002df` | yes | `symbolic` | `movabs rax, 0x326bcb6bf8ed644` | no | no | — | — | — |
| `0x140453ff1` | `0x140094f35` | yes | `symbolic` | `movabs rax, 0xf36a2a3fa406ef8f` | no | no | — | — | — |
| `0x1404540b0` | `0x1411e8f4b` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140454133` | `0x142736e2c` | yes | `symbolic` | `movabs rax, 0x3ea83d7702cc84d6` | no | no | — | — | — |
| `0x1404541bd` | `0x142599fb7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404541ff` | `0x141adcd92` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404545b0` | `0x14213ca2f` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14045484a` | `0x1401ff806` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1404548a2` | `0x1401dccf1` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1404548d5` | `0x14003b76f` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x140454acc` | `0x1400a12d7` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140454c12` | `0x141ab314f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140454e95` | `0x14017a5ab` | yes | `symbolic` | `movabs rax, 0x700e2dbccc2faa22` | no | no | — | — | — |
| `0x140454fcd` | `0x140163834` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14045526b` | `0x1400167b3` | yes | `symbolic` | `movabs rax, 0xef70aaebd560c8de` | no | no | — | — | — |
| `0x1404555c8` | `0x140163bd5` | yes | `symbolic` | `movabs rax, 0xdeedd04bcb7bfd59` | no | no | — | — | — |
| `0x140455a5a` | `0x141ab754d` | yes | `symbolic` | `movabs rax, 0x8c9f94536e0181a9` | no | no | — | — | — |
| `0x140455d48` | `0x141469406` | yes | `symbolic` | `xchg dword ptr [rbx], eax` | no | no | — | — | — |
| `0x140455fa3` | `0x14288ab5e` | yes | `symbolic` | `movabs rax, 0x3d9f7d8915c32b5d` | no | no | — | — | — |
| `0x1404560e6` | `0x142ad04bd` | yes | `symbolic` | `movabs rax, 0x7840d7c2a9aba242` | no | no | — | — | — |
| `0x1404562c2` | `0x142718f91` | yes | `symbolic` | `movabs rax, 0x701acfa90ff8531f` | no | no | — | — | — |
| `0x140456340` | `0x1421f6a14` | yes | `symbolic` | `movabs rax, 0x7b9bd7b3ecc2c330` | no | no | — | — | — |
| `0x1404563be` | `0x142a09f57` | yes | `symbolic` | `movabs rax, 0x904e7afd5fe3446a` | no | no | — | — | — |
| `0x140456667` | `0x1401744d2` | yes | `symbolic` | `movabs rax, 0x384696814007215e` | no | no | — | — | — |
| `0x140456a70` | `0x1425b5e9c` | yes | `symbolic` | `movabs rax, 0x2d605096cb92d254` | no | no | — | — | — |
| `0x140456ce6` | `0x1424aca50` | yes | `symbolic` | `movabs rax, 0xf42d83dc8c35dcf0` | no | no | — | — | — |
| `0x140456d95` | `0x142b27ae6` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140456f27` | `0x14217855d` | yes | `symbolic` | `movabs rax, 0xac6f2f3625efa430` | no | no | — | — | — |
| `0x1404572b6` | `0x14024798f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140457616` | `0x140177130` | yes | `symbolic` | `movabs rax, 0x557523486191a19a` | no | no | — | — | — |
| `0x140457685` | `0x142613255` | yes | `symbolic` | `movabs rax, 0xc88cfb7c07cff88f` | no | no | — | — | — |
| `0x1404579c0` | `0x140092b43` | yes | `symbolic` | `movabs rax, 0x7ab233bcd0ffc714` | no | no | — | — | — |
| `0x140457b47` | `0x14019ca65` | yes | `symbolic` | `movabs rax, 0x614880efdbe6875e` | no | no | — | — | — |
| `0x140457bbb` | `0x1401fe323` | yes | `symbolic` | `movabs rax, 0xc76d2db5f91930fc` | no | no | — | — | — |
| `0x140457bf3` | `0x14211f36f` | yes | `symbolic` | `movabs rax, 0xc76d2db5f91930fc` | no | no | — | — | — |
| `0x140457c21` | `0x14147c4d1` | yes | `symbolic` | `movabs rax, 0xc76d2db5f91930fc` | no | no | — | — | — |
| `0x140457c4f` | `0x1428c9cb4` | yes | `symbolic` | `movabs rax, 0xc76d2db5f91930fc` | no | no | — | — | — |
| `0x140457ddc` | `0x1400eae40` | yes | `symbolic` | `movabs rax, 0x544a1e939bbc1099` | no | no | — | — | — |
| `0x140457e91` | `0x141ca873f` | yes | `symbolic` | `movabs rax, 0xcd9443949610034a` | no | no | — | — | — |
| `0x140457ed3` | `0x141c31895` | yes | `symbolic` | `movabs rax, 0xcd9443949610034a` | no | no | — | — | — |
| `0x140457ef2` | `0x1421a7d25` | yes | `symbolic` | `movabs rax, 0xcd9443949610034a` | no | no | — | — | — |
| `0x1404580a6` | `0x1400d7551` | yes | `symbolic` | `movabs rax, 0xd6f2fa029d4a4f7c` | no | no | — | — | — |
| `0x14045814a` | `0x140f7f3b3` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140458231` | `0x14132f728` | yes | `symbolic` | `movabs rax, 0xdca22146fcd61b67` | no | no | — | — | — |
| `0x14045834a` | `0x142904587` | yes | `symbolic` | `movabs rax, 0xcdcf07a4fd8f2665` | no | no | — | — | — |
| `0x14045867b` | `0x142349982` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1404587fd` | `0x140177470` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x1404589fe` | `0x141f86c5c` | yes | `symbolic` | `movabs rax, 0x5f70d3391376a579` | no | no | — | — | — |
| `0x140458b0c` | `0x14170c5a9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140458bbb` | `0x1400a6eb2` | yes | `symbolic` | `movabs rax, 0x98c7b76c7d41b16a` | no | no | — | — | — |
| `0x140458ec7` | `0x141ab74eb` | yes | `symbolic` | `movabs rax, 0xdca071b108fdb21d` | no | no | — | — | — |
| `0x140459252` | `0x140f63884` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404593a4` | `0x140fbb142` | yes | `symbolic` | `movabs rax, 0x39d21e0b381a34b3` | no | no | — | — | — |
| `0x14045979a` | `0x14113b605` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x140459863` | `0x1421f14c7` | yes | `symbolic` | `movabs rax, 0xef9235ff8ca3b7fd` | no | no | — | — | — |
| `0x1404598eb` | `0x142832140` | yes | `symbolic` | `movabs rax, 0xa475afb364fbf227` | no | no | — | — | — |
| `0x140459c65` | `0x140013164` | yes | `symbolic` | `movabs rax, 0x1eaf37342c7babc4` | no | no | — | — | — |
| `0x140459cc5` | `0x142a4434b` | yes | `symbolic` | `movabs rax, 0xfd6167765f04d63c` | no | no | — | — | — |
| `0x140459d4a` | `0x1421fcf2d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140459dd6` | `0x14202c9f4` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14045a11d` | `0x14018c7d8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14045a2d9` | `0x141709600` | yes | `symbolic` | `movabs rax, 0x5efe61b38846c6db` | no | no | — | — | — |
| `0x14045a373` | `0x1401f5619` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14045a744` | `0x141f27df8` | yes | `symbolic` | `movabs rax, 0xa38f53efcff693a5` | no | no | — | — | — |
| `0x14045a772` | `0x142c2017e` | yes | `symbolic` | `movabs rax, 0xa38f53efcff693a5` | no | no | — | — | — |
| `0x14045a7eb` | `0x142219867` | yes | `symbolic` | `movabs rax, 0xe1b0532fb6c4162a` | no | no | — | — | — |
| `0x14045aaaa` | `0x14197a46a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14045ac66` | `0x14237a142` | yes | `symbolic` | `movabs rax, 0xa17509ccb5dda51b` | no | no | — | — | — |
| `0x14045ae1c` | `0x14267b22b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14045aea2` | `0x14016c216` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14045afbd` | `0x14263b182` | yes | `symbolic` | `movabs rax, 0xbed48e8748b2984d` | no | no | — | — | — |
| `0x14045b26e` | `0x1411ad3cb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14045b29c` | `0x141e285d5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14045b309` | `0x1422278d0` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x14045b493` | `0x14222bffb` | yes | `symbolic` | `movabs rax, 0x121742924e237355` | no | no | — | — | — |
| `0x14045b59b` | `0x141284074` | yes | `symbolic` | `movabs rax, 0x7c14e901e41f4edf` | no | no | — | — | — |
| `0x14045b628` | `0x140176da8` | yes | `symbolic` | `movabs rax, 0xb950f87767748f36` | no | no | — | — | — |
| `0x14045b7a5` | `0x141181dc7` | yes | `symbolic` | `movabs rax, 0x24458427e10c1408` | no | no | — | — | — |
| `0x14045bac1` | `0x14243dc86` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14045bb3a` | `0x1400a734a` | yes | `symbolic` | `movabs rax, 0x8132611eb4e377ac` | no | no | — | — | — |
| `0x14045bcab` | `0x14105edfb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14045bd2a` | `0x141df444d` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x14045be2c` | `0x142240c54` | yes | `symbolic` | `movabs rax, 0x57653d77cbb62be8` | no | no | — | — | — |
| `0x14045c0ff` | `0x1400cfb7b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14045c2cd` | `0x14018a03c` | yes | `symbolic` | `movabs rax, 0x216cd66bd797cccb` | no | no | — | — | — |
| `0x14045c2fb` | `0x141282ec0` | yes | `symbolic` | `movabs rax, 0x216cd66bd797cccb` | no | no | — | — | — |
| `0x14045c4a5` | `0x142249cf2` | yes | `symbolic` | `movabs rax, 0x93f56c3399a4abb0` | no | no | — | — | — |
| `0x14045c923` | `0x141b545f6` | yes | `symbolic` | `movabs rax, 0x49f36313948a934e` | no | no | — | — | — |
| `0x14045ca39` | `0x1428c2da4` | yes | `symbolic` | `movabs rax, 0x7714cc4556879b14` | no | no | — | — | — |
| `0x14045cc8c` | `0x140f6488a` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14045cd00` | `0x14013235f` | yes | `symbolic` | `movabs rax, 0xfd8c816d850563af` | no | no | — | — | — |
| `0x14045ce81` | `0x141c7fa75` | yes | `symbolic` | `movabs rax, 0xad4e54ca2332d1b4` | no | no | — | — | — |
| `0x14045cfbb` | `0x141be5fbf` | yes | `symbolic` | `movabs rax, 0x6ebceee5f3be6e12` | no | no | — | — | — |
| `0x14045d1dc` | `0x14135430e` | yes | `symbolic` | `movabs rax, 0x2abfd2a2cfcd03ad` | no | no | — | — | — |
| `0x14045d301` | `0x141f2c178` | yes | `symbolic` | `movabs rax, 0x5be465a587f7d05f` | no | no | — | — | — |
| `0x14045d33e` | `0x14290476e` | yes | `symbolic` | `movabs rax, 0x5be465a587f7d05f` | no | no | — | — | — |
| `0x14045d3ad` | `0x141a6bb8e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14045d516` | `0x1400d92a1` | yes | `symbolic` | `movabs rax, 0x5ee1cc6efc5cbe16` | no | no | — | — | — |
| `0x14045d6f7` | `0x14258abfe` | yes | `symbolic` | `movabs rax, 0x81d25a3c4fc4571f` | no | no | — | — | — |
| `0x14045d7ac` | `0x1400a0fb6` | yes | `symbolic` | `movabs rax, 0x82a881b963409281` | no | no | — | — | — |
| `0x14045d93e` | `0x141ab2fe9` | yes | `symbolic` | `cpuid ` | no | no | — | — | — |
| `0x14045dc07` | `0x1400df231` | yes | `symbolic` | `movabs rax, 0x28ff777655efd17d` | no | no | — | — | — |
| `0x14045dd91` | `0x141238a5e` | yes | `symbolic` | `movabs rax, 0xc180c453bb8a5c82` | no | no | — | — | — |
| `0x14045ddec` | `0x14140fe3e` | yes | `symbolic` | `movabs rax, 0x8648fc2342ed20d1` | no | no | — | — | — |
| `0x14045de4c` | `0x142546f9f` | yes | `symbolic` | `movabs rax, 0xe45a3096ffe24ebc` | no | no | — | — | — |
| `0x14045de7a` | `0x1401e2d74` | yes | `symbolic` | `movabs rax, 0xe45a3096ffe24ebc` | no | no | — | — | — |
| `0x14045df72` | `0x14019caac` | yes | `symbolic` | `movabs rax, 0xe77b075d637393ba` | no | no | — | — | — |
| `0x14045dfe1` | `0x1400a585e` | yes | `symbolic` | `movabs rax, 0x61f289f6a83cf3b6` | no | no | — | — | — |
| `0x14045e02a` | `0x141638a34` | yes | `symbolic` | `movabs rax, 0x61f289f6a83cf3b6` | no | no | — | — | — |
| `0x14045e386` | `0x140012a36` | yes | `symbolic` | `movabs rax, 0xc5fb8184527dc72c` | no | no | — | — | — |
| `0x14045e430` | `0x140214cc0` | yes | `symbolic` | `movabs rax, 0xaf5d45bff2f0ad4` | no | no | — | — | — |
| `0x14045e723` | `0x1426c1d0e` | yes | `symbolic` | `movabs rax, 0xe4984d829b07335` | no | no | — | — | — |
| `0x14045e819` | `0x141df02e5` | yes | `symbolic` | `movabs rax, 0x9c3996bb760b6d79` | no | no | — | — | — |
| `0x14045e986` | `0x140181cc0` | yes | `symbolic` | `movabs rax, 0xc09f879802bb2e16` | no | no | — | — | — |
| `0x14045ea24` | `0x142adf53a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14045ebc7` | `0x1400bf7e7` | yes | `symbolic` | `movabs rax, 0xa320a69f322c0ed9` | no | no | — | — | — |
| `0x14045ece8` | `0x141c71ff9` | yes | `symbolic` | `movabs rax, 0xe436d9c0634b8ec8` | no | no | — | — | — |
| `0x14045ed1b` | `0x141c6b16a` | yes | `symbolic` | `movabs rax, 0xe436d9c0634b8ec8` | no | no | — | — | — |
| `0x14045f0ff` | `0x1428bb7c0` | yes | `symbolic` | `movabs rax, 0xa2ecae83ed09f092` | no | no | — | — | — |
| `0x14045f173` | `0x1401d75b9` | yes | `symbolic` | `movabs rax, 0x54622465d4c74d40` | no | no | — | — | — |
| `0x14045f2ff` | `0x1400be431` | yes | `symbolic` | `movabs rax, 0xebf668912b474c1e` | no | no | — | — | — |
| `0x14045f4b1` | `0x142ad70e8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14045f752` | `0x1411ba2ec` | yes | `symbolic` | `movabs rax, 0x645e3c9b5c788aea` | no | no | — | — | — |
| `0x14045f8ca` | `0x14010ec4c` | yes | `symbolic` | `movabs rax, 0xa768bc7ffad17011` | no | no | — | — | — |
| `0x14045f934` | `0x141a8bb8a` | yes | `symbolic` | `movabs rax, 0x2f9f73c80dda3783` | no | no | — | — | — |
| `0x14045f9b5` | `0x14014d198` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14045fcdf` | `0x1400b089c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14045fd12` | `0x142469589` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404600e2` | `0x1401d02fc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14046011f` | `0x1416c69d7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140460256` | `0x1400b1ded` | yes | `symbolic` | `movabs rax, 0x1d72dce71a018372` | no | no | — | — | — |
| `0x1404603b2` | `0x1400ec8d8` | yes | `symbolic` | `movabs rax, 0xed715c4c21cf95bd` | no | no | — | — | — |
| `0x140460559` | `0x1400d5180` | yes | `symbolic` | `movabs rax, 0xc1dc8f4bfbc81f63` | no | no | — | — | — |
| `0x140460685` | `0x1422ef168` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140460747` | `0x141f0cd92` | yes | `symbolic` | `and al, 8` | no | no | — | — | — |
| `0x14046078e` | `0x142a75591` | yes | `symbolic` | `in al, dx` | no | no | — | — | — |
| `0x1404608fb` | `0x1425b38a0` | yes | `symbolic` | `movabs rax, 0x1943156b70b47b05` | no | no | — | — | — |
| `0x140460a00` | `0x14146324f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140460b03` | `0x1422f6a7d` | yes | `symbolic` | `movabs rax, 0xded68f0bb735dfb9` | no | no | — | — | — |
| `0x140460ccc` | `0x141803a61` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x194]` | no | no | — | — | — |
| `0x140460ef2` | `0x14000eff7` | yes | `symbolic` | `movabs rax, 0x1a295ce4b838fa99` | no | no | — | — | — |
| `0x140460f2a` | `0x1414f82df` | yes | `symbolic` | `movabs rax, 0x1a295ce4b838fa99` | no | no | — | — | — |
| `0x14046119d` | `0x1418c79fa` | yes | `symbolic` | `movabs rax, 0x63a78dc15c3fd8aa` | no | no | — | — | — |
| `0x1404611bc` | `0x142304d07` | yes | `symbolic` | `movabs rax, 0x63a78dc15c3fd8aa` | no | no | — | — | — |
| `0x14046141a` | `0x14230c187` | yes | `symbolic` | `movabs rax, 0xea651bed58f1c3c1` | no | no | — | — | — |
| `0x1404615a2` | `0x14230d7a5` | yes | `symbolic` | `movabs rax, 0x39566e0e3d224a20` | no | no | — | — | — |
| `0x1404616e8` | `0x141157eac` | yes | `symbolic` | `movabs rax, 0x939779ccbfcab705` | no | no | — | — | — |
| `0x1404617cc` | `0x1413a9556` | yes | `symbolic` | `movabs rax, 0x125edc9a7c578938` | no | no | — | — | — |
| `0x1404619d4` | `0x140114083` | yes | `symbolic` | `movabs rax, 0x48fe87d795dab80f` | no | no | — | — | — |
| `0x140461bf1` | `0x142496c9f` | yes | `symbolic` | `movabs rax, 0x676bd4af1c65240a` | no | no | — | — | — |
| `0x140461e19` | `0x1414072f4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140462388` | `0x142537a49` | yes | `symbolic` | `movabs rax, 0x98df92736cc66231` | no | no | — | — | — |
| `0x1404624bf` | `0x1401161a3` | yes | `symbolic` | `movabs rax, 0x568c52769abe25dd` | no | no | — | — | — |
| `0x1404625ad` | `0x140ef0fb8` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x1404626a2` | `0x14001ebec` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404628e4` | `0x140150342` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140462c0b` | `0x14146ed79` | yes | `symbolic` | `movabs rax, 0x420b092e8df52164` | no | no | — | — | — |
| `0x140462c65` | `0x1423453e2` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x194]` | no | no | — | — | — |
| `0x140462ddd` | `0x142b4e0c9` | yes | `symbolic` | `movabs rax, 0xeb489149fd47f4ad` | no | no | — | — | — |
| `0x140463489` | `0x141ab2e3c` | yes | `symbolic` | `movabs rax, 0x3a9d9e7ba0735eb4` | no | no | — | — | — |
| `0x1404634b7` | `0x1422c158b` | yes | `symbolic` | `movabs rax, 0x3a9d9e7ba0735eb4` | no | no | — | — | — |
| `0x1404634ec` | `0x1423533a1` | yes | `symbolic` | `movabs rax, 0x3a9d9e7ba0735eb4` | no | no | — | — | — |
| `0x14046364a` | `0x142b9cd5b` | yes | `symbolic` | `movabs rax, 0x6e619410a1c64bca` | no | no | — | — | — |
| `0x14046386e` | `0x1429aed96` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140463978` | `0x141d25fe6` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140463aa0` | `0x142368f57` | yes | `symbolic` | `movabs rax, 0xad5db6147dec654e` | no | no | — | — | — |
| `0x140463b73` | `0x141837a48` | yes | `symbolic` | `movabs rax, 0xecfd63f96264d0f8` | no | no | — | — | — |
| `0x140463ba6` | `0x1401acc27` | yes | `symbolic` | `movabs rax, 0xecfd63f96264d0f8` | no | no | — | — | — |
| `0x140463bde` | `0x140047bf3` | yes | `symbolic` | `movabs rax, 0xecfd63f96264d0f8` | no | no | — | — | — |
| `0x140463d91` | `0x1400d733c` | yes | `symbolic` | `movabs rax, 0xb5697d73fe384c2a` | no | no | — | — | — |
| `0x140463f03` | `0x1414a680e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140463ff4` | `0x14146a3a6` | yes | `symbolic` | `movabs rax, 0x9d2d7b9a05896f39` | no | no | — | — | — |
| `0x140464036` | `0x142a591d0` | yes | `symbolic` | `movabs rax, 0x9d2d7b9a05896f39` | no | no | — | — | — |
| `0x1404643d2` | `0x1428c5c6b` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404644d5` | `0x1422a4dcf` | yes | `symbolic` | `movabs rax, 0x10e506991511a8c5` | no | no | — | — | — |
| `0x14046457f` | `0x14000b1dc` | yes | `symbolic` | `movabs rax, 0x133803546c2e4a4a` | no | no | — | — | — |
| `0x14046461b` | `0x1422cc846` | yes | `symbolic` | `movabs rax, 0x997d759e2ba3b0e2` | no | no | — | — | — |
| `0x1404646ef` | `0x1400b0690` | yes | `symbolic` | `movabs rax, 0xf968f0cd74fde538` | no | no | — | — | — |
| `0x140464736` | `0x1401d6068` | yes | `symbolic` | `movabs rax, 0xf968f0cd74fde538` | no | no | — | — | — |
| `0x1404647b9` | `0x1413ec665` | yes | `symbolic` | `movabs rax, 0x9ebb600f11398ede` | no | no | — | — | — |
| `0x1404648d2` | `0x14010d93d` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140464929` | `0x140010337` | yes | `symbolic` | `rdmsr ` | no | no | — | — | — |
| `0x140464a16` | `0x1421f030f` | yes | `symbolic` | `movabs rax, 0x296630002982e6c3` | no | no | — | — | — |
| `0x140464a9e` | `0x141dbc2b5` | yes | `symbolic` | `movabs rax, 0xe40751879b1332d3` | no | no | — | — | — |
| `0x140464acc` | `0x14016cfcf` | yes | `symbolic` | `movabs rax, 0xe40751879b1332d3` | no | no | — | — | — |
| `0x140464fa2` | `0x140114826` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404651a3` | `0x140021ea0` | yes | `symbolic` | `movabs rax, 0xbcadbcc5e85cf853` | no | no | — | — | — |
| `0x1404652e4` | `0x140080820` | yes | `symbolic` | `movabs rax, 0x2c3446e300598644` | no | no | — | — | — |
| `0x140465312` | `0x1400af564` | yes | `symbolic` | `movabs rax, 0x2c3446e300598644` | no | no | — | — | — |
| `0x140465555` | `0x1422719e9` | yes | `symbolic` | `movabs rax, 0x11254597baa87ecf` | no | no | — | — | — |
| `0x140465a40` | `0x1420ef308` | yes | `symbolic` | `movabs rax, 0x506a847357da20a3` | no | no | — | — | — |
| `0x140465ab7` | `0x1423a9f95` | yes | `symbolic` | `movabs rax, 0x506a847357da20a3` | no | no | — | — | — |
| `0x140465d16` | `0x142578431` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140465e5a` | `0x1400dfb96` | yes | `symbolic` | `movabs rax, 0xf95d2f22b0713a5f` | no | no | — | — | — |
| `0x14046613a` | `0x14010f93f` | yes | `symbolic` | `movabs rax, 0x35c3b2655c8669b` | no | no | — | — | — |
| `0x140466168` | `0x142925004` | yes | `symbolic` | `movabs rax, 0x35c3b2655c8669b` | no | no | — | — | — |
| `0x1404662aa` | `0x140137fef` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140466904` | `0x141f14402` | yes | `symbolic` | `movabs rax, 0x9b1a7a0e5c21c45` | no | no | — | — | — |
| `0x140466a38` | `0x1421d244b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140466acd` | `0x1423d027f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140466d43` | `0x1400f0bb0` | yes | `symbolic` | `movabs rax, 0xcbdc03f5829f152d` | no | no | — | — | — |
| `0x140466ff0` | `0x1427b6918` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14046706b` | `0x14110994b` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404675b6` | `0x14001f073` | yes | `symbolic` | `movabs rax, 0xadd12a2d68df97ab` | no | no | — | — | — |
| `0x1404677c0` | `0x14223f973` | yes | `symbolic` | `movabs rax, 0xb9970971765975b1` | no | no | — | — | — |
| `0x1404677fd` | `0x14280e2d1` | yes | `symbolic` | `movabs rax, 0xb9970971765975b1` | no | no | — | — | — |
| `0x1404679d9` | `0x141434c19` | yes | `symbolic` | `movabs rax, 0x98e4e7a32eb61892` | no | no | — | — | — |
| `0x140467c18` | `0x1400d319e` | yes | `symbolic` | `movabs rax, 0x1b8e3612aa46ba8d` | no | no | — | — | — |
| `0x140467da6` | `0x1402290a3` | yes | `symbolic` | `movabs rax, 0x56bf9b05732ab220` | no | no | — | — | — |
| `0x140467e59` | `0x140016587` | yes | `symbolic` | `movabs rax, 0xf1a2dfe1075534cd` | no | no | — | — | — |
| `0x1404680ed` | `0x14240bd52` | yes | `symbolic` | `movabs rax, 0x30aed02d0b277f0b` | no | no | — | — | — |
| `0x140468219` | `0x14132359c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404682c9` | `0x1426ad318` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404684a2` | `0x141f50d0b` | yes | `symbolic` | `movabs rax, 0x398f7a787b439f1e` | no | no | — | — | — |
| `0x14046854f` | `0x14164392c` | yes | `symbolic` | `movabs rax, 0x9b3bbf8fcce81781` | no | no | — | — | — |
| `0x1404686c2` | `0x141adb8d1` | yes | `symbolic` | `movabs rax, 0xf8e59f520740ec7a` | no | no | — | — | — |
| `0x140468777` | `0x1415c8265` | yes | `symbolic` | `movabs rax, 0x788fcd268b262eb9` | no | no | — | — | — |
| `0x140468863` | `0x14010adec` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140468b05` | `0x14241b852` | yes | `symbolic` | `movabs rax, 0x395397a803cfea31` | no | no | — | — | — |
| `0x140468c3c` | `0x14168c4b5` | yes | `symbolic` | `movabs rax, 0x807e94df07795f53` | no | no | — | — | — |
| `0x140468d28` | `0x1400d0349` | yes | `symbolic` | `movabs rax, 0xf3383c3256074672` | no | no | — | — | — |
| `0x140468ed1` | `0x1410e66b9` | yes | `symbolic` | `movabs rax, 0x460ed70949970427` | no | no | — | — | — |
| `0x140468f22` | `0x142428726` | yes | `symbolic` | `movabs rax, 0x41dfba31bb901fdc` | no | no | — | — | — |
| `0x140468f50` | `0x141c47ff2` | yes | `symbolic` | `movabs rax, 0x41dfba31bb901fdc` | no | no | — | — | — |
| `0x140468f7e` | `0x14277e11f` | yes | `symbolic` | `movabs rax, 0x41dfba31bb901fdc` | no | no | — | — | — |
| `0x14046905e` | `0x1427b650e` | yes | `symbolic` | `movabs rax, 0xcfde6b53012c56d8` | no | no | — | — | — |
| `0x140469109` | `0x141819af6` | yes | `symbolic` | `movabs rax, 0xa53e0bd1624253cd` | no | no | — | — | — |
| `0x140469256` | `0x14242b54c` | yes | `symbolic` | `movabs rax, 0x45454b0e492079ce` | no | no | — | — | — |
| `0x1404695c8` | `0x1428129f2` | yes | `symbolic` | `movabs rax, 0x7680b1b4076431bb` | no | no | — | — | — |
| `0x140469706` | `0x14243701e` | yes | `symbolic` | `movabs rax, 0xeb217aae66398d6a` | no | no | — | — | — |
| `0x140469987` | `0x14243dae0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404699f1` | `0x14016d025` | yes | `symbolic` | `movabs rax, 0x8df39df9b65cb66d` | no | no | — | — | — |
| `0x140469ba6` | `0x141ada085` | yes | `symbolic` | `movabs rax, 0xd6ed4f342640e8f2` | no | no | — | — | — |
| `0x140469dc3` | `0x1401725ef` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140469f6f` | `0x142050b1f` | yes | `symbolic` | `movabs rax, 0x3ea7a22485196a0d` | no | no | — | — | — |
| `0x14046a146` | `0x1416c6cf7` | yes | `symbolic` | `movabs rax, 0xbe50e81eb4d4b7d6` | no | no | — | — | — |
| `0x14046a459` | `0x1401ce69a` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x14046a4dd` | `0x141813d2d` | yes | `mov_mem` | `mov rax, qword ptr [r12]` | no | no | — | — | — |
| `0x14046a683` | `0x1401f5b23` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046a877` | `0x142b1cc40` | yes | `symbolic` | `movabs rax, 0xfa020c4947aa1e4e` | no | no | — | — | — |
| `0x14046ab8e` | `0x14000f46d` | yes | `symbolic` | `movabs rax, 0xbddca0231fc1914f` | no | no | — | — | — |
| `0x14046ad99` | `0x1400478dc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14046ae19` | `0x141d035e8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14046aed5` | `0x14162cccc` | yes | `symbolic` | `movabs rax, 0x72896c993082602f` | no | no | — | — | — |
| `0x14046afad` | `0x14246e3ad` | yes | `symbolic` | `movabs rax, 0x3a8e23ae5fb93620` | no | no | — | — | — |
| `0x14046b030` | `0x142971f34` | yes | `symbolic` | `movabs rax, 0x6ed28c0384d8df0f` | no | no | — | — | — |
| `0x14046b3a5` | `0x1412d5504` | yes | `symbolic` | `movabs rax, 0x93ae01438bec9f0d` | no | no | — | — | — |
| `0x14046b3ec` | `0x14169a324` | yes | `symbolic` | `movabs rax, 0x93ae01438bec9f0d` | no | no | — | — | — |
| `0x14046b55f` | `0x1400cb851` | yes | `symbolic` | `movabs rax, 0xae145579efc75d1c` | no | no | — | — | — |
| `0x14046b5e7` | `0x1415118b0` | yes | `symbolic` | `movabs rax, 0xb19add16d03bf959` | no | no | — | — | — |
| `0x14046b702` | `0x14014ed1b` | yes | `symbolic` | `movabs rax, 0x64de31627848edea` | no | no | — | — | — |
| `0x14046b7eb` | `0x141a0613f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046b9bb` | `0x142783001` | yes | `symbolic` | `movabs rax, 0xad5313b1b0359586` | no | no | — | — | — |
| `0x14046ba25` | `0x141f31f68` | yes | `symbolic` | `movabs rax, 0x381229a7c81dc68` | no | no | — | — | — |
| `0x14046bb8e` | `0x140109c68` | yes | `symbolic` | `movabs rax, 0xed429220baa1752f` | no | no | — | — | — |
| `0x14046befd` | `0x1424a32c6` | yes | `symbolic` | `movabs rax, 0xb95571c933364054` | no | no | — | — | — |
| `0x14046c1d7` | `0x1416cbf6c` | yes | `symbolic` | `movabs rax, 0x7aa2f2e2edfc7ef6` | no | no | — | — | — |
| `0x14046c28b` | `0x141a2970d` | yes | `symbolic` | `movabs rax, 0x4baf5e1ffbdd2372` | no | no | — | — | — |
| `0x14046c3e2` | `0x140fc62dd` | yes | `symbolic` | `movabs rax, 0x7ffff2c2600e68e7` | no | no | — | — | — |
| `0x14046c702` | `0x14016d38b` | yes | `symbolic` | `movabs rax, 0x5cfed849f900e5fa` | no | no | — | — | — |
| `0x14046c879` | `0x140092d09` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14046c9ae` | `0x1424aa26e` | yes | `symbolic` | `movabs rax, 0xf22beb6c2503cf36` | no | no | — | — | — |
| `0x14046cb32` | `0x14146edd2` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14046cc40` | `0x1424b6427` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046ccac` | `0x1414c0ba2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046ce2b` | `0x140179d3e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x120]` | no | no | — | — | — |
| `0x14046d318` | `0x140f2a8ec` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14046d346` | `0x1401fe775` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14046d4c4` | `0x141700263` | yes | `symbolic` | `movabs rax, 0x9fa84261fcac0b9e` | no | no | — | — | — |
| `0x14046d698` | `0x1414a2497` | yes | `symbolic` | `movabs rax, 0x811d2f162158b353` | no | no | — | — | — |
| `0x14046d8fb` | `0x14142fc87` | yes | `symbolic` | `movabs rax, 0xef45eb6c2ae61561` | no | no | — | — | — |
| `0x14046db3b` | `0x141fbcc52` | yes | `symbolic` | `movabs rax, 0x8aafc394487c6bd7` | no | no | — | — | — |
| `0x14046dc06` | `0x1424e7454` | yes | `symbolic` | `movabs rax, 0x47ac2bf6451c8cbc` | no | no | — | — | — |
| `0x14046de1e` | `0x141eba684` | yes | `symbolic` | `movabs rax, 0x75274e25770852b9` | no | no | — | — | — |
| `0x14046df40` | `0x142130b57` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14046e1f4` | `0x140012c00` | yes | `symbolic` | `movabs rax, 0x6b6490bc987ff810` | no | no | — | — | — |
| `0x14046e24a` | `0x140fa55c8` | yes | `symbolic` | `movabs rax, 0x6b6490bc987ff810` | no | no | — | — | — |
| `0x14046e4d8` | `0x1419b1ad8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14046e5da` | `0x1401851f8` | yes | `symbolic` | `movabs rax, 0xe7b2f49bfa59cebd` | no | no | — | — | — |
| `0x14046e60d` | `0x140016977` | yes | `symbolic` | `movabs rax, 0xe7b2f49bfa59cebd` | no | no | — | — | — |
| `0x14046e708` | `0x140169a89` | yes | `symbolic` | `movabs rax, 0x1d5b0c0f8f651a0d` | no | no | — | — | — |
| `0x14046e7b5` | `0x14282dccd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046e89c` | `0x14294078a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046ec70` | `0x141588dec` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046ed53` | `0x1400faf68` | yes | `symbolic` | `movabs rax, 0x1f0dfcdecd0da6b8` | no | no | — | — | — |
| `0x14046eebf` | `0x1424dad36` | yes | `symbolic` | `movabs rax, 0xc2af7e139cacffbd` | no | no | — | — | — |
| `0x14046f36f` | `0x140fd598c` | yes | `symbolic` | `movabs rax, 0xbccee2a43ae04ef7` | no | no | — | — | — |
| `0x14046f4b9` | `0x1415945a9` | yes | `symbolic` | `movabs rax, 0xadd81b4ce2f82282` | no | no | — | — | — |
| `0x14046f85e` | `0x140012d11` | yes | `symbolic` | `movabs rax, 0x850bf90f40b79c33` | no | no | — | — | — |
| `0x14046f901` | `0x141a8badb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14046fa4c` | `0x14017161c` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14046fcd6` | `0x140112d7a` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x14046fd65` | `0x1421a42b9` | yes | `symbolic` | `movabs rax, 0x2d4a7347f027faec` | no | no | — | — | — |
| `0x14046fde3` | `0x141aa810d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14046fee0` | `0x14192bc83` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14046ffbd` | `0x14254b0b9` | yes | `symbolic` | `movabs rax, 0xa63b2eee64847edb` | no | no | — | — | — |
| `0x140470068` | `0x1400f0ad7` | yes | `symbolic` | `movabs rax, 0xc22d62757ca978ca` | no | no | — | — | — |
| `0x14047045e` | `0x142791178` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404705ba` | `0x141e9dfac` | yes | `symbolic` | `movabs rax, 0x5cdbe69dff8e4ca8` | no | no | — | — | — |
| `0x14047068b` | `0x1401addfe` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140470ca6` | `0x141963611` | yes | `symbolic` | `movabs rax, 0xa3d5f1b958bc94d7` | no | no | — | — | — |
| `0x140470e21` | `0x140ec198a` | yes | `symbolic` | `movabs rax, 0xa3a9c10d481087a6` | no | no | — | — | — |
| `0x140470f37` | `0x14282b1a0` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404715b6` | `0x1426ff45b` | yes | `symbolic` | `movabs rax, 0xc5b1bb865b91cf4f` | no | no | — | — | — |
| `0x1404717c1` | `0x141239a77` | yes | `symbolic` | `movabs rax, 0x193ccbc7e32992d0` | no | no | — | — | — |
| `0x1404719c5` | `0x1425b253f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140471a68` | `0x1419268e7` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140471c64` | `0x14018856b` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140472406` | `0x14005bfb4` | yes | `symbolic` | `movabs rax, 0xc4f4cc773dcc2f40` | no | no | — | — | — |
| `0x14047246b` | `0x14019a560` | yes | `symbolic` | `movabs rax, 0x2824d3446869bbbb` | no | no | — | — | — |
| `0x140472764` | `0x1425b5e71` | yes | `symbolic` | `movabs rax, 0xd23480ad90e3f6d1` | no | no | — | — | — |
| `0x140472792` | `0x1428fad97` | yes | `symbolic` | `movabs rax, 0xd23480ad90e3f6d1` | no | no | — | — | — |
| `0x1404728f6` | `0x1421aeaa4` | yes | `symbolic` | `movabs rax, 0x4671ae8200cd6d07` | no | no | — | — | — |
| `0x140472b1c` | `0x14023e05a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140472c3a` | `0x1425bf8cf` | yes | `symbolic` | `movabs rax, 0x36469da04f64a9f3` | no | no | — | — | — |
| `0x140472c68` | `0x1417a5fa7` | yes | `symbolic` | `movabs rax, 0x36469da04f64a9f3` | no | no | — | — | — |
| `0x1404731c4` | `0x140191abb` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140473754` | `0x1422c5446` | yes | `symbolic` | `movabs rax, 0x67c29b6c65d1feca` | no | no | — | — | — |
| `0x1404739c1` | `0x1426078c2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404739db` | `0x1425e236c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140473be6` | `0x1401979fb` | yes | `symbolic` | `movabs rax, 0xd426f469c18915c2` | no | no | — | — | — |
| `0x140473ce0` | `0x140fab59f` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x140473ed7` | `0x1417f1119` | yes | `symbolic` | `movabs rax, 0xa27bbbf235981baf` | no | no | — | — | — |
| `0x140473f5a` | `0x1401115ec` | yes | `symbolic` | `movabs rax, 0xf0813e6779103f8b` | no | no | — | — | — |
| `0x140473f8f` | `0x1425f8316` | yes | `symbolic` | `movabs rax, 0xf0813e6779103f8b` | no | no | — | — | — |
| `0x140473fbd` | `0x1422689c4` | yes | `symbolic` | `movabs rax, 0xf0813e6779103f8b` | no | no | — | — | — |
| `0x1404740ce` | `0x1402131cd` | yes | `symbolic` | `movabs rax, 0xd7117c630b19c766` | no | no | — | — | — |
| `0x1404741da` | `0x142aad518` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140474355` | `0x1401941f9` | yes | `symbolic` | `movabs rax, 0xd14b0762ccab9dac` | no | no | — | — | — |
| `0x1404743e2` | `0x142533e1a` | yes | `symbolic` | `movabs rax, 0x2f18e5f3c2d90900` | no | no | — | — | — |
| `0x14047441f` | `0x141eba974` | yes | `symbolic` | `movabs rax, 0x2f18e5f3c2d90900` | no | no | — | — | — |
| `0x1404744b8` | `0x142acdbeb` | yes | `symbolic` | `movabs rax, 0x2fab6a70921be995` | no | no | — | — | — |
| `0x14047472c` | `0x140037aa7` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404747f0` | `0x14245cb37` | yes | `symbolic` | `movabs rax, 0xeeddfb7c88484c39` | no | no | — | — | — |
| `0x14047496d` | `0x142336fe5` | yes | `symbolic` | `movabs rax, 0xfcaceed8cf6cbcdf` | no | no | — | — | — |
| `0x140474a2c` | `0x141af707a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140474ae1` | `0x1426130c1` | yes | `symbolic` | `movabs rax, 0xdecb946a2c21d729` | no | no | — | — | — |
| `0x140474e01` | `0x14113b0d3` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140474e57` | `0x142617a8c` | yes | `symbolic` | `movabs rax, 0xd9e7418669e2f29a` | no | no | — | — | — |
| `0x140474e8a` | `0x14192bdb3` | yes | `symbolic` | `movabs rax, 0xd9e7418669e2f29a` | no | no | — | — | — |
| `0x140474f6c` | `0x14261ac4a` | yes | `symbolic` | `movabs rax, 0x9ebb0d94923c5f11` | no | no | — | — | — |
| `0x14047508a` | `0x1412b6471` | yes | `symbolic` | `movabs rax, 0x32b2ea1be23c5df` | no | no | — | — | — |
| `0x14047524b` | `0x1400d03e9` | yes | `symbolic` | `mov rax, cr4` | no | no | — | — | — |
| `0x1404752b8` | `0x14261dc9a` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140475349` | `0x14003e2fe` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047548f` | `0x141c587aa` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140475530` | `0x14005fb5a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140475aa1` | `0x1424f7850` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140475c4d` | `0x1422f2f9b` | yes | `symbolic` | `movabs rax, 0x713784b0ce96d01f` | no | no | — | — | — |
| `0x140475d21` | `0x1400d78e5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404762dd` | `0x141e4b257` | yes | `symbolic` | `movabs rax, 0xd6f6ee7d22f05e1a` | no | no | — | — | — |
| `0x140476696` | `0x142b03bc6` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14047676d` | `0x1420df750` | yes | `mov_mem` | `mov al, byte ptr [r12 + 0x19a]` | no | no | — | — | — |
| `0x140476cc7` | `0x142657149` | yes | `symbolic` | `movabs rax, 0x73d99d45c9efc4bf` | no | no | — | — | — |
| `0x140476d3b` | `0x141d73ae2` | yes | `symbolic` | `movabs rax, 0x6643bdacb042e3a7` | no | no | — | — | — |
| `0x140476d78` | `0x1400a7a58` | yes | `symbolic` | `movabs rax, 0x6643bdacb042e3a7` | no | no | — | — | — |
| `0x140476e23` | `0x14265acf7` | yes | `symbolic` | `movabs rax, 0x1435f14c95bb65c` | no | no | — | — | — |
| `0x1404771da` | `0x1428d00a3` | yes | `symbolic` | `movabs rax, 0xa41a668162b39121` | no | no | — | — | — |
| `0x1404772f4` | `0x140205847` | yes | `symbolic` | `movabs rax, 0xc741300c5e981859` | no | no | — | — | — |
| `0x140477726` | `0x141cf29d7` | yes | `symbolic` | `movabs rax, 0xdd89b4daf6861855` | no | no | — | — | — |
| `0x140477754` | `0x14011a9c9` | yes | `symbolic` | `movabs rax, 0xdd89b4daf6861855` | no | no | — | — | — |
| `0x1404777d7` | `0x1400db816` | yes | `symbolic` | `movabs rax, 0x2d17624311522e3d` | no | no | — | — | — |
| `0x1404778cb` | `0x14142f354` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140477983` | `0x1401ae348` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x1404779ed` | `0x141197fa8` | yes | `symbolic` | `movabs rax, 0xbfae9073802c7c10` | no | no | — | — | — |
| `0x140477c92` | `0x1415ab521` | yes | `symbolic` | `movabs rax, 0x95a83703318ce193` | no | no | — | — | — |
| `0x140477de4` | `0x14160ca33` | yes | `symbolic` | `movabs rax, 0x4b6195444c066378` | no | no | — | — | — |
| `0x140478022` | `0x14267f63f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x120]` | no | no | — | — | — |
| `0x1404784c9` | `0x14282b384` | yes | `symbolic` | `movabs rax, 0x7b7b5c2c4f3d360c` | no | no | — | — | — |
| `0x14047858b` | `0x140192a66` | yes | `symbolic` | `movabs rax, 0x1c554871fd31f83a` | no | no | — | — | — |
| `0x140478769` | `0x142494832` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140478800` | `0x14196367c` | yes | `symbolic` | `movabs rax, 0xd8bc948f83645c54` | no | no | — | — | — |
| `0x14047890a` | `0x1401beab1` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140478be2` | `0x1423f1437` | yes | `symbolic` | `movabs rax, 0xf62c815b467a4cdb` | no | no | — | — | — |
| `0x140478dfd` | `0x1423de3ab` | yes | `symbolic` | `movabs rax, 0x88dd6c3dfd5fbf4c` | no | no | — | — | — |
| `0x140478e30` | `0x14268a628` | yes | `symbolic` | `movabs rax, 0x88dd6c3dfd5fbf4c` | no | no | — | — | — |
| `0x140478ea4` | `0x141872725` | yes | `symbolic` | `movabs rax, 0x92cd355c216aafe1` | no | no | — | — | — |
| `0x140478f6d` | `0x14010f868` | yes | `symbolic` | `movabs rax, 0xde7a86ac5fd6fa76` | no | no | — | — | — |
| `0x140478f9d` | `0x142690a7d` | yes | `symbolic` | `movabs rax, 0xde7a86ac5fd6fa76` | no | no | — | — | — |
| `0x14047933b` | `0x14221ec91` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404794b0` | `0x142695f91` | yes | `symbolic` | `movabs rax, 0x9f3205126a87cd4c` | no | no | — | — | — |
| `0x14047975c` | `0x1418c141d` | yes | `symbolic` | `movabs rax, 0x4749fbbc1529d782` | no | no | — | — | — |
| `0x1404798cd` | `0x1423d40a8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x194]` | no | no | — | — | — |
| `0x140479984` | `0x141aec351` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404799b2` | `0x141310705` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404799f9` | `0x14005aec5` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140479b71` | `0x141730f84` | yes | `symbolic` | `movabs rax, 0xa348df2d875cd185` | no | no | — | — | — |
| `0x140479d80` | `0x141da05cf` | yes | `symbolic` | `movabs rax, 0x780ec00b8e71d57a` | no | no | — | — | — |
| `0x140479f14` | `0x1426b62ee` | yes | `symbolic` | `movabs rax, 0x8c0b17d89f6e41b1` | no | no | — | — | — |
| `0x140479f4c` | `0x14000adc8` | yes | `symbolic` | `movabs rax, 0x8c0b17d89f6e41b1` | no | no | — | — | — |
| `0x140479fb1` | `0x1426b857d` | yes | `symbolic` | `movabs rax, 0xa5543a4be3720b5a` | no | no | — | — | — |
| `0x14047a3e8` | `0x140ecec56` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047a41b` | `0x141f87c1c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047a518` | `0x1418635c8` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14047a686` | `0x14229e60b` | yes | `symbolic` | `movabs rax, 0xfc2ab0a5fb0f121` | no | no | — | — | — |
| `0x14047a6b4` | `0x14293a1c6` | yes | `symbolic` | `movabs rax, 0xfc2ab0a5fb0f121` | no | no | — | — | — |
| `0x14047a796` | `0x14233f565` | yes | `symbolic` | `movabs rax, 0x49bdeb4ce48b71f1` | no | no | — | — | — |
| `0x14047a858` | `0x1413ba176` | yes | `symbolic` | `movabs rax, 0x58672717201c4e3c` | no | no | — | — | — |
| `0x14047a903` | `0x1426c9aa3` | yes | `symbolic` | `movabs rax, 0xcd8a431b8cd9768c` | no | no | — | — | — |
| `0x14047a9c2` | `0x141b9b748` | yes | `symbolic` | `movabs rax, 0xf00a946b295bd7cd` | no | no | — | — | — |
| `0x14047aa45` | `0x14294411c` | yes | `symbolic` | `movabs rax, 0x2b21f2fee068a36a` | no | no | — | — | — |
| `0x14047ab31` | `0x1400e5fc7` | yes | `symbolic` | `movabs rax, 0xe15a31e395e3faa0` | no | no | — | — | — |
| `0x14047ab5f` | `0x14221a7b5` | yes | `symbolic` | `movabs rax, 0xe15a31e395e3faa0` | no | no | — | — | — |
| `0x14047ab8d` | `0x142241d46` | yes | `symbolic` | `movabs rax, 0xe15a31e395e3faa0` | no | no | — | — | — |
| `0x14047ac70` | `0x142686094` | yes | `symbolic` | `movabs rax, 0xdbf6d074299a4256` | no | no | — | — | — |
| `0x14047ade3` | `0x1425e2397` | yes | `symbolic` | `movabs rax, 0x7f4547ab7e1e256e` | no | no | — | — | — |
| `0x14047afa8` | `0x141fd16c5` | yes | `symbolic` | `movabs rax, 0x465e7474a9c3c60c` | no | no | — | — | — |
| `0x14047b2d9` | `0x14014e452` | yes | `symbolic` | `movabs rax, 0x13fb62d6ba9de0de` | no | no | — | — | — |
| `0x14047b5db` | `0x14003aca4` | yes | `symbolic` | `movabs rax, 0x998b313b1b27ec41` | no | no | — | — | — |
| `0x14047b659` | `0x140200645` | yes | `symbolic` | `movabs rax, 0xcf5a254588feec70` | no | no | — | — | — |
| `0x14047b797` | `0x1401701dc` | yes | `symbolic` | `movabs rax, 0xd98d2244b48ac813` | no | no | — | — | — |
| `0x14047b974` | `0x14290899a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047b9c2` | `0x14004adcd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047badb` | `0x1426ea4cf` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047bb4a` | `0x142227723` | yes | `symbolic` | `movabs rax, 0x1d3061dece26f45b` | no | no | — | — | — |
| `0x14047be23` | `0x14295afa3` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14047bef2` | `0x141b9cf03` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14047c0cd` | `0x141ba1fdf` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14047c207` | `0x14130cea5` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14047c23a` | `0x1400d757a` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14047c56e` | `0x1401fe66c` | yes | `symbolic` | `movabs rax, 0x943f4e64b78cd1b2` | no | no | — | — | — |
| `0x14047c686` | `0x1426f8f99` | yes | `symbolic` | `movabs rax, 0xf2fc61fe2ebff28` | no | no | — | — | — |
| `0x14047cadb` | `0x1418abdbe` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047cb63` | `0x142702ae0` | yes | `symbolic` | `movabs rax, 0x672fe5054a357d72` | no | no | — | — | — |
| `0x14047cd57` | `0x14270c463` | yes | `symbolic` | `movabs rax, 0x92923d7f23bc1939` | no | no | — | — | — |
| `0x14047cdc0` | `0x1401a9985` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14047ce2a` | `0x1401232e2` | yes | `symbolic` | `movabs rax, 0x1aabbd23e83ada46` | no | no | — | — | — |
| `0x14047cffb` | `0x1400a1567` | yes | `symbolic` | `cpuid ` | no | no | — | — | — |
| `0x14047d31b` | `0x14001efee` | yes | `symbolic` | `movabs rax, 0x136f927906831e93` | no | no | — | — | — |
| `0x14047d385` | `0x141baaede` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047d50e` | `0x141ceeb2b` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14047d68d` | `0x1400f3501` | yes | `symbolic` | `movabs rax, 0xe5e38fda06fec99b` | no | no | — | — | — |
| `0x14047d783` | `0x14008fa1c` | yes | `symbolic` | `movabs rax, 0x2524fa359e9fdad3` | no | no | — | — | — |
| `0x14047d7e8` | `0x1418d5189` | yes | `symbolic` | `movabs rax, 0x2524fa359e9fdad3` | no | no | — | — | — |
| `0x14047d83e` | `0x1428e670d` | yes | `symbolic` | `movabs rax, 0x6e293fa6634eddd0` | no | no | — | — | — |
| `0x14047db0d` | `0x141093063` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047db7c` | `0x14021e771` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047dbaa` | `0x14000f545` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047dcc8` | `0x141952024` | yes | `symbolic` | `movabs rax, 0x2c22cb10d57e4a47` | no | no | — | — | — |
| `0x14047e007` | `0x140163efb` | yes | `symbolic` | `movabs rax, 0x1e13fa606f5a7182` | no | no | — | — | — |
| `0x14047e08d` | `0x140174ce2` | yes | `symbolic` | `movabs rax, 0x1e13fa606f5a7182` | no | no | — | — | — |
| `0x14047e1be` | `0x141655795` | yes | `symbolic` | `movabs rax, 0xdf1027ad1d242cc1` | no | no | — | — | — |
| `0x14047e200` | `0x141ab63e9` | yes | `symbolic` | `movabs rax, 0xdf1027ad1d242cc1` | no | no | — | — | — |
| `0x14047e2fb` | `0x14102b927` | yes | `symbolic` | `movabs rax, 0xcf897f7e79ec819b` | no | no | — | — | — |
| `0x14047e60b` | `0x14266795b` | yes | `symbolic` | `movabs rax, 0x546ce232fd521e40` | no | no | — | — | — |
| `0x14047ed2c` | `0x141b48202` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047ed5a` | `0x142751097` | yes | `symbolic` | `in eax, 0x48` | no | no | — | — | — |
| `0x14047f034` | `0x14289189c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14047f62a` | `0x1402275da` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14047f6a5` | `0x1422de1f2` | yes | `symbolic` | `movabs rax, 0x55bd0fccc70a0994` | no | no | — | — | — |
| `0x14047f782` | `0x142074c38` | yes | `symbolic` | `movabs rax, 0xe1f1f5d15b430d2b` | no | no | — | — | — |
| `0x14047fb36` | `0x141adf4b6` | yes | `symbolic` | `movabs rax, 0x12c1b7f1b85d8c8b` | no | no | — | — | — |
| `0x14047ffd0` | `0x1424c2cb7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14048018e` | `0x141e2354f` | yes | `symbolic` | `movabs rax, 0xd60a1a131cac93e0` | no | no | — | — | — |
| `0x1404804b6` | `0x14016cc59` | yes | `symbolic` | `movabs rax, 0x8af5eca7bf0d3c3b` | no | no | — | — | — |
| `0x140480528` | `0x140fcff31` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404806b0` | `0x14010ebb1` | yes | `symbolic` | `movabs rax, 0x43ec37492941390c` | no | no | — | — | — |
| `0x1404808ba` | `0x1411a74f1` | yes | `symbolic` | `movabs rax, 0x1fac1ee98cca6eda` | no | no | — | — | — |
| `0x1404809a6` | `0x14229e3d8` | yes | `symbolic` | `movabs rax, 0xaed6e7978939a04e` | no | no | — | — | — |
| `0x1404809e3` | `0x1429c5f0b` | yes | `symbolic` | `movabs rax, 0xaed6e7978939a04e` | no | no | — | — | — |
| `0x140480aff` | `0x1401858c2` | yes | `symbolic` | `movabs rax, 0x38075270e9e774b` | no | no | — | — | — |
| `0x140481058` | `0x141f839ae` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140481090` | `0x141ee04dc` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404811e0` | `0x141333784` | yes | `symbolic` | `movabs rax, 0x1c1dbdb6f2261d60` | no | no | — | — | — |
| `0x1404812cc` | `0x1400ec844` | yes | `symbolic` | `movabs rax, 0xaf1b8597c200c126` | no | no | — | — | — |
| `0x140481755` | `0x14207d5c8` | yes | `symbolic` | `movabs rax, 0x9acad7778ab8f142` | no | no | — | — | — |
| `0x140481792` | `0x14214040d` | yes | `symbolic` | `movabs rax, 0x9acad7778ab8f142` | no | no | — | — | — |
| `0x1404818c0` | `0x1417e45e0` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404818da` | `0x142796331` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140481a3a` | `0x14010d6d7` | yes | `symbolic` | `movabs rax, 0x23b44e3539bf30da` | no | no | — | — | — |
| `0x140481b58` | `0x14016ec56` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140481bcc` | `0x141c3336f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140481d73` | `0x14118c73c` | yes | `symbolic` | `movabs rax, 0xf539995635db1ca7` | no | no | — | — | — |
| `0x140481d8d` | `0x1427a5bf1` | yes | `symbolic` | `movabs rax, 0xf539995635db1ca7` | no | no | — | — | — |
| `0x140481dbb` | `0x14168b3d4` | yes | `symbolic` | `movabs rax, 0xf539995635db1ca7` | no | no | — | — | — |
| `0x140481e3b` | `0x14019416a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140482053` | `0x1419a68e1` | yes | `symbolic` | `movabs rax, 0xe1f267548a2eb6bb` | no | no | — | — | — |
| `0x1404822e0` | `0x140138f95` | yes | `symbolic` | `movabs rax, 0x2f5fd0033a37b4b9` | no | no | — | — | — |
| `0x1404823fa` | `0x14272b254` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140482414` | `0x1427add7a` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14048256c` | `0x14292cf08` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404825a4` | `0x140f2975f` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14048273c` | `0x141e0457a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140482a8d` | `0x14021aac4` | yes | `symbolic` | `movabs rax, 0x2e773e3b42c726b8` | no | no | — | — | — |
| `0x140482b08` | `0x14006c824` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140482ca5` | `0x1400bb2a2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140482d70` | `0x140236a18` | yes | `symbolic` | `movabs rax, 0x7225abdcf6f47ac8` | no | no | — | — | — |
| `0x140482dc2` | `0x14021827c` | yes | `symbolic` | `rdmsr ` | no | no | — | — | — |
| `0x140482e72` | `0x140223e1e` | yes | `symbolic` | `movabs rax, 0xbb9eb9a225ff5fa0` | no | no | — | — | — |
| `0x140482eb4` | `0x1400aea65` | yes | `symbolic` | `movabs rax, 0xbb9eb9a225ff5fa0` | no | no | — | — | — |
| `0x1404830ef` | `0x140171586` | yes | `symbolic` | `movabs rax, 0x4d7e584b2243ad2d` | no | no | — | — | — |
| `0x1404832f2` | `0x141f8a005` | yes | `symbolic` | `movabs rax, 0x3d01e9b51073cd63` | no | no | — | — | — |
| `0x1404833c4` | `0x1424921ff` | yes | `symbolic` | `movabs rax, 0xc029ccde241360ac` | no | no | — | — | — |
| `0x140483548` | `0x141664113` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140483576` | `0x14196c127` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404835a4` | `0x1429cb45c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x1404838c3` | `0x14005b05e` | yes | `symbolic` | `movabs rax, 0x5ba082013dad6f4c` | no | no | — | — | — |
| `0x140483b19` | `0x141effabd` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140483cf1` | `0x1413a0364` | yes | `symbolic` | `movabs rax, 0x47430d618ddf7ebf` | no | no | — | — | — |
| `0x140483db0` | `0x1400f6bf4` | yes | `symbolic` | `movabs rax, 0x312f5449f2c13655` | no | no | — | — | — |
| `0x140483ee7` | `0x1401050c7` | yes | `symbolic` | `movabs rax, 0xa8568dffb648cdd4` | no | no | — | — | — |
| `0x140483f56` | `0x141d04306` | yes | `symbolic` | `movabs rax, 0x34a966c9f93c3652` | no | no | — | — | — |
| `0x140483f8e` | `0x14019aef3` | yes | `symbolic` | `movabs rax, 0x34a966c9f93c3652` | no | no | — | — | — |
| `0x140484083` | `0x140080bf6` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404840b1` | `0x14003b1bf` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404841f1` | `0x141775f9d` | yes | `symbolic` | `movabs rax, 0x53f7b157b23cb881` | no | no | — | — | — |
| `0x1404843c2` | `0x1415381ce` | yes | `mov_mem` | `mov al, byte ptr [rax]` | no | no | — | — | — |
| `0x140484560` | `0x1400a0fcc` | yes | `symbolic` | `movabs rax, 0x1a9bef1384d10c29` | no | no | — | — | — |
| `0x1404845ea` | `0x1427e991d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140484704` | `0x142ae3854` | yes | `symbolic` | `movabs rax, 0x3f04602aeaf1ff5e` | no | no | — | — | — |
| `0x140484782` | `0x1427ed650` | yes | `symbolic` | `movabs rax, 0xe3f8a46eb965ae37` | no | no | — | — | — |
| `0x140484811` | `0x1427ed78b` | yes | `symbolic` | `movabs rax, 0x8c69be716e5689a7` | no | no | — | — | — |
| `0x14048497c` | `0x1427f1ca7` | yes | `symbolic` | `movabs rax, 0x47668ca1b5c1fd18` | no | no | — | — | — |
| `0x1404849f5` | `0x1401ca663` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140484b7e` | `0x140247957` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140484d38` | `0x1417b4517` | yes | `symbolic` | `movabs rax, 0x955a03bcd6083db7` | no | no | — | — | — |
| `0x1404850fc` | `0x140fef5be` | yes | `symbolic` | `movabs rax, 0x7d3263a8b15f06e9` | no | no | — | — | — |
| `0x140485249` | `0x142808cf1` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404852d8` | `0x140191e7b` | yes | `symbolic` | `movabs rax, 0x32b02acfda8f372d` | no | no | — | — | — |
| `0x14048553f` | `0x1400c2069` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140485716` | `0x140089daa` | yes | `symbolic` | `movabs rax, 0x5763ce08bf9ec489` | no | no | — | — | — |
| `0x14048575a` | `0x142ab5660` | yes | `symbolic` | `movabs rax, 0x5763ce08bf9ec489` | no | no | — | — | — |
| `0x1404857a6` | `0x142313063` | yes | `symbolic` | `movabs rax, 0x5763ce08bf9ec489` | no | no | — | — | — |
| `0x140485a02` | `0x14011122e` | yes | `symbolic` | `movabs rax, 0x406981b76fea3c68` | no | no | — | — | — |
| `0x140485a4b` | `0x1426c9b56` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140485a8d` | `0x14235d7fc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x140485b0b` | `0x1401c7db2` | yes | `symbolic` | `movabs rax, 0x37cb83ec97940ef1` | no | no | — | — | — |
| `0x140485c41` | `0x1400f24d5` | yes | `symbolic` | `movabs rax, 0x703295baf7a85bf9` | no | no | — | — | — |
| `0x140485c6f` | `0x140f8d93a` | yes | `symbolic` | `movabs rax, 0x703295baf7a85bf9` | no | no | — | — | — |
| `0x140485ce5` | `0x140f8bad0` | yes | `symbolic` | `movabs rax, 0xed2e849c56beae1e` | no | no | — | — | — |
| `0x140485d68` | `0x1420d7ff8` | yes | `symbolic` | `movabs rax, 0x2afdf099a9e8c5e8` | no | no | — | — | — |
| `0x140485fe0` | `0x14013f402` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x80]` | no | no | — | — | — |
| `0x1404861aa` | `0x14011b16a` | yes | `symbolic` | `movabs rax, 0xd54c49b8bbaf8340` | no | no | — | — | — |
| `0x1404862cd` | `0x142084a52` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404863dd` | `0x140f9a4b7` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404865ae` | `0x14009748a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14048669b` | `0x140172318` | yes | `symbolic` | `movabs rax, 0xa08cd3beb761f3c0` | no | no | — | — | — |
| `0x140486961` | `0x1401f4f9a` | yes | `symbolic` | `movabs rax, 0x8473daec4b85bf50` | no | no | — | — | — |
| `0x140486b2c` | `0x1400d79fe` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140486cd2` | `0x142834e47` | yes | `symbolic` | `movabs rax, 0x6f695b16ea64a3c2` | no | no | — | — | — |
| `0x140486dd9` | `0x14021019f` | yes | `symbolic` | `movabs rax, 0xc2e259f8bd546b9` | no | no | — | — | — |
| `0x140486ec2` | `0x140216c16` | yes | `symbolic` | `movabs rax, 0xa1b68612f0877abc` | no | no | — | — | — |
| `0x140487903` | `0x141d73ca7` | yes | `symbolic` | `movabs rax, 0x9df74b90e19e7811` | no | no | — | — | — |
| `0x1404879ef` | `0x1400b745f` | yes | `symbolic` | `movabs rax, 0x6db2a3f881b5e462` | no | no | — | — | — |
| `0x140487ab1` | `0x14239da09` | yes | `symbolic` | `movabs rax, 0xe5c48d05ae034a11` | no | no | — | — | — |
| `0x140487b16` | `0x142852500` | yes | `symbolic` | `movabs rax, 0xf0def897dd38f59` | no | no | — | — | — |
| `0x140487d0a` | `0x1425df5cc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140487d4c` | `0x141166a1f` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140487d7f` | `0x14246953a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140487ddf` | `0x1428642cb` | yes | `symbolic` | `movabs rax, 0xf2820b5d4d2bc79a` | no | no | — | — | — |
| `0x1404883c4` | `0x140179f14` | yes | `symbolic` | `movabs rax, 0x50c9053f363f866a` | no | no | — | — | — |
| `0x140488824` | `0x14148a4a1` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140488c7d` | `0x1429d1340` | yes | `symbolic` | `movabs rax, 0x996c61ac5db8327b` | no | no | — | — | — |
| `0x140488cfb` | `0x1411cff37` | yes | `symbolic` | `movabs rax, 0x3292ebcea69f56a8` | no | no | — | — | — |
| `0x140488d67` | `0x141750526` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140488e66` | `0x1427f1d95` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xe8]` | no | no | — | — | — |
| `0x1404890f3` | `0x14288ec5d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 8]` | no | no | — | — | — |
| `0x14048942f` | `0x140223d0f` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404895cf` | `0x140047cc9` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140489607` | `0x14168aefc` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14048974f` | `0x142a20508` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xe8]` | no | no | — | — | — |
| `0x140489893` | `0x1401627ca` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140489b72` | `0x1400d5564` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x140489ce5` | `0x141a99baa` | yes | `symbolic` | `movabs rax, 0x3cca8e8e150741de` | no | no | — | — | — |
| `0x140489d4f` | `0x14023b6e2` | yes | `symbolic` | `movabs rax, 0x7c6dba187f1f8cd9` | no | no | — | — | — |
| `0x140489d96` | `0x141774bf0` | yes | `symbolic` | `movabs rax, 0x7c6dba187f1f8cd9` | no | no | — | — | — |
| `0x140489fcd` | `0x141937c32` | yes | `symbolic` | `movabs rax, 0x36c959ab01232f64` | no | no | — | — | — |
| `0x14048a234` | `0x1401d5a3a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048a27b` | `0x141a02235` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048a4a2` | `0x142991405` | yes | `symbolic` | `movabs rax, 0xc497b74d84e6d2cc` | no | no | — | — | — |
| `0x14048a688` | `0x14292f55e` | yes | `symbolic` | `movabs rax, 0xc60b0f06dfd1c957` | no | no | — | — | — |
| `0x14048a7a4` | `0x140ed68c1` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14048a818` | `0x1400479e8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048a8e7` | `0x1424eecc5` | yes | `symbolic` | `movabs rax, 0x4b5483e8e9832925` | no | no | — | — | — |
| `0x14048aac3` | `0x140193c73` | yes | `symbolic` | `movabs rax, 0xca285df9348f140e` | no | no | — | — | — |
| `0x14048adcf` | `0x1414bcc46` | yes | `symbolic` | `movabs rax, 0xf2d92f4bcca0fae` | no | no | — | — | — |
| `0x14048b153` | `0x141153261` | yes | `symbolic` | `movabs rax, 0x785f5632f72663f9` | no | no | — | — | — |
| `0x14048b441` | `0x1414f04b7` | yes | `symbolic` | `movabs rax, 0x449f9a04ba6ca924` | no | no | — | — | — |
| `0x14048b5e8` | `0x14158ba36` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14048b700` | `0x14003a37e` | yes | `symbolic` | `movabs rax, 0xe220b98e149cb3fa` | no | no | — | — | — |
| `0x14048b7d8` | `0x1413f4dec` | yes | `symbolic` | `movabs rax, 0xad1773a04492b5a0` | no | no | — | — | — |
| `0x14048b935` | `0x14114e338` | yes | `symbolic` | `movabs rax, 0xd666a2cd30e10fe5` | no | no | — | — | — |
| `0x14048ba62` | `0x1412e908b` | yes | `symbolic` | `movabs rax, 0x2ac05912740ff24e` | no | no | — | — | — |
| `0x14048badb` | `0x140016998` | yes | `symbolic` | `movabs rax, 0x73a2b0d4a410f473` | no | no | — | — | — |
| `0x14048bf1d` | `0x142b9bf90` | yes | `symbolic` | `movabs rax, 0xdcfe140e158baa00` | no | no | — | — | — |
| `0x14048c198` | `0x1428fd760` | yes | `symbolic` | `movabs rax, 0x3f0c1d36c12ba15` | no | no | — | — | — |
| `0x14048c25c` | `0x14239c514` | yes | `symbolic` | `movabs rax, 0x4d5d3a6df9b204e0` | no | no | — | — | — |
| `0x14048c28a` | `0x1401864b6` | yes | `symbolic` | `movabs rax, 0x4d5d3a6df9b204e0` | no | no | — | — | — |
| `0x14048c391` | `0x1421f1533` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048c478` | `0x142901dd5` | yes | `symbolic` | `movabs rax, 0x8d291a5252ae7101` | no | no | — | — | — |
| `0x14048c4ab` | `0x1426b6441` | yes | `symbolic` | `movabs rax, 0x8d291a5252ae7101` | no | no | — | — | — |
| `0x14048cac2` | `0x141c646b8` | yes | `symbolic` | `movabs rax, 0xe0818f7f7df171e7` | no | no | — | — | — |
| `0x14048ce21` | `0x1422b20b2` | yes | `symbolic` | `movabs rax, 0xacd2a42d3521ba13` | no | no | — | — | — |
| `0x14048ce54` | `0x14148a6cc` | yes | `symbolic` | `movabs rax, 0xacd2a42d3521ba13` | no | no | — | — | — |
| `0x14048ce82` | `0x140f649ae` | yes | `symbolic` | `movabs rax, 0xacd2a42d3521ba13` | no | no | — | — | — |
| `0x14048cefb` | `0x14005fd9b` | yes | `symbolic` | `movabs rax, 0x72c237ab45713db1` | no | no | — | — | — |
| `0x14048d096` | `0x141d4d7a3` | yes | `symbolic` | `movabs rax, 0x20da572607127057` | no | no | — | — | — |
| `0x14048d20d` | `0x1402167aa` | yes | `symbolic` | `movabs rax, 0x6d619c75eaf2578a` | no | no | — | — | — |
| `0x14048d450` | `0x140194364` | yes | `symbolic` | `movabs rax, 0x789197d9a9c47939` | no | no | — | — | — |
| `0x14048d5e0` | `0x14016f4d3` | yes | `symbolic` | `movabs rax, 0x58a4fdfb2a99d9a6` | no | no | — | — | — |
| `0x14048d6b3` | `0x1418781c1` | yes | `symbolic` | `movabs rax, 0x9399359318cb415` | no | no | — | — | — |
| `0x14048d7f2` | `0x142b7ebee` | yes | `symbolic` | `movabs rax, 0x7f60dac33e7ca092` | no | no | — | — | — |
| `0x14048db06` | `0x141ffa1e2` | yes | `symbolic` | `movabs rax, 0xa99edd700a2540e0` | no | no | — | — | — |
| `0x14048db78` | `0x142935346` | yes | `symbolic` | `movabs rax, 0xa99edd700a2540e0` | no | no | — | — | — |
| `0x14048dc0f` | `0x1418e9cc0` | yes | `symbolic` | `movabs rax, 0x4bb3a64f86a4104f` | no | no | — | — | — |
| `0x14048dc79` | `0x1421a9929` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048dd6c` | `0x140014f40` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14048ddb3` | `0x14209731e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14048dedb` | `0x141d0aab0` | yes | `symbolic` | `movabs rax, 0x554e28e89e3f8535` | no | no | — | — | — |
| `0x14048df4a` | `0x1400d8ba4` | yes | `symbolic` | `cpuid ` | no | no | — | — | — |
| `0x14048e126` | `0x140073968` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048e186` | `0x14284ac44` | yes | `symbolic` | `movabs rax, 0xa201c164aa5f4af9` | no | no | — | — | — |
| `0x14048e338` | `0x141c97c16` | yes | `symbolic` | `movabs rax, 0x5fa51a4ebad2f0ad` | no | no | — | — | — |
| `0x14048e43f` | `0x1400737c0` | yes | `symbolic` | `movabs rax, 0xd6e675a651e407d9` | no | no | — | — | — |
| `0x14048e651` | `0x141e0b7b0` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14048e6a9` | `0x14147d236` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14048e722` | `0x141c2fac9` | yes | `symbolic` | `movabs rax, 0xdf355bf527a45d01` | no | no | — | — | — |
| `0x14048e88a` | `0x142793b16` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14048ea83` | `0x141127aaf` | yes | `symbolic` | `movabs rax, 0xff946de8a3f5948b` | no | no | — | — | — |
| `0x14048ec8c` | `0x14214f39c` | yes | `symbolic` | `movabs rax, 0x172535c9147a2eb3` | no | no | — | — | — |
| `0x14048ed00` | `0x142386f39` | yes | `symbolic` | `movabs rax, 0x1614e665c2ce48db` | no | no | — | — | — |
| `0x14048ed33` | `0x141e90fd8` | yes | `symbolic` | `movabs rax, 0x1614e665c2ce48db` | no | no | — | — | — |
| `0x14048eef1` | `0x14226878d` | yes | `symbolic` | `movabs rax, 0xac5b8ff8873a715d` | no | no | — | — | — |
| `0x14048f20d` | `0x14121045f` | yes | `symbolic` | `movabs rax, 0x67f4cd22b42153ea` | no | no | — | — | — |
| `0x14048f45e` | `0x1400af29d` | yes | `symbolic` | `movabs rax, 0x5f83bb29b269708f` | no | no | — | — | — |
| `0x14048f57c` | `0x142967033` | yes | `symbolic` | `movabs rax, 0xeb3a688b10412580` | no | no | — | — | — |
| `0x14048f663` | `0x140fbb2f8` | yes | `symbolic` | `movabs rax, 0x73092089048f0bf0` | no | no | — | — | — |
| `0x14048f74a` | `0x1413967c8` | yes | `symbolic` | `movabs rax, 0x7f2693b34f161871` | no | no | — | — | — |
| `0x14048f7e1` | `0x14137b5c9` | yes | `symbolic` | `movabs rax, 0xd4ef3bf1201fa836` | no | no | — | — | — |
| `0x14048f864` | `0x14014f8f8` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14048f9aa` | `0x1416dd3b3` | yes | `symbolic` | `movabs rax, 0x6c533f268a92fd4d` | no | no | — | — | — |
| `0x14048f9d8` | `0x14232862c` | yes | `symbolic` | `movabs rax, 0x6c533f268a92fd4d` | no | no | — | — | — |
| `0x14048fa06` | `0x1421a452f` | yes | `symbolic` | `movabs rax, 0x6c533f268a92fd4d` | no | no | — | — | — |
| `0x14048fb6a` | `0x140fbb1b5` | yes | `symbolic` | `movabs rax, 0x6c8cbf1e20ffebc` | no | no | — | — | — |
| `0x14048fc27` | `0x1401be9e9` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14048fd5f` | `0x14017436d` | yes | `symbolic` | `movabs rax, 0xf874cc5a86ae151d` | no | no | — | — | — |
| `0x14048fe14` | `0x1421926e8` | yes | `symbolic` | `movabs rax, 0xe361ae9b15034698` | no | no | — | — | — |
| `0x14048feba` | `0x14297f899` | yes | `symbolic` | `movabs rax, 0xbd03dc707750e075` | no | no | — | — | — |
| `0x14049017e` | `0x1400a1d82` | yes | `symbolic` | `movabs rax, 0x415e941dd3683309` | no | no | — | — | — |
| `0x14049048a` | `0x141e90cf4` | yes | `symbolic` | `movabs rax, 0x4fa695130e3ca8f4` | no | no | — | — | — |
| `0x14049067a` | `0x14020e284` | yes | `symbolic` | `movabs rax, 0x2a8496f8e980abaf` | no | no | — | — | — |
| `0x140490858` | `0x14299b77c` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140490a05` | `0x140134bb7` | yes | `symbolic` | `movabs rax, 0x77146034266ce9e2` | no | no | — | — | — |
| `0x140490c44` | `0x141ab7516` | yes | `mov_mem` | `mov eax, dword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14049113c` | `0x140222dcd` | yes | `symbolic` | `movabs rax, 0xcbc8aa634e7aba22` | no | no | — | — | — |
| `0x140491214` | `0x1400652b2` | yes | `symbolic` | `movabs rax, 0x5700b7a3fda6205d` | no | no | — | — | — |
| `0x1404913cd` | `0x1412c7948` | yes | `symbolic` | `movabs rax, 0x9376420d2ab8d497` | no | no | — | — | — |
| `0x14049152d` | `0x140037ac7` | yes | `symbolic` | `movabs rax, 0x57f2fd923b30713a` | no | no | — | — | — |
| `0x140491693` | `0x141b6fdb7` | yes | `symbolic` | `movabs rax, 0xf7254272c2f9cb9e` | no | no | — | — | — |
| `0x1404919b5` | `0x1425c7737` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140491a38` | `0x140247c48` | yes | `symbolic` | `movabs rax, 0xca17f8010b81a9b0` | no | no | — | — | — |
| `0x140491bd2` | `0x1429c9030` | yes | `symbolic` | `movabs rax, 0x62a6c8ad901a2853` | no | no | — | — | — |
| `0x140491ca7` | `0x142aa1fc6` | yes | `symbolic` | `movabs rax, 0x62e1291865fb705c` | no | no | — | — | — |
| `0x140491e38` | `0x1401974af` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140491f3f` | `0x14010a248` | yes | `symbolic` | `movabs rax, 0x884a9bef1d1964c3` | no | no | — | — | — |
| `0x140492675` | `0x141ef6fe7` | yes | `symbolic` | `movabs rax, 0x4fba82550063fdf5` | no | no | — | — | — |
| `0x14049271b` | `0x1429e88d8` | yes | `symbolic` | `movabs rax, 0xd62a2a429d1ee332` | no | no | — | — | — |
| `0x140492753` | `0x1401c07bb` | yes | `symbolic` | `movabs rax, 0xd62a2a429d1ee332` | no | no | — | — | — |
| `0x1404927c7` | `0x14288eb0c` | yes | `symbolic` | `movabs rax, 0x136a176b16633f3f` | no | no | — | — | — |
| `0x140492947` | `0x140143dce` | yes | `symbolic` | `movabs rax, 0x9d1ac98e8f4f7b9e` | no | no | — | — | — |
| `0x140492961` | `0x1429ed462` | yes | `symbolic` | `movabs rax, 0x9d1ac98e8f4f7b9e` | no | no | — | — | — |
| `0x140492a3b` | `0x14130d06c` | yes | `symbolic` | `movabs rax, 0x2240b38a30e793e5` | no | no | — | — | — |
| `0x140492c42` | `0x142485f36` | yes | `symbolic` | `movabs rax, 0x548dc77ebf3d2069` | no | no | — | — | — |
| `0x140492cb1` | `0x140f182a2` | yes | `symbolic` | `movabs rax, 0x1b8023250d031556` | no | no | — | — | — |
| `0x140492fcd` | `0x140247fcc` | yes | `symbolic` | `movabs rax, 0xdeb32ed46402b41` | no | no | — | — | — |
| `0x140492ffb` | `0x14141e2d9` | yes | `symbolic` | `movabs rax, 0xdeb32ed46402b41` | no | no | — | — | — |
| `0x14049313c` | `0x140192861` | yes | `symbolic` | `movabs rax, 0xa3dcd09342caecef` | no | no | — | — | — |
| `0x140493183` | `0x1401dfb33` | yes | `symbolic` | `movabs rax, 0xa3dcd09342caecef` | no | no | — | — | — |
| `0x140493304` | `0x1422d6208` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x140493620` | `0x142369fbf` | yes | `symbolic` | `movabs rax, 0xa48629783879c3a2` | no | no | — | — | — |
| `0x140493cfa` | `0x14196c16f` | yes | `symbolic` | `movabs rax, 0x1a4cad22ca3bd238` | no | no | — | — | — |
| `0x140493d41` | `0x142146d22` | yes | `symbolic` | `movabs rax, 0x1a4cad22ca3bd238` | no | no | — | — | — |
| `0x14049446a` | `0x142269a74` | yes | `symbolic` | `movabs rax, 0x33b7b613758ba364` | no | no | — | — | — |
| `0x140494b51` | `0x1401a3105` | yes | `symbolic` | `movabs rax, 0xf3c24a88fd10ec67` | no | no | — | — | — |
| `0x140494d5f` | `0x1401e1d91` | yes | `symbolic` | `movabs rax, 0xc7f6f8557d45c4fa` | no | no | — | — | — |
| `0x140494ed8` | `0x142a5cdaa` | yes | `symbolic` | `movabs rax, 0xc3082d7c0853e21f` | no | no | — | — | — |
| `0x140495055` | `0x142a63d3b` | yes | `symbolic` | `movabs rax, 0x436b47f74858c15` | no | no | — | — | — |
| `0x1404950ad` | `0x141ef9e70` | yes | `symbolic` | `movabs rax, 0x436b47f74858c15` | no | no | — | — | — |
| `0x1404951aa` | `0x1423fb144` | yes | `symbolic` | `movabs rax, 0x65f568f6ad2b3b74` | no | no | — | — | — |
| `0x14049535c` | `0x1429961d9` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049564e` | `0x141f7728b` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404956b8` | `0x142a7db48` | yes | `symbolic` | `movabs rax, 0x1d5565a32a66859a` | no | no | — | — | — |
| `0x1404957ea` | `0x1410091c8` | yes | `symbolic` | `movabs rax, 0xf649a0b9e522a5ab` | no | no | — | — | — |
| `0x14049590a` | `0x1421bac42` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140495942` | `0x140184c73` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049599d` | `0x142a81dc6` | yes | `symbolic` | `movabs rax, 0x7b548683ebac97ed` | no | no | — | — | — |
| `0x140495e2f` | `0x14007bfc6` | yes | `symbolic` | `movabs rax, 0x73f8d7600fef5e74` | no | no | — | — | — |
| `0x140495fb1` | `0x141a875b5` | yes | `symbolic` | `movabs rax, 0x1044880a653f27c5` | no | no | — | — | — |
| `0x140496372` | `0x14106ebad` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140496610` | `0x140213205` | yes | `symbolic` | `movabs rax, 0xf73030e8379f4cae` | no | no | — | — | — |
| `0x1404967cc` | `0x141d73a43` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140496877` | `0x141ce75b5` | yes | `symbolic` | `movabs rax, 0x231fa8b98f641307` | no | no | — | — | — |
| `0x1404969e1` | `0x14016c2b3` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x140496ba4` | `0x140fd560a` | yes | `symbolic` | `movabs rax, 0x76c2a810badb50b7` | no | no | — | — | — |
| `0x140496c13` | `0x14003b64a` | yes | `symbolic` | `movabs rax, 0xa9a3b37108b82a16` | no | no | — | — | — |
| `0x140496d09` | `0x14023e1d9` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140496d37` | `0x142450aae` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x140496da0` | `0x1400f2c90` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x1404970f3` | `0x141b6e00d` | yes | `symbolic` | `movabs rax, 0xc48e2d8aa5380ce6` | no | no | — | — | — |
| `0x140497227` | `0x140022672` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049735e` | `0x140013012` | yes | `symbolic` | `movabs rax, 0x2f0efed84e42f15e` | no | no | — | — | — |
| `0x140497569` | `0x1411ce925` | yes | `symbolic` | `movabs rax, 0xddf98906409d838a` | no | no | — | — | — |
| `0x1404976f9` | `0x1410d2f6c` | yes | `symbolic` | `movabs rax, 0x2191264eb5463969` | no | no | — | — | — |
| `0x140497b33` | `0x14017993b` | yes | `symbolic` | `movabs rax, 0x7057e396426a8abf` | no | no | — | — | — |
| `0x140497bfa` | `0x142316c31` | yes | `symbolic` | `movabs rax, 0x869c8940257fceb9` | no | no | — | — | — |
| `0x140497c78` | `0x1401d47bc` | yes | `symbolic` | `movabs rax, 0xfcf1d413b5099a9a` | no | no | — | — | — |
| `0x140497eba` | `0x142ae1af1` | yes | `symbolic` | `movabs rax, 0xd3047a8d9fc6a956` | no | no | — | — | — |
| `0x140498068` | `0x14017bd34` | yes | `symbolic` | `movabs rax, 0xa9a4fbeb857d2ddb` | no | no | — | — | — |
| `0x14049823f` | `0x1415876da` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404982ae` | `0x141b0bf05` | yes | `symbolic` | `movabs rax, 0xef8c12a2da57ae76` | no | no | — | — | — |
| `0x14049858d` | `0x142160bef` | yes | `symbolic` | `movabs rax, 0x4af23a970327235a` | no | no | — | — | — |
| `0x14049880d` | `0x142af8173` | yes | `symbolic` | `movabs rax, 0x452c5b43c043c95a` | no | no | — | — | — |
| `0x140498859` | `0x1400d2346` | yes | `symbolic` | `movabs rax, 0x452c5b43c043c95a` | no | no | — | — | — |
| `0x140498977` | `0x14265ae9d` | yes | `symbolic` | `movabs rax, 0x7333807803c22e6d` | no | no | — | — | — |
| `0x140498d30` | `0x14227997e` | yes | `symbolic` | `movabs rax, 0x61e346ab7d3e8412` | no | no | — | — | — |
| `0x140498dd6` | `0x141b5545c` | yes | `symbolic` | `movabs rax, 0x188ffd562504561` | no | no | — | — | — |
| `0x140498e18` | `0x141e2abc5` | yes | `symbolic` | `movabs rax, 0x188ffd562504561` | no | no | — | — | — |
| `0x140498fc2` | `0x141bb3d67` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x140498ff5` | `0x141312cd4` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x1404992e3` | `0x1423d0516` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x1404994d9` | `0x1400c16a3` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049954d` | `0x142b2cf08` | yes | `symbolic` | `movabs rax, 0xfd0c80a60751869` | no | no | — | — | — |
| `0x140499585` | `0x1418acf14` | yes | `symbolic` | `movabs rax, 0xfd0c80a60751869` | no | no | — | — | — |
| `0x1404996d6` | `0x140179c70` | yes | `symbolic` | `movabs rax, 0x3ba589bd2839e986` | no | no | — | — | — |
| `0x14049976e` | `0x142b446a1` | yes | `symbolic` | `movabs rax, 0xd09d904f18719d45` | no | no | — | — | — |
| `0x14049979c` | `0x140089533` | yes | `symbolic` | `movabs rax, 0xd09d904f18719d45` | no | no | — | — | — |
| `0x140499824` | `0x140165c5b` | yes | `symbolic` | `movabs rax, 0x1bff141ccd590416` | no | no | — | — | — |
| `0x140499acd` | `0x14001de4a` | yes | `symbolic` | `movabs rax, 0x6145700e069c7544` | no | no | — | — | — |
| `0x140499de3` | `0x1400636f2` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140499dfd` | `0x142b4d814` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140499e21` | `0x142b4dfa4` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x140499f12` | `0x141f8fb70` | yes | `symbolic` | `movabs rax, 0x52728893031fa695` | no | no | — | — | — |
| `0x140499fab` | `0x142b504ae` | yes | `symbolic` | `movabs rax, 0x397d46e711bf53fb` | no | no | — | — | — |
| `0x14049a03d` | `0x141d107e0` | yes | `symbolic` | `movabs rax, 0xa31683e9f1da24d6` | no | no | — | — | — |
| `0x14049a1ea` | `0x14155fed4` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14049a21d` | `0x1401dfb88` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14049a270` | `0x1400b54df` | yes | `symbolic` | `mov rax, cr8` | no | no | — | — | — |
| `0x14049a44a` | `0x142b5be1a` | yes | `symbolic` | `movabs rax, 0x2adc9083720845de` | no | no | — | — | — |
| `0x14049a502` | `0x14174471c` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14049a576` | `0x14248607f` | yes | `symbolic` | `movabs rax, 0xc4c1628a1e2c22bf` | no | no | — | — | — |
| `0x14049a5d1` | `0x142b5e8b3` | yes | `symbolic` | `movabs rax, 0xdbccada8b25c88d9` | no | no | — | — | — |
| `0x14049a5ff` | `0x14013f84b` | yes | `symbolic` | `movabs rax, 0xdbccada8b25c88d9` | no | no | — | — | — |
| `0x14049aa44` | `0x1401407b7` | yes | `symbolic` | `movabs rax, 0x18308f2f096dcb0a` | no | no | — | — | — |
| `0x14049aac7` | `0x140193f6b` | yes | `symbolic` | `movabs rax, 0xdac001f436445124` | no | no | — | — | — |
| `0x14049ab36` | `0x14296a67c` | yes | `symbolic` | `movabs rax, 0x752e8ef58808e452` | no | no | — | — | — |
| `0x14049abbe` | `0x1425b289a` | yes | `symbolic` | `movabs rax, 0xc41a2c8a524b34a5` | no | no | — | — | — |
| `0x14049ae7e` | `0x142be823a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xe8]` | no | no | — | — | — |
| `0x14049b2f5` | `0x142b7801a` | yes | `symbolic` | `movabs rax, 0x7b9fca722fb9cbd1` | no | no | — | — | — |
| `0x14049b328` | `0x1416d46c8` | yes | `symbolic` | `movabs rax, 0x7b9fca722fb9cbd1` | no | no | — | — | — |
| `0x14049b3e7` | `0x14162829d` | yes | `symbolic` | `movabs rax, 0xe39ca3225a2b857c` | no | no | — | — | — |
| `0x14049b456` | `0x140145e8f` | yes | `symbolic` | `movabs rax, 0x630a51e1c544e4ae` | no | no | — | — | — |
| `0x14049b5b1` | `0x141443cbf` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14049b9d4` | `0x1424f5a87` | yes | `symbolic` | `movabs rax, 0x4c1358565276c231` | no | no | — | — | — |
| `0x14049bc79` | `0x14271dc3e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049be35` | `0x1400c2045` | yes | `symbolic` | `movabs rax, 0x635723af54f20e10` | no | no | — | — | — |
| `0x14049bedf` | `0x14017169e` | yes | `symbolic` | `movabs rax, 0xfe3eaf9ec6536abf` | no | no | — | — | — |
| `0x14049bf89` | `0x14006dbde` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14049c256` | `0x140233008` | yes | `symbolic` | `movabs rax, 0x2c25586e2f5479da` | no | no | — | — | — |
| `0x14049c30b` | `0x1400b888a` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049c3b4` | `0x140012f32` | yes | `symbolic` | `xchg dword ptr [rbx], eax` | no | no | — | — | — |
| `0x14049ccb7` | `0x1426b51be` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14049ccdb` | `0x142ba962d` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14049cf4e` | `0x1428b48c4` | yes | `symbolic` | `movabs rax, 0x666b7231db5248dd` | no | no | — | — | — |
| `0x14049d306` | `0x1411300cc` | yes | `symbolic` | `movabs rax, 0x7f1888cae40cf767` | no | no | — | — | — |
| `0x14049d3c7` | `0x141798444` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14049d409` | `0x14295c35e` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x190]` | no | no | — | — | — |
| `0x14049d509` | `0x14016fc69` | yes | `symbolic` | `movabs rax, 0xd4eb5fd394835ad5` | no | no | — | — | — |
| `0x14049d5b9` | `0x14221fe25` | yes | `symbolic` | `movabs rax, 0x7110b59d4f7d6c5f` | no | no | — | — | — |
| `0x14049d757` | `0x142bbd334` | yes | `symbolic` | `movabs rax, 0x9d373781da3cb6ce` | no | no | — | — | — |
| `0x14049d78f` | `0x1410ccbde` | yes | `symbolic` | `movabs rax, 0x9d373781da3cb6ce` | no | no | — | — | — |
| `0x14049d970` | `0x14016e9c0` | yes | `symbolic` | `movabs rax, 0x1e62087561ac0055` | no | no | — | — | — |
| `0x14049d9a8` | `0x1402476c4` | yes | `symbolic` | `movabs rax, 0x1e62087561ac0055` | no | no | — | — | — |
| `0x14049dc09` | `0x1400c625e` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049dd53` | `0x1401aca9e` | yes | `symbolic` | `movabs rax, 0x80a312b538ec86a2` | no | no | — | — | — |
| `0x14049ddf9` | `0x142bd110a` | yes | `symbolic` | `movabs rax, 0x5b565f3dc055c148` | no | no | — | — | — |
| `0x14049df67` | `0x140061b49` | yes | `symbolic` | `movabs rax, 0x1163e44fd9bd07c0` | no | no | — | — | — |
| `0x14049dfc7` | `0x1421d22d1` | yes | `symbolic` | `movabs rax, 0xd0eee365ca12a9ad` | no | no | — | — | — |
| `0x14049e439` | `0x142be6f6c` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0xf0]` | no | no | — | — | — |
| `0x14049e47b` | `0x142be6fd8` | yes | `symbolic` | `movabs rax, 0x3a2670a762636a37` | no | no | — | — | — |
| `0x14049e57a` | `0x140066062` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14049e7fc` | `0x14023c518` | yes | `mov_mem` | `mov eax, dword ptr [rax]` | no | no | — | — | — |
| `0x14049ea4e` | `0x142654d98` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049ec72` | `0x141087adb` | yes | `symbolic` | `lock cmpxchg16b xmmword ptr [rsi]` | no | no | — | — | — |
| `0x14049ee2e` | `0x1418f8b89` | yes | `symbolic` | `movabs rax, 0xb94e4f61b20dabcb` | no | no | — | — | — |
| `0x14049ee98` | `0x141712060` | yes | `symbolic` | `movabs rax, 0xe810ba4d828fd908` | no | no | — | — | — |
| `0x14049ef05` | `0x142c0ff7d` | yes | `symbolic` | `movabs rax, 0xe810ba4d828fd908` | no | no | — | — | — |
| `0x14049ef88` | `0x140226b65` | yes | `symbolic` | `movabs rax, 0xafeb24bd22f5544f` | no | no | — | — | — |
| `0x14049f1e0` | `0x1429251f3` | yes | `symbolic` | `movabs rax, 0x799b39298d909906` | no | no | — | — | — |
| `0x14049f2d8` | `0x1424618bb` | yes | `symbolic` | `movabs rax, 0xa8fa7385ae13aba4` | no | no | — | — | — |
| `0x14049f383` | `0x140f4a904` | yes | `symbolic` | `movabs rax, 0x4f3fe65d0eab7ea4` | no | no | — | — | — |
| `0x14049f4dd` | `0x142c1ba40` | yes | `mov_mem` | `mov rax, qword ptr [rax]` | no | no | — | — | — |
| `0x14049f610` | `0x141df02c2` | yes | `symbolic` | `movabs rax, 0xf02e9b0eb1826cb4` | no | no | — | — | — |
| `0x14049faae` | `0x142a57eca` | yes | `symbolic` | `movabs rax, 0xbb986060661207b4` | no | no | — | — | — |
| `0x14049fb7c` | `0x1400f2f5a` | yes | `mov_mem` | `mov rax, qword ptr [r12 + 0x198]` | no | no | — | — | — |
| `0x14049fbe6` | `0x142326e5f` | yes | `symbolic` | `movabs rax, 0x2a9548ea29186216` | no | no | — | — | — |

## Methodology

1. Load `EasyAntiCheat_EOS.sys` (AMD64, ImageBase 0x140000000).
2. Scan every executable section for `E8 rel32` whose rel32 resolves to the alt dispatcher VA 0x14038d2b0, and for `FF 15 rel32` whose pointed-to pointer equals the dispatcher VA.
3. For each call site, Capstone-disassemble the 0x100 bytes ending at the call site. Try up to 16 start-alignment shifts; keep the longest disasm run whose last instruction ends exactly at the call site.
4. Walk that run forward and record the LATEST instruction that writes RAX (via Capstone `regs_access()`). Classify by form: `imm64` (movabs rax, imm), `imm32` (`mov eax, imm32`), `lea_rip` (RIP-relative LEA), `mov_rip_mem` (RIP-relative memory load), `pop`, `xor_zero`, `symbolic` (reg-to-reg / arithmetic), or `live_on_entry` (no RAX write in window).
5. Resolve the ground-truth first handler VA via the universal post-call pattern `48 83 e4 f0 48 83 ec 08 e9 rel32` — the JMP target.
6. Cross-check every first-handler VA against: the primary-pool key set (`primary_handler_full_keys.json`, 9,064 entries), the primary-template signature `49 8b 04 24`, and the VMP-LONG classified handler list.
7. If the first handler starts with the primary template, extract the three `movabs imm64` constants in body prefix as its local (K1,K2,K3).
