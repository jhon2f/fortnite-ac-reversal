# Driver — Stage 63: dyn-resolved API slot clustering by .rdata table base

Stage 43 recovered **1,902 unique .rdata QWORD slots** used by **882 fmix64 API-wrapper** functions.  The Stage 43 verdict was 'each slot is used by exactly one wrapper' — implying 1,902 scattered single-API slots.

Stage 63 re-examines the raw .rdata-address distribution.  If the 1,902 slots are packed into a small number of contiguous .rdata regions, those regions are **master dispatch tables** and each slot is an ENTRY of a larger table, not an independent pointer-slot.

## 1. Slot inventory

- `.rdata` section:   `0x14027d000` .. `0x140326a00` (size `0xa9a00`)
- Unique .rdata slots (slot_calls ∩ .rdata): **1894**
- Enclosing API-wrapper fns (ever call via any .rdata slot): **782**
- Slot VA range:  `0x1403137f8` .. `0x14031b978`
- Slot span:  `0x8180`  (33152 bytes = 4144 qwords)

## 2. Contiguous .rdata clusters (= candidate master dispatch tables)

Clustering threshold: any two slot VAs with gap `<= 0x100` bytes are considered the same table.

| rank | table range | span | #slots | #wrappers | #call-sites | density (slots/qword-span) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | `0x1403137f8` .. `0x140318220` | `0x4a30` | 1758 | 740 | 2995 | 0.741 |
| 2 | `0x140318480` .. `0x140318b00` | `0x688` | 124 | 42 | 186 | 0.593 |
| 3 | `0x14031a3b0` .. `0x14031a428` | `0x80` | 2 | 2 | 2 | 0.125 |
| 4 | `0x14031b3c0` .. `0x14031b480` | `0xc8` | 2 | 2 | 2 | 0.080 |
| 5 | `0x1403192b8` .. `0x1403192b8` | `0x8` | 1 | 1 | 1 | 1.000 |
| 6 | `0x140319800` .. `0x140319800` | `0x8` | 1 | 1 | 1 | 1.000 |
| 7 | `0x1403199d8` .. `0x1403199d8` | `0x8` | 1 | 1 | 1 | 1.000 |
| 8 | `0x140319c60` .. `0x140319c60` | `0x8` | 1 | 1 | 1 | 1.000 |
| 9 | `0x14031a098` .. `0x14031a098` | `0x8` | 1 | 1 | 1 | 1.000 |
| 10 | `0x14031a8b0` .. `0x14031a8b0` | `0x8` | 1 | 1 | 1 | 1.000 |
| 11 | `0x14031b7f0` .. `0x14031b7f0` | `0x8` | 1 | 1 | 1 | 1.000 |
| 12 | `0x14031b978` .. `0x14031b978` | `0x8` | 1 | 1 | 1 | 1.000 |

## 3. Per-master-table contents (first 32 qwords from .rdata)

### Table #1 — `0x1403137f8` (span `0x4a30`, 1758 slots, 740 wrappers)

- sample member slots (first 8):
    * `0x1403137f8`  (wrappers: 0x14000aa94)
    * `0x140313800`  (wrappers: 0x14000b5aa)
    * `0x140313808`  (wrappers: 0x14000b67c)
    * `0x140313820`  (wrappers: 0x14000f24c)
    * `0x140313828`  (wrappers: 0x14000f314)
    * `0x140313830`  (wrappers: 0x14000f5d0)
    * `0x140313838`  (wrappers: 0x14000f698)
    * `0x140313840`  (wrappers: 0x14000f9c6)

- first 32 qwords of table region (raw .rdata values):

```
  0x1403137f8 *  = 9d425dc3f997a9af   
  0x140313800 *  = 540a93c084094a9a   
  0x140313808 *  = c255d0635949f668   
  0x140313810    = 1ee010400d7a141a   
  0x140313818    = 823c44ac0f3acc49   
  0x140313820 *  = 17fe7b5cd5e2e6a8   
  0x140313828 *  = 19cc12a159c5fd71   
  0x140313830 *  = b867c708a0ed8e38   
  0x140313838 *  = c25f5d21f5c07b0c   
  0x140313840 *  = e27f2ce79ca35bfb   
  0x140313848 *  = d63f1d3d9a4767c0   
  0x140313850 *  = fba8265cb757da8c   
  0x140313858 *  = 82d64af29ae07098   
  0x140313860 *  = b3e274fc5c9ac365   
  0x140313868 *  = 4019a0b45d3e8655   
  0x140313870 *  = 9fca60b5ea9513df   
  0x140313878 *  = aedc2df39871e26f   
  0x140313880    = e8a403385f26c6db   
  0x140313888 *  = fee83dfd9bb34f64   
  0x140313890 *  = feb51267c87231df   
  0x140313898 *  = ae16c8fe30793108   
  0x1403138a0 *  = ef29dd6cbddc0678   
  0x1403138a8 *  = 900d979bcce0e8ab   
  0x1403138b0 *  = c23adf5e497775e0   
  0x1403138b8 *  = e84a0e0b6b75e44f   
  0x1403138c0 *  = e5c864f92812c288   
  0x1403138c8 *  = 0c6da91471a63244   
  0x1403138d0 *  = 911bd88273eee9ca   
  0x1403138d8 *  = a984b3817a0619d8   
  0x1403138e0 *  = 9cb8d66fb0bfdd19   
  0x1403138e8 *  = 0b8a926d97eae8ba   
  0x1403138f0 *  = 37e9d5fe84990856   
```
  (*  = slot VA is in Stage 43's 1,902-slot set)

### Table #2 — `0x140318480` (span `0x688`, 124 slots, 42 wrappers)

- sample member slots (first 8):
    * `0x140318480`  (wrappers: 0x14022e4c0)
    * `0x140318488`  (wrappers: 0x14022e4c0)
    * `0x140318490`  (wrappers: 0x14022e4c0)
    * `0x140318498`  (wrappers: 0x14022e4c0)
    * `0x1403184a0`  (wrappers: 0x14022e4c0)
    * `0x1403184a8`  (wrappers: 0x14022e4c0)
    * `0x1403184b0`  (wrappers: 0x14022e4c0)
    * `0x1403184b8`  (wrappers: 0x14022e4c0)

- first 32 qwords of table region (raw .rdata values):

```
  0x140318480 *  = 1d41a27113fe3f22   
  0x140318488 *  = 00f698fcfe7a0542   
  0x140318490 *  = e4d6bdbb40616c45   
  0x140318498 *  = 67e66d41423af10d   
  0x1403184a0 *  = e016b6b1651f2368   
  0x1403184a8 *  = 32e74c064609688e   
  0x1403184b0 *  = 15fecb4854aa4ba2   
  0x1403184b8 *  = fb0511c2ed668fca   
  0x1403184c0 *  = 57d9569498bb5680   
  0x1403184c8 *  = d6b7215d8582d154   
  0x1403184d0 *  = faab412388ab722a   
  0x1403184d8 *  = 21b6caab0cd6b985   
  0x1403184e0 *  = 3f38424a2a749f1d   
  0x1403184e8 *  = da37c7f617830f3c   
  0x1403184f0 *  = 49d3443d0bdbc990   
  0x1403184f8 *  = 31091e9e852fa0d7   
  0x140318500 *  = 94095e3e4fa2f4bc   
  0x140318508 *  = 235fe2756396ba9b   
  0x140318510 *  = 3a4ac3484150ea1f   
  0x140318518 *  = 9210041f28ae9926   
  0x140318520 *  = 08d9069561980630   
  0x140318528 *  = 355cbf448adeaf21   
  0x140318530 *  = 9cab96b615740ed2   
  0x140318538 *  = 69f0fb53c9c5fab6   
  0x140318540 *  = 10b1b235a29d6d6c   
  0x140318548 *  = 1255c43812eac2b6   
  0x140318550 *  = 4c2b0cb0171bedb7   
  0x140318558 *  = 575a6618947e648a   
  0x140318560 *  = 720163038090c9e2   
  0x140318568 *  = 550707245d9f6858   
  0x140318570 *  = 7964cdb555be2760   
  0x140318578 *  = 498abea50f0cf9b5   
```
  (*  = slot VA is in Stage 43's 1,902-slot set)

### Table #3 — `0x14031a3b0` (span `0x80`, 2 slots, 2 wrappers)

- sample member slots (first 8):
    * `0x14031a3b0`  (wrappers: 0x1400ea023)
    * `0x14031a428`  (wrappers: 0x1400eae4f)

- first 32 qwords of table region (raw .rdata values):

```
  0x14031a3b0 *  = 9d1f007c80470440   
  0x14031a3b8    = 28c6a13a1f1c2ad0   
  0x14031a3c0    = 0d1df9da65af5120   
  0x14031a3c8    = 69e58dd19116d328   
  0x14031a3d0    = cfef98f200ec3c4c   
  0x14031a3d8    = a8b4e67fe962e498   
  0x14031a3e0    = d580b0072bc19308   
  0x14031a3e8    = e3f1cd3db7d1185c   
  0x14031a3f0    = b27366f6ea77ea30   
  0x14031a3f8    = 599d841083b53f88   
  0x14031a400    = 4edb1fcde05000d8   
  0x14031a408    = 56fa52fe024db160   
  0x14031a410    = 8eecde9438990dc2   
  0x14031a418    = 0fdad1466ea5744c   
  0x14031a420    = 0f1e3e21fc5ef1d0   
  0x14031a428 *  = d940db39e8fc4a04   
  0x14031a430    = 1ff07cf128061504   
  0x14031a438    = 431bbc3d78e70a31   
  0x14031a440    = 5d64c58c4be6b8cd   
  0x14031a448    = 1025cfe86b17d5cf   
  0x14031a450    = b40cf86cdc1ca6f5   
  0x14031a458    = e1f18edbb523cd6b   
  0x14031a460    = e95f8f4c26a5155b   
  0x14031a468    = 52e89a2a0d50f3ff   
  0x14031a470    = 80453d1259fe0556   
  0x14031a478    = 136bb1bc820283e4   
  0x14031a480    = d642520a13773262   
  0x14031a488    = eb94b736ef923e64   
  0x14031a490    = 164a6bf6616f87d2   
  0x14031a498    = 3a8da86efc47cd46   
  0x14031a4a0    = 5fdbe46e2656533f   
  0x14031a4a8    = 06706fd9f5f84ac8   
```
  (*  = slot VA is in Stage 43's 1,902-slot set)

### Table #4 — `0x14031b3c0` (span `0xc8`, 2 slots, 2 wrappers)

- sample member slots (first 8):
    * `0x14031b3c0`  (wrappers: 0x1401b82f1)
    * `0x14031b480`  (wrappers: 0x1401b9172)

- first 32 qwords of table region (raw .rdata values):

```
  0x14031b3c0 *  = 9d987fcec40c6ff8   
  0x14031b3c8    = 1e4385480a807740   
  0x14031b3d0    = d7fdc1f93fd261bf   
  0x14031b3d8    = 48a697e981125db2   
  0x14031b3e0    = d8d42a05c21dab54   
  0x14031b3e8    = c6ffe0103e06e414   
  0x14031b3f0    = d1cf9d6cf2cc3c09   
  0x14031b3f8    = ee68b55838c45b21   
  0x14031b400    = 90f6549cf9afe0e5   
  0x14031b408    = d85248b731dd4984   
  0x14031b410    = 45c2fb7ec6b7782b   
  0x14031b418    = eb5f7a4d8ce47358   
  0x14031b420    = 75fce6d928849d50   
  0x14031b428    = 654531b32c41dd79   
  0x14031b430    = 6903ff7e49639157   
  0x14031b438    = b7c935110c97d433   
  0x14031b440    = 4342817f64ebadb0   
  0x14031b448    = 8cd2b03b4cb7f808   
  0x14031b450    = f93859f838b484b0   
  0x14031b458    = 167e8bcab88351c3   
  0x14031b460    = 9be8f5c6a65e2541   
  0x14031b468    = 79759c712d557312   
  0x14031b470    = d1728cb4e110ec26   
  0x14031b478    = 25dc82616b7a6698   
  0x14031b480 *  = 7ee0967fc5b7cb20   
  0x14031b488    = a792f5621d49e362   
  0x14031b490    = a007ef905a675f6c   
  0x14031b498    = ce46c7bae58837b4   
  0x14031b4a0    = 5e21eea862aa189a   
  0x14031b4a8    = 0827be994ce86eab   
  0x14031b4b0    = 44a45a70aa0fe510   
  0x14031b4b8    = e97bd189fec9e24e   
```
  (*  = slot VA is in Stage 43's 1,902-slot set)

### Table #5 — `0x1403192b8` (span `0x8`, 1 slots, 1 wrappers)

- sample member slots (first 8):
    * `0x1403192b8`  (wrappers: 0x14003b1ce)

- first 32 qwords of table region (raw .rdata values):

```
  0x1403192b8 *  = 87989242a958959f   
  0x1403192c0    = 2f86daf7060b3de4   
  0x1403192c8    = 1a43364af764eaf0   
  0x1403192d0    = dc0e409eb4c384b8   
  0x1403192d8    = 422324cb77c0b628   
  0x1403192e0    = 21f0221ecf328808   
  0x1403192e8    = d550950be814f870   
  0x1403192f0    = 12b239b1c695a940   
  0x1403192f8    = 7ebfa23e4aa19ba0   
  0x140319300    = acb1fa73e24dd4ef   
  0x140319308    = ba71b33c8ccff030   
  0x140319310    = 4f208481dec18385   
  0x140319318    = ea8ba50432b5c85c   
  0x140319320    = 578dbaac59c473e0   
  0x140319328    = baff2b14eb85fa11   
  0x140319330    = c7cea0b2a3dea50b   
  0x140319338    = f37a48d87820a3b7   
  0x140319340    = ba4da5f60ac32a76   
  0x140319348    = 42c80a2adc31b274   
  0x140319350    = d91ecbdddc5756ce   
  0x140319358    = 522954d2cfd05458   
  0x140319360    = a36f0c4080bb8990   
  0x140319368    = 71b67ec7fd2388a8   
  0x140319370    = 22dacac0916ff058   
  0x140319378    = de16fffb62277e40   
  0x140319380    = 37e0437b7dbd2270   
  0x140319388    = 103b9ac8b25bd210   
  0x140319390    = f6ee8e5e311daa68   
  0x140319398    = 95e3f6ffb60ff7b0   
  0x1403193a0    = 940d871f3343f330   
  0x1403193a8    = 46480baa471d68f8   
  0x1403193b0    = 782ab5c8afa5e558   
```
  (*  = slot VA is in Stage 43's 1,902-slot set)

## 4. Honest verdict

- Total unique .rdata slots: **1894**
- Contiguous .rdata clusters (gap `<= 0x100`): **12**
- Clusters with >=10 slots (big enough to be called 'master tables'): **2**
- Biggest cluster: `0x1403137f8` .. `0x140318220`, holds **1758** slots (**92.8% of all 1,902 slots**), covers **740** wrappers.

**Verdict:** the 1,902 slots cluster into 2 master dispatch table(s).  The architecture is NOT '1,902 scattered independent slots' — it is a small number of large dense dispatch tables with 1,902 ENTRIES across them.

## 5. Top single `.rdata` sources by wrapper count

(Each slot_va considered in isolation; wrapper_count = how many distinct enclosing wrappers call via that slot.)

| rank | slot_va | #wrappers | #call-sites |
|---:|---|---:|---:|
| 1 | `0x1403137f8` | 1 | 3 |
| 2 | `0x140313800` | 1 | 2 |
| 3 | `0x140313808` | 1 | 1 |
| 4 | `0x140313820` | 1 | 2 |
| 5 | `0x140313828` | 1 | 1 |
| 6 | `0x140313830` | 1 | 2 |
| 7 | `0x140313838` | 1 | 1 |
| 8 | `0x140313840` | 1 | 1 |
| 9 | `0x140313848` | 1 | 1 |
| 10 | `0x140313850` | 1 | 1 |
| 11 | `0x140313858` | 1 | 2 |
| 12 | `0x140313860` | 1 | 1 |
| 13 | `0x140313868` | 1 | 1 |
| 14 | `0x140313870` | 1 | 1 |
| 15 | `0x140313878` | 1 | 2 |
| 16 | `0x140313888` | 1 | 1 |
| 17 | `0x140313890` | 1 | 4 |
| 18 | `0x140313898` | 1 | 2 |
| 19 | `0x1403138a0` | 1 | 1 |
| 20 | `0x1403138a8` | 1 | 2 |

### Wrappers-per-slot histogram

| wrappers-per-slot | #slots |
|---:|---:|
| 1 | 1894 |
