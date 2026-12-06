# bdll (EasyAntiCheat_EOS.dll) — Full Syscall Numeric-to-API Resolution

Generated: 2026-11-24 22:28:07

ImageBase: `0x180000000`  — exec sections: `.text` @ `0x180001000` and the VMP blob @ `0x180390000`.

## Summary

- Total `0F 05` syscall sites: **237**
- Resolved (preceding `mov eax, imm32` found in `[0, 0x600]`): **0**
- Unresolved (no plausible imm found, SSN set via register / runtime): **237**
- Numbers resolved to an API in the reference table: **0**
- Numbers *not* in the reference table (newer build / custom syscall / junk-imm): **0**
- Unique APIs observed: **0**
- Most-used API: **** (0 sites)

### Sites per exec section

| section | sites |
|---|---:|
| `unnamed@180390000` | 131 |
| `.text` | 106 |

### Resolution method distribution

| method | sites |
|---|---:|
| runtime_computed | 237 |

## Capability categories

| category | sites |
|---|---:|

- memory_manipulation sites: **0**
- process_introspection sites: **0**
- file_io sites: **0**
- handle_manipulation sites: **0**
- synchronization sites: **0**
- system_information sites: **0**

## API usage ranking

| rank | api_name | sites |
|---:|---|---:|

## Every syscall site (va | ssn | api_name | capability)

| va | syscall_num | api_name | capability_category | section |
|---|---|---|---|---|
| `0x18001916b` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800272f7` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180027410` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180027578` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180029638` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18003bb0d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18003bb15` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800438c9` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180043979` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180043ede` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800441fa` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800443da` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180074cba` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008db82` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008dc36` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008dd0b` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008dde6` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008de9d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008e649` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008e768` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f219` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f334` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f44f` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f56c` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f6d9` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f7f6` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008f913` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18008fa31` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800a9986` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800c6bc4` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800cca6f` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800cd4b4` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1800f47b2` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801099d5` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180126bad` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180177d15` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019770a` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801979b3` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180198c07` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180198d75` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180199367` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019941f` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801999a1` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180199c61` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180199f86` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019a4e0` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019a5ab` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019a653` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019a9f7` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019ab61` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019ac0e` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019adde` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019b031` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019b620` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019b959` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019bca8` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019bedb` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019c106` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019c1af` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019c4fd` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019c6cc` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019ccaa` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019d01d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019d2bd` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019d441` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019d5e3` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019d81d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019d98d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019db10` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019e488` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019e568` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019ed4f` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18019f321` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a1fad` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a216c` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a24c1` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a27f5` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a2c3f` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a2e36` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a31b3` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a34db` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801a362f` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801ab3fe` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801ab8e3` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801ab98c` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801aba20` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801abb5a` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801ac06d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801bb42b` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801bce06` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801cf3df` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801dbf3d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801f63bd` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801f7187` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1801fe15d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180212b90` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180212d2a` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180212ec4` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180213036` | runtime | `runtime_computed` | unknown | `.text` |
| `0x1802131a8` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18021338d` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180217932` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180217aca` | runtime | `runtime_computed` | unknown | `.text` |
| `0x18022091c` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180223651` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180240ff0` | runtime | `runtime_computed` | unknown | `.text` |
| `0x180390dcd` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180391758` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180391d87` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180394794` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180394e67` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180395583` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180396368` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039703c` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180398377` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039c0e1` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039c5c8` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039cd07` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039d278` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039db45` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18039ffbd` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803a1578` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803a2f54` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803a4a11` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803a5bed` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803a7584` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803a9589` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803aa089` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ab17a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ac720` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ae5c9` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803aeca6` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b0542` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b07a0` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b5f68` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b6ff9` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b7bb1` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b8a87` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b96bd` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b9a15` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803b9d77` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ba07f` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803bbd9e` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803bdcbe` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803be9cd` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803bea88` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803bed54` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803c0b55` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803c0d87` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803c11ef` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803c2d55` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803c7d15` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803c7ff6` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803cdd20` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803cdf72` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803cfbd1` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803d0b0a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803d1c03` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803d2c64` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803d547a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803d6092` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803d952c` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803dacbb` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803e3742` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803e46ea` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803e7a2e` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803e8083` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803e849b` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ec06b` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ecead` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803ef726` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f097d` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f179a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f48a2` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f4f26` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f4f52` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f64f4` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f7a57` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803f979d` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1803fb340` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18040006a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180400466` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180400535` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180404021` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180404e1a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180405035` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180408260` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180409462` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18040a61c` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18040b5ca` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18040b91d` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18043eb9a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18045b8cd` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1804ae5b2` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1804c56aa` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1804d9e6b` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1804de11c` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18057d665` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1805b0658` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1805f55cc` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180667bf3` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180677856` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1806a2418` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18070c2f2` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180829566` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180897159` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1808e2b30` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180a3de09` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180ae1c9f` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180b120ea` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180ce3ba1` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180cf53bd` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180dd073e` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x180e3356d` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18110eeb6` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x181143ae7` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18115c080` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1811cb4c3` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1811fe654` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1812697e9` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1812e2835` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1812e5af4` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1813064c1` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1813261af` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1813a4369` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1813b6c6e` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1813d8f49` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x181433079` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x181466063` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1814b9974` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x181511d01` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18160d68a` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1816757c7` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18169b6b8` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x1816acc2e` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18177843f` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |
| `0x18177f05f` | runtime | `runtime_computed` | unknown | `unnamed@180390000` |

## Syscall numbers NOT in reference table

_All resolved SSN values matched the reference table._

## Sites with runtime-computed SSN (no preceding `mov eax, imm32`)

237 sites had no plausible `mov eax, imm32` in the preceding 0x80 bytes.  These are either:

- VMP-mutated syscalls where SSN is reconstructed via XOR chains;
- register-threaded SSNs (e.g. `mov eax, r11d` after a decrypt);
- `0F 05` bytes that are *not* syscalls at all (data / junk in the VMP blob).

<details><summary>Click to expand site list</summary>

- `0x18001916b`
- `0x1800272f7`
- `0x180027410`
- `0x180027578`
- `0x180029638`
- `0x18003bb0d`
- `0x18003bb15`
- `0x1800438c9`
- `0x180043979`
- `0x180043ede`
- `0x1800441fa`
- `0x1800443da`
- `0x180074cba`
- `0x18008db82`
- `0x18008dc36`
- `0x18008dd0b`
- `0x18008dde6`
- `0x18008de9d`
- `0x18008e649`
- `0x18008e768`
- `0x18008f219`
- `0x18008f334`
- `0x18008f44f`
- `0x18008f56c`
- `0x18008f6d9`
- `0x18008f7f6`
- `0x18008f913`
- `0x18008fa31`
- `0x1800a9986`
- `0x1800c6bc4`
- `0x1800cca6f`
- `0x1800cd4b4`
- `0x1800f47b2`
- `0x1801099d5`
- `0x180126bad`
- `0x180177d15`
- `0x18019770a`
- `0x1801979b3`
- `0x180198c07`
- `0x180198d75`
- `0x180199367`
- `0x18019941f`
- `0x1801999a1`
- `0x180199c61`
- `0x180199f86`
- `0x18019a4e0`
- `0x18019a5ab`
- `0x18019a653`
- `0x18019a9f7`
- `0x18019ab61`
- `0x18019ac0e`
- `0x18019adde`
- `0x18019b031`
- `0x18019b620`
- `0x18019b959`
- `0x18019bca8`
- `0x18019bedb`
- `0x18019c106`
- `0x18019c1af`
- `0x18019c4fd`
- `0x18019c6cc`
- `0x18019ccaa`
- `0x18019d01d`
- `0x18019d2bd`
- `0x18019d441`
- `0x18019d5e3`
- `0x18019d81d`
- `0x18019d98d`
- `0x18019db10`
- `0x18019e488`
- `0x18019e568`
- `0x18019ed4f`
- `0x18019f321`
- `0x1801a1fad`
- `0x1801a216c`
- `0x1801a24c1`
- `0x1801a27f5`
- `0x1801a2c3f`
- `0x1801a2e36`
- `0x1801a31b3`
- `0x1801a34db`
- `0x1801a362f`
- `0x1801ab3fe`
- `0x1801ab8e3`
- `0x1801ab98c`
- `0x1801aba20`
- `0x1801abb5a`
- `0x1801ac06d`
- `0x1801bb42b`
- `0x1801bce06`
- `0x1801cf3df`
- `0x1801dbf3d`
- `0x1801f63bd`
- `0x1801f7187`
- `0x1801fe15d`
- `0x180212b90`
- `0x180212d2a`
- `0x180212ec4`
- `0x180213036`
- `0x1802131a8`
- `0x18021338d`
- `0x180217932`
- `0x180217aca`
- `0x18022091c`
- `0x180223651`
- `0x180240ff0`
- `0x180390dcd`
- `0x180391758`
- `0x180391d87`
- `0x180394794`
- `0x180394e67`
- `0x180395583`
- `0x180396368`
- `0x18039703c`
- `0x180398377`
- `0x18039c0e1`
- `0x18039c5c8`
- `0x18039cd07`
- `0x18039d278`
- `0x18039db45`
- `0x18039ffbd`
- `0x1803a1578`
- `0x1803a2f54`
- `0x1803a4a11`
- `0x1803a5bed`
- `0x1803a7584`
- `0x1803a9589`
- `0x1803aa089`
- `0x1803ab17a`
- `0x1803ac720`
- `0x1803ae5c9`
- `0x1803aeca6`
- `0x1803b0542`
- `0x1803b07a0`
- `0x1803b5f68`
- `0x1803b6ff9`
- `0x1803b7bb1`
- `0x1803b8a87`
- `0x1803b96bd`
- `0x1803b9a15`
- `0x1803b9d77`
- `0x1803ba07f`
- `0x1803bbd9e`
- `0x1803bdcbe`
- `0x1803be9cd`
- `0x1803bea88`
- `0x1803bed54`
- `0x1803c0b55`
- `0x1803c0d87`
- `0x1803c11ef`
- `0x1803c2d55`
- `0x1803c7d15`
- `0x1803c7ff6`
- `0x1803cdd20`
- `0x1803cdf72`
- `0x1803cfbd1`
- `0x1803d0b0a`
- `0x1803d1c03`
- `0x1803d2c64`
- `0x1803d547a`
- `0x1803d6092`
- `0x1803d952c`
- `0x1803dacbb`
- `0x1803e3742`
- `0x1803e46ea`
- `0x1803e7a2e`
- `0x1803e8083`
- `0x1803e849b`
- `0x1803ec06b`
- `0x1803ecead`
- `0x1803ef726`
- `0x1803f097d`
- `0x1803f179a`
- `0x1803f48a2`
- `0x1803f4f26`
- `0x1803f4f52`
- `0x1803f64f4`
- `0x1803f7a57`
- `0x1803f979d`
- `0x1803fb340`
- `0x18040006a`
- `0x180400466`
- `0x180400535`
- `0x180404021`
- `0x180404e1a`
- `0x180405035`
- `0x180408260`
- `0x180409462`
- `0x18040a61c`
- `0x18040b5ca`
- `0x18040b91d`
- `0x18043eb9a`
- `0x18045b8cd`
- `0x1804ae5b2`
- `0x1804c56aa`
- `0x1804d9e6b`
- `0x1804de11c`
- `0x18057d665`
- `0x1805b0658`
- `0x1805f55cc`
- _... and 37 more_

</details>

## Notes

- SSN lookup table is the canonical j00ru/winsyscall Win10 2004+ / Win11 21H2 numbering (also the current Microsoft docs numbering).
- An unresolved SSN does NOT necessarily mean the syscall is exotic — in VMP-protected code many `mov eax, imm32` instructions are mutator junk; the real SSN may be reconstructed via XOR chains captured in `bdll_syscalls_resolved.json`.
- This full-resolve pass covers **both** exec sections of bdll: `.text` and the unnamed VMP blob at `0x180390000`.
