# svc.exe - Stage 58: Shared Section Creator for `Global\EasyAntiCheat_EOSBin`

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

## 1. `EasyAntiCheat_EOSBin` string references

### 1.a ASCII occurrences

_No ASCII occurrence._

### 1.b UTF-16LE occurrences

| VA | section |
|---|---|
| `0x004bd4d6` | `.rdata` |

### 1.c `Global\\` prefix occurrences

| VA | section | encoding |
|---|---|---|
| `0x004bd362` | `.rdata` | UTF-16LE |
| `0x004bd4c8` | `.rdata` | UTF-16LE |
| `0x004bde36` | `.rdata` | UTF-16LE |
| `0x004bde7a` | `.rdata` | UTF-16LE |

### 1.d imm32 callers of the name string

_No imm32 reference to the name string from exec sections._

## 2. IAT thunk resolution

| API | IAT slot | caller count |
|---|---|---|
| `CreateFileMappingW` | `0x004cbf44` | 1 |
| `CreateFileMappingA` | _not imported_ | - |
| `MapViewOfFile` | `0x004cc0c4` | 1 |
| `MapViewOfFileEx` | _not imported_ | - |
| `OpenFileMappingW` | _not imported_ | - |
| `UnmapViewOfFile` | `0x004cc154` | - |
| `VirtualAlloc` | _not imported_ | - |
| `FindResourceW` | _not imported_ | - |
| `FindResourceA` | _not imported_ | - |
| `LoadResource` | _not imported_ | - |
| `LockResource` | _not imported_ | - |
| `SizeofResource` | _not imported_ | - |
| `CreateFileW` | `0x004cbf48` | - |
| `CreateFileA` | _not imported_ | - |
| `ReadFile` | `0x004cc0f4` | - |
| `wsprintfW` | _not imported_ | - |
| `wsprintfA` | _not imported_ | - |
| `_snprintf` | _not imported_ | - |
| `_snwprintf` | _not imported_ | - |
| `sprintf_s` | _not imported_ | - |
| `swprintf_s` | _not imported_ | - |
| `lstrcatW` | _not imported_ | - |
| `lstrcpyW` | _not imported_ | - |

## 3. CreateFileMapping* call sites

| call VA | variant | enclosing fn | lpName | size_low | size_high | flProtect | name match |
|---|---|---|---|---|---|---|---|
| `0x00424412` | W | `0x004243c0` | `0x4bd4c8` | 0x6000000 | 0x0 | 0x4 | no |

### Call site `0x00424412` - pre-call pushes (newest first)

```
  0x00424410  push   -1
  0x0042440f  push   edi
  0x0042440d  push   4
  0x0042440b  push   0
  0x00424406  push   0x6000000
  0x00424401  push   0x4bd4c8
```

## 4. Section creator function

**Enclosing function: `0x004243c0`**

- `dwMaximumSizeLow`  = `100663296` (= `0x6000000`)
- `dwMaximumSizeHigh` = `0` (= `0x0`)
- **Total size**      = `0x6000000` bytes (= 96.0 MiB)
- `flProtect`         = `4` (= `0x4` = PAGE_READWRITE)

### 4.a MapViewOfFile companions inside fn body

| MapViewOfFile call VA |
|---|
| `0x00424436` |

### 4.b bdll source API hits inside fn body

| category | VA | API |
|---|---|---|
| _none_ | _-_ | _-_ |

### 4.c Disassembly (0x400 B window)

```
0x004243c0  push     ebp
0x004243c1  mov      ebp, esp
0x004243c3  push     ebx
0x004243c4  push     edi
0x004243c5  push     esi
0x004243c6  sub      esp, 0x10
0x004243c9  mov      esi, ecx
0x004243cb  mov      eax, dword ptr [0x4d2340]
0x004243d0  xor      eax, ebp
0x004243d2  mov      dword ptr [ebp - 0x10], eax
0x004243d5  xorps    xmm0, xmm0
0x004243d8  movsd    qword ptr [ebp - 0x1c], xmm0
0x004243dd  mov      dword ptr [ebp - 0x14], 0
0x004243e4  lea      eax, [ebp - 0x18]
0x004243e7  push     0
0x004243e9  push     eax
0x004243ea  push     1
0x004243ec  push     0x4beede
0x004243f1  call     0x4afdea
0x004243f6  test     eax, eax
0x004243f8  je       0x4244db
0x004243fe  lea      edi, [ebp - 0x1c]
0x00424401  push     0x4bd4c8
0x00424406  push     0x6000000
0x0042440b  push     0
0x0042440d  push     4
0x0042440f  push     edi
0x00424410  push     -1
0x00424412  call     dword ptr [0x4cbf44]
0x00424418  mov      dword ptr [esi + 4], eax
0x0042441b  test     eax, eax
0x0042441d  je       0x4244ce
0x00424423  sub      esp, 0x14
0x00424426  movss    xmm0, dword ptr [0x4b1914]
0x0042442e  movups   xmmword ptr [esp + 4], xmm0
0x00424433  mov      dword ptr [esp], eax
0x00424436  call     dword ptr [0x4cc0c4]
0x0042443c  mov      dword ptr [esi + 8], eax
0x0042443f  test     eax, eax
0x00424441  je       0x4244ce
0x00424447  mov      dword ptr [eax], 1
0x0042444d  mov      eax, dword ptr [esi + 8]
0x00424450  mov      dword ptr [eax + 4], 0x6000000
0x00424457  mov      eax, dword ptr [esi + 8]
0x0042445a  mov      dword ptr [eax + 0x10], 0
0x00424461  mov      eax, dword ptr [esi + 8]
0x00424464  mov      dword ptr [eax + 0x14], 0
0x0042446b  mov      eax, dword ptr [esi + 8]
0x0042446e  mov      dword ptr [eax + 0xc], 0x10005
0x00424475  mov      dword ptr [eax + 8], 0x90000
0x0042447c  mov      eax, dword ptr [esi + 8]
0x0042447f  mov      dword ptr [eax + 0x18], 0
0x00424486  push     0x4bde7a
0x0042448b  push     0
0x0042448d  push     1
0x0042448f  push     edi
0x00424490  call     dword ptr [0x4cbf40]
0x00424496  mov      dword ptr [esi + 0x10], eax
0x00424499  test     eax, eax
0x0042449b  je       0x4244ce
0x0042449d  push     0x4bd362
0x004244a2  push     0
0x004244a4  push     1
0x004244a6  push     edi
0x004244a7  call     dword ptr [0x4cbf40]
0x004244ad  mov      dword ptr [esi + 0x14], eax
0x004244b0  test     eax, eax
0x004244b2  je       0x4244ce
0x004244b4  push     0x4bde36
0x004244b9  push     0
0x004244bb  push     1
0x004244bd  push     edi
0x004244be  call     dword ptr [0x4cbf40]
0x004244c4  mov      dword ptr [esi + 0x18], eax
0x004244c7  test     eax, eax
0x004244c9  setne    bl
0x004244cc  jmp      0x4244d0
0x004244ce  xor      ebx, ebx
0x004244d0  push     dword ptr [ebp - 0x18]
0x004244d3  call     dword ptr [0x4cc0c0]
0x004244d9  jmp      0x4244dd
0x004244db  xor      ebx, ebx
0x004244dd  mov      eax, dword ptr [ebp - 0x10]
0x004244e0  xor      eax, ebp
0x004244e2  mov      ecx, dword ptr [0x4d2340]
0x004244e8  cmp      ecx, eax
0x004244ea  jne      0x4244f6
0x004244ec  mov      eax, ebx
0x004244ee  add      esp, 0x10
0x004244f1  pop      esi
0x004244f2  pop      edi
0x004244f3  pop      ebx
0x004244f4  pop      ebp
0x004244f5  ret      
0x004244f6  mov      ecx, dword ptr [ebp - 0x10]
0x004244f9  xor      ecx, ebp
0x004244fb  call     0x44c771
0x00424500  mov      eax, dword ptr [ecx + 0xc]
0x00424503  test     eax, eax
0x00424505  je       0x424512
0x00424507  push     ebp
0x00424508  mov      ebp, esp
0x0042450a  push     eax
0x0042450b  call     dword ptr [0x4cc110]
0x00424511  pop      ebp
0x00424512  ret      
0x00424513  int3     
0x00424514  int3     
0x00424515  int3     
0x00424516  int3     
0x00424517  int3     
0x00424518  int3     
0x00424519  int3     
0x0042451a  int3     
0x0042451b  int3     
0x0042451c  int3     
0x0042451d  int3     
0x0042451e  int3     
0x0042451f  int3     
0x00424520  push     ebp
0x00424521  mov      ebp, esp
0x00424523  push     ebx
0x00424524  push     edi
0x00424525  push     esi
0x00424526  sub      esp, 0x3c
0x00424529  mov      dword ptr [ebp - 0x1c], esp
0x0042452c  mov      dword ptr [ebp - 0x10], 0xffffffff
0x00424533  lea      eax, [ebp - 0x18]
0x00424536  mov      dword ptr [ebp - 0x14], 0x42a130
0x0042453d  mov      edx, dword ptr fs:[0]
0x00424544  mov      dword ptr [ebp - 0x18], edx
0x00424547  mov      dword ptr fs:[0], eax
0x0042454d  xorps    xmm0, xmm0
0x00424550  movups   xmmword ptr [ebp - 0x48], xmm0
0x00424554  mov      dword ptr [ebp - 0x38], 0
0x0042455b  mov      dword ptr [ebp - 0x34], 7
0x00424562  mov      eax, dword ptr [ecx + 0xc]
0x00424565  mov      dword ptr [ebp - 0x30], eax
0x00424568  mov      eax, dword ptr [ecx]
0x0042456a  mov      dword ptr [ebp - 0x2c], eax
0x0042456d  mov      dword ptr [ebp - 0x20], ecx
0x00424570  mov      eax, dword ptr [ecx + 0x10]
0x00424573  mov      dword ptr [ebp - 0x28], eax
0x00424576  mov      dword ptr [ebp - 0x24], 0
0x0042457d  xor      ecx, ecx
0x0042457f  nop      
0x00424580  test     cl, 1
0x00424583  jne      0x4245d3
0x00424585  cmp      dword ptr [ebp - 0x24], 0x31
0x00424589  ja       0x4245d3
0x0042458b  push     -1
0x0042458d  push     0
0x0042458f  lea      eax, [ebp - 0x30]
0x00424592  push     eax
0x00424593  push     3
0x00424595  call     dword ptr [0x4cc164]
0x0042459b  cmp      eax, 2
0x0042459e  jne      0x4245c0
0x004245a0  mov      dword ptr [ebp - 0x10], 0
0x004245a7  mov      ecx, dword ptr [ebp - 0x20]
0x004245aa  lea      eax, [ebp - 0x48]
0x004245ad  push     eax
0x004245ae  call     0x4246f0
0x004245b3  mov      cl, 1
0x004245b5  test     al, al
0x004245b7  jne      0x424580
0x004245b9  jmp      0x42466e
0x004245be  nop      
0x004245c0  jb       0x42466e
0x004245c6  push     0x64
0x004245c8  call     dword ptr [0x4cc128]
0x004245ce  inc      dword ptr [ebp - 0x24]
0x004245d1  jmp      0x42457d
0x004245d3  test     cl, 1
0x004245d6  je       0x42466e
0x004245dc  mov      eax, dword ptr [ebp - 0x20]
0x004245df  mov      eax, dword ptr [eax + 0x18]
0x004245e2  mov      dword ptr [ebp - 0x28], eax
0x004245e5  mov      esi, 0xffffffff
0x004245ea  nop      word ptr [eax + eax]
0x004245f0  push     -1
0x004245f2  push     0
0x004245f4  lea      eax, [ebp - 0x30]
0x004245f7  push     eax
0x004245f8  push     3
0x004245fa  call     dword ptr [0x4cc164]
0x00424600  cmp      eax, 2
0x00424603  jb       0x42466e
0x00424605  je       0x424617
0x00424607  push     0x64
0x00424609  call     dword ptr [0x4cc128]
0x0042460f  inc      esi
0x00424610  cmp      esi, 0x30
0x00424613  jbe      0x4245f0
0x00424615  jmp      0x42466e
0x00424617  mov      eax, dword ptr [ebp - 0x20]
0x0042461a  mov      eax, dword ptr [eax + 8]
0x0042461d  mov      eax, dword ptr [eax + 0x10]
0x00424620  test     eax, eax
0x00424622  je       0x42466e
0x00424624  push     eax
0x00424625  push     0
0x00424627  push     0x101000
0x0042462c  call     dword ptr [0x4cc0d8]
0x00424632  mov      dword ptr [ebp - 0x24], eax
0x00424635  test     eax, eax
0x00424637  je       0x42466e
0x00424639  mov      dword ptr [ebp - 0x10], 0
0x00424640  call     0x4250a0
0x00424645  cmp      eax, 2
0x00424648  jne      0x42465d
0x0042464a  push     1
0x0042464c  push     0
0x0042464e  push     0
0x00424650  push     0x4253c0
0x00424655  call     0x413e20
0x0042465a  add      esp, 0x10
0x0042465d  push     dword ptr [ebp - 0x24]
0x00424660  mov      eax, dword ptr [ebp - 0x20]
0x00424663  push     dword ptr [eax + 0xc]
0x00424666  call     0x4253e0
0x0042466b  add      esp, 8
0x0042466e  mov      eax, dword ptr [ebp - 0x34]
0x00424671  cmp      eax, 8
0x00424674  jb       0x4246a8
0x00424676  mov      ecx, dword ptr [ebp - 0x48]
0x00424679  lea      esi, [eax*2 + 2]
0x00424680  cmp      esi, 0x1000
0x00424686  jb       0x42469e
0x00424688  mov      edx, dword ptr [ecx - 4]
0x0042468b  add      ecx, -4
0x0042468e  sub      ecx, edx
0x00424690  cmp      ecx, 0x20
0x00424693  jae      0x4246b9
0x00424695  add      eax, eax
0x00424697  add      eax, 0x25
0x0042469a  mov      esi, eax
0x0042469c  mov      ecx, edx
0x0042469e  push     esi
0x0042469f  push     ecx
0x004246a0  call     0x44c724
0x004246a5  add      esp, 8
0x004246a8  mov      eax, dword ptr [ebp - 0x18]
0x004246ab  mov      dword ptr fs:[0], eax
0x004246b1  add      esp, 0x3c
0x004246b4  pop      esi
0x004246b5  pop      edi
0x004246b6  pop      ebx
0x004246b7  pop      ebp
0x004246b8  ret      
0x004246b9  sub      esp, 0x14
0x004246bc  xorps    xmm0, xmm0
0x004246bf  movups   xmmword ptr [esp], xmm0
0x004246c3  mov      dword ptr [esp + 0x10], 0
0x004246cb  call     0x495efa
0x004246d0  push     ebp
0x004246d1  sub      esp, 0x14
0x004246d4  add      ebp, 0xc
0x004246d7  lea      ecx, [ebp - 0x48]
0x004246da  call     0x404960
0x004246df  add      esp, 0x14
0x004246e2  pop      ebp
0x004246e3  ret      
0x004246e4  int3     
0x004246e5  int3     
0x004246e6  int3     
0x004246e7  int3     
0x004246e8  int3     
0x004246e9  int3     
0x004246ea  int3     
0x004246eb  int3     
0x004246ec  int3     
0x004246ed  int3     
0x004246ee  int3     
0x004246ef  int3     
0x004246f0  push     ebp
0x004246f1  mov      ebp, esp
0x004246f3  push     ebx
0x004246f4  push     edi
0x004246f5  push     esi
0x004246f6  sub      esp, 0xb8
0x004246fc  mov      esi, dword ptr [ebp + 8]
0x004246ff  mov      dword ptr [ebp - 0x1c], esp
0x00424702  mov      dword ptr [ebp - 0x10], 0xffffffff
0x00424709  lea      eax, [ebp - 0x18]
0x0042470c  mov      dword ptr [ebp - 0x14], 0x42a140
0x00424713  mov      edx, dword ptr fs:[0]
0x0042471a  mov      dword ptr [ebp - 0x18], edx
0x0042471d  mov      dword ptr fs:[0], eax
0x00424723  xorps    xmm0, xmm0
0x00424726  movups   xmmword ptr [ebp - 0x3c], xmm0
0x0042472a  mov      dword ptr [ebp - 0x2c], 0
0x00424731  mov      dword ptr [ebp - 0x28], 7
0x00424738  movups   xmmword ptr [ebp - 0xc0], xmm0
0x0042473f  mov      dword ptr [ebp - 0xb0], 0
0x00424749  mov      dword ptr [ebp - 0xac], 7
0x00424753  mov      dword ptr [ebp - 0x24], ecx
0x00424756  mov      eax, dword ptr [ecx + 8]
0x00424759  mov      eax, dword ptr [eax + 0x18]
0x0042475c  mov      dword ptr [ebp - 0x20], eax
0x0042475f  mov      dword ptr [esi + 0x10], 0
0x00424766  cmp      dword ptr [esi + 0x14], 8
0x0042476a  mov      eax, esi
0x0042476c  jb       0x424770
0x0042476e  mov      eax, dword ptr [esi]
0x00424770  mov      word ptr [eax], 0
0x00424775  xorps    xmm1, xmm1
0x00424778  movsd    qword ptr [ebp - 0x94], xmm1
0x00424780  movups   xmmword ptr [ebp - 0xa4], xmm0
0x00424787  mov      dword ptr [ebp - 0x10], 0
0x0042478e  lea      ecx, [ebp - 0xa4]
0x00424794  push     0x14
0x00424796  push     0x4bd24c
0x0042479b  call     0x405940
0x004247a0  mov      dword ptr [ebp - 0x10], 5
0x004247a7  lea      eax, [ebp - 0xc0]
0x004247ad  push     eax
0x004247ae  lea      eax, [ebp - 0xa4]
0x004247b4  push     eax
0x004247b5  call     0x430f00
0x004247ba  add      esp, 8
```

## 5. bdll source classification

**Classification: `embedded .rdata blob (decrypted at runtime)`**

No resource / file API calls were observed in the creator fn's first 0x400 bytes. The bdll image is most likely stored as an encrypted blob in `.rdata` and decrypted into the mapped view at runtime (copy via `memcpy` / `rep movsd`, decrypt via a crypto primitive called from the fn body).

## 6. MapViewOfFile call sites (global list)

| call VA | variant | enclosing fn |
|---|---|---|
| `0x00424436` | `MapViewOfFile` | `0x004243c0` |

## Reproducibility

```bash
python svc_shared_section_creator.py
```
