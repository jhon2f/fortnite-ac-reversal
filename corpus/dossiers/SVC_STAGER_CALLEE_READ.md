# svc.exe - Stage 88: stager-callee bdll ReadFile into shared view

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

Prior stages pinned:

- stager fn:   `0x004246f0` (size 0xcc4)
- stager opens `EasyAntiCheat_EOSSys` (CreateFileW x4 inside stager)
- stager signals SetEvent@`0x00424eff` ([section+0x10] ready-event)
- shared-view ptr stored at `[esi+8]` by Stage 58's MapViewOfFile
- Stage 78: 0 ReadFile sites inside stager body (handle handed off to callee)

## 1. E8 callees of stager fn

Total E8 call sites in stager: **57**  (unique targets: **26**)

| target | size | src | call sites | IAT calls | ReadFile | GetFileSize* | SetFilePtr* | CloseHandle | crypto | [esi+N] refs |
|---|---|---|---|---|---|---|---|---|---|---|
| `0x00401110` | 0x67 | fn-table | 0x4253aa | 0 | no | no | no | no | 0 | 4 |
| `0x00404960` | 0x73 | fn-table | 0x424cff 0x424d6d 0x424dd6 ... | 0 | no | no | no | no | 0 | 4 |
| `0x00405940` | 0xe7 | fn-table | 0x42479b 0x42482a | 0 | no | no | no | no | 0 | 5 |
| `0x0040b4b0` | 0x12a | fn-table | 0x4248e1 0x424915 | 0 | no | no | no | no | 0 | 0 |
| `0x0040b5e0` | 0x11b | fn-table | 0x4251dc | 0 | no | no | no | no | 0 | 9 |
| `0x0040f110` | 0x32 | fn-table | 0x424d40 | 0 | no | no | no | no | 0 | 0 |
| `0x0041dfc0` | 0xad | fn-table | 0x424cf8 0x424dcf | 0 | no | no | no | no | 0 | 5 |
| `0x00423aa0` | 0x282 | fn-table | 0x424cb8 | 0 | no | no | no | no | 0 | 0 |
| `0x004284d0` | 0x302 | fn-table | 0x424fa2 | 10 | no | no | no | no | 0 | 0 |
| `0x004287e0` | 0x23c | fn-table | 0x424e2c | 0 | no | no | no | no | 0 | 6 |
| `0x00428a20` | 0x103 | fn-table | 0x424e60 0x42502d | 0 | no | no | no | no | 0 | 11 |
| `0x00428b30` | 0xfc | fn-table | 0x4250d7 0x425132 0x425326 | 2 | no | no | no | no | 0 | 0 |
| `0x00429b50` | 0x4cc | fn-table | 0x424e55 | 0 | no | no | no | no | 0 | 1 |
| `0x0042a590` | 0x154 | fn-table | 0x424aca 0x424c4f 0x424ce6 ... | 0 | no | no | no | no | 0 | 0 |
| `0x00430bc0` | 0x33e | fn-table | 0x424844 | 6 | no | no | no | no | 0 | 3 |
| `0x00430f00` | 0x273 | fn-table | 0x4247b5 | 7 | no | no | no | no | 0 | 14 |
| `0x00431a30` | 0x367 | fn-table | 0x424a23 | 5 | no | no | no | no | 0 | 39 |
| `0x00431f50` | 0xa18 | fn-table | 0x424d5e | 18 | no | no | no | yes | 0 | 6 |
| `0x00432b60` | 0x144 | fn-table | 0x4250de | 4 | no | no | no | no | 0 | 0 |
| `0x0044c724` | 0xe2 | fn-table | 0x4247f9 0x42488a 0x424b18 ... | 3 | no | no | no | no | 0 | 4 |
| `0x00495efa` | 0x7f0 | fn-table | 0x424fd9 0x425382 | 16 | **yes** | no | no | no | 0 | 4 |
| `0x0049be60` | 0x1ab | fn-table | 0x424eae | 0 | no | no | no | no | 0 | 6 |
| `0x004afdf0` | 0x400 | fallback | 0x425113 | 0 | no | no | no | no | 0 | 0 |
| `0x004afdf6` | 0x400 | fallback | 0x425178 | 0 | no | no | no | no | 0 | 0 |
| `0x004afdfc` | 0x400 | fallback | 0x425186 0x425225 0x42522d ... | 0 | no | no | no | no | 0 | 0 |
| `0x004afe02` | 0x400 | fallback | 0x4251b4 0x42520d | 0 | no | no | no | no | 0 | 0 |

## 2. Callees containing a ReadFile IAT call

| candidate | ReadFile sites | GetFileSizeEx | SetFilePointer | CloseHandle | crypto adj |
|---|---|---|---|---|---|
| `0x00495efa` | 1 | 0 | 0 | 0 | 0 |

## 3. Populate fn

- **populate fn VA**     : `0x00495efa`
- **body size**          : 0x7f0 bytes
- **size source**        : fn-table
- **stager call sites**  : `0x00424fd9`, `0x00425382`

### 3a. IAT calls in populate fn

| VA | DLL | API |
|---|---|---|
| `0x00495efc` | `KERNEL32.dll` | `IsProcessorFeaturePresent` |
| `0x00495f1f` | `KERNEL32.dll` | `GetCurrentProcess` |
| `0x00495f26` | `KERNEL32.dll` | `TerminateProcess` |
| `0x00496026` | `KERNEL32.dll` | `IsDebuggerPresent` |
| `0x00496030` | `KERNEL32.dll` | `SetUnhandledExceptionFilter` |
| `0x0049603d` | `KERNEL32.dll` | `UnhandledExceptionFilter` |
| `0x004960fe` | `KERNEL32.dll` | `GetLastError` |
| `0x0049610d` | `KERNEL32.dll` | `SetLastError` |
| `0x004961c8` | `KERNEL32.dll` | `DeleteCriticalSection` |
| `0x004961f0` | `KERNEL32.dll` | `EnterCriticalSection` |
| `0x00496207` | `KERNEL32.dll` | `LeaveCriticalSection` |
| `0x004965a8` | `KERNEL32.dll` | `GetConsoleMode` |
| `0x004965c8` | `KERNEL32.dll` | `ReadConsoleW` |
| `0x004965d2` | `KERNEL32.dll` | `GetLastError` |
| `0x0049660e` | `KERNEL32.dll` | `ReadFile` |
| `0x00496674` | `KERNEL32.dll` | `GetLastError` |

### 3b. ReadFile site arg resolution

ReadFile @ `0x0049660e` (n_pushes = 5):

- hFile                = `0`
- lpBuffer             = `eax`
- nNumberOfBytesToRead = `ebx` (register/dynamic - size derived at runtime)
- lpNumberOfBytesRead  = `ebx`
- lpOverlapped         = `dword ptr [ebp - 0x14]`

### 3c. `[esi+N]` field refs (shared-section struct access)

- `0x004960f8  cmp byte ptr [esi + 8], 0`
- `0x00496104  and dword ptr [esi + 4], 0`
- `0x00496109  mov byte ptr [esi + 8], 1`
- `0x00496117  mov eax, dword ptr [esi + 4]`

### 3d. File-size derivation adjacency

_no GetFileSize/SetFilePointer calls - size may come from a header prefix read at a prior ReadFile, or from the section size constant (0x6000000)_

### 3e. Integrity / crypto-check adjacency

_no Hash/Verify/Decrypt/Crypt/Sign IAT calls inside the populate fn - integrity verification is not present at this level; it may occur higher in the stager, lower in a grandchild callee, or inline (SHA256 implemented in-situ)._

### 3f. Full populate-fn disasm

```
0x00495efa  6a17              push     0x17
0x00495efc  ff1584c04c00      call     dword ptr [0x4cc084]
0x00495f02  85c0              test     eax, eax
0x00495f04  7405              je       0x495f0b
0x00495f06  6a05              push     5
0x00495f08  59                pop      ecx
0x00495f09  cd29              int      0x29
0x00495f0b  56                push     esi
0x00495f0c  6a01              push     1
0x00495f0e  be170400c0        mov      esi, 0xc0000417
0x00495f13  56                push     esi
0x00495f14  6a02              push     2
0x00495f16  e813000000        call     0x495f2e
0x00495f1b  83c40c            add      esp, 0xc
0x00495f1e  56                push     esi
0x00495f1f  ff15ccbf4c00      call     dword ptr [0x4cbfcc]
0x00495f25  50                push     eax
0x00495f26  ff1538c14c00      call     dword ptr [0x4cc138]
0x00495f2c  5e                pop      esi
0x00495f2d  c3                ret      
0x00495f2e  8bff              mov      edi, edi
0x00495f30  55                push     ebp
0x00495f31  8bec              mov      ebp, esp
0x00495f33  81ec28030000      sub      esp, 0x328
0x00495f39  a140234d00        mov      eax, dword ptr [0x4d2340]
0x00495f3e  33c5              xor      eax, ebp
0x00495f40  8945fc            mov      dword ptr [ebp - 4], eax
0x00495f43  837d08ff          cmp      dword ptr [ebp + 8], -1
0x00495f47  57                push     edi
0x00495f48  7409              je       0x495f53
0x00495f4a  ff7508            push     dword ptr [ebp + 8]
0x00495f4d  e8fb44fdff        call     0x46a44d
0x00495f52  59                pop      ecx
0x00495f53  6a50              push     0x50
0x00495f55  8d85e0fcffff      lea      eax, [ebp - 0x320]
0x00495f5b  6a00              push     0
0x00495f5d  50                push     eax
0x00495f5e  e83dfdfeff        call     0x485ca0
0x00495f63  68cc020000        push     0x2cc
0x00495f68  8d8530fdffff      lea      eax, [ebp - 0x2d0]
0x00495f6e  6a00              push     0
0x00495f70  50                push     eax
0x00495f71  e82afdfeff        call     0x485ca0
0x00495f76  8d85e0fcffff      lea      eax, [ebp - 0x320]
0x00495f7c  83c418            add      esp, 0x18
0x00495f7f  8985d8fcffff      mov      dword ptr [ebp - 0x328], eax
0x00495f85  8d8530fdffff      lea      eax, [ebp - 0x2d0]
0x00495f8b  8985dcfcffff      mov      dword ptr [ebp - 0x324], eax
0x00495f91  8985e0fdffff      mov      dword ptr [ebp - 0x220], eax
0x00495f97  898ddcfdffff      mov      dword ptr [ebp - 0x224], ecx
0x00495f9d  8995d8fdffff      mov      dword ptr [ebp - 0x228], edx
0x00495fa3  899dd4fdffff      mov      dword ptr [ebp - 0x22c], ebx
0x00495fa9  89b5d0fdffff      mov      dword ptr [ebp - 0x230], esi
0x00495faf  89bdccfdffff      mov      dword ptr [ebp - 0x234], edi
0x00495fb5  668c95f8fdffff    mov      word ptr [ebp - 0x208], ss
0x00495fbc  668c8decfdffff    mov      word ptr [ebp - 0x214], cs
0x00495fc3  668c9dc8fdffff    mov      word ptr [ebp - 0x238], ds
0x00495fca  668c85c4fdffff    mov      word ptr [ebp - 0x23c], es
0x00495fd1  668ca5c0fdffff    mov      word ptr [ebp - 0x240], fs
0x00495fd8  668cadbcfdffff    mov      word ptr [ebp - 0x244], gs
0x00495fdf  9c                pushfd   
0x00495fe0  8f85f0fdffff      pop      dword ptr [ebp - 0x210]
0x00495fe6  8b4504            mov      eax, dword ptr [ebp + 4]
0x00495fe9  8985e8fdffff      mov      dword ptr [ebp - 0x218], eax
0x00495fef  8d4504            lea      eax, [ebp + 4]
0x00495ff2  8985f4fdffff      mov      dword ptr [ebp - 0x20c], eax
0x00495ff8  c78530fdffff01000100  mov      dword ptr [ebp - 0x2d0], 0x10001
0x00496002  8b40fc            mov      eax, dword ptr [eax - 4]
0x00496005  8985e4fdffff      mov      dword ptr [ebp - 0x21c], eax
0x0049600b  8b450c            mov      eax, dword ptr [ebp + 0xc]
0x0049600e  8985e0fcffff      mov      dword ptr [ebp - 0x320], eax
0x00496014  8b4510            mov      eax, dword ptr [ebp + 0x10]
0x00496017  8985e4fcffff      mov      dword ptr [ebp - 0x31c], eax
0x0049601d  8b4504            mov      eax, dword ptr [ebp + 4]
0x00496020  8985ecfcffff      mov      dword ptr [ebp - 0x314], eax
0x00496026  ff1580c04c00      call     dword ptr [0x4cc080]
0x0049602c  6a00              push     0
0x0049602e  8bf8              mov      edi, eax
0x00496030  ff1524c14c00      call     dword ptr [0x4cc124]
0x00496036  8d85d8fcffff      lea      eax, [ebp - 0x328]
0x0049603c  50                push     eax
0x0049603d  ff1550c14c00      call     dword ptr [0x4cc150]
0x00496043  85c0              test     eax, eax
0x00496045  7513              jne      0x49605a
0x00496047  85ff              test     edi, edi
0x00496049  750f              jne      0x49605a
0x0049604b  837d08ff          cmp      dword ptr [ebp + 8], -1
0x0049604f  7409              je       0x49605a
0x00496051  ff7508            push     dword ptr [ebp + 8]
0x00496054  e8f443fdff        call     0x46a44d
0x00496059  59                pop      ecx
0x0049605a  8b4dfc            mov      ecx, dword ptr [ebp - 4]
0x0049605d  33cd              xor      ecx, ebp
0x0049605f  5f                pop      edi
0x00496060  e80c67fbff        call     0x44c771
0x00496065  c9                leave    
0x00496066  c3                ret      
0x00496067  8bff              mov      edi, edi
0x00496069  55                push     ebp
0x0049606a  8bec              mov      ebp, esp
0x0049606c  8b4508            mov      eax, dword ptr [ebp + 8]
0x0049606f  a354534d00        mov      dword ptr [0x4d5354], eax
0x00496074  5d                pop      ebp
0x00496075  c3                ret      
0x00496076  8bff              mov      edi, edi
0x00496078  55                push     ebp
0x00496079  8bec              mov      ebp, esp
0x0049607b  56                push     esi
0x0049607c  57                push     edi
0x0049607d  8b7d1c            mov      edi, dword ptr [ebp + 0x1c]
0x00496080  8b07              mov      eax, dword ptr [edi]
0x00496082  85c0              test     eax, eax
0x00496084  750b              jne      0x496091
0x00496086  8bcf              mov      ecx, edi
0x00496088  e8b331ffff        call     0x489240
0x0049608d  85c0              test     eax, eax
0x0049608f  742a              je       0x4960bb
0x00496091  8bb05c030000      mov      esi, dword ptr [eax + 0x35c]
0x00496097  85f6              test     esi, esi
0x00496099  7420              je       0x4960bb
0x0049609b  ff7518            push     dword ptr [ebp + 0x18]
0x0049609e  ff7514            push     dword ptr [ebp + 0x14]
0x004960a1  ff7510            push     dword ptr [ebp + 0x10]
0x004960a4  ff750c            push     dword ptr [ebp + 0xc]
0x004960a7  ff7508            push     dword ptr [ebp + 8]
0x004960aa  8bce              mov      ecx, esi
0x004960ac  ff15d8b94c00      call     dword ptr [0x4cb9d8]
0x004960b2  ffd6              call     esi
0x004960b4  83c414            add      esp, 0x14
0x004960b7  5f                pop      edi
0x004960b8  5e                pop      esi
0x004960b9  5d                pop      ebp
0x004960ba  c3                ret      
0x004960bb  8bcf              mov      ecx, edi
0x004960bd  e831000000        call     0x4960f3
0x004960c2  ff7518            push     dword ptr [ebp + 0x18]
0x004960c5  8b0d40234d00      mov      ecx, dword ptr [0x4d2340]
0x004960cb  ff7514            push     dword ptr [ebp + 0x14]
0x004960ce  8b348554534d00    mov      esi, dword ptr [eax*4 + 0x4d5354]
0x004960d5  83e11f            and      ecx, 0x1f
0x004960d8  ff7510            push     dword ptr [ebp + 0x10]
0x004960db  333540234d00      xor      esi, dword ptr [0x4d2340]
0x004960e1  ff750c            push     dword ptr [ebp + 0xc]
0x004960e4  d3ce              ror      esi, cl
0x004960e6  ff7508            push     dword ptr [ebp + 8]
0x004960e9  85f6              test     esi, esi
0x004960eb  75bd              jne      0x4960aa
0x004960ed  e808feffff        call     0x495efa
0x004960f2  cc                int3     
0x004960f3  8bff              mov      edi, edi
0x004960f5  56                push     esi
0x004960f6  8bf1              mov      esi, ecx
0x004960f8  807e0800          cmp      byte ptr [esi + 8], 0
0x004960fc  7519              jne      0x496117
0x004960fe  ff1508c04c00      call     dword ptr [0x4cc008]
0x00496104  83660400          and      dword ptr [esi + 4], 0
0x00496108  50                push     eax
0x00496109  c6460801          mov      byte ptr [esi + 8], 1
0x0049610d  ff151cc14c00      call     dword ptr [0x4cc11c]
0x00496113  33c0              xor      eax, eax
0x00496115  5e                pop      esi
0x00496116  c3                ret      
0x00496117  8b4604            mov      eax, dword ptr [esi + 4]
0x0049611a  5e                pop      esi
0x0049611b  c3                ret      
0x0049611c  8bff              mov      edi, edi
0x0049611e  55                push     ebp
0x0049611f  8bec              mov      ebp, esp
0x00496121  83ec28            sub      esp, 0x28
0x00496124  8d4dd8            lea      ecx, [ebp - 0x28]
0x00496127  6a00              push     0
0x00496129  e8b22fffff        call     0x4890e0
0x0049612e  8d45d8            lea      eax, [ebp - 0x28]
0x00496131  50                push     eax
0x00496132  ff7518            push     dword ptr [ebp + 0x18]
0x00496135  ff7514            push     dword ptr [ebp + 0x14]
0x00496138  ff7510            push     dword ptr [ebp + 0x10]
0x0049613b  ff750c            push     dword ptr [ebp + 0xc]
0x0049613e  ff7508            push     dword ptr [ebp + 8]
0x00496141  e830ffffff        call     0x496076
0x00496146  83c418            add      esp, 0x18
0x00496149  8d4dd8            lea      ecx, [ebp - 0x28]
0x0049614c  e8ef2fffff        call     0x489140
0x00496151  c9                leave    
0x00496152  c3                ret      
0x00496153  cc                int3     
0x00496154  cc                int3     
0x00496155  cc                int3     
0x00496156  cc                int3     
0x00496157  cc                int3     
0x00496158  cc                int3     
0x00496159  cc                int3     
0x0049615a  cc                int3     
0x0049615b  cc                int3     
0x0049615c  cc                int3     
0x0049615d  cc                int3     
0x0049615e  cc                int3     
0x0049615f  cc                int3     
0x00496160  8bff              mov      edi, edi
0x00496162  56                push     esi
0x00496163  57                push     edi
0x00496164  bf58534d00        mov      edi, 0x4d5358
0x00496169  33f6              xor      esi, esi
0x0049616b  6a00              push     0
0x0049616d  68a00f0000        push     0xfa0
0x00496172  57                push     edi
0x00496173  e8d2960000        call     0x49f84a
0x00496178  85c0              test     eax, eax
0x0049617a  7418              je       0x496194
0x0049617c  ff05c0544d00      inc      dword ptr [0x4d54c0]
0x00496182  83c618            add      esi, 0x18
0x00496185  83c718            add      edi, 0x18
0x00496188  81fe68010000      cmp      esi, 0x168
0x0049618e  72db              jb       0x49616b
0x00496190  b001              mov      al, 1
0x00496192  eb0a              jmp      0x49619e
0x00496194  6a00              push     0
0x00496196  e815000000        call     0x4961b0
0x0049619b  59                pop      ecx
0x0049619c  32c0              xor      al, al
0x0049619e  5f                pop      edi
0x0049619f  5e                pop      esi
0x004961a0  c3                ret      
0x004961a1  cc                int3     
0x004961a2  cc                int3     
0x004961a3  cc                int3     
0x004961a4  cc                int3     
0x004961a5  cc                int3     
0x004961a6  cc                int3     
0x004961a7  cc                int3     
0x004961a8  cc                int3     
0x004961a9  cc                int3     
0x004961aa  cc                int3     
0x004961ab  cc                int3     
0x004961ac  cc                int3     
0x004961ad  cc                int3     
0x004961ae  cc                int3     
0x004961af  cc                int3     
0x004961b0  8bff              mov      edi, edi
0x004961b2  56                push     esi
0x004961b3  8b35c0544d00      mov      esi, dword ptr [0x4d54c0]
0x004961b9  85f6              test     esi, esi
0x004961bb  7420              je       0x4961dd
0x004961bd  6bc618            imul     eax, esi, 0x18
0x004961c0  57                push     edi
0x004961c1  8db840534d00      lea      edi, [eax + 0x4d5340]
0x004961c7  57                push     edi
0x004961c8  ff1554bf4c00      call     dword ptr [0x4cbf54]
0x004961ce  ff0dc0544d00      dec      dword ptr [0x4d54c0]
0x004961d4  83ef18            sub      edi, 0x18
0x004961d7  83ee01            sub      esi, 1
0x004961da  75eb              jne      0x4961c7
0x004961dc  5f                pop      edi
0x004961dd  b001              mov      al, 1
0x004961df  5e                pop      esi
0x004961e0  c3                ret      
0x004961e1  8bff              mov      edi, edi
0x004961e3  55                push     ebp
0x004961e4  8bec              mov      ebp, esp
0x004961e6  6b450818          imul     eax, dword ptr [ebp + 8], 0x18
0x004961ea  0558534d00        add      eax, 0x4d5358
0x004961ef  50                push     eax
0x004961f0  ff1564bf4c00      call     dword ptr [0x4cbf64]
0x004961f6  5d                pop      ebp
0x004961f7  c3                ret      
0x004961f8  8bff              mov      edi, edi
0x004961fa  55                push     ebp
0x004961fb  8bec              mov      ebp, esp
0x004961fd  6b450818          imul     eax, dword ptr [ebp + 8], 0x18
0x00496201  0558534d00        add      eax, 0x4d5358
0x00496206  50                push     eax
0x00496207  ff15acc04c00      call     dword ptr [0x4cc0ac]
0x0049620d  5d                pop      ebp
0x0049620e  c3                ret      
0x0049620f  e877980000        call     0x49fa8b
0x00496214  6a04              push     4
0x00496216  e8c6ffffff        call     0x4961e1
0x0049621b  59                pop      ecx
0x0049621c  c3                ret      
0x0049621d  6a04              push     4
0x0049621f  e8d4ffffff        call     0x4961f8
0x00496224  59                pop      ecx
0x00496225  c3                ret      
0x00496226  6a14              push     0x14
0x00496228  68180a4d00        push     0x4d0a18
0x0049622d  e8ee43fdff        call     0x46a620
0x00496232  8b7508            mov      esi, dword ptr [ebp + 8]
0x00496235  83fefe            cmp      esi, -2
0x00496238  751b              jne      0x496255
0x0049623a  e872e7ffff        call     0x4949b1
0x0049623f  832000            and      dword ptr [eax], 0
0x00496242  e855e7ffff        call     0x49499c
0x00496247  c70009000000      mov      dword ptr [eax], 9
0x0049624d  83c8ff            or       eax, 0xffffffff
0x00496250  e9cc000000        jmp      0x496321
0x00496255  85f6              test     esi, esi
0x00496257  780d              js       0x496266
0x00496259  3b3560584d00      cmp      esi, dword ptr [0x4d5860]
0x0049625f  7305              jae      0x496266
0x00496261  33c0              xor      eax, eax
0x00496263  40                inc      eax
0x00496264  eb02              jmp      0x496268
0x00496266  33c0              xor      eax, eax
0x00496268  85c0              test     eax, eax
0x0049626a  751a              jne      0x496286
0x0049626c  e840e7ffff        call     0x4949b1
0x00496271  832000            and      dword ptr [eax], 0
0x00496274  e823e7ffff        call     0x49499c
0x00496279  c70009000000      mov      dword ptr [eax], 9
0x0049627f  e866fcffff        call     0x495eea
0x00496284  ebc7              jmp      0x49624d
0x00496286  8bce              mov      ecx, esi
0x00496288  c1f906            sar      ecx, 6
0x0049628b  894de0            mov      dword ptr [ebp - 0x20], ecx
0x0049628e  8bc6              mov      eax, esi
0x00496290  83e03f            and      eax, 0x3f
0x00496293  6bd038            imul     edx, eax, 0x38
0x00496296  8955dc            mov      dword ptr [ebp - 0x24], edx
0x00496299  8b048d60564d00    mov      eax, dword ptr [ecx*4 + 0x4d5660]
0x004962a0  f644102801        test     byte ptr [eax + edx + 0x28], 1
0x004962a5  74c5              je       0x49626c
0x004962a7  817d10ffffff7f    cmp      dword ptr [ebp + 0x10], 0x7fffffff
0x004962ae  7615              jbe      0x4962c5
0x004962b0  e8fce6ffff        call     0x4949b1
0x004962b5  832000            and      dword ptr [eax], 0
0x004962b8  e8dfe6ffff        call     0x49499c
0x004962bd  c70016000000      mov      dword ptr [eax], 0x16
0x004962c3  ebba              jmp      0x49627f
0x004962c5  56                push     esi
0x004962c6  e8861c0100        call     0x4a7f51
0x004962cb  59                pop      ecx
0x004962cc  83cbff            or       ebx, 0xffffffff
0x004962cf  895de4            mov      dword ptr [ebp - 0x1c], ebx
0x004962d2  8365fc00          and      dword ptr [ebp - 4], 0
0x004962d6  8b45e0            mov      eax, dword ptr [ebp - 0x20]
0x004962d9  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x004962e0  8b4ddc            mov      ecx, dword ptr [ebp - 0x24]
0x004962e3  f644082801        test     byte ptr [eax + ecx + 0x28], 1
0x004962e8  7515              jne      0x4962ff
0x004962ea  e8ade6ffff        call     0x49499c
0x004962ef  c70009000000      mov      dword ptr [eax], 9
0x004962f5  e8b7e6ffff        call     0x4949b1
0x004962fa  832000            and      dword ptr [eax], 0
0x004962fd  eb14              jmp      0x496313
0x004962ff  ff7510            push     dword ptr [ebp + 0x10]
0x00496302  ff750c            push     dword ptr [ebp + 0xc]
0x00496305  56                push     esi
0x00496306  e834000000        call     0x49633f
0x0049630b  83c40c            add      esp, 0xc
0x0049630e  8bd8              mov      ebx, eax
0x00496310  895de4            mov      dword ptr [ebp - 0x1c], ebx
0x00496313  c745fcfeffffff    mov      dword ptr [ebp - 4], 0xfffffffe
0x0049631a  e818000000        call     0x496337
0x0049631f  8bc3              mov      eax, ebx
0x00496321  8b4df0            mov      ecx, dword ptr [ebp - 0x10]
0x00496324  64890d00000000    mov      dword ptr fs:[0], ecx
0x0049632b  59                pop      ecx
0x0049632c  5f                pop      edi
0x0049632d  5e                pop      esi
0x0049632e  5b                pop      ebx
0x0049632f  c9                leave    
0x00496330  c3                ret      
0x00496331  8b7508            mov      esi, dword ptr [ebp + 8]
0x00496334  8b5de4            mov      ebx, dword ptr [ebp - 0x1c]
0x00496337  56                push     esi
0x00496338  e8371c0100        call     0x4a7f74
0x0049633d  59                pop      ecx
0x0049633e  c3                ret      
0x0049633f  8bff              mov      edi, edi
0x00496341  55                push     ebp
0x00496342  8bec              mov      ebp, esp
0x00496344  8b4d08            mov      ecx, dword ptr [ebp + 8]
0x00496347  83ec24            sub      esp, 0x24
0x0049634a  53                push     ebx
0x0049634b  57                push     edi
0x0049634c  83f9fe            cmp      ecx, -2
0x0049634f  7518              jne      0x496369
0x00496351  e85be6ffff        call     0x4949b1
0x00496356  832000            and      dword ptr [eax], 0
0x00496359  e83ee6ffff        call     0x49499c
0x0049635e  c70009000000      mov      dword ptr [eax], 9
0x00496364  e95b030000        jmp      0x4966c4
0x00496369  85c9              test     ecx, ecx
0x0049636b  0f883b030000      js       0x4966ac
0x00496371  3b0d60584d00      cmp      ecx, dword ptr [0x4d5860]
0x00496377  0f832f030000      jae      0x4966ac
0x0049637d  8bc1              mov      eax, ecx
0x0049637f  8bd1              mov      edx, ecx
0x00496381  c1ea06            shr      edx, 6
0x00496384  83e03f            and      eax, 0x3f
0x00496387  6bf838            imul     edi, eax, 0x38
0x0049638a  33db              xor      ebx, ebx
0x0049638c  8955f8            mov      dword ptr [ebp - 8], edx
0x0049638f  43                inc      ebx
0x00496390  895de4            mov      dword ptr [ebp - 0x1c], ebx
0x00496393  8b049560564d00    mov      eax, dword ptr [edx*4 + 0x4d5660]
0x0049639a  897df0            mov      dword ptr [ebp - 0x10], edi
0x0049639d  8a540728          mov      dl, byte ptr [edi + eax + 0x28]
0x004963a1  8855ff            mov      byte ptr [ebp - 1], dl
0x004963a4  84d3              test     bl, dl
0x004963a6  0f8400030000      je       0x4966ac
0x004963ac  8b5510            mov      edx, dword ptr [ebp + 0x10]
0x004963af  81faffffff7f      cmp      edx, 0x7fffffff
0x004963b5  7618              jbe      0x4963cf
0x004963b7  e8f5e5ffff        call     0x4949b1
0x004963bc  832000            and      dword ptr [eax], 0
0x004963bf  e8d8e5ffff        call     0x49499c
0x004963c4  c70016000000      mov      dword ptr [eax], 0x16
0x004963ca  e9f0020000        jmp      0x4966bf
0x004963cf  85d2              test     edx, edx
0x004963d1  0f84d1020000      je       0x4966a8
0x004963d7  f645ff02          test     byte ptr [ebp - 1], 2
0x004963db  0f85c7020000      jne      0x4966a8
0x004963e1  837d0c00          cmp      dword ptr [ebp + 0xc], 0
0x004963e5  74d0              je       0x4963b7
0x004963e7  56                push     esi
0x004963e8  8b740718          mov      esi, dword ptr [edi + eax + 0x18]
0x004963ec  8a440729          mov      al, byte ptr [edi + eax + 0x29]
0x004963f0  8845ff            mov      byte ptr [ebp - 1], al
0x004963f3  8975ec            mov      dword ptr [ebp - 0x14], esi
0x004963f6  33f6              xor      esi, esi
0x004963f8  0fbec0            movsx    eax, al
0x004963fb  83e801            sub      eax, 1
0x004963fe  7433              je       0x496433
0x00496400  83e801            sub      eax, 1
0x00496403  7524              jne      0x496429
0x00496405  8bc2              mov      eax, edx
0x00496407  f7d0              not      eax
0x00496409  84c3              test     bl, al
0x0049640b  751c              jne      0x496429
0x0049640d  e89fe5ffff        call     0x4949b1
0x00496412  2130              and      dword ptr [eax], esi
0x00496414  e883e5ffff        call     0x49499c
0x00496419  c70016000000      mov      dword ptr [eax], 0x16
0x0049641f  e8c6faffff        call     0x495eea
0x00496424  e9b6010000        jmp      0x4965df
0x00496429  8bda              mov      ebx, edx
0x0049642b  8b550c            mov      edx, dword ptr [ebp + 0xc]
0x0049642e  8955f4            mov      dword ptr [ebp - 0xc], edx
0x00496431  eb74              jmp      0x4964a7
0x00496433  8bc2              mov      eax, edx
0x00496435  f7d0              not      eax
0x00496437  84c3              test     bl, al
0x00496439  74d2              je       0x49640d
0x0049643b  8bda              mov      ebx, edx
0x0049643d  6a04              push     4
0x0049643f  58                pop      eax
0x00496440  d1eb              shr      ebx, 1
0x00496442  3bd8              cmp      ebx, eax
0x00496444  0f42d8            cmovb    ebx, eax
0x00496447  53                push     ebx
0x00496448  e893880000        call     0x49ece0
0x0049644d  6a00              push     0
0x0049644f  8bf0              mov      esi, eax
0x00496451  e83a880000        call     0x49ec90
0x00496456  6a00              push     0
0x00496458  e833880000        call     0x49ec90
0x0049645d  83c40c            add      esp, 0xc
0x00496460  8975f4            mov      dword ptr [ebp - 0xc], esi
0x00496463  85f6              test     esi, esi
0x00496465  751b              jne      0x496482
0x00496467  e830e5ffff        call     0x49499c
0x0049646c  c7000c000000      mov      dword ptr [eax], 0xc
0x00496472  e83ae5ffff        call     0x4949b1
0x00496477  c70008000000      mov      dword ptr [eax], 8
0x0049647d  e95d010000        jmp      0x4965df
0x00496482  6a01              push     1
0x00496484  6a00              push     0
0x00496486  6a00              push     0
0x00496488  ff7508            push     dword ptr [ebp + 8]
0x0049648b  e8a6070100        call     0x4a6c36
0x00496490  8b4df8            mov      ecx, dword ptr [ebp - 8]
0x00496493  83c410            add      esp, 0x10
0x00496496  8b0c8d60564d00    mov      ecx, dword ptr [ecx*4 + 0x4d5660]
0x0049649d  89440f20          mov      dword ptr [edi + ecx + 0x20], eax
0x004964a1  89540f24          mov      dword ptr [edi + ecx + 0x24], edx
0x004964a5  8bd6              mov      edx, esi
0x004964a7  8b45f8            mov      eax, dword ptr [ebp - 8]
0x004964aa  33ff              xor      edi, edi
0x004964ac  8955e0            mov      dword ptr [ebp - 0x20], edx
0x004964af  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x004964b6  8945e8            mov      dword ptr [ebp - 0x18], eax
0x004964b9  8bc8              mov      ecx, eax
0x004964bb  8b45f0            mov      eax, dword ptr [ebp - 0x10]
0x004964be  f644082848        test     byte ptr [eax + ecx + 0x28], 0x48
0x004964c3  8b4d08            mov      ecx, dword ptr [ebp + 8]
0x004964c6  0f84b6000000      je       0x496582
0x004964cc  8b55e8            mov      edx, dword ptr [ebp - 0x18]
0x004964cf  8a44102a          mov      al, byte ptr [eax + edx + 0x2a]
0x004964d3  8b55f4            mov      edx, dword ptr [ebp - 0xc]
0x004964d6  3c0a              cmp      al, 0xa
0x004964d8  0f84a4000000      je       0x496582
0x004964de  85db              test     ebx, ebx
0x004964e0  0f849c000000      je       0x496582
0x004964e6  8b4df0            mov      ecx, dword ptr [ebp - 0x10]
0x004964e9  47                inc      edi
0x004964ea  8802              mov      byte ptr [edx], al
0x004964ec  42                inc      edx
0x004964ed  8b45f8            mov      eax, dword ptr [ebp - 8]
0x004964f0  4b                dec      ebx
0x004964f1  807dff00          cmp      byte ptr [ebp - 1], 0
0x004964f5  8955f4            mov      dword ptr [ebp - 0xc], edx
0x004964f8  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x004964ff  c644012a0a        mov      byte ptr [ecx + eax + 0x2a], 0xa
0x00496504  8b4d08            mov      ecx, dword ptr [ebp + 8]
0x00496507  7479              je       0x496582
0x00496509  8b45f8            mov      eax, dword ptr [ebp - 8]
0x0049650c  8b4df0            mov      ecx, dword ptr [ebp - 0x10]
0x0049650f  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x00496516  8a44012b          mov      al, byte ptr [ecx + eax + 0x2b]
0x0049651a  8b4d08            mov      ecx, dword ptr [ebp + 8]
0x0049651d  3c0a              cmp      al, 0xa
0x0049651f  7461              je       0x496582
0x00496521  85db              test     ebx, ebx
0x00496523  745d              je       0x496582
0x00496525  8b4df0            mov      ecx, dword ptr [ebp - 0x10]
0x00496528  8802              mov      byte ptr [edx], al
0x0049652a  42                inc      edx
0x0049652b  8b45f8            mov      eax, dword ptr [ebp - 8]
0x0049652e  4b                dec      ebx
0x0049652f  807dff01          cmp      byte ptr [ebp - 1], 1
0x00496533  6a02              push     2
0x00496535  8955f4            mov      dword ptr [ebp - 0xc], edx
0x00496538  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x0049653f  5f                pop      edi
0x00496540  c644012b0a        mov      byte ptr [ecx + eax + 0x2b], 0xa
0x00496545  8b4d08            mov      ecx, dword ptr [ebp + 8]
0x00496548  7538              jne      0x496582
0x0049654a  8b45f8            mov      eax, dword ptr [ebp - 8]
0x0049654d  8b4df0            mov      ecx, dword ptr [ebp - 0x10]
0x00496550  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x00496557  8a44012c          mov      al, byte ptr [ecx + eax + 0x2c]
0x0049655b  8b4d08            mov      ecx, dword ptr [ebp + 8]
0x0049655e  3c0a              cmp      al, 0xa
0x00496560  7420              je       0x496582
0x00496562  85db              test     ebx, ebx
0x00496564  741c              je       0x496582
0x00496566  8802              mov      byte ptr [edx], al
0x00496568  42                inc      edx
0x00496569  8b45f8            mov      eax, dword ptr [ebp - 8]
0x0049656c  4b                dec      ebx
0x0049656d  8955f4            mov      dword ptr [ebp - 0xc], edx
0x00496570  8b55f0            mov      edx, dword ptr [ebp - 0x10]
0x00496573  6a03              push     3
0x00496575  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x0049657c  5f                pop      edi
0x0049657d  c644022c0a        mov      byte ptr [edx + eax + 0x2c], 0xa
0x00496582  51                push     ecx
0x00496583  e885150100        call     0x4a7b0d
0x00496588  59                pop      ecx
0x00496589  85c0              test     eax, eax
0x0049658b  746f              je       0x4965fc
0x0049658d  8b45f8            mov      eax, dword ptr [ebp - 8]
0x00496590  8b4df0            mov      ecx, dword ptr [ebp - 0x10]
0x00496593  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x0049659a  807c012800        cmp      byte ptr [ecx + eax + 0x28], 0
0x0049659f  7d5b              jge      0x4965fc
0x004965a1  8d45dc            lea      eax, [ebp - 0x24]
0x004965a4  50                push     eax
0x004965a5  ff75ec            push     dword ptr [ebp - 0x14]
0x004965a8  ff15c0bf4c00      call     dword ptr [0x4cbfc0]
0x004965ae  85c0              test     eax, eax
0x004965b0  744a              je       0x4965fc
0x004965b2  807dff02          cmp      byte ptr [ebp - 1], 2
0x004965b6  7548              jne      0x496600
0x004965b8  6a00              push     0
0x004965ba  8d45e8            lea      eax, [ebp - 0x18]
0x004965bd  d1eb              shr      ebx, 1
0x004965bf  50                push     eax
0x004965c0  53                push     ebx
0x004965c1  8b5df4            mov      ebx, dword ptr [ebp - 0xc]
0x004965c4  53                push     ebx
0x004965c5  ff75ec            push     dword ptr [ebp - 0x14]
0x004965c8  ff15f0c04c00      call     dword ptr [0x4cc0f0]
0x004965ce  85c0              test     eax, eax
0x004965d0  751f              jne      0x4965f1
0x004965d2  ff1508c04c00      call     dword ptr [0x4cc008]
0x004965d8  50                push     eax
0x004965d9  e8e8e3ffff        call     0x4949c6
0x004965de  59                pop      ecx
0x004965df  83cfff            or       edi, 0xffffffff
0x004965e2  56                push     esi
0x004965e3  e8a8860000        call     0x49ec90
0x004965e8  59                pop      ecx
0x004965e9  8bc7              mov      eax, edi
0x004965eb  5e                pop      esi
0x004965ec  e9d6000000        jmp      0x4966c7
0x004965f1  8b45e8            mov      eax, dword ptr [ebp - 0x18]
0x004965f4  8b4d10            mov      ecx, dword ptr [ebp + 0x10]
0x004965f7  8d3c47            lea      edi, [edi + eax*2]
0x004965fa  eb27              jmp      0x496623
0x004965fc  c645e400          mov      byte ptr [ebp - 0x1c], 0
0x00496600  6a00              push     0
0x00496602  8d45e8            lea      eax, [ebp - 0x18]
0x00496605  50                push     eax
0x00496606  53                push     ebx
0x00496607  8b5df4            mov      ebx, dword ptr [ebp - 0xc]
0x0049660a  53                push     ebx
0x0049660b  ff75ec            push     dword ptr [ebp - 0x14]
0x0049660e  ff15f4c04c00      call     dword ptr [0x4cc0f4]
0x00496614  85c0              test     eax, eax
0x00496616  745c              je       0x496674
0x00496618  8b4d10            mov      ecx, dword ptr [ebp + 0x10]
0x0049661b  394de8            cmp      dword ptr [ebp - 0x18], ecx
0x0049661e  7754              ja       0x496674
0x00496620  037de8            add      edi, dword ptr [ebp - 0x18]
0x00496623  8b45f8            mov      eax, dword ptr [ebp - 8]
0x00496626  8b55f0            mov      edx, dword ptr [ebp - 0x10]
0x00496629  8b048560564d00    mov      eax, dword ptr [eax*4 + 0x4d5660]
0x00496630  807c022800        cmp      byte ptr [edx + eax + 0x28], 0
0x00496635  7dab              jge      0x4965e2
0x00496637  807dff02          cmp      byte ptr [ebp - 1], 2
0x0049663b  7417              je       0x496654
0x0049663d  d1e9              shr      ecx, 1
0x0049663f  51                push     ecx
0x00496640  ff750c            push     dword ptr [ebp + 0xc]
0x00496643  57                push     edi
0x00496644  53                push     ebx
0x00496645  ff7508            push     dword ptr [ebp + 8]
0x00496648  e8fb000000        call     0x496748
0x0049664d  83c414            add      esp, 0x14
0x00496650  8bf8              mov      edi, eax
0x00496652  eb8e              jmp      0x4965e2
0x00496654  d1ef              shr      edi, 1
0x00496656  807de400          cmp      byte ptr [ebp - 0x1c], 0
0x0049665a  57                push     edi
0x0049665b  ff75e0            push     dword ptr [ebp - 0x20]
0x0049665e  ff7508            push     dword ptr [ebp + 8]
0x00496661  740a              je       0x49666d
0x00496663  e863000000        call     0x4966cb
0x00496668  83c40c            add      esp, 0xc
0x0049666b  ebe3              jmp      0x496650
0x0049666d  e880030000        call     0x4969f2
0x00496672  ebf4              jmp      0x496668
0x00496674  ff1508c04c00      call     dword ptr [0x4cc008]
0x0049667a  6a05              push     5
0x0049667c  5f                pop      edi
0x0049667d  3bc7              cmp      eax, edi
0x0049667f  7517              jne      0x496698
0x00496681  e816e3ffff        call     0x49499c
0x00496686  c70009000000      mov      dword ptr [eax], 9
0x0049668c  e820e3ffff        call     0x4949b1
0x00496691  8938              mov      dword ptr [eax], edi
0x00496693  e947ffffff        jmp      0x4965df
0x00496698  83f86d            cmp      eax, 0x6d
0x0049669b  0f8537ffffff      jne      0x4965d8
0x004966a1  33ff              xor      edi, edi
0x004966a3  e93affffff        jmp      0x4965e2
0x004966a8  33c0              xor      eax, eax
0x004966aa  eb1b              jmp      0x4966c7
0x004966ac  e800e3ffff        call     0x4949b1
0x004966b1  832000            and      dword ptr [eax], 0
0x004966b4  e8e3e2ffff        call     0x49499c
0x004966b9  c70009000000      mov      dword ptr [eax], 9
0x004966bf  e826f8ffff        call     0x495eea
0x004966c4  83c8ff            or       eax, 0xffffffff
0x004966c7  5f                pop      edi
0x004966c8  5b                pop      ebx
0x004966c9  c9                leave    
0x004966ca  c3                ret      
0x004966cb  8bff              mov      edi, edi
0x004966cd  55                push     ebp
0x004966ce  8bec              mov      ebp, esp
0x004966d0  51                push     ecx
0x004966d1  8b4510            mov      eax, dword ptr [ebp + 0x10]
0x004966d4  56                push     esi
0x004966d5  57                push     edi
0x004966d6  8b7d0c            mov      edi, dword ptr [ebp + 0xc]
0x004966d9  8bcf              mov      ecx, edi
0x004966db  8bf7              mov      esi, edi
0x004966dd  8d1447            lea      edx, [edi + eax*2]
0x004966e0  3bfa              cmp      edi, edx
0x004966e2  7359              jae      0x49673d
0x004966e4  53                push     ebx
0x004966e5  0fb701            movzx    eax, word ptr [ecx]
```

## 4. Verdict

- **populate fn VA**   : `0x00495efa`
- **ReadFile sites**   : 1
- **integrity calls**  : 0
- **size derivation**  : register/dynamic (likely GetFileSizeEx result stashed in a register or struct field)

## Reproducibility

```bash
python svc_stager_callee_read.py
```
