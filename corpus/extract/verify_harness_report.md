# verify_harness report

- Generator: `C:\Users\user\Downloads\eac\extract\verify_harness.py`
- YAML:      `C:\Users\user\Downloads\eac\extract\verify_harness_claims.yaml`
- Started:   2026-12-06T18:17:56Z
- Ended:     2026-12-06T18:18:34Z
- Run mode:  execute
- Exit code: 0

## Counts

| status | count |
|---|---:|
| PASS | 23 |
| FAIL | 0 |
| STALE_INPUT | 0 |
| INDETERMINATE | 0 |
| ERROR | 0 |

## Binaries

| name | status | size | sha256 (actual) |
|---|---|---:|---|
| driver | PASS | 46171808 | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` |
| bdll | PASS | 24245760 | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` |
| adll | PASS | 36403128 | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` |
| svc | PASS | 1041336 | `0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9` |
| eossdk | PASS | 47839632 | `7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2` |
| launcher | PASS | 5210040 | `ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b` |
| stub | PASS | 21432 | `052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112` |

## Claims

| id | gap | severity | kind | status | detail |
|---|---|---|---|---|---|
| `HASH_DRIVER` | G003 | high | hash | PASS | sha256=3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b |
| `HASH_BDLL` | G003 | high | hash | PASS | sha256=c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0 |
| `HASH_ADLL` | G003 | high | hash | PASS | sha256=28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7 |
| `HASH_SVC` | G003 | high | hash | PASS | sha256=0bbe6d48f45fc155f1c1d029df8de67f221b7329010164eda2dd06d7978340b9 |
| `HASH_EOSSDK` | G003 | high | hash | PASS | sha256=7c3310271c39c19b140554f7263813853ce3c116636f7cb1c85ba35c056811e2 |
| `HASH_LAUNCHER` | G003 | high | hash | PASS | sha256=ece78de48adf5793902f312ea520822530120c2ab240e016531daab21024283b |
| `HASH_STUB` | G001 | critical | hash | PASS | sha256=052c169c1f7384e119a75ca02e12e808237647076ac2522d0487e0a0fc527112 |
| `BYTE_MZ_DRIVER` | G003 | low | byte | PASS | foff=0x0 bytes=4d5a |
| `BYTE_MZ_BDLL` | G003 | low | byte | PASS | foff=0x0 bytes=4d5a |
| `BYTE_DRIVER_SIG_DB_FIRST_RULE` | G004 | high | byte | PASS | foff=0x2dd020 bytes=38ddf35aac26fbc18787e2d5409d396c |
| `BYTE_ADLL_DATA_CIPHERTEXT_HEAD` | G014 | medium | byte | PASS | foff=0x101200 bytes=2649c8979e16081cb29b5fb7cbf9a22e |
| `ENTROPY_ADLL_DATA_CIPHERTEXT` | G014 | medium | entropy | PASS | foff=0x101200 size=65536 H=7.9973 (window [7.95,8.00]) |
| `BYTE_STUB_IPC_DISPATCHER_PROLOGUE` | G010 | high | byte | PASS | foff=0x1d02 bytes=41574156565755534881eca8000000 |
| `BYTE_STUB_TRAMPOLINE_1_PROLOGUE` | G031 | low | byte | PASS | foff=0x1ae3 bytes=55534883ec |
| `BYTE_LAUNCHER_DIGICERT_PEM` | G003 | high | byte | PASS | foff=0x35e42c bytes=2d2d2d2d2d424547494e2043455254494649434154452d2d2d2d2d |
| `SCRIPT_SECTION_HASHES` | G003 | high | script | PASS | script section_hashes.py rc=0 in 0.4s -> C:\Users\user\Downloads\eac\SECTION_HASHES.md (9477 B); 4/4 probes passed |
| `SCRIPT_AUTHENTICODE` | G019 | medium | script | PASS | script authenticode.py rc=0 in 15.3s -> C:\Users\user\Downloads\eac\AUTHENTICODE.md (43650 B); 3/3 probes passed |
| `SCRIPT_DOS_STUB` | G003 | low | script | PASS | script dos_stub.py rc=0 in 0.2s -> C:\Users\user\Downloads\eac\DOS_STUB.md (4122 B); 2/2 probes passed |
| `SCRIPT_PE_HEADER_FULL` | G003 | low | script | PASS | script pe_header_full.py rc=0 in 0.2s -> C:\Users\user\Downloads\eac\PE_HEADER_FULL.md (12557 B); 3/3 probes passed |
| `SCRIPT_DEBUG_DIR` | G003 | low | script | PASS | script debug_dir.py rc=0 in 16.4s -> C:\Users\user\Downloads\eac\DEBUG_DIR.md (2501 B); 2/2 probes passed |
| `SCRIPT_RICH_HEADER` | G003 | low | script | PASS | script rich_header.py rc=0 in 0.1s -> C:\Users\user\Downloads\eac\RICH_HEADER.md (2442 B); 2/2 probes passed |
| `SCRIPT_RUNTIME_FUNCTIONS` | G029 | low | script | PASS | script runtime_functions.py rc=0 in 5.1s -> C:\Users\user\Downloads\eac\RUNTIME_FUNCTIONS.md (3342 B); 2/2 probes passed |
| `SCRIPT_STUB_DISASM_TRAMPOLINES` | G031 | low | script | PASS | script eac_usermode/disasm_8_trampolines.py rc=0 in 0.2s -> <stdout> (24548 B); 8/8 probes passed |
