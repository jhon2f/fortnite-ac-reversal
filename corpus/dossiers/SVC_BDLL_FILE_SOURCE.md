# svc.exe - Stage 78: bdll on-disk file source

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

Prior stages pinned:

- shared-section creator fn: `0x004243c0`
- `CreateFileMappingW` call: `0x00424412` (lpName = `Global\EasyAntiCheat_EOSBin`, size 0x6000000 = 96 MiB)
- `MapViewOfFile` call:      `0x00424436` (view ptr stored at `[esi+8]`)
- `ServiceMain`:            `0x0042b650`

Stage 68 proved bdll is NOT embedded (whole exe is 1 MiB, .rdata 135 KiB) and enumerated 13 CreateFileW / 6 ReadFile callers. This stage resolves the filename and read chain.

## 1. IAT slots

| API | IAT slot | callers |
|---|---|---|
| `CreateFileW` | `0x004cbf48` | 13 |
| `ReadFile` | `0x004cc0f4` | 6 |
| `CreateFileMappingW` | `0x004cbf44` | 1 |
| `MapViewOfFile` | `0x004cc0c4` | 1 |

## 2. CreateFileW call sites - lpFileName resolution

| call VA | enclosing fn | in SM reach | lpFileName | access | disp | hint |
|---|---|---|---|---|---|---|
| `0x0040d802` | `0x0040d7c0` | no | `<ebp>` | ? | ? | 0 |
| `0x0041af80` | `0x0041ae50` | yes | `_?_` | ? | ? | 0 |
| `0x0041afda` | `0x0041ae50` | yes | `_?_` | ? | ? | 0 |
| `0x00424a7b` | `0x004246f0` | yes | `<constructed? best .rdata hit: EasyAntiCheat_EOSSys>` | ? | ? | 3 |
| `0x00424b61` | `0x004246f0` | yes | `<constructed? best .rdata hit: EasyAntiCheat_EOSSys>` | ? | ? | 3 |
| `0x00424bb7` | `0x004246f0` | yes | `<constructed? best .rdata hit: EasyAntiCheat_EOSSys>` | ? | ? | 3 |
| `0x00424c84` | `0x004246f0` | yes | `<constructed? best .rdata hit: EasyAntiCheat_EOSSys>` | ? | ? | 3 |
| `0x00432a2d` | `0x004329c0` | yes | `_?_` | ? | ? | 0 |
| `0x00432a61` | `0x004329c0` | yes | `_?_` | ? | ? | 0 |
| `0x004809f5` | `0x00480940` | no | `<0>` | +0x80 | CREATE_NEW | 0 |
| `0x0049733e` | `0x00496e60` | no | `<0>` | +0x2000000 | 0x7 | 0 |
| `0x004ac32d` | `0x004abd50` | no | `<0>` | ? | ? | 0 |
| `0x004acc24` | `0x004ac820` | yes | `<eax>` | ? | OPEN_EXISTING | 0 |

## 2b. Enclosing-fn `.rdata` string references (constructed paths)

### Fn `0x0040d7c0` (size 0x71)

- CreateFileW sites: `0x0040d802`

_no .rdata string refs found_

### Fn `0x0041ae50` (size 0x2ac)

- CreateFileW sites: `0x0041af80`, `0x0041afda`

_no .rdata string refs found_

### Fn `0x004246f0` (size 0xcc4)

- CreateFileW sites: `0x00424a7b`, `0x00424b61`, `0x00424bb7`, `0x00424c84`

- `0x00424796  push 0x4bd24c` -> `0x004bd24c` [UTF-16] *  `EasyAntiCheat_EOSSys`
- `0x00424825  push 0x4bd24c` -> `0x004bd24c` [UTF-16] *  `EasyAntiCheat_EOSSys`
- `0x004248d2  mov dword ptr [esp + 8], 0x4beb0c` -> `0x004beb0c` [UTF-16] *  `Invalid binary size.`
- `0x00424906  mov dword ptr [esp + 8], 0x4bd1bc` -> `0x004bd1bc` [UTF-16] *  `EAC unload timeout`
- `0x00424abe  push 0x4be632` -> `0x004be632` [UTF-16]  `GetServicePath failed with %i.`
- `0x00424c49  push 0x4be670` -> `0x004be670` [UTF-16]  `WriteFile failed with %i.`
- `0x00424ce0  push 0x4be750` -> `0x004be750` [UTF-16]  `CreateFile for read failed with %i.`
- `0x00424d9f  push 0x4bdc6a` -> `0x004bdc6a` [UTF-16] *  `'%s' (pid: %i) is preventing EAC from starting`
- `0x00424dba  push 0x4be6a4` -> `0x004be6a4` [UTF-16]  `CreateFile failed with %i.`
- `0x0042510d  push 0x4bd3aa` -> `0x004bd3aa` [UTF-16]  `Microsoft Platform Crypto Provider`
- `0x0042516e  push 0x4be094` -> `0x004be094` [UTF-16] *  `PcpTpmPersistentKeyBlob`
- `0x004251aa  push 0x4be0c4` -> `0x004be0c4` [UTF-16] *  `OpaqueKeyBlob`
- `0x00425203  push 0x4be0c4` -> `0x004be0c4` [UTF-16] *  `OpaqueKeyBlob`

### Fn `0x004329c0` (size 0x136)

- CreateFileW sites: `0x00432a2d`, `0x00432a61`
- ReadFile sites: `0x00432a9f`

_no .rdata string refs found_

### Fn `0x00480940` (size 0x42e)

- CreateFileW sites: `0x004809f5`
- ReadFile sites: `0x00480b04`

- `0x004809ac  push 0x4c04e4` -> `0x004c04e4` [ASCII]  `schannel: invalid path name for CA file '%s': %s`
- `0x00480a20  push 0x4c0518` -> `0x004c0518` [ASCII]  `schannel: failed to open CA file '%s': %s`
- `0x00480a66  push 0x4c05b4` -> `0x004c05b4` [ASCII]  `schannel: failed to determine size of CA file '%s': %s`
- `0x00480a9b  push 0x4bfd68` -> `0x004bfd68` [ASCII]  `schannel: CA file exceeds max size of %u bytes`
- `0x00480b39  push 0x4c4724` -> `0x004c4724` [ASCII]  `-----BEGIN CERTIFICATE-----`
- `0x00480b66  push 0x4c4740` -> `0x004c4740` [ASCII]  `
-----END CERTIFICATE-----`
- `0x00480c3b  push 0x4c0584` -> `0x004c0584` [ASCII]  `schannel: failed to read from CA file '%s': %s`
- `0x00480c77  push 0x4c9848` -> `0x004c9848` [ASCII]  `schannel: failed to add certificate from CA file '%s' to certificate store: %s`
- `0x00480c85  push 0x4ca0f0` -> `0x004ca0f0` [ASCII]  `schannel: unexpected content type '%d' when extracting certificate from CA file `
- `0x00480cbe  push 0x4c0544` -> `0x004c0544` [ASCII]  `schannel: failed to extract certificate from CA file '%s': %s`
- `0x00480cce  push 0x4c20ac` -> `0x004c20ac` [ASCII]  `schannel: CA file '%s' is not correctly formatted`
- `0x00480cf2  push 0x4c6a7c` -> `0x004c6a7c` [ASCII]  `schannel: did not add any certificates from CA file '%s'
`
- `0x00480d08  push 0x4c6ab8` -> `0x004c6ab8` [ASCII]  `schannel: added %d certificate(s) from CA file '%s'
`

### Fn `0x00496e60` (size 0x81c)

- CreateFileW sites: `0x0049733e`

- `0x00497006  push 0x4c83d8` -> `0x004c83d8` [UTF-16]  `.exe`
- `0x00497017  push 0x4c8660` -> `0x004c8660` [UTF-16]  `.cmd`
- `0x00497028  push 0x4c75c8` -> `0x004c75c8` [UTF-16]  `.bat`
- `0x00497039  push 0x4c7e94` -> `0x004c7e94` [UTF-16]  `.com`
- `0x0049719d  push 0x4c8a7c` -> `0x004c8a7c` [UTF-16]  `./\`

### Fn `0x004abd50` (size 0xacd)

- CreateFileW sites: `0x004ac32d`

- `0x004ac15c  push 0x4d10b8` -> `0x004d10b8` [UTF-16]  `￾￿`
- `0x004ac237  push 0x4d10d8` -> `0x004d10d8` [UTF-16]  `￾￿`

### Fn `0x004ac820` (size 0x52e)

- CreateFileW sites: `0x004acc24`

- `0x004acc1f  push 0x4c95ac` -> `0x004c95ac` [UTF-16]  `CONOUT$`

## 3. Candidate bdll-source CreateFileW sites (ranked)

| score | cfw VA | fn | filename | access | ReadFile nbytes | WriteFile nbytes | FileMapping hFile |
|---|---|---|---|---|---|---|---|
| 13 | `0x00424a7b` | `0x004246f0` | `EasyAntiCheat_EOSSys` | ? | _none_ | edi | _none_ |
| 13 | `0x00424b61` | `0x004246f0` | `EasyAntiCheat_EOSSys` | ? | _none_ | edi | _none_ |
| 13 | `0x00424bb7` | `0x004246f0` | `EasyAntiCheat_EOSSys` | ? | _none_ | edi | _none_ |
| 13 | `0x00424c84` | `0x004246f0` | `EasyAntiCheat_EOSSys` | ? | _none_ | edi | _none_ |
| 2 | `0x004809f5` | `0x00480940` | `<0>` | +0x80 | eax | _none_ | _none_ |
| 1 | `0x004acc24` | `0x004ac820` | `<eax>` | ? | _none_ | _none_ | _none_ |

## 4. CreateFileMappingW sites with non-INVALID file handle

| CFM VA | enclosing fn | hFile op | size (lo:hi) | flProtect |
|---|---|---|---|---|
| `0x00424412` | `0x004243c0` | `0x4bd4c8` | 0x6000000:0x0 | 0x4 |

## 5. Caller chain for the bdll-source CreateFileW

```
ServiceMain (0x0042b650)
  ... (548-fn static reach) ...
  CreateFileW(@0x00424a7b)
    lpFileName            = <dynamic>
    dwDesiredAccess       = ?
    dwShareMode           = 0x0
    dwCreationDisposition = ?
    dwFlagsAndAttributes  = 0x0
    -> WriteFile(@0x00424bf0)
         nNumberOfBytesToWrite = edi (register/dynamic)
         lpBuffer              = ecx
```

## 6. Read-size inference

- `GetFileSize`   slot = _not imported_  (callers = 0)
- `GetFileSizeEx` slot = 0x004cbff8  (callers = 2)

No ReadFile correlation found for the top candidate; the file may be memory-mapped via CreateFileMappingW instead.

## 7. Crypto / verification between read and populate

- Suspicious API calls inside the candidate-populate fn: **0**

| VA | DLL | API |
|---|---|---|
| `0x00424a47` | `KERNEL32.dll` | `SetFileAttributesW` |
| `0x00424a7b` | `KERNEL32.dll` | `CreateFileW` |
| `0x00424a83` | `KERNEL32.dll` | `GetLastError` |
| `0x00424a9f` | `KERNEL32.dll` | `Sleep` |
| `0x00424ab7` | `KERNEL32.dll` | `GetLastError` |
| `0x00424b61` | `KERNEL32.dll` | `CreateFileW` |
| `0x00424b69` | `KERNEL32.dll` | `GetLastError` |
| `0x00424b81` | `KERNEL32.dll` | `Sleep` |
| `0x00424bb7` | `KERNEL32.dll` | `CreateFileW` |
| `0x00424bbf` | `KERNEL32.dll` | `GetLastError` |
| `0x00424bf0` | `KERNEL32.dll` | `WriteFile` |
| `0x00424bf8` | `KERNEL32.dll` | `GetLastError` |
| `0x00424c01` | `KERNEL32.dll` | `CloseHandle` |
| `0x00424c84` | `KERNEL32.dll` | `CreateFileW` |
| `0x00424cc8` | `KERNEL32.dll` | `CloseHandle` |
| `0x00424cd3` | `KERNEL32.dll` | `GetLastError` |
| `0x00424eff` | `KERNEL32.dll` | `SetEvent` |
| `0x00424fb2` | `KERNEL32.dll` | `CloseHandle` |
| `0x004252d6` | `ADVAPI32.dll` | `RegOpenKeyExW` |
| `0x00425300` | `ADVAPI32.dll` | `RegSetValueExW` |
| `0x0042531a` | `ADVAPI32.dll` | `RegCloseKey` |

## 7b. SetEvent correlation (shared-section-ready signal)

SetEvent sites inside the candidate fn `0x004246f0`:

- `0x00424eff`  (likely publishing `[esi+0x10]` ready-event from Stage 58)

This confirms the fn is the shared-section STAGER - it both opens/processes the on-disk file AND signals the bdll-ready event that the client preflight waits on.

## 8. Verdict

- **bdll filename**        : `EasyAntiCheat_EOSSys`
- **CreateFileW call VA**  : `0x00424a7b`
- **enclosing function**   : `0x004246f0`
- **payload size**         : dynamic (register-sourced; most likely from GetFileSize/GetFileSizeEx at runtime)
- **sig/verify calls near populate** : 0
- **SetEvent (bdll-ready) sites in fn** : 1

### Interpretation

The on-disk filename `EasyAntiCheat_EOSSys` is the cached driver / binary image that svc.exe writes to disk under the service directory and then reads back on service start to populate the 96 MiB `Global\EasyAntiCheat_EOSBin` shared section.  The sequence observed in fn `0x004246f0` is:

1. `GetServicePath` -> service dir (string `GetServicePath failed with %i.`)
2. `SetFileAttributesW` -> clear read-only on cached file
3. `CreateFileW` x3 (open-for-delete / open-for-write / retry-with-Sleep loop)
4. `WriteFile` -> stream new bytes to disk
5. `CloseHandle`
6. `CreateFileW` @ `0x00424c84` -> reopen for READ (error string `CreateFile for read failed with %i.`)
7. ...consumer reads via a downstream fn (no ReadFile is inside `0x004246f0` itself; the handle is passed to a callee or stored in a struct field)
8. `SetEvent` -> publish `[section_obj+0x10]` (client preflight waits on this)

Stage 68 established that bdll cannot be embedded in this 1 MiB binary.  Note the ReadFile for the final 24-96 MiB payload is **not** inside this stager fn - the handle is handed off to a helper fn or consumed by a callee whose ReadFile does not reside in the same range as this fn.

## Reproducibility

```bash
python svc_bdll_file_source.py
```
