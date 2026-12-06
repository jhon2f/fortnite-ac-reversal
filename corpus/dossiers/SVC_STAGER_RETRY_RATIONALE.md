# svc stager retry-loop rationale (Stage 92)
- Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`
- Function: `0x004246f0`  size `0xcc4`  (3268 bytes, 878 insns)
- IAT slots found: CloseHandle=0x4cbf30, CreateFileW=0x4cbf48, DeleteFileW=0x4cbf58, GetFileAttributesW=0x4cbff0, GetLastError=0x4cc008, MoveFileExW=0x4cc0cc, MoveFileW=0x4cc0d0, SetFileAttributesW=0x4cc114, Sleep=0x4cc128

## Sleep callers
| call VA | duration (ms) |
|---|---|
| 0x00424a9f | 5000 |
| 0x00424b81 | 5000 |

## File-op IAT callers (ordered by VA)
| call VA | API | arg summary |
|---|---|---|
| 0x00424a47 | SetFileAttributesW | - |
| 0x00424a7b | CreateFileW | access=GENERIC_WRITE, share=FILE_SHARE_NONE, disp=CREATE_ALWAYS |
| 0x00424b61 | CreateFileW | access=GENERIC_WRITE, share=FILE_SHARE_NONE, disp=CREATE_ALWAYS |
| 0x00424bb7 | CreateFileW | access=GENERIC_WRITE, share=FILE_SHARE_NONE, disp=CREATE_ALWAYS |
| 0x00424c84 | CreateFileW | access=GENERIC_READ, share=R, disp=OPEN_EXISTING |

## Backward conditional branches (candidate loops)
| branch VA | mnem | target VA | span (bytes) | sleeps enclosed | fileops enclosed |
|---|---|---|---|---|---|
| 0x00424a04 | jne | 0x004249e0 | 36 | 0 | - |
| 0x00424fbc | jne | 0x00424ef0 | 204 | 0 | - |

## ERROR_SHARING_VIOLATION check pattern
Found `xor edx, 0x20` at: 0x424a8f, 0x424b75, 0x424bcb (0x20 = ERROR_SHARING_VIOLATION)

## Unrolled retry sequence
Detected **unrolled retry** across 3 CreateFileW attempts:
- CreateFileW 0x424a7b -> Sleep 0x424a9f -> CreateFileW 0x424b61
- CreateFileW 0x424b61 -> Sleep 0x424b81 -> CreateFileW 0x424bb7

## Primary retry loop
_No qualifying backward-branch retry loop; the retry is **unrolled** linearly (see section above)._

Unrolled retry body disasm:

```
  00424a47  call   dword ptr [0x4cc114]
  00424a4d  cmp    dword ptr [ebp - 0x28], 8
  00424a51  mov    edi, dword ptr [ebp - 0x20]
  00424a54  jb     0x424a59
  00424a56  mov    esi, dword ptr [ebp - 0x3c]
  00424a59  sub    esp, 0x1c
  00424a5c  movaps xmm0, xmmword ptr [0x4b1920]
  00424a63  movups xmmword ptr [esp + 4], xmm0
  00424a68  mov    dword ptr [esp], esi
  00424a6b  mov    dword ptr [esp + 0x18], 0
  00424a73  mov    dword ptr [esp + 0x14], 0x80
  00424a7b  call   dword ptr [0x4cbf48]
  00424a81  mov    esi, eax
  00424a83  call   dword ptr [0x4cc008]
  00424a89  mov    ecx, esi
  00424a8b  not    ecx
  00424a8d  mov    edx, eax
  00424a8f  xor    edx, 0x20
  00424a92  or     edx, ecx
  00424a94  jne    0x424bd6
  00424a9a  push   0x1388
  00424a9f  call   dword ptr [0x4cc128]
  00424aa5  cmp    dword ptr [ebp - 0x28], 8
  00424aa9  jb     0x424b3c
  00424aaf  mov    eax, dword ptr [ebp - 0x3c]
  00424ab2  jmp    0x424b3f
  00424ab7  call   dword ptr [0x4cc008]
  00424abd  push   eax
  00424abe  push   0x4be632
  00424ac3  lea    eax, [ebp - 0xa4]
  00424ac9  push   eax
  00424aca  call   0x42a590
  00424acf  add    esp, 0xc
  00424ad2  mov    edi, dword ptr [ebp + 8]
  00424ad5  lea    eax, [ebp - 0xa4]
  00424adb  cmp    edi, eax
  00424add  je     0x424ddb
  00424ae3  mov    eax, dword ptr [edi + 0x14]
  00424ae6  cmp    eax, 8
  00424ae9  jb     0x424b20
  00424aeb  mov    ecx, dword ptr [edi]
  00424aed  lea    esi, [eax*2 + 2]
  00424af4  cmp    esi, 0x1000
  00424afa  jb     0x424b16
  00424afc  mov    edx, dword ptr [ecx - 4]
  00424aff  add    ecx, -4
  00424b02  sub    ecx, edx
  00424b04  cmp    ecx, 0x20
  00424b07  jae    0x424fc7
  00424b0d  add    eax, eax
  00424b0f  add    eax, 0x25
  00424b12  mov    esi, eax
  00424b14  mov    ecx, edx
  00424b16  push   esi
  00424b17  push   ecx
  00424b18  call   0x44c724
  00424b1d  add    esp, 8
  00424b20  movsd  xmm0, qword ptr [ebp - 0x94]
  00424b28  movsd  qword ptr [edi + 0x10], xmm0
  00424b2d  movups xmm0, xmmword ptr [ebp - 0xa4]
  00424b34  movups xmmword ptr [edi], xmm0
  00424b37  jmp    0x424e1f
  00424b3c  lea    eax, [ebp - 0x3c]
  00424b3f  sub    esp, 0x1c
  00424b42  movaps xmm0, xmmword ptr [0x4b1920]
  00424b49  movups xmmword ptr [esp + 4], xmm0
  00424b4e  mov    dword ptr [esp], eax
  00424b51  mov    dword ptr [esp + 0x18], 0
  00424b59  mov    dword ptr [esp + 0x14], 0x80
  00424b61  call   dword ptr [0x4cbf48]
  00424b67  mov    esi, eax
  00424b69  call   dword ptr [0x4cc008]
  00424b6f  mov    ecx, esi
  00424b71  not    ecx
  00424b73  mov    edx, eax
  00424b75  xor    edx, 0x20
  00424b78  or     edx, ecx
  00424b7a  jne    0x424bd6
  00424b7c  push   0x1388
  00424b81  call   dword ptr [0x4cc128]
  00424b87  cmp    dword ptr [ebp - 0x28], 8
  00424b8b  jb     0x424b92
  00424b8d  mov    eax, dword ptr [ebp - 0x3c]
  00424b90  jmp    0x424b95
  00424b92  lea    eax, [ebp - 0x3c]
  00424b95  sub    esp, 0x1c
  00424b98  movaps xmm0, xmmword ptr [0x4b1920]
  00424b9f  movups xmmword ptr [esp + 4], xmm0
  00424ba4  mov    dword ptr [esp], eax
  00424ba7  mov    dword ptr [esp + 0x18], 0
  00424baf  mov    dword ptr [esp + 0x14], 0x80
  00424bb7  call   dword ptr [0x4cbf48]
  00424bbd  mov    esi, eax
  00424bbf  call   dword ptr [0x4cc008]
  00424bc5  mov    ecx, esi
  00424bc7  not    ecx
```

## Classification
- Mechanism: **exclusivity-acquisition (attribute-clear + exclusive overwrite)**
  - SetFileAttributesW(FILE_ATTRIBUTE_NORMAL) clears R/O|HIDDEN; then CreateFileW GENERIC_WRITE + FILE_SHARE_NONE (+ CREATE_ALWAYS) attempts an exclusive overwrite, retrying on ERROR_SHARING_VIOLATION.
- SetFileAttributesW calls: 1
- DeleteFileW calls: 0
- MoveFileEx/W calls: 0  
- CreateFileW calls: 4
- Sleep durations (ms): [5000, 5000]  (min=5000, max=5000)
- Bounded retry: **True**
  - The retry is unrolled linearly across 3 CreateFileW attempts (no backward branch), i.e. a bounded N-attempt retry.
