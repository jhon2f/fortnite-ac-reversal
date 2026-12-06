# EAC — ALL 14845 chains labeled with specific ANTI-CHEAT PURPOSE

Byte-verified via execution-profile + instruction-mix inference.

## Purpose distribution across all 14,845 primary VMENTER chains

| Purpose | Count | % | Interpretation |
|---|---|---|---|
| MEM_HASH_SCAN | 14824 | 99.86% | Hash computation combined with external memory reads. Signature of code-integrit... |
| CHECK_LOGIC | 14 | 0.09% | Comparison-heavy chain. Signature of policy enforcement: evaluates whether obser... |
| HASH_CHECK | 5 | 0.03% | Mid-sized hash function with few memory touches. Likely a per-item hash step in ... |
| POINTER_WALK | 1 | 0.01% | Chain touches external memory via multiple dereferences. Likely traverses a data... |
| STATE_TRANSITION | 1 | 0.01% | Arithmetic-dominated chain without hash signature. Likely a state-update functio... |

## Full description per purpose class

### `MEM_HASH_SCAN` (14824 chains)

Hash computation combined with external memory reads. Signature of code-integrity scanner: reads bytes from target addresses and hashes them.

### `CHECK_LOGIC` (14 chains)

Comparison-heavy chain. Signature of policy enforcement: evaluates whether observed state matches expected invariants.

### `POINTER_WALK` (1 chains)

Chain touches external memory via multiple dereferences. Likely traverses a data structure (linked list, hash table bucket).

### `HASH_CHECK` (5 chains)

Mid-sized hash function with few memory touches. Likely a per-item hash step in a scan loop.

### `STATE_TRANSITION` (1 chains)

Arithmetic-dominated chain without hash signature. Likely a state-update function (counter advance, FSM step, or challenge derivation).


## Per-binary purpose distribution

| Binary | CHECK_LOGIC | HASH_CHECK | MEM_HASH_SCAN | POINTER_WALK | STATE_TRANSITION |
|---|---|---|---|---|---|
| driver | 9 | 1 | 9179 | 1 | 1 |
| bdll | 5 | 4 | 5016 | 0 | 0 |
| adll | 0 | 0 | 629 | 0 | 0 |

## Per-chain purpose labels (first 300)

| Binary | VMENTER | Insns | Purpose |
|---|---|---|---|
| driver | `0x14038d288` | 940 | **MEM_HASH_SCAN** |
| driver | `0x14038d5d0` | 907 | **MEM_HASH_SCAN** |
| driver | `0x14038d616` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038d741` | 926 | **MEM_HASH_SCAN** |
| driver | `0x14038d787` | 1380 | **MEM_HASH_SCAN** |
| driver | `0x14038d80a` | 1053 | **MEM_HASH_SCAN** |
| driver | `0x14038d918` | 1937 | **MEM_HASH_SCAN** |
| driver | `0x14038d940` | 1616 | **MEM_HASH_SCAN** |
| driver | `0x14038da49` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038da9e` | 1302 | **MEM_HASH_SCAN** |
| driver | `0x14038dada` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038db16` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038db57` | 1233 | **MEM_HASH_SCAN** |
| driver | `0x14038dbf6` | 974 | **MEM_HASH_SCAN** |
| driver | `0x14038dc32` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038dcec` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038dd37` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038ddb8` | 500 | **MEM_HASH_SCAN** |
| driver | `0x14038de22` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038de5e` | 1158 | **MEM_HASH_SCAN** |
| driver | `0x14038de9a` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038df4b` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038dfca` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e03e` | 1331 | **MEM_HASH_SCAN** |
| driver | `0x14038e089` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e0ca` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e153` | 1665 | **MEM_HASH_SCAN** |
| driver | `0x14038e19e` | 1671 | **MEM_HASH_SCAN** |
| driver | `0x14038e1e4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e220` | 1213 | **MEM_HASH_SCAN** |
| driver | `0x14038e299` | 1722 | **MEM_HASH_SCAN** |
| driver | `0x14038e312` | 657 | **MEM_HASH_SCAN** |
| driver | `0x14038e395` | 689 | **MEM_HASH_SCAN** |
| driver | `0x14038e445` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e4a4` | 1436 | **MEM_HASH_SCAN** |
| driver | `0x14038e4e0` | 1053 | **MEM_HASH_SCAN** |
| driver | `0x14038e530` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e5a4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e5cc` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e704` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e74a` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038e7b7` | 1011 | **MEM_HASH_SCAN** |
| driver | `0x14038e82d` | 1610 | **MEM_HASH_SCAN** |
| driver | `0x14038e869` | 796 | **MEM_HASH_SCAN** |
| driver | `0x14038eaaf` | 1128 | **MEM_HASH_SCAN** |
| driver | `0x14038eaf5` | 1019 | **MEM_HASH_SCAN** |
| driver | `0x14038eb53` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038eb94` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038ebd0` | 762 | **MEM_HASH_SCAN** |
| driver | `0x14038ec69` | 1099 | **MEM_HASH_SCAN** |
| driver | `0x14038eeb9` | 825 | **MEM_HASH_SCAN** |
| driver | `0x14038ef31` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f025` | 1021 | **MEM_HASH_SCAN** |
| driver | `0x14038f0a7` | 1136 | **MEM_HASH_SCAN** |
| driver | `0x14038f0e8` | 1300 | **MEM_HASH_SCAN** |
| driver | `0x14038f1e6` | 1597 | **MEM_HASH_SCAN** |
| driver | `0x14038f332` | 625 | **MEM_HASH_SCAN** |
| driver | `0x14038f3b4` | 956 | **MEM_HASH_SCAN** |
| driver | `0x14038f3f0` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f422` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f45e` | 1708 | **MEM_HASH_SCAN** |
| driver | `0x14038f50e` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f54f` | 1155 | **MEM_HASH_SCAN** |
| driver | `0x14038f595` | 1083 | **MEM_HASH_SCAN** |
| driver | `0x14038f65b` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f6d9` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f7ac` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f7ed` | 1193 | **MEM_HASH_SCAN** |
| driver | `0x14038f857` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f8bb` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038f8fc` | 963 | **MEM_HASH_SCAN** |
| driver | `0x14038f9a1` | 848 | **MEM_HASH_SCAN** |
| driver | `0x14038f9dd` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038fa19` | 877 | **MEM_HASH_SCAN** |
| driver | `0x14038fa55` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038fa96` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038fad2` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038fb13` | 989 | **MEM_HASH_SCAN** |
| driver | `0x14038fb8a` | 518 | **MEM_HASH_SCAN** |
| driver | `0x14038fbc6` | 1048 | **MEM_HASH_SCAN** |
| driver | `0x14038fcf8` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038fda4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038fdf1` | 1509 | **MEM_HASH_SCAN** |
| driver | `0x14038fe41` | 1641 | **MEM_HASH_SCAN** |
| driver | `0x14038fe7d` | 1687 | **MEM_HASH_SCAN** |
| driver | `0x14038ff04` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14038ffbd` | 922 | **MEM_HASH_SCAN** |
| driver | `0x14038fff9` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039003a` | 1047 | **MEM_HASH_SCAN** |
| driver | `0x140390076` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403900f8` | 1470 | **MEM_HASH_SCAN** |
| driver | `0x14039014a` | 1202 | **MEM_HASH_SCAN** |
| driver | `0x140390195` | 1836 | **MEM_HASH_SCAN** |
| driver | `0x140390249` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390285` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039043c` | 1458 | **MEM_HASH_SCAN** |
| driver | `0x140390482` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390507` | 301 | **CHECK_LOGIC** |
| driver | `0x140390600` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390641` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039067d` | 1406 | **MEM_HASH_SCAN** |
| driver | `0x140390737` | 905 | **MEM_HASH_SCAN** |
| driver | `0x1403907a2` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403907e8` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390883` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390900` | 980 | **MEM_HASH_SCAN** |
| driver | `0x140390946` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390982` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403909be` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403909ff` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390a54` | 872 | **MEM_HASH_SCAN** |
| driver | `0x140390add` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390b37` | 1060 | **MEM_HASH_SCAN** |
| driver | `0x140390cd8` | 1877 | **MEM_HASH_SCAN** |
| driver | `0x140390d63` | 928 | **MEM_HASH_SCAN** |
| driver | `0x140390d9f` | 982 | **MEM_HASH_SCAN** |
| driver | `0x140390de0` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140390e5d` | 1409 | **MEM_HASH_SCAN** |
| driver | `0x140390ea3` | 927 | **MEM_HASH_SCAN** |
| driver | `0x140390ef3` | 1417 | **MEM_HASH_SCAN** |
| driver | `0x140390f34` | 1153 | **MEM_HASH_SCAN** |
| driver | `0x140390fbd` | 1941 | **MEM_HASH_SCAN** |
| driver | `0x1403910a5` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403910e1` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391145` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403911c1` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039128f` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039130e` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391359` | 800 | **MEM_HASH_SCAN** |
| driver | `0x1403913db` | 1078 | **MEM_HASH_SCAN** |
| driver | `0x14039142d` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391483` | 1990 | **MEM_HASH_SCAN** |
| driver | `0x1403915e0` | 1352 | **MEM_HASH_SCAN** |
| driver | `0x14039161c` | 1966 | **MEM_HASH_SCAN** |
| driver | `0x1403916a3` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039175b` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039180a` | 1386 | **MEM_HASH_SCAN** |
| driver | `0x140391846` | 1853 | **MEM_HASH_SCAN** |
| driver | `0x1403918be` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403918fa` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391ab2` | 1541 | **MEM_HASH_SCAN** |
| driver | `0x140391bb4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391be6` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391c2c` | 828 | **MEM_HASH_SCAN** |
| driver | `0x140391c68` | 877 | **MEM_HASH_SCAN** |
| driver | `0x140391ca4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391d51` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391d8d` | 1627 | **MEM_HASH_SCAN** |
| driver | `0x140391e3f` | 1760 | **MEM_HASH_SCAN** |
| driver | `0x140391e85` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391ec6` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391f4d` | 1091 | **MEM_HASH_SCAN** |
| driver | `0x140391f89` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140391fcf` | 1186 | **MEM_HASH_SCAN** |
| driver | `0x1403920e7` | 880 | **MEM_HASH_SCAN** |
| driver | `0x140392132` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039216e` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403921b4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403922e1` | 917 | **MEM_HASH_SCAN** |
| driver | `0x140392322` | 999 | **MEM_HASH_SCAN** |
| driver | `0x140392402` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140392457` | 616 | **MEM_HASH_SCAN** |
| driver | `0x1403924ea` | 1162 | **MEM_HASH_SCAN** |
| driver | `0x1403925c1` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140392602` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403926c3` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403926ff` | 848 | **MEM_HASH_SCAN** |
| driver | `0x140392751` | 1941 | **MEM_HASH_SCAN** |
| driver | `0x1403927ab` | 1318 | **MEM_HASH_SCAN** |
| driver | `0x1403927f1` | 1614 | **MEM_HASH_SCAN** |
| driver | `0x140392832` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140392873` | 990 | **MEM_HASH_SCAN** |
| driver | `0x140392902` | 834 | **MEM_HASH_SCAN** |
| driver | `0x140392952` | 1124 | **MEM_HASH_SCAN** |
| driver | `0x140392993` | 766 | **MEM_HASH_SCAN** |
| driver | `0x1403929d4` | 1029 | **MEM_HASH_SCAN** |
| driver | `0x140392add` | 1922 | **MEM_HASH_SCAN** |
| driver | `0x140392b1e` | 1091 | **MEM_HASH_SCAN** |
| driver | `0x140392b74` | 1601 | **MEM_HASH_SCAN** |
| driver | `0x140392bb0` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140392bfb` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140392c92` | 1282 | **MEM_HASH_SCAN** |
| driver | `0x140392d72` | 1129 | **MEM_HASH_SCAN** |
| driver | `0x140392de6` | 946 | **MEM_HASH_SCAN** |
| driver | `0x140392e22` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039301c` | 1971 | **MEM_HASH_SCAN** |
| driver | `0x1403930c3` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393152` | 583 | **MEM_HASH_SCAN** |
| driver | `0x1403931c7` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393203` | 891 | **MEM_HASH_SCAN** |
| driver | `0x14039323f` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039327b` | 1192 | **MEM_HASH_SCAN** |
| driver | `0x1403932bc` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403932f8` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393377` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393403` | 1144 | **MEM_HASH_SCAN** |
| driver | `0x140393509` | 902 | **MEM_HASH_SCAN** |
| driver | `0x14039354f` | 998 | **MEM_HASH_SCAN** |
| driver | `0x1403937d7` | 879 | **MEM_HASH_SCAN** |
| driver | `0x140393813` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403938d7` | 1010 | **MEM_HASH_SCAN** |
| driver | `0x14039399c` | 754 | **MEM_HASH_SCAN** |
| driver | `0x140393a8c` | 1379 | **MEM_HASH_SCAN** |
| driver | `0x140393aec` | 1102 | **MEM_HASH_SCAN** |
| driver | `0x140393b4c` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393c2a` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393c66` | 1260 | **MEM_HASH_SCAN** |
| driver | `0x140393cb3` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393d51` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393df3` | 771 | **MEM_HASH_SCAN** |
| driver | `0x140393e39` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140393f08` | 1339 | **MEM_HASH_SCAN** |
| driver | `0x14039400a` | 783 | **MEM_HASH_SCAN** |
| driver | `0x140394050` | 1941 | **MEM_HASH_SCAN** |
| driver | `0x1403940ae` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403940f4` | 1188 | **MEM_HASH_SCAN** |
| driver | `0x1403941cb` | 1025 | **MEM_HASH_SCAN** |
| driver | `0x140394250` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394278` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394304` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394345` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039441f` | 897 | **MEM_HASH_SCAN** |
| driver | `0x140394465` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403944e3` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394549` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394585` | 1292 | **MEM_HASH_SCAN** |
| driver | `0x1403945fb` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394652` | 1479 | **MEM_HASH_SCAN** |
| driver | `0x140394693` | 852 | **MEM_HASH_SCAN** |
| driver | `0x140394777` | 1249 | **MEM_HASH_SCAN** |
| driver | `0x1403947ef` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039486e` | 1147 | **MEM_HASH_SCAN** |
| driver | `0x1403948aa` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394976` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403949b2` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394a0e` | 945 | **MEM_HASH_SCAN** |
| driver | `0x140394a68` | 1018 | **MEM_HASH_SCAN** |
| driver | `0x140394b0f` | 1194 | **MEM_HASH_SCAN** |
| driver | `0x140394b7e` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394bba` | 898 | **MEM_HASH_SCAN** |
| driver | `0x140394bf6` | 1650 | **MEM_HASH_SCAN** |
| driver | `0x140394c5f` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394dd8` | 1076 | **MEM_HASH_SCAN** |
| driver | `0x140394e14` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394e6e` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394eaf` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140394f40` | 1745 | **MEM_HASH_SCAN** |
| driver | `0x140394fff` | 726 | **MEM_HASH_SCAN** |
| driver | `0x14039504f` | 1612 | **MEM_HASH_SCAN** |
| driver | `0x140395077` | 1750 | **MEM_HASH_SCAN** |
| driver | `0x1403950d2` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039516f` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395197` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395218` | 939 | **MEM_HASH_SCAN** |
| driver | `0x1403952f1` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039532d` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039536e` | 1581 | **MEM_HASH_SCAN** |
| driver | `0x1403953ef` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403954b1` | 1227 | **MEM_HASH_SCAN** |
| driver | `0x1403954ed` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403955ac` | 1914 | **MEM_HASH_SCAN** |
| driver | `0x1403956be` | 793 | **MEM_HASH_SCAN** |
| driver | `0x140395900` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395941` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039597d` | 1496 | **MEM_HASH_SCAN** |
| driver | `0x1403959b9` | 1199 | **MEM_HASH_SCAN** |
| driver | `0x140395a66` | 1936 | **MEM_HASH_SCAN** |
| driver | `0x140395ac1` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395b18` | 1191 | **MEM_HASH_SCAN** |
| driver | `0x140395b54` | 1334 | **MEM_HASH_SCAN** |
| driver | `0x140395ca4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395d5d` | 989 | **MEM_HASH_SCAN** |
| driver | `0x140395d94` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395de4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395e2a` | 1716 | **MEM_HASH_SCAN** |
| driver | `0x140395e75` | 684 | **MEM_HASH_SCAN** |
| driver | `0x140395ede` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395f0b` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140395f51` | 1248 | **MEM_HASH_SCAN** |
| driver | `0x140395fb9` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140396055` | 841 | **MEM_HASH_SCAN** |
| driver | `0x140396091` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403960fd` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403961a9` | 1055 | **MEM_HASH_SCAN** |
| driver | `0x140396222` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039629a` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403962d6` | 1203 | **MEM_HASH_SCAN** |
| driver | `0x14039637d` | 1303 | **MEM_HASH_SCAN** |
| driver | `0x1403963c8` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403964a6` | 738 | **MEM_HASH_SCAN** |
| driver | `0x140396510` | 1098 | **MEM_HASH_SCAN** |
| driver | `0x1403965ef` | 1125 | **MEM_HASH_SCAN** |
| driver | `0x1403966c0` | 1110 | **MEM_HASH_SCAN** |
| driver | `0x1403966fc` | 1304 | **MEM_HASH_SCAN** |
| driver | `0x140396742` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403967e1` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x14039681d` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x140396868` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403968a4` | 2000 | **MEM_HASH_SCAN** |
| driver | `0x1403968ea` | 2000 | **MEM_HASH_SCAN** |
