# svc.exe - Stage 68: bdll decrypt + populate carve

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

Prior stage (58) pinned:

- shared-section creator fn: `0x004243c0`
- `CreateFileMappingW` call: `0x00424412` (lpName = `Global\EasyAntiCheat_EOSBin`, size = 0x6000000 = 96 MiB)
- `MapViewOfFile` call:      `0x00424436` (result stored at `[esi+8]`)
- `ServiceMain`:            `0x0042b650`

## 1. Image fundamentals

- `EasyAntiCheat_EOS.exe` on-disk size = **1,041,336 B = 0.99 MiB**
- `.rdata` VA = `0x004b0000`, size = `0x21200` = 135,680 B

**Observation**: the bdll image is ~24.7 MiB. The entire svc executable is only ~1 MiB.  A 24-96 MiB encrypted blob **cannot** reside in any section of this PE.  Any decrypt-and-populate code found below must therefore source its bytes **off-disk** (CreateFileW/ReadFile) - not from an embedded .rdata blob.

## 2. High-entropy region scan

- Scan window = `0x1000` B
- Entropy threshold >= 7.5 bits/byte
- Minimum region size = `0x8000` B

_No high-entropy region >= 32 KiB in any non-code section._

Largest high-entropy region: **0 B** (= 0.00 MiB).

## 3. Decompression / decryption IAT availability

| API | IAT slot | callers |
|---|---|---|
| `RtlDecompressBuffer` | _not imported_ | - |
| `RtlDecompressBufferEx` | _not imported_ | - |
| `CreateFileW` | `0x004cbf48` | 13 |
| `ReadFile` | `0x004cc0f4` | 6 |

**ntdll is not in the import table at all** - svc.exe does not statically import any ntdll decompression API.

## 4. Static reach from ServiceMain

- Reachable functions (static call graph): **548**
- Section-creator `0x004243c0` reachable: **True**

## 5. Decrypt-and-populate candidates

Scoring: read-of-`[reg+8]` is mandatory; bonus for `rep movs`, `xor byte ptr [reg]`, AES intrinsics, RtlDecompressBuffer calls, arithmetic chains, and `.rdata` LEAs.

| score | fn VA | n_insn | reads [+8] | rep movsb | rep movsd | xor mem | aes | RtlDec | +/- chain | .rdata leas |
|---|---|---|---|---|---|---|---|---|---|---|
| 37 | `0x004a9c20` | 1544 | 17 | 0 | 0 | 0 | 0 | 0 | 4/8 | 0 |
| 37 | `0x00498254` | 1419 | 17 | 0 | 0 | 0 | 0 | 0 | 5/1 | 0 |
| 35 | `0x004246f0` | 878 | 15 | 0 | 0 | 0 | 0 | 0 | 3/3 | 2 |
| 23 | `0x00497a80` | 700 | 10 | 0 | 0 | 0 | 0 | 0 | 3/2 | 0 |
| 13 | `0x00485720` | 333 | 5 | 0 | 0 | 0 | 0 | 0 | 6/0 | 0 |
| 11 | `0x0042b9e0` | 491 | 4 | 0 | 0 | 0 | 0 | 0 | 3/5 | 0 |
| 5 | `0x00430bc0` | 284 | 1 | 0 | 0 | 0 | 0 | 0 | 6/1 | 0 |

### Top candidate IAT fingerprint

Function `0x004a9c20` (score 37):

_No IAT calls_

## 6. CreateFileW / ReadFile call sites (off-disk source fallback)

| API | call VA |
|---|---|
| CreateFileW | `0x0040d802` |
| CreateFileW | `0x0041af80` |
| CreateFileW | `0x0041afda` |
| CreateFileW | `0x00424a7b` |
| CreateFileW | `0x00424b61` |
| CreateFileW | `0x00424bb7` |
| CreateFileW | `0x00424c84` |
| CreateFileW | `0x00432a2d` |
| CreateFileW | `0x00432a61` |
| CreateFileW | `0x004809f5` |
| CreateFileW | `0x0049733e` |
| CreateFileW | `0x004ac32d` |
| CreateFileW | `0x004acc24` |
| ReadFile | `0x00432a9f` |
| ReadFile | `0x00480b04` |
| ReadFile | `0x0049660e` |
| ReadFile | `0x00496960` |
| ReadFile | `0x00496ae0` |
| ReadFile | `0x0049a8ca` |

## 7. Full chain: embedded blob -> mapped section

Observed (static) chain:

```
ServiceMain (0x42b650)
    |
    +-> ...callee chain (see Stage 48 SCM table)...
    +-> section-creator fn 0x004243c0
    |      CreateFileMappingW(hFile=INVALID_HANDLE_VALUE=-1,
    |                         lpAttributes=NULL,
    |                         flProtect=PAGE_READWRITE (0x4),
    |                         dwMaximumSizeHigh=0,
    |                         dwMaximumSizeLow=0x6000000,
    |                         lpName=L"EasyAntiCheat_EOSBin")
    |                         -> [esi+4] = handle
    |      MapViewOfFile(hFileMappingObject=[esi+4],
    |                     dwDesiredAccess=FILE_MAP_WRITE|READ (0x6),
    |                     dwFileOffsetHigh=0,
    |                     dwFileOffsetLow=0,
    |                     dwNumberOfBytesToMap=0)
    |                     -> [esi+8] = view ptr      <-- bdll destination
    |      [esi+0x10] = CreateEventW(...)  (bdll-ready signal)
    |      [esi+0x14] = CreateEventW(...)  (bdll-ack  signal)
    |
    +-> (candidate) populate fn 0x004a9c20
    |      reads [struct+8] (view ptr)
    |      copies bytes in from a source buffer
```

## 8. Inferred algorithm

**arithmetic (ADD/SUB chain)**

Top candidate fn: `0x004a9c20`

## Reproducibility

```bash
python svc_bdll_decrypt_populate.py
```
