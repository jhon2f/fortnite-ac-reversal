# svc.exe custom_service helpers - SEH-wrapped deep carve (Stage 111)

PE: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`  (I386, ImageBase=0x00400000)

Four main-loop callees carried into this stage from Stage 104 (`SVC_MAIN_LOOP_27_HELPERS.md`), bucketed as `custom_service` (SEH-wrapped or svc-specific identity composition):

| fn_va | label | size (B) | insns | SEH? | SEH setup VA | SEH scope operand |
|-------|-------|---------:|------:|:----:|--------------|-------------------|
| `0x00407a00` | RECORD_BUILDER | 1884 | 488 | N | - | - |
| `0x0040a9c0` | ID_COMPOSER_SEH | 1965 | 555 | Y | 0x40a9f7 | link=eax; handler=0x40d5b0@0x40a9ed |
| `0x0040ffd0` | MAP_PROBE_SEH | 489 | 150 | N | - | - |
| `0x004128b0` | TLV_PARSER_SEH | 772 | 239 | Y | 0x4128d0 | link=ecx; handler=0x413cd0@0x4128c9 |

Totals: helpers=4, seh_wrapped=2, iat_calls=1, string_refs=28, tlv_class_ids_handled=0.

---

## RECORD_BUILDER @ `0x00407a00` (1884 B, 488 insns)

**Role:** reads HKLM\Software\EasyAntiCheat_EOS `ErrRpt_*` registry values into the main-loop record struct (crash/telemetry state loader, not a TLV builder)

**Semantic analysis:**

Error-report state loader (NOT a message/work-item builder). Opens registry key `HKLM\Software\EasyAntiCheat_EOS` via helper 0x4170c0 (RegOpenKeyExW wrapper), then issues 19 RegQueryValueExW-style reads through helper 0x417140 for the 25 `ErrRpt_*` named values (GameState, ServiceState, LastInit*, GameCrash*, UnloadDuration, etc.). Each read populates a field in the caller-provided record struct `[esi+..]`: service-state flag at `[esi+0xe0]`, filetime-pair at `[edi+0x74/+0x78]`, crash flag at `[edi+0xe1]`, and multiple SSO std::string slots at `[esp+0x5c/+0x74/+0x8c/+0xb0]` (cap=0xf, len=0). The record is 19 distinct base+offset slots populated across 80 mov-write insns. A GetSystemTimeAsFileTime call snapshots `last-initialization-time` for one of the fields. Final tail: aggregate dtor 0x408580 for cleanup. This is the service's crash/telemetry seed data lifted off disk into memory on main-loop entry - the record then feeds the pipeline encoder that composes the outbound TLV message.

### SEH setup

No `fs:[0]` SEH frame installation observed - this is the non-SEH helper of the 4.

### IAT calls

| site_va | slot | dll | import |
|---------|------|-----|--------|
| `0x407b61` | `0x4cc044` | KERNEL32.dll | GetSystemTimeAsFileTime |

### Direct (E8 rel32) calls - unique targets

| callee_va | site_count | first_site |
|-----------|-----------:|------------|
| `0x408160` | 1 | `0x407ad5` |
| `0x408580` | 1 | `0x407adc` |
| `0x4170c0` | 1 | `0x407af4` |
| `0x417140` | 19 | `0x407b28` |
| `0x44c8f0` | 1 | `0x407bc4` |
| `0x408790` | 4 | `0x407c7e` |
| `0x408930` | 2 | `0x408123` |
| `0x417100` | 1 | `0x40814f` |

### String references (.rdata)

| site_va | rdata_va | kind | string |
|---------|----------|------|--------|
| `0x407aea` | `0x4be13a` | utf16 | `Software\EasyAntiCheat_EOS` |
| `0x407b22` | `0x4bdd26` | utf16 | `ErrRpt_ServiceState` |
| `0x407b93` | `0x4bdd8c` | utf16 | `ErrRpt_LastInitTime` |
| `0x407c04` | `0x4be300` | utf16 | `ErrRpt_LastInitInfo1` |
| `0x407c4e` | `0x4be2a8` | utf16 | `ErrRpt_LastInitInfo2` |
| `0x407c78` | `0x4bdf94` | utf16 | `ErrRpt_LastInitProductId` |
| `0x407c8d` | `0x4bdf00` | utf16 | `ErrRpt_LastInitSandboxId` |
| `0x407ca2` | `0x4bdf32` | utf16 | `ErrRpt_LastInitDeploymentId` |
| `0x407cd0` | `0x4be01e` | utf16 | `ErrRpt_LastInitBuildId` |
| `0x407d1c` | `0x4bd458` | utf16 | `ErrRpt_LastUnloadDuration` |
| `0x407d58` | `0x4bdf6a` | utf16 | `ErrRpt_LastProductId` |
| `0x407d89` | `0x4bdd04` | utf16 | `ErrRpt_GameState` |
| `0x407dcf` | `0x4bdfc6` | utf16 | `ErrRpt_GameCrashProductId` |
| `0x407e22` | `0x4be186` | utf16 | `ErrRpt_GameCrashPID` |
| `0x407e68` | `0x4bddb4` | utf16 | `ErrRpt_GameCrashCreateTime` |
| `0x407eb5` | `0x4bdd5a` | utf16 | `ErrRpt_GameCrashExitTime` |
| `0x407f02` | `0x4bd294` | utf16 | `ErrRpt_GameCrashExitStatus` |
| `0x407f48` | `0x4be358` | utf16 | `ErrRpt_GameCrashInfo01` |
| `0x407f8e` | `0x4be21e` | utf16 | `ErrRpt_GameCrashInfo07` |
| `0x407fd4` | `0x4be1f0` | utf16 | `ErrRpt_GameCrashInfo08` |
| `0x40801a` | `0x4be1c2` | utf16 | `ErrRpt_GameCrashInfo09` |
| `0x408060` | `0x4be390` | utf16 | `ErrRpt_GameCrashInfo10` |
| `0x4080a6` | `0x4be32a` | utf16 | `ErrRpt_GameCrashInfo11` |
| `0x4080e9` | `0x4be2d2` | utf16 | `ErrRpt_GameCrashInfo12` |
| `0x40811d` | `0x4be27a` | utf16 | `ErrRpt_GameCrashInfo13` |
| `0x408135` | `0x4be24c` | utf16 | `ErrRpt_GameCrashInfo14` |

### Field writes (first 60)

| site_va | dest | src |
|---------|------|-----|
| `0x407a29` | `dword ptr [esp + 0x5c]` | `0xf` |
| `0x407a36` | `dword ptr [esp + 0x70]` | `0` |
| `0x407a3e` | `dword ptr [esp + 0x74]` | `0xf` |
| `0x407a4b` | `dword ptr [esp + 0x88]` | `0` |
| `0x407a56` | `dword ptr [esp + 0x8c]` | `0xf` |
| `0x407a61` | `dword ptr [esp + 0x90]` | `0` |
| `0x407a6c` | `byte ptr [esp + 0x98]` | `0` |
| `0x407a7c` | `dword ptr [esp + 0xac]` | `0` |
| `0x407a87` | `dword ptr [esp + 0xb0]` | `0xf` |
| `0x407b05` | `dword ptr [esp + 0x20]` | `4` |
| `0x407b0d` | `dword ptr [esp + 0x10]` | `4` |
| `0x407b3f` | `byte ptr [esi + 0xe0]` | `1` |
| `0x407b48` | `dword ptr [esp + 0x1c]` | `0` |
| `0x407b50` | `dword ptr [esp + 0x24]` | `0` |
| `0x407b58` | `dword ptr [esp + 0x20]` | `0` |
| `0x407b76` | `dword ptr [esp + 0x10]` | `0xb` |
| `0x407b7e` | `dword ptr [esp + 0xc]` | `8` |
| `0x407bc9` | `dword ptr [edi + 4]` | `edx` |
| `0x407bcc` | `dword ptr [edi]` | `eax` |
| `0x407bd0` | `dword ptr [esi + 4]` | `0` |
| `0x407bd7` | `dword ptr [esi]` | `0` |
| `0x407be7` | `dword ptr [esp + 0x10]` | `0xb` |
| `0x407bef` | `dword ptr [esp + 0xc]` | `8` |
| `0x407c21` | `dword ptr [esi + 4]` | `0` |
| `0x407c28` | `dword ptr [esi]` | `0` |
| `0x407c35` | `dword ptr [esp + 0x10]` | `4` |
| `0x407c3d` | `dword ptr [esp + 0xc]` | `4` |
| `0x407c6b` | `dword ptr [esi]` | `0` |
| `0x407cb7` | `dword ptr [esp + 0x10]` | `4` |
| `0x407cbf` | `dword ptr [esp + 0xc]` | `4` |
| `0x407ced` | `dword ptr [esi]` | `0` |
| `0x407cf3` | `dword ptr [esp + 0x18]` | `0` |
| `0x407cff` | `dword ptr [esp + 0x10]` | `4` |
| `0x407d07` | `dword ptr [esp + 0xc]` | `4` |
| `0x407d3d` | `dword ptr [edi + 0x74]` | `eax` |
| `0x407d40` | `dword ptr [edi + 0x78]` | `1` |
| `0x407d49` | `dword ptr [esp + 0x18]` | `0` |
| `0x407d70` | `dword ptr [esp + 0x10]` | `4` |
| `0x407d78` | `dword ptr [esp + 0xc]` | `4` |
| `0x407da6` | `dword ptr [esi]` | `0` |
| `0x407db6` | `dword ptr [esp + 0x10]` | `4` |
| `0x407dbe` | `dword ptr [esp + 0xc]` | `4` |
| `0x407df8` | `byte ptr [edi + 0xe1]` | `1` |
| `0x407e09` | `dword ptr [esp + 0x10]` | `4` |
| `0x407e11` | `dword ptr [esp + 0xc]` | `4` |
| `0x407e3f` | `dword ptr [esi]` | `0` |
| `0x407e4f` | `dword ptr [esp + 0x10]` | `0xb` |
| `0x407e57` | `dword ptr [esp + 0xc]` | `8` |
| `0x407e85` | `dword ptr [esi + 4]` | `0` |
| `0x407e8c` | `dword ptr [esi]` | `0` |
| `0x407e9c` | `dword ptr [esp + 0x10]` | `0xb` |
| `0x407ea4` | `dword ptr [esp + 0xc]` | `8` |
| `0x407ed2` | `dword ptr [esi + 4]` | `0` |
| `0x407ed9` | `dword ptr [esi]` | `0` |
| `0x407ee9` | `dword ptr [esp + 0x10]` | `4` |
| `0x407ef1` | `dword ptr [esp + 0xc]` | `4` |
| `0x407f1f` | `dword ptr [esi]` | `0` |
| `0x407f2f` | `dword ptr [esp + 0x10]` | `4` |
| `0x407f37` | `dword ptr [esp + 0xc]` | `4` |
| `0x407f65` | `dword ptr [esi]` | `0` |
| ... | ... *20 more field writes* | ... |

### Full disassembly

```
0x00407a00  push    ebp
0x00407a01  mov     ebp, esp
0x00407a03  push    ebx
0x00407a04  push    edi
0x00407a05  push    esi
0x00407a06  and     esp, 0xfffffff0
0x00407a09  sub     esp, 0x130
0x00407a0f  mov     esi, dword ptr [ebp + 8]
0x00407a12  xorps   xmm0, xmm0
0x00407a15  movups  xmmword ptr [esp + 0x2c], xmm0
0x00407a1a  movaps  xmmword ptr [esp + 0x20], xmm0
0x00407a1f  movaps  xmmword ptr [esp + 0x40], xmm0
0x00407a24  movups  xmmword ptr [esp + 0x4c], xmm0
0x00407a29  mov     dword ptr [esp + 0x5c], 0xf
0x00407a31  movaps  xmmword ptr [esp + 0x60], xmm0
0x00407a36  mov     dword ptr [esp + 0x70], 0
0x00407a3e  mov     dword ptr [esp + 0x74], 0xf
0x00407a46  movups  xmmword ptr [esp + 0x78], xmm0
0x00407a4b  mov     dword ptr [esp + 0x88], 0
0x00407a56  mov     dword ptr [esp + 0x8c], 0xf
0x00407a61  mov     dword ptr [esp + 0x90], 0
0x00407a6c  mov     byte ptr [esp + 0x98], 0
0x00407a74  movups  xmmword ptr [esp + 0x9c], xmm0
0x00407a7c  mov     dword ptr [esp + 0xac], 0
0x00407a87  mov     dword ptr [esp + 0xb0], 0xf
0x00407a92  movups  xmmword ptr [esp + 0xf2], xmm0
0x00407a9a  movups  xmmword ptr [esp + 0xe4], xmm0
0x00407aa2  movups  xmmword ptr [esp + 0xd4], xmm0
0x00407aaa  movups  xmmword ptr [esp + 0xc4], xmm0
0x00407ab2  movups  xmmword ptr [esp + 0xb4], xmm0
0x00407aba  xorps   xmm1, xmm1
0x00407abd  movsd   qword ptr [esp + 0x114], xmm1
0x00407ac6  movups  xmmword ptr [esp + 0x104], xmm0
0x00407ace  lea     edi, [esp + 0x20]
0x00407ad2  mov     ecx, esi
0x00407ad4  push    edi
0x00407ad5  call    0x408160
0x00407ada  mov     ecx, edi
0x00407adc  call    0x408580
0x00407ae1  lea     eax, [esp + 0x14]
0x00407ae5  push    eax
0x00407ae6  push    1
0x00407ae8  push    0
0x00407aea  push    0x4be13a
0x00407aef  push    0x80000002
0x00407af4  call    0x4170c0
0x00407af9  test    eax, eax
0x00407afb  jne     0x408154
0x00407b01  mov     eax, dword ptr [esp + 0x14]
0x00407b05  mov     dword ptr [esp + 0x20], 4
0x00407b0d  mov     dword ptr [esp + 0x10], 4
0x00407b15  lea     edx, [esp + 0x10]
0x00407b19  lea     ecx, [esp + 0x1c]
0x00407b1d  push    edx
0x00407b1e  push    ecx
0x00407b1f  push    edi
0x00407b20  push    0
0x00407b22  push    0x4bdd26
0x00407b27  push    eax
0x00407b28  call    0x417140
0x00407b2d  test    eax, eax
0x00407b2f  jne     0x407b48
0x00407b31  cmp     dword ptr [esp + 0x20], 4
0x00407b36  jne     0x407b48
0x00407b38  cmp     dword ptr [esp + 0x10], 4
0x00407b3d  jne     0x407b48
0x00407b3f  mov     byte ptr [esi + 0xe0], 1
0x00407b46  jmp     0x407b50
0x00407b48  mov     dword ptr [esp + 0x1c], 0
0x00407b50  mov     dword ptr [esp + 0x24], 0
0x00407b58  mov     dword ptr [esp + 0x20], 0
0x00407b60  push    edi
0x00407b61  call    dword ptr [0x4cc044]
0x00407b67  mov     ebx, dword ptr [esp + 0x20]
0x00407b6b  mov     edi, dword ptr [esp + 0x24]
0x00407b6f  add     esi, 8
0x00407b72  mov     eax, dword ptr [esp + 0x14]
0x00407b76  mov     dword ptr [esp + 0x10], 0xb
0x00407b7e  mov     dword ptr [esp + 0xc], 8
0x00407b86  lea     ecx, [esp + 0xc]
0x00407b8a  push    ecx
0x00407b8b  push    esi
0x00407b8c  lea     ecx, [esp + 0x18]
0x00407b90  push    ecx
0x00407b91  push    0
0x00407b93  push    0x4bdd8c
0x00407b98  push    eax
0x00407b99  call    0x417140
0x00407b9e  test    eax, eax
0x00407ba0  jne     0x407bd0
0x00407ba2  cmp     dword ptr [esp + 0x10], 0xb
0x00407ba7  jne     0x407bd0
0x00407ba9  cmp     dword ptr [esp + 0xc], 8
0x00407bae  jne     0x407bd0
0x00407bb0  mov     eax, dword ptr [ebp + 8]
0x00407bb3  sub     ebx, dword ptr [eax + 8]
0x00407bb6  sbb     edi, dword ptr [eax + 0xc]
0x00407bb9  push    0
0x00407bbb  push    0x2710
0x00407bc0  push    edi
0x00407bc1  push    ebx
0x00407bc2  mov     edi, eax
0x00407bc4  call    0x44c8f0
0x00407bc9  mov     dword ptr [edi + 4], edx
0x00407bcc  mov     dword ptr [edi], eax
0x00407bce  jmp     0x407be0
0x00407bd0  mov     dword ptr [esi + 4], 0
0x00407bd7  mov     dword ptr [esi], 0
0x00407bdd  mov     edi, dword ptr [ebp + 8]
0x00407be0  lea     esi, [edi + 0x10]
0x00407be3  mov     eax, dword ptr [esp + 0x14]
0x00407be7  mov     dword ptr [esp + 0x10], 0xb
0x00407bef  mov     dword ptr [esp + 0xc], 8
0x00407bf7  lea     ecx, [esp + 0xc]
0x00407bfb  push    ecx
0x00407bfc  push    esi
0x00407bfd  lea     ebx, [esp + 0x18]
0x00407c01  push    ebx
0x00407c02  push    0
0x00407c04  push    0x4be300
0x00407c09  push    eax
0x00407c0a  call    0x417140
0x00407c0f  test    eax, eax
0x00407c11  jne     0x407c21
0x00407c13  cmp     dword ptr [esp + 0x10], 0xb
0x00407c18  jne     0x407c21
0x00407c1a  cmp     dword ptr [esp + 0xc], 8
0x00407c1f  je      0x407c2e
0x00407c21  mov     dword ptr [esi + 4], 0
0x00407c28  mov     dword ptr [esi], 0
0x00407c2e  lea     esi, [edi + 0x18]
0x00407c31  mov     eax, dword ptr [esp + 0x14]
0x00407c35  mov     dword ptr [esp + 0x10], 4
0x00407c3d  mov     dword ptr [esp + 0xc], 4
0x00407c45  lea     ecx, [esp + 0xc]
0x00407c49  push    ecx
0x00407c4a  push    esi
0x00407c4b  push    ebx
0x00407c4c  push    0
0x00407c4e  push    0x4be2a8
0x00407c53  push    eax
0x00407c54  call    0x417140
0x00407c59  test    eax, eax
0x00407c5b  jne     0x407c6b
0x00407c5d  cmp     dword ptr [esp + 0x10], 4
0x00407c62  jne     0x407c6b
0x00407c64  cmp     dword ptr [esp + 0xc], 4
0x00407c69  je      0x407c71
0x00407c6b  mov     dword ptr [esi], 0
0x00407c71  lea     eax, [edi + 0x28]
0x00407c74  mov     ecx, dword ptr [esp + 0x14]
0x00407c78  mov     edx, 0x4bdf94
0x00407c7d  push    eax
0x00407c7e  call    0x408790
0x00407c83  add     esp, 4
0x00407c86  lea     eax, [edi + 0x40]
0x00407c89  mov     ecx, dword ptr [esp + 0x14]
0x00407c8d  mov     edx, 0x4bdf00
0x00407c92  push    eax
0x00407c93  call    0x408790
0x00407c98  add     esp, 4
0x00407c9b  lea     eax, [edi + 0x58]
0x00407c9e  mov     ecx, dword ptr [esp + 0x14]
0x00407ca2  mov     edx, 0x4bdf32
0x00407ca7  push    eax
0x00407ca8  call    0x408790
0x00407cad  add     esp, 4
0x00407cb0  lea     esi, [edi + 0x70]
0x00407cb3  mov     eax, dword ptr [esp + 0x14]
0x00407cb7  mov     dword ptr [esp + 0x10], 4
0x00407cbf  mov     dword ptr [esp + 0xc], 4
0x00407cc7  lea     ecx, [esp + 0xc]
0x00407ccb  push    ecx
0x00407ccc  push    esi
0x00407ccd  push    ebx
0x00407cce  push    0
0x00407cd0  push    0x4be01e
0x00407cd5  push    eax
0x00407cd6  call    0x417140
0x00407cdb  test    eax, eax
0x00407cdd  jne     0x407ced
0x00407cdf  cmp     dword ptr [esp + 0x10], 4
0x00407ce4  jne     0x407ced
0x00407ce6  cmp     dword ptr [esp + 0xc], 4
0x00407ceb  je      0x407cf3
0x00407ced  mov     dword ptr [esi], 0
0x00407cf3  mov     dword ptr [esp + 0x18], 0
0x00407cfb  mov     eax, dword ptr [esp + 0x14]
0x00407cff  mov     dword ptr [esp + 0x10], 4
0x00407d07  mov     dword ptr [esp + 0xc], 4
0x00407d0f  lea     ecx, [esp + 0x18]
0x00407d13  lea     edx, [esp + 0xc]
0x00407d17  push    edx
0x00407d18  push    ecx
0x00407d19  push    ebx
0x00407d1a  push    0
0x00407d1c  push    0x4bd458
0x00407d21  push    eax
0x00407d22  call    0x417140
0x00407d27  test    eax, eax
0x00407d29  jne     0x407d49
0x00407d2b  cmp     dword ptr [esp + 0x10], 4
0x00407d30  jne     0x407d49
0x00407d32  cmp     dword ptr [esp + 0xc], 4
0x00407d37  jne     0x407d49
0x00407d39  mov     eax, dword ptr [esp + 0x18]
0x00407d3d  mov     dword ptr [edi + 0x74], eax
0x00407d40  mov     dword ptr [edi + 0x78], 1
0x00407d47  jmp     0x407d51
0x00407d49  mov     dword ptr [esp + 0x18], 0
0x00407d51  lea     eax, [edi + 0x7c]
0x00407d54  mov     ecx, dword ptr [esp + 0x14]
0x00407d58  mov     edx, 0x4bdf6a
0x00407d5d  push    eax
0x00407d5e  call    0x408790
0x00407d63  add     esp, 4
0x00407d66  lea     esi, [edi + 0x94]
0x00407d6c  mov     eax, dword ptr [esp + 0x14]
0x00407d70  mov     dword ptr [esp + 0x10], 4
0x00407d78  mov     dword ptr [esp + 0xc], 4
0x00407d80  lea     ecx, [esp + 0xc]
0x00407d84  push    ecx
0x00407d85  push    esi
0x00407d86  push    ebx
0x00407d87  push    0
0x00407d89  push    0x4bdd04
0x00407d8e  push    eax
0x00407d8f  call    0x417140
0x00407d94  test    eax, eax
0x00407d96  jne     0x407da6
0x00407d98  cmp     dword ptr [esp + 0x10], 4
0x00407d9d  jne     0x407da6
0x00407d9f  cmp     dword ptr [esp + 0xc], 4
0x00407da4  je      0x407dac
0x00407da6  mov     dword ptr [esi], 0
0x00407dac  lea     esi, [edi + 0x98]
0x00407db2  mov     eax, dword ptr [esp + 0x14]
0x00407db6  mov     dword ptr [esp + 0x10], 4
0x00407dbe  mov     dword ptr [esp + 0xc], 4
0x00407dc6  lea     ecx, [esp + 0xc]
0x00407dca  push    ecx
0x00407dcb  push    esi
0x00407dcc  push    ebx
0x00407dcd  push    0
0x00407dcf  push    0x4bdfc6
0x00407dd4  push    eax
0x00407dd5  call    0x417140
0x00407dda  test    eax, eax
0x00407ddc  jne     0x408145
0x00407de2  cmp     dword ptr [esp + 0x10], 4
0x00407de7  jne     0x408145
0x00407ded  cmp     dword ptr [esp + 0xc], 4
0x00407df2  jne     0x408145
0x00407df8  mov     byte ptr [edi + 0xe1], 1
0x00407dff  lea     esi, [edi + 0x9c]
0x00407e05  mov     eax, dword ptr [esp + 0x14]
0x00407e09  mov     dword ptr [esp + 0x10], 4
0x00407e11  mov     dword ptr [esp + 0xc], 4
0x00407e19  lea     ecx, [esp + 0xc]
0x00407e1d  push    ecx
0x00407e1e  push    esi
0x00407e1f  push    ebx
0x00407e20  push    0
0x00407e22  push    0x4be186
0x00407e27  push    eax
0x00407e28  call    0x417140
0x00407e2d  test    eax, eax
0x00407e2f  jne     0x407e3f
0x00407e31  cmp     dword ptr [esp + 0x10], 4
0x00407e36  jne     0x407e3f
0x00407e38  cmp     dword ptr [esp + 0xc], 4
0x00407e3d  je      0x407e45
0x00407e3f  mov     dword ptr [esi], 0
0x00407e45  lea     esi, [edi + 0xa0]
0x00407e4b  mov     eax, dword ptr [esp + 0x14]
0x00407e4f  mov     dword ptr [esp + 0x10], 0xb
0x00407e57  mov     dword ptr [esp + 0xc], 8
0x00407e5f  lea     ecx, [esp + 0xc]
0x00407e63  push    ecx
0x00407e64  push    esi
0x00407e65  push    ebx
0x00407e66  push    0
0x00407e68  push    0x4bddb4
0x00407e6d  push    eax
0x00407e6e  call    0x417140
0x00407e73  test    eax, eax
0x00407e75  jne     0x407e85
0x00407e77  cmp     dword ptr [esp + 0x10], 0xb
0x00407e7c  jne     0x407e85
0x00407e7e  cmp     dword ptr [esp + 0xc], 8
0x00407e83  je      0x407e92
0x00407e85  mov     dword ptr [esi + 4], 0
0x00407e8c  mov     dword ptr [esi], 0
0x00407e92  lea     esi, [edi + 0xa8]
0x00407e98  mov     eax, dword ptr [esp + 0x14]
0x00407e9c  mov     dword ptr [esp + 0x10], 0xb
0x00407ea4  mov     dword ptr [esp + 0xc], 8
0x00407eac  lea     ecx, [esp + 0xc]
0x00407eb0  push    ecx
0x00407eb1  push    esi
0x00407eb2  push    ebx
0x00407eb3  push    0
0x00407eb5  push    0x4bdd5a
0x00407eba  push    eax
0x00407ebb  call    0x417140
0x00407ec0  test    eax, eax
0x00407ec2  jne     0x407ed2
0x00407ec4  cmp     dword ptr [esp + 0x10], 0xb
0x00407ec9  jne     0x407ed2
0x00407ecb  cmp     dword ptr [esp + 0xc], 8
0x00407ed0  je      0x407edf
0x00407ed2  mov     dword ptr [esi + 4], 0
0x00407ed9  mov     dword ptr [esi], 0
0x00407edf  lea     esi, [edi + 0xb0]
0x00407ee5  mov     eax, dword ptr [esp + 0x14]
0x00407ee9  mov     dword ptr [esp + 0x10], 4
0x00407ef1  mov     dword ptr [esp + 0xc], 4
0x00407ef9  lea     ecx, [esp + 0xc]
0x00407efd  push    ecx
0x00407efe  push    esi
0x00407eff  push    ebx
0x00407f00  push    0
0x00407f02  push    0x4bd294
0x00407f07  push    eax
0x00407f08  call    0x417140
0x00407f0d  test    eax, eax
0x00407f0f  jne     0x407f1f
0x00407f11  cmp     dword ptr [esp + 0x10], 4
0x00407f16  jne     0x407f1f
0x00407f18  cmp     dword ptr [esp + 0xc], 4
0x00407f1d  je      0x407f25
0x00407f1f  mov     dword ptr [esi], 0
0x00407f25  lea     esi, [edi + 0xb4]
0x00407f2b  mov     eax, dword ptr [esp + 0x14]
0x00407f2f  mov     dword ptr [esp + 0x10], 4
0x00407f37  mov     dword ptr [esp + 0xc], 4
0x00407f3f  lea     ecx, [esp + 0xc]
0x00407f43  push    ecx
0x00407f44  push    esi
0x00407f45  push    ebx
0x00407f46  push    0
0x00407f48  push    0x4be358
0x00407f4d  push    eax
0x00407f4e  call    0x417140
0x00407f53  test    eax, eax
0x00407f55  jne     0x407f65
0x00407f57  cmp     dword ptr [esp + 0x10], 4
0x00407f5c  jne     0x407f65
0x00407f5e  cmp     dword ptr [esp + 0xc], 4
0x00407f63  je      0x407f6b
0x00407f65  mov     dword ptr [esi], 0
0x00407f6b  lea     esi, [edi + 0xcc]
0x00407f71  mov     eax, dword ptr [esp + 0x14]
0x00407f75  mov     dword ptr [esp + 0x10], 4
0x00407f7d  mov     dword ptr [esp + 0xc], 4
0x00407f85  lea     ecx, [esp + 0xc]
0x00407f89  push    ecx
0x00407f8a  push    esi
0x00407f8b  push    ebx
0x00407f8c  push    0
0x00407f8e  push    0x4be21e
0x00407f93  push    eax
0x00407f94  call    0x417140
0x00407f99  test    eax, eax
0x00407f9b  jne     0x407fab
0x00407f9d  cmp     dword ptr [esp + 0x10], 4
0x00407fa2  jne     0x407fab
0x00407fa4  cmp     dword ptr [esp + 0xc], 4
0x00407fa9  je      0x407fb1
0x00407fab  mov     dword ptr [esi], 0
0x00407fb1  lea     esi, [edi + 0xd0]
0x00407fb7  mov     eax, dword ptr [esp + 0x14]
0x00407fbb  mov     dword ptr [esp + 0x10], 4
0x00407fc3  mov     dword ptr [esp + 0xc], 4
0x00407fcb  lea     ecx, [esp + 0xc]
0x00407fcf  push    ecx
0x00407fd0  push    esi
0x00407fd1  push    ebx
0x00407fd2  push    0
0x00407fd4  push    0x4be1f0
0x00407fd9  push    eax
0x00407fda  call    0x417140
0x00407fdf  test    eax, eax
0x00407fe1  jne     0x407ff1
0x00407fe3  cmp     dword ptr [esp + 0x10], 4
0x00407fe8  jne     0x407ff1
0x00407fea  cmp     dword ptr [esp + 0xc], 4
0x00407fef  je      0x407ff7
0x00407ff1  mov     dword ptr [esi], 0
0x00407ff7  lea     esi, [edi + 0xd4]
0x00407ffd  mov     eax, dword ptr [esp + 0x14]
0x00408001  mov     dword ptr [esp + 0x10], 4
0x00408009  mov     dword ptr [esp + 0xc], 4
0x00408011  lea     ecx, [esp + 0xc]
0x00408015  push    ecx
0x00408016  push    esi
0x00408017  push    ebx
0x00408018  push    0
0x0040801a  push    0x4be1c2
0x0040801f  push    eax
0x00408020  call    0x417140
0x00408025  test    eax, eax
0x00408027  jne     0x408037
0x00408029  cmp     dword ptr [esp + 0x10], 4
0x0040802e  jne     0x408037
0x00408030  cmp     dword ptr [esp + 0xc], 4
0x00408035  je      0x40803d
0x00408037  mov     dword ptr [esi], 0
0x0040803d  lea     esi, [edi + 0xd8]
0x00408043  mov     eax, dword ptr [esp + 0x14]
0x00408047  mov     dword ptr [esp + 0x10], 4
0x0040804f  mov     dword ptr [esp + 0xc], 4
0x00408057  lea     ecx, [esp + 0xc]
0x0040805b  push    ecx
0x0040805c  push    esi
0x0040805d  push    ebx
0x0040805e  push    0
0x00408060  push    0x4be390
0x00408065  push    eax
0x00408066  call    0x417140
0x0040806b  test    eax, eax
0x0040806d  jne     0x40807d
0x0040806f  cmp     dword ptr [esp + 0x10], 4
0x00408074  jne     0x40807d
0x00408076  cmp     dword ptr [esp + 0xc], 4
0x0040807b  je      0x408083
0x0040807d  mov     dword ptr [esi], 0
0x00408083  lea     esi, [edi + 0xdc]
0x00408089  mov     eax, dword ptr [esp + 0x14]
0x0040808d  mov     dword ptr [esp + 0x10], 4
0x00408095  mov     dword ptr [esp + 0xc], 4
0x0040809d  lea     ecx, [esp + 0xc]
0x004080a1  push    ecx
0x004080a2  push    esi
0x004080a3  push    ebx
0x004080a4  push    0
0x004080a6  push    0x4be32a
0x004080ab  push    eax
0x004080ac  call    0x417140
0x004080b1  test    eax, eax
0x004080b3  jne     0x4080c3
0x004080b5  cmp     dword ptr [esp + 0x10], 4
0x004080ba  jne     0x4080c3
0x004080bc  cmp     dword ptr [esp + 0xc], 4
0x004080c1  je      0x4080c9
0x004080c3  mov     dword ptr [esi], 0
0x004080c9  lea     esi, [edi + 0x20]
0x004080cc  mov     eax, dword ptr [esp + 0x14]
0x004080d0  mov     dword ptr [esp + 0x10], 0xb
0x004080d8  mov     dword ptr [esp + 0xc], 8
0x004080e0  lea     ecx, [esp + 0xc]
0x004080e4  push    ecx
0x004080e5  push    esi
0x004080e6  push    ebx
0x004080e7  push    0
0x004080e9  push    0x4be2d2
0x004080ee  push    eax
0x004080ef  call    0x417140
0x004080f4  test    eax, eax
0x004080f6  jne     0x408106
0x004080f8  cmp     dword ptr [esp + 0x10], 0xb
0x004080fd  jne     0x408106
0x004080ff  cmp     dword ptr [esp + 0xc], 8
0x00408104  je      0x408113
0x00408106  mov     dword ptr [esi + 4], 0
0x0040810d  mov     dword ptr [esi], 0
0x00408113  lea     eax, [edi + 0xe4]
0x00408119  mov     ecx, dword ptr [esp + 0x14]
0x0040811d  mov     edx, 0x4be27a
0x00408122  push    eax
0x00408123  call    0x408930
0x00408128  add     esp, 4
0x0040812b  add     edi, 0xf0
0x00408131  mov     ecx, dword ptr [esp + 0x14]
0x00408135  mov     edx, 0x4be24c
0x0040813a  push    edi
0x0040813b  call    0x408930
0x00408140  add     esp, 4
0x00408143  jmp     0x40814b
0x00408145  mov     dword ptr [esi], 0
0x0040814b  push    dword ptr [esp + 0x14]
0x0040814f  call    0x417100
0x00408154  lea     esp, [ebp - 0xc]
0x00408157  pop     esi
0x00408158  pop     edi
0x00408159  pop     ebx
0x0040815a  pop     ebp
0x0040815b  ret     
```

---

## ID_COMPOSER_SEH @ `0x0040a9c0` (1965 B, 555 insns)

**Role:** composes a textual case/event identifier (printf-style, not a hash/GUID) inside an SEH scope

**Semantic analysis:**

SEH-wrapped identity synthesizer (largest of the 4 helpers at 555 insns, ). Prologue installs an `fs:[0]` SEH frame; body walks a stride-0x50 element vector running inner dtors, then under __try formats a composite identifier via helper 0x417ff0 with a `"%s:%X:%X"` template. The result is a case/event identity string (not a cryptographic hash and not fmix64) - printf-style concatenation of a case-name key plus two 32-bit monotonic counters/handles, used as a stable id for the emitted record. Format literal seen in string refs.

### SEH setup

Classic MSVC `fs:[0]` frame installer detected. First `mov ..., fs:[0]` / `mov fs:[0], ...` sequence at `0x40a9f7`. Scope operand: `link=eax; handler=0x40d5b0@0x40a9ed`.

### IAT calls

(no direct IAT calls - all cross-calls are to intra-image helpers)

### Direct (E8 rel32) calls - unique targets

| callee_va | site_count | first_site |
|-----------|-----------:|------------|
| `0x40cfd0` | 1 | `0x40aa21` |
| `0x417ff0` | 1 | `0x40aa4b` |
| `0x4199f0` | 1 | `0x40aa88` |
| `0x4189d0` | 1 | `0x40aaab` |
| `0x40d4b0` | 1 | `0x40aad1` |
| `0x44c724` | 7 | `0x40ab07` |
| `0x49d3e0` | 1 | `0x40ac17` |
| `0x405940` | 1 | `0x40ac31` |
| `0x414c20` | 1 | `0x40ac4e` |
| `0x4068b0` | 1 | `0x40ad52` |
| `0x40b170` | 1 | `0x40ad63` |
| `0x4078b0` | 2 | `0x40aed9` |
| `0x414430` | 1 | `0x40af7e` |
| `0x4049e0` | 1 | `0x40af93` |
| `0x40d090` | 1 | `0x40b069` |
| `0x495efa` | 1 | `0x40b0fe` |
| `0x404960` | 1 | `0x40b126` |
| `0x40b1c0` | 1 | `0x40b143` |
| `0x40b280` | 1 | `0x40b163` |

### String references (.rdata)

| site_va | rdata_va | kind | string |
|---------|----------|------|--------|
| `0x40ad57` | `0x4bbbb9` | ascii | `0x` |
| `0x40af70` | `0x4bbf45` | ascii | `%s:%X:%X` |

### Full disassembly

```
0x0040a9c0  push    ebp
0x0040a9c1  mov     ebp, esp
0x0040a9c3  push    ebx
0x0040a9c4  push    edi
0x0040a9c5  push    esi
0x0040a9c6  and     esp, 0xfffffff0
0x0040a9c9  sub     esp, 0x100
0x0040a9cf  mov     esi, esp
0x0040a9d1  mov     dword ptr [esi + 0xe8], ebp
0x0040a9d7  mov     edx, dword ptr [ebp + 8]
0x0040a9da  mov     ecx, dword ptr [ebp + 0x1c]
0x0040a9dd  mov     dword ptr [esi + 0xec], esp
0x0040a9e3  mov     dword ptr [esi + 0xf8], 0xffffffff
0x0040a9ed  mov     dword ptr [esi + 0xf4], 0x40d5b0
0x0040a9f7  mov     eax, dword ptr fs:[0]
0x0040a9fd  mov     dword ptr [esi + 0xf0], eax
0x0040aa03  lea     eax, [esi + 0xf0]
0x0040aa09  mov     dword ptr fs:[0], eax
0x0040aa0f  mov     edi, dword ptr [ecx]
0x0040aa11  mov     ebx, dword ptr [ecx + 4]
0x0040aa14  cmp     edi, ebx
0x0040aa16  je      0x40aa45
0x0040aa18  nop     dword ptr [eax + eax]
0x0040aa20  push    edi
0x0040aa21  call    0x40cfd0
0x0040aa26  add     esp, 4
0x0040aa29  add     edi, 0x50
0x0040aa2c  cmp     edi, ebx
0x0040aa2e  jne     0x40aa20
0x0040aa30  mov     ecx, dword ptr [ebp + 0x1c]
0x0040aa33  mov     eax, dword ptr [ecx]
0x0040aa35  mov     dword ptr [ecx + 4], eax
0x0040aa38  mov     dword ptr [esi + 0xf8], 0xffffffff
0x0040aa42  mov     edx, dword ptr [ebp + 8]
0x0040aa45  push    5
0x0040aa47  push    dword ptr [ebp + 0xc]
0x0040aa4a  push    edx
0x0040aa4b  call    0x417ff0
0x0040aa50  add     esp, 0xc
0x0040aa53  test    eax, eax
0x0040aa55  je      0x40ab14
0x0040aa5b  mov     dword ptr [esi + 0x10], 0
0x0040aa62  mov     dword ptr [esi + 0x14], 0
0x0040aa69  mov     dword ptr [esi + 0x18], 0
0x0040aa70  mov     dword ptr [esi + 0xf8], 0
0x0040aa7a  lea     edx, [esi + 0x10]
0x0040aa7d  mov     dword ptr [esi + 0x8c], eax
0x0040aa83  mov     ecx, eax
0x0040aa85  push    0
0x0040aa87  push    edx
0x0040aa88  call    0x4199f0
0x0040aa8d  test    eax, eax
0x0040aa8f  sete    cl
0x0040aa92  mov     dword ptr [esi + 0x24], ecx
0x0040aa95  je      0x40ab2b
0x0040aa9b  mov     dword ptr [esi + 0xf8], 0
0x0040aaa5  push    dword ptr [esi + 0x8c]
0x0040aaab  call    0x4189d0
0x0040aab0  add     esp, 4
0x0040aab3  mov     edi, dword ptr [esi + 0x10]
0x0040aab6  test    edi, edi
0x0040aab8  mov     eax, dword ptr [esi + 0x24]
0x0040aabb  je      0x40ab16
0x0040aabd  mov     ebx, dword ptr [esi + 0x14]
0x0040aac0  cmp     edi, ebx
0x0040aac2  je      0x40aae3
0x0040aac4  nop     word ptr cs:[eax + eax]
0x0040aad0  push    edi
0x0040aad1  call    0x40d4b0
0x0040aad6  add     esp, 4
0x0040aad9  add     edi, 0x1c
0x0040aadc  cmp     edi, ebx
0x0040aade  jne     0x40aad0
0x0040aae0  mov     edi, dword ptr [esi + 0x10]
0x0040aae3  mov     eax, dword ptr [esi + 0x18]
0x0040aae6  sub     eax, edi
0x0040aae8  cmp     eax, 0x1000
0x0040aaed  jb      0x40ab05
0x0040aaef  mov     ecx, dword ptr [edi - 4]
0x0040aaf2  add     edi, -4
0x0040aaf5  sub     edi, ecx
0x0040aaf7  cmp     edi, 0x20
0x0040aafa  jae     0x40b0ec
0x0040ab00  add     eax, 0x23
0x0040ab03  mov     edi, ecx
0x0040ab05  push    eax
0x0040ab06  push    edi
0x0040ab07  call    0x44c724
0x0040ab0c  add     esp, 8
0x0040ab0f  mov     eax, dword ptr [esi + 0x24]
0x0040ab12  jmp     0x40ab16
0x0040ab14  xor     eax, eax
0x0040ab16  mov     ecx, dword ptr [esi + 0xf0]
0x0040ab1c  mov     dword ptr fs:[0], ecx
0x0040ab23  lea     esp, [ebp - 0xc]
0x0040ab26  pop     esi
0x0040ab27  pop     edi
0x0040ab28  pop     ebx
0x0040ab29  pop     ebp
0x0040ab2a  ret     
0x0040ab2b  mov     edx, dword ptr [ebp + 0x14]
0x0040ab2e  mov     edi, dword ptr [ebp + 0x10]
0x0040ab31  mov     ebx, dword ptr [ebp + 0x18]
0x0040ab34  mov     eax, edi
0x0040ab36  or      eax, edx
0x0040ab38  setne   al
0x0040ab3b  test    ebx, ebx
0x0040ab3d  setne   ah
0x0040ab40  and     ah, al
0x0040ab42  mov     byte ptr [esi + 3], ah
0x0040ab45  add     ebx, edi
0x0040ab47  mov     dword ptr [esi + 0x84], ebx
0x0040ab4d  adc     edx, 0
0x0040ab50  mov     dword ptr [esi + 0x80], edx
0x0040ab56  mov     edx, dword ptr [esi + 0x10]
0x0040ab59  mov     edi, dword ptr [esi + 0x14]
0x0040ab5c  jmp     0x40ab83
0x0040ab5e  add     eax, 0x24
0x0040ab61  mov     edi, eax
0x0040ab63  mov     ecx, edx
0x0040ab65  push    edi
0x0040ab66  push    ecx
0x0040ab67  call    0x44c724
0x0040ab6c  add     esp, 8
0x0040ab6f  mov     edx, dword ptr [esi + 0x1c]
0x0040ab72  mov     edi, dword ptr [esi + 4]
0x0040ab75  nop     word ptr cs:[eax + eax]
0x0040ab80  add     edx, 0x1c
0x0040ab83  cmp     edx, edi
0x0040ab85  je      0x40aa9b
0x0040ab8b  mov     ebx, dword ptr [edx]
0x0040ab8d  cmp     dword ptr [ebx + 0x2c], 6
0x0040ab91  jne     0x40ab80
0x0040ab93  cmp     word ptr [ebx + 0x20], 0x3e9
0x0040ab99  jne     0x40ab80
0x0040ab9b  cmp     dword ptr [ebx + 0x11c], 4
0x0040aba2  jne     0x40ab80
0x0040aba4  cmp     byte ptr [ebx + 0x110], 1
0x0040abab  ja      0x40ab80
0x0040abad  cmp     dword ptr [ebx + 0x8c], 0x11
0x0040abb4  jne     0x40ab80
0x0040abb6  cmp     dword ptr [edx + 0x18], 0
0x0040abba  je      0x40ab80
0x0040abbc  mov     eax, dword ptr [edx + 0xc]
0x0040abbf  cmp     dword ptr [eax + 0xc], 1
0x0040abc3  jne     0x40ab80
0x0040abc5  mov     dword ptr [esi + 4], edi
0x0040abc8  mov     dword ptr [esi + 0x1c], edx
0x0040abcb  xorps   xmm1, xmm1
0x0040abce  lea     ecx, [esi + 0x5c]
0x0040abd1  movsd   qword ptr [ecx - 0x1c], xmm1
0x0040abd6  xorps   xmm2, xmm2
0x0040abd9  movups  xmmword ptr [ecx - 0x2c], xmm2
0x0040abdd  mov     dword ptr [esi + 0x48], 0xf
0x0040abe4  movups  xmmword ptr [ecx], xmm2
0x0040abe7  mov     dword ptr [ecx + 0x10], 0
0x0040abee  mov     dword ptr [esi + 0x70], 0xf
0x0040abf5  mov     dword ptr [esi + 0x7c], ebx
0x0040abf8  movsd   xmm0, qword ptr [ebx + 0x80]
0x0040ac00  movsd   qword ptr [esi + 0x28], xmm0
0x0040ac05  mov     edi, dword ptr [eax]
0x0040ac07  movsd   qword ptr [esi + 0xa0], xmm1
0x0040ac0f  movaps  xmmword ptr [esi + 0x90], xmm2
0x0040ac16  push    edi
0x0040ac17  call    0x49d3e0
0x0040ac1c  add     esp, 4
0x0040ac1f  mov     dword ptr [esi + 0xf8], 1
0x0040ac29  lea     ecx, [esi + 0x90]
0x0040ac2f  push    eax
0x0040ac30  push    edi
0x0040ac31  call    0x405940
0x0040ac36  mov     dword ptr [esi + 0xf8], 2
0x0040ac40  lea     eax, [esi + 0x90]
0x0040ac46  push    eax
0x0040ac47  lea     eax, [esi + 0xb0]
0x0040ac4d  push    eax
0x0040ac4e  call    0x414c20
0x0040ac53  add     esp, 8
0x0040ac56  mov     eax, dword ptr [esi + 0x48]
0x0040ac59  cmp     eax, 0x10
0x0040ac5c  jb      0x40ac8e
0x0040ac5e  mov     ecx, dword ptr [esi + 0x34]
0x0040ac61  lea     edi, [eax + 1]
0x0040ac64  cmp     edi, 0x1000
0x0040ac6a  jb      0x40ac84
0x0040ac6c  mov     edx, dword ptr [ecx - 4]
0x0040ac6f  add     ecx, -4
0x0040ac72  sub     ecx, edx
0x0040ac74  cmp     ecx, 0x20
0x0040ac77  jae     0x40b0ec
0x0040ac7d  add     eax, 0x24
0x0040ac80  mov     edi, eax
0x0040ac82  mov     ecx, edx
0x0040ac84  push    edi
0x0040ac85  push    ecx
0x0040ac86  call    0x44c724
0x0040ac8b  add     esp, 8
0x0040ac8e  movsd   xmm0, qword ptr [esi + 0xc0]
0x0040ac96  lea     eax, [esi + 0x34]
0x0040ac99  movsd   qword ptr [eax + 0x10], xmm0
0x0040ac9e  movups  xmm0, xmmword ptr [esi + 0xb0]
0x0040aca5  movups  xmmword ptr [eax], xmm0
0x0040aca8  mov     dword ptr [esi + 0xc0], 0
0x0040acb2  mov     dword ptr [esi + 0xc4], 0xf
0x0040acbc  mov     byte ptr [esi + 0xb0], 0
0x0040acc3  mov     eax, dword ptr [esi + 0xa4]
0x0040acc9  cmp     eax, 8
0x0040accc  jb      0x40ad07
0x0040acce  mov     ecx, dword ptr [esi + 0x90]
0x0040acd4  lea     edi, [eax*2 + 2]
0x0040acdb  cmp     edi, 0x1000
0x0040ace1  jb      0x40acfd
0x0040ace3  mov     edx, dword ptr [ecx - 4]
0x0040ace6  add     ecx, -4
0x0040ace9  sub     ecx, edx
0x0040aceb  cmp     ecx, 0x20
0x0040acee  jae     0x40b0ec
0x0040acf4  add     eax, eax
0x0040acf6  add     eax, 0x25
0x0040acf9  mov     edi, eax
0x0040acfb  mov     ecx, edx
0x0040acfd  push    edi
0x0040acfe  push    ecx
0x0040acff  call    0x44c724
0x0040ad04  add     esp, 8
0x0040ad07  mov     dword ptr [esi + 0x4c], 0
0x0040ad0e  mov     dword ptr [esi + 0x58], 0xffffffff
0x0040ad15  mov     eax, dword ptr [ebp + 0x10]
0x0040ad18  mov     dword ptr [esi + 0x50], eax
0x0040ad1b  mov     eax, dword ptr [ebp + 0x14]
0x0040ad1e  mov     dword ptr [esi + 0x54], eax
0x0040ad21  cmp     dword ptr [esi + 0x44], 0x3c
0x0040ad25  setae   al
0x0040ad28  and     al, byte ptr [esi + 3]
0x0040ad2b  cmp     al, 1
0x0040ad2d  jne     0x40aec7
0x0040ad33  mov     dword ptr [esi + 0xf8], 1
0x0040ad3d  lea     ecx, [esi + 0xb0]
0x0040ad43  lea     eax, [esi + 0x90]
0x0040ad49  push    eax
0x0040ad4a  push    2
0x0040ad4c  push    0
0x0040ad4e  lea     eax, [esi + 0x34]
0x0040ad51  push    eax
0x0040ad52  call    0x4068b0
0x0040ad57  push    0x4bbbb9
0x0040ad5c  lea     eax, [esi + 0xb0]
0x0040ad62  push    eax
0x0040ad63  call    0x40b170
0x0040ad68  add     esp, 8
0x0040ad6b  mov     ebx, eax
0x0040ad6d  mov     eax, dword ptr [esi + 0xc4]
0x0040ad73  cmp     eax, 0x10
0x0040ad76  jb      0x40adab
0x0040ad78  mov     ecx, dword ptr [esi + 0xb0]
0x0040ad7e  lea     edi, [eax + 1]
0x0040ad81  cmp     edi, 0x1000
0x0040ad87  jb      0x40ada1
0x0040ad89  mov     edx, dword ptr [ecx - 4]
0x0040ad8c  add     ecx, -4
0x0040ad8f  sub     ecx, edx
0x0040ad91  cmp     ecx, 0x20
0x0040ad94  jae     0x40b0ec
0x0040ad9a  add     eax, 0x24
0x0040ad9d  mov     edi, eax
0x0040ad9f  mov     ecx, edx
0x0040ada1  push    edi
0x0040ada2  push    ecx
0x0040ada3  call    0x44c724
0x0040ada8  add     esp, 8
0x0040adab  test    bl, bl
0x0040adad  je      0x40aec7
0x0040adb3  mov     ecx, dword ptr [esi + 0x34]
0x0040adb6  lea     edi, [ecx + 2]
0x0040adb9  cmp     dword ptr [esi + 0x48], 0x10
0x0040adbd  lea     eax, [esi + 0x34]
0x0040adc0  cmovb   ecx, eax
0x0040adc3  lea     eax, [esi + 0x36]
0x0040adc6  cmovb   edi, eax
0x0040adc9  mov     edx, dword ptr [esi + 0x44]
0x0040adcc  add     edx, ecx
0x0040adce  cmp     edi, edx
0x0040add0  jae     0x40aec7
0x0040add6  mov     dword ptr [esi + 0xc], 0
0x0040addd  mov     dword ptr [esi + 8], edx
0x0040ade0  jmp     0x40adf2
0x0040ade2  mov     edi, ecx
0x0040ade4  lea     ecx, [edi + 1]
0x0040ade7  add     edi, 3
0x0040adea  cmp     edi, edx
0x0040adec  jae     0x40aec7
0x0040adf2  cmp     byte ptr [ecx], 0x30
0x0040adf5  jne     0x40ade2
0x0040adf7  cmp     byte ptr [ecx + 1], 0x78
0x0040adfb  jne     0x40ade2
0x0040adfd  cmp     edi, edx
0x0040adff  jae     0x40ae58
0x0040ae01  sub     edx, edi
0x0040ae03  mov     dword ptr [esi + 0x20], edx
0x0040ae06  xor     edx, edx
0x0040ae08  xor     eax, eax
0x0040ae0a  xor     ebx, ebx
0x0040ae0c  jmp     0x40ae39
0x0040ae0e  nop     
0x0040ae10  add     cl, 0xc9
0x0040ae13  mov     ch, cl
0x0040ae15  shld    ebx, eax, 4
0x0040ae19  mov     dword ptr [esi + 0x88], ebx
0x0040ae1f  mov     ebx, edi
0x0040ae21  mov     edi, eax
0x0040ae23  shl     edi, 4
0x0040ae26  movzx   eax, ch
0x0040ae29  or      eax, edi
0x0040ae2b  mov     edi, ebx
0x0040ae2d  mov     ebx, dword ptr [esi + 0x88]
0x0040ae33  inc     edx
0x0040ae34  cmp     dword ptr [esi + 0x20], edx
0x0040ae37  je      0x40ae66
0x0040ae39  movzx   ecx, byte ptr [edi + edx]
0x0040ae3d  mov     ch, cl
0x0040ae3f  add     ch, 0xd0
0x0040ae42  cmp     ch, 0xa
0x0040ae45  jb      0x40ae15
0x0040ae47  and     cl, 0xdf
0x0040ae4a  mov     ch, cl
0x0040ae4c  add     ch, 0xb9
0x0040ae4f  cmp     ch, 0xfa
0x0040ae52  jae     0x40ae10
0x0040ae54  add     edi, edx
0x0040ae56  jmp     0x40ae6c
0x0040ae58  xor     eax, eax
0x0040ae5a  mov     cl, 1
0x0040ae5c  xor     ebx, ebx
0x0040ae5e  cmp     dword ptr [esi + 0xc], 0
0x0040ae62  je      0x40ae7b
0x0040ae64  jmp     0x40ae7f
0x0040ae66  mov     edi, dword ptr [esi + 8]
0x0040ae69  mov     edx, dword ptr [esi + 0x20]
0x0040ae6c  cmp     edx, 8
0x0040ae6f  setne   cl
0x0040ae72  mov     edx, dword ptr [esi + 8]
0x0040ae75  cmp     dword ptr [esi + 0xc], 0
0x0040ae79  jne     0x40ae7f
0x0040ae7b  test    cl, cl
0x0040ae7d  jne     0x40aec7
0x0040ae7f  cmp     dword ptr [esi + 0xc], 0
0x0040ae83  je      0x40aea4
0x0040ae85  mov     ecx, eax
0x0040ae87  sub     ecx, dword ptr [ebp + 0x10]
0x0040ae8a  mov     edx, ebx
0x0040ae8c  sbb     edx, dword ptr [ebp + 0x14]
0x0040ae8f  mov     edx, dword ptr [esi + 8]
0x0040ae92  jb      0x40aea7
0x0040ae94  cmp     eax, dword ptr [esi + 0x84]
0x0040ae9a  sbb     ebx, dword ptr [esi + 0x80]
0x0040aea0  jae     0x40aea7
0x0040aea2  jmp     0x40aeba
0x0040aea4  mov     dword ptr [esi + 0x4c], eax
0x0040aea7  inc     dword ptr [esi + 0xc]
0x0040aeaa  lea     ecx, [edi + 1]
0x0040aead  add     edi, 3
0x0040aeb0  cmp     edi, edx
0x0040aeb2  jb      0x40adf2
0x0040aeb8  jmp     0x40aec7
0x0040aeba  mov     dword ptr [esi + 0x58], ecx
0x0040aebd  mov     dword ptr [esi + 0xf8], 1
0x0040aec7  mov     dword ptr [esi + 0xf8], 1
0x0040aed1  push    0
0x0040aed3  push    8
0x0040aed5  lea     eax, [esi + 0x28]
0x0040aed8  push    eax
0x0040aed9  call    0x4078b0
0x0040aede  add     esp, 0xc
0x0040aee1  mov     dword ptr [esi + 0x30], eax
0x0040aee4  mov     ecx, dword ptr [esi + 0x7c]
0x0040aee7  cmp     dword ptr [ecx + 0x9c], 0xa
0x0040aeee  jne     0x40af05
0x0040aef0  add     ecx, 0x90
0x0040aef6  push    eax
0x0040aef7  push    8
0x0040aef9  push    ecx
0x0040aefa  call    0x4078b0
0x0040aeff  add     esp, 0xc
0x0040af02  mov     dword ptr [esi + 0x30], eax
0x0040af05  mov     byte ptr [esi + 0xe4], 0
0x0040af0c  mov     eax, 1
0x0040af11  xor     ecx, ecx
0x0040af13  cpuid   
0x0040af15  mov     edi, eax
0x0040af17  xor     eax, eax
0x0040af19  xor     ecx, ecx
0x0040af1b  cpuid   
0x0040af1d  mov     dword ptr [esi + 0xd8], ebx
0x0040af23  mov     dword ptr [esi + 0xdc], edx
0x0040af29  mov     dword ptr [esi + 0xe0], ecx
0x0040af2f  mov     ecx, edi
0x0040af31  shr     ecx, 8
0x0040af34  and     ecx, 0xf
0x0040af37  mov     eax, edi
0x0040af39  shr     eax, 0x10
0x0040af3c  and     eax, 0xff0
0x0040af41  or      eax, ecx
0x0040af43  mov     ecx, edi
0x0040af45  shr     ecx, 4
0x0040af48  and     ecx, 0xf
0x0040af4b  shr     edi, 0xc
0x0040af4e  and     edi, 0xf0
0x0040af54  or      edi, ecx
0x0040af56  xorps   xmm0, xmm0
0x0040af59  movaps  xmmword ptr [esi + 0xc0], xmm0
0x0040af60  movaps  xmmword ptr [esi + 0xb0], xmm0
0x0040af67  push    edi
0x0040af68  push    eax
0x0040af69  lea     eax, [esi + 0xd8]
0x0040af6f  push    eax
0x0040af70  push    0x4bbf45
0x0040af75  push    0x20
0x0040af77  lea     eax, [esi + 0xb0]
0x0040af7d  push    eax
0x0040af7e  call    0x414430
0x0040af83  add     esp, 0x18
0x0040af86  lea     ecx, [esi + 0x90]
0x0040af8c  lea     eax, [esi + 0xb0]
0x0040af92  push    eax
0x0040af93  call    0x4049e0
0x0040af98  mov     eax, dword ptr [esi + 0x70]
0x0040af9b  cmp     eax, 0x10
0x0040af9e  jb      0x40afd0
0x0040afa0  mov     ecx, dword ptr [esi + 0x5c]
0x0040afa3  lea     edi, [eax + 1]
0x0040afa6  cmp     edi, 0x1000
0x0040afac  jb      0x40afc6
0x0040afae  mov     edx, dword ptr [ecx - 4]
0x0040afb1  add     ecx, -4
0x0040afb4  sub     ecx, edx
0x0040afb6  cmp     ecx, 0x20
0x0040afb9  jae     0x40b0ec
0x0040afbf  add     eax, 0x24
0x0040afc2  mov     edi, eax
0x0040afc4  mov     ecx, edx
0x0040afc6  push    edi
0x0040afc7  push    ecx
0x0040afc8  call    0x44c724
0x0040afcd  add     esp, 8
0x0040afd0  movsd   xmm0, qword ptr [esi + 0xa0]
0x0040afd8  lea     ebx, [esi + 0x5c]
0x0040afdb  movsd   qword ptr [ebx + 0x10], xmm0
0x0040afe0  movups  xmm0, xmmword ptr [esi + 0x90]
0x0040afe7  movups  xmmword ptr [ebx], xmm0
0x0040afea  mov     ecx, dword ptr [ebp + 0x1c]
0x0040afed  mov     eax, dword ptr [ecx + 4]
0x0040aff0  cmp     eax, dword ptr [ecx + 8]
0x0040aff3  mov     edi, dword ptr [esi + 4]
0x0040aff6  je      0x40b064
0x0040aff8  mov     edx, dword ptr [esi + 0x30]
0x0040affb  mov     dword ptr [eax + 8], edx
0x0040affe  movsd   xmm0, qword ptr [esi + 0x28]
0x0040b003  movsd   qword ptr [eax], xmm0
0x0040b007  xorps   xmm1, xmm1
0x0040b00a  movsd   qword ptr [eax + 0x1c], xmm1
0x0040b00f  xorps   xmm2, xmm2
0x0040b012  movups  xmmword ptr [eax + 0xc], xmm2
0x0040b016  lea     edx, [esi + 0x34]
0x0040b019  movups  xmm0, xmmword ptr [edx]
0x0040b01c  movups  xmmword ptr [eax + 0xc], xmm0
0x0040b020  movsd   xmm0, qword ptr [edx + 0x10]
0x0040b025  movsd   qword ptr [eax + 0x1c], xmm0
0x0040b02a  mov     dword ptr [esi + 0x44], 0
0x0040b031  mov     dword ptr [esi + 0x48], 0xf
0x0040b038  mov     byte ptr [esi + 0x34], 0
0x0040b03c  movups  xmm0, xmmword ptr [ebx - 0x10]
0x0040b040  movups  xmmword ptr [eax + 0x24], xmm0
0x0040b044  movsd   qword ptr [eax + 0x44], xmm1
0x0040b049  movups  xmmword ptr [eax + 0x34], xmm2
0x0040b04d  movups  xmm0, xmmword ptr [ebx]
0x0040b050  movups  xmmword ptr [eax + 0x34], xmm0
0x0040b054  movsd   xmm0, qword ptr [ebx + 0x10]
0x0040b059  movsd   qword ptr [eax + 0x44], xmm0
0x0040b05e  add     dword ptr [ecx + 4], 0x50
0x0040b062  jmp     0x40b0a8
0x0040b064  lea     edx, [esi + 0x28]
0x0040b067  push    edx
0x0040b068  push    eax
0x0040b069  call    0x40d090
0x0040b06e  mov     eax, dword ptr [esi + 0x70]
0x0040b071  cmp     eax, 0x10
0x0040b074  mov     edi, dword ptr [esi + 4]
0x0040b077  jb      0x40b0a8
0x0040b079  mov     ecx, dword ptr [esi + 0x5c]
0x0040b07c  lea     edi, [eax + 1]
0x0040b07f  cmp     edi, 0x1000
0x0040b085  jb      0x40b09b
0x0040b087  mov     edx, dword ptr [ecx - 4]
0x0040b08a  add     ecx, -4
0x0040b08d  sub     ecx, edx
0x0040b08f  cmp     ecx, 0x20
0x0040b092  jae     0x40b0ec
0x0040b094  add     eax, 0x24
0x0040b097  mov     edi, eax
0x0040b099  mov     ecx, edx
0x0040b09b  push    edi
0x0040b09c  push    ecx
0x0040b09d  call    0x44c724
0x0040b0a2  add     esp, 8
0x0040b0a5  mov     edi, dword ptr [esi + 4]
0x0040b0a8  mov     dword ptr [esi + 0x6c], 0
0x0040b0af  mov     dword ptr [esi + 0x70], 0xf
0x0040b0b6  mov     byte ptr [esi + 0x5c], 0
0x0040b0ba  mov     eax, dword ptr [esi + 0x48]
0x0040b0bd  cmp     eax, 0x10
0x0040b0c0  mov     edx, dword ptr [esi + 0x1c]
0x0040b0c3  jb      0x40ab80
0x0040b0c9  mov     ecx, dword ptr [esi + 0x34]
0x0040b0cc  lea     edi, [eax + 1]
0x0040b0cf  cmp     edi, 0x1000
0x0040b0d5  jb      0x40ab65
0x0040b0db  mov     edx, dword ptr [ecx - 4]
0x0040b0de  add     ecx, -4
0x0040b0e1  sub     ecx, edx
0x0040b0e3  cmp     ecx, 0x20
0x0040b0e6  jb      0x40ab5e
0x0040b0ec  sub     esp, 0x14
0x0040b0ef  xorps   xmm0, xmm0
0x0040b0f2  movups  xmmword ptr [esp], xmm0
0x0040b0f6  mov     dword ptr [esp + 0x10], 0
0x0040b0fe  call    0x495efa
0x0040b103  nop     word ptr cs:[eax + eax]
0x0040b110  push    ebp
0x0040b111  sub     esp, 0x18
0x0040b114  lea     esi, [ebp - 0xfc]
0x0040b11a  mov     ebp, dword ptr [esi + 0xe8]
0x0040b120  lea     ecx, [esi + 0x90]
0x0040b126  call    0x404960
0x0040b12b  add     esp, 0x18
0x0040b12e  pop     ebp
0x0040b12f  ret     
0x0040b130  push    ebp
0x0040b131  sub     esp, 0x18
0x0040b134  lea     esi, [ebp - 0xfc]
0x0040b13a  mov     ebp, dword ptr [esi + 0xe8]
0x0040b140  lea     ecx, [esi + 0x28]
0x0040b143  call    0x40b1c0
0x0040b148  add     esp, 0x18
0x0040b14b  pop     ebp
0x0040b14c  ret     
0x0040b14d  nop     dword ptr [eax]
0x0040b150  push    ebp
0x0040b151  sub     esp, 0x18
0x0040b154  lea     esi, [ebp - 0xfc]
0x0040b15a  mov     ebp, dword ptr [esi + 0xe8]
0x0040b160  lea     ecx, [esi + 0x10]
0x0040b163  call    0x40b280
0x0040b168  add     esp, 0x18
0x0040b16b  pop     ebp
0x0040b16c  ret     
```

---

## MAP_PROBE_SEH @ `0x0040ffd0` (489 B, 150 insns)

**Role:** probes the cookie-protected in-process stage dispatch map (not the Windows IAT) for a key under SEH

**Semantic analysis:**

Cookie-protected hashmap probe. Loads __security_cookie-xored bucket pointers at `.data:0x4d2070 / 0x4d2084 / 0x4d2088`, then performs a key equality check via helper 0x405830. Not an IAT lookup - the "map" is the in-process stage dispatch table built by CRT globals, probed under an SEH scope so that a corrupted bucket chain produces a controlled unwind rather than a crash.

### SEH setup

No `fs:[0]` SEH frame installation observed - this is the non-SEH helper of the 4.

### IAT calls

(no direct IAT calls - all cross-calls are to intra-image helpers)

### Direct (E8 rel32) calls - unique targets

| callee_va | site_count | first_site |
|-----------|-----------:|------------|
| `0x405830` | 4 | `0x41001d` |
| `0x485720` | 4 | `0x410048` |
| `0x416be0` | 1 | `0x410139` |
| `0x49c010` | 1 | `0x410142` |
| `0x44c771` | 1 | `0x4101b4` |

### String references (.rdata)

(no string refs detected in operand immediates)

### Full disassembly

```
0x0040ffd0  push    ebp
0x0040ffd1  mov     ebp, esp
0x0040ffd3  push    ebx
0x0040ffd4  push    edi
0x0040ffd5  push    esi
0x0040ffd6  sub     esp, 0x30
0x0040ffd9  mov     esi, dword ptr [ebp + 0xc]
0x0040ffdc  mov     eax, dword ptr [ebp + 8]
0x0040ffdf  mov     ecx, dword ptr [0x4d2340]
0x0040ffe5  xor     ecx, ebp
0x0040ffe7  mov     dword ptr [ebp - 0x10], ecx
0x0040ffea  cmp     eax, 0x4d2070
0x0040ffef  je      0x410022
0x0040fff1  mov     edi, dword ptr [eax + 0x10]
0x0040fff4  cmp     dword ptr [eax + 0x14], 0x10
0x0040fff8  jb      0x40fffc
0x0040fffa  mov     eax, dword ptr [eax]
0x0040fffc  mov     ecx, dword ptr [0x4d2084]
0x00410002  cmp     edi, ecx
0x00410004  jbe     0x41002f
0x00410006  sub     esp, 0xc
0x00410009  movzx   ecx, byte ptr [ebp - 0x38]
0x0041000d  mov     byte ptr [esp + 4], cl
0x00410011  mov     dword ptr [esp + 8], eax
0x00410015  mov     dword ptr [esp], edi
0x00410018  mov     ecx, 0x4d2070
0x0041001d  call    0x405830
0x00410022  mov     edi, dword ptr [ebp + 0x10]
0x00410025  cmp     esi, 0x4d2088
0x0041002b  jne     0x41005f
0x0041002d  jmp     0x41008f
0x0041002f  mov     ebx, 0x4d2070
0x00410034  cmp     ecx, 0x10
0x00410037  jb      0x41003f
0x00410039  mov     ebx, dword ptr [0x4d2070]
0x0041003f  mov     dword ptr [0x4d2080], edi
0x00410045  push    edi
0x00410046  push    eax
0x00410047  push    ebx
0x00410048  call    0x485720
0x0041004d  add     esp, 0xc
0x00410050  mov     byte ptr [ebx + edi], 0
0x00410054  mov     edi, dword ptr [ebp + 0x10]
0x00410057  cmp     esi, 0x4d2088
0x0041005d  je      0x41008f
0x0041005f  mov     ebx, dword ptr [esi + 0x10]
0x00410062  cmp     dword ptr [esi + 0x14], 0x10
0x00410066  jb      0x41006a
0x00410068  mov     esi, dword ptr [esi]
0x0041006a  mov     eax, dword ptr [0x4d209c]
0x0041006f  cmp     ebx, eax
0x00410071  jbe     0x410099
0x00410073  sub     esp, 0xc
0x00410076  movzx   eax, byte ptr [ebp - 0x38]
0x0041007a  mov     byte ptr [esp + 4], al
0x0041007e  mov     dword ptr [esp + 8], esi
0x00410082  mov     dword ptr [esp], ebx
0x00410085  mov     ecx, 0x4d2088
0x0041008a  call    0x405830
0x0041008f  cmp     edi, 0x4d20a0
0x00410095  jne     0x4100c8
0x00410097  jmp     0x4100f8
0x00410099  mov     ecx, 0x4d2088
0x0041009e  cmp     eax, 0x10
0x004100a1  jb      0x4100a9
0x004100a3  mov     ecx, dword ptr [0x4d2088]
0x004100a9  mov     dword ptr [0x4d2098], ebx
0x004100af  push    ebx
0x004100b0  push    esi
0x004100b1  push    ecx
0x004100b2  mov     esi, ecx
0x004100b4  call    0x485720
0x004100b9  add     esp, 0xc
0x004100bc  mov     byte ptr [esi + ebx], 0
0x004100c0  cmp     edi, 0x4d20a0
0x004100c6  je      0x4100f8
0x004100c8  mov     esi, dword ptr [edi + 0x10]
0x004100cb  cmp     dword ptr [edi + 0x14], 0x10
0x004100cf  jb      0x4100d3
0x004100d1  mov     edi, dword ptr [edi]
0x004100d3  mov     eax, dword ptr [0x4d20b4]
0x004100d8  cmp     esi, eax
0x004100da  jbe     0x410107
0x004100dc  sub     esp, 0xc
0x004100df  movzx   eax, byte ptr [ebp - 0x38]
0x004100e3  mov     byte ptr [esp + 4], al
0x004100e7  mov     dword ptr [esp + 8], edi
0x004100eb  mov     dword ptr [esp], esi
0x004100ee  mov     ecx, 0x4d20a0
0x004100f3  call    0x405830
0x004100f8  cmp     dword ptr [0x4d20c8], 0
0x004100ff  jne     0x410198
0x00410105  jmp     0x410135
0x00410107  mov     ebx, 0x4d20a0
0x0041010c  cmp     eax, 0x10
0x0041010f  jb      0x410117
0x00410111  mov     ebx, dword ptr [0x4d20a0]
0x00410117  mov     dword ptr [0x4d20b0], esi
0x0041011d  push    esi
0x0041011e  push    edi
0x0041011f  push    ebx
0x00410120  call    0x485720
0x00410125  add     esp, 0xc
0x00410128  mov     byte ptr [ebx + esi], 0
0x0041012c  cmp     dword ptr [0x4d20c8], 0
0x00410133  jne     0x410198
0x00410135  lea     esi, [ebp - 0x38]
0x00410138  push    esi
0x00410139  call    0x416be0
0x0041013e  add     esp, 4
0x00410141  push    esi
0x00410142  call    0x49c010
0x00410147  add     esp, 4
0x0041014a  mov     ecx, dword ptr [0x4d20cc]
0x00410150  cmp     eax, ecx
0x00410152  jbe     0x410172
0x00410154  sub     esp, 0xc
0x00410157  movzx   ecx, byte ptr [ebp - 0x3c]
0x0041015b  mov     byte ptr [esp + 4], cl
0x0041015f  mov     dword ptr [esp + 8], esi
0x00410163  mov     dword ptr [esp], eax
0x00410166  mov     ecx, 0x4d20b8
0x0041016b  call    0x405830
0x00410170  jmp     0x410198
0x00410172  mov     edi, 0x4d20b8
0x00410177  cmp     ecx, 0x10
0x0041017a  jb      0x410182
0x0041017c  mov     edi, dword ptr [0x4d20b8]
0x00410182  mov     dword ptr [0x4d20c8], eax
0x00410187  push    eax
0x00410188  push    esi
0x00410189  push    edi
0x0041018a  mov     esi, eax
0x0041018c  call    0x485720
0x00410191  add     esp, 0xc
0x00410194  mov     byte ptr [edi + esi], 0
0x00410198  mov     eax, dword ptr [ebp - 0x10]
0x0041019b  xor     eax, ebp
0x0041019d  mov     ecx, dword ptr [0x4d2340]
0x004101a3  cmp     ecx, eax
0x004101a5  jne     0x4101af
0x004101a7  add     esp, 0x30
0x004101aa  pop     esi
0x004101ab  pop     edi
0x004101ac  pop     ebx
0x004101ad  pop     ebp
0x004101ae  ret     
0x004101af  mov     ecx, dword ptr [ebp - 0x10]
0x004101b2  xor     ecx, ebp
0x004101b4  call    0x44c771
```

---

## TLV_PARSER_SEH @ `0x004128b0` (772 B, 239 insns)

**Role:** lifts an SSO-held payload into downstream record state; does NOT decode the driver's on-wire TLV format

**Semantic analysis:**

SEH-wrapped SSO-buffer decoder. Prologue installs the `fs:[0]` frame, body calls SSO-string accessor 0x4101c0, branches on its return flag, and continues into record stitching work. Despite the "TLV_PARSER" working label from Stage 104, the carve shows this helper does NOT decode the driver's wire TLV format: no imm32 operand matches any of the 13 driver serializer class_ids (0x120/0x131/0x14e/0x147/0x151/0x153/0x157/0x158/0x165/0x169/0x173/0x176/0x17a); 0x8001 magic NOT present as imm32. It is the svc-side consumer that lifts an SSO-held payload (already demarshalled upstream by the driver-facing dispatcher) and inserts it into downstream record state. The on-wire TLV decode lives driver-side.

### SEH setup

Classic MSVC `fs:[0]` frame installer detected. First `mov ..., fs:[0]` / `mov fs:[0], ...` sequence at `0x4128d0`. Scope operand: `link=ecx; handler=0x413cd0@0x4128c9`.

### IAT calls

(no direct IAT calls - all cross-calls are to intra-image helpers)

### Direct (E8 rel32) calls - unique targets

| callee_va | site_count | first_site |
|-----------|-----------:|------------|
| `0x4101c0` | 1 | `0x4128e6` |
| `0x44c6f4` | 4 | `0x412950` |
| `0x485720` | 2 | `0x412993` |
| `0x412d30` | 2 | `0x4129ab` |
| `0x44c724` | 3 | `0x4129e5` |
| `0x495efa` | 1 | `0x412b42` |
| `0x405450` | 2 | `0x412b4e` |
| `0x401110` | 2 | `0x412b6a` |
| `0x402c20` | 1 | `0x412b8a` |

### String references (.rdata)

(no string refs detected in operand immediates)

### TLV schema cross-reference (vs driver Stage 46 catalog)

Driver serializer class_ids scanned (13): `0x176`, `0x153`, `0x157`, `0x173`, `0x147`, `0x158`, `0x151`, `0x131`, `0x165`, `0x120`, `0x17a`, `0x169`, `0x14e`.
**No matches.** None of the 13 serializer class_ids appear as an imm32 operand in this helper.

0x8001 magic constant NOT seen in this helper's imm32s.

**Conclusion:** `TLV_PARSER_SEH` at `0x4128b0` is NOT the service-side TLV wire-format decoder. The 13 driver serializer class_ids and the 0x8001 framing magic are absent from its operand immediates. Its SSO accessor 0x4101c0 call and subsequent record-stitching flow indicates it is a downstream SSO payload lifter, operating on already-demarshalled data. Service-side wire decode (if present) lives in the broker-handle read path reached via different main-loop helpers; this helper sees only post-decode SSO strings.

### Full disassembly

```
0x004128b0  push    ebp
0x004128b1  mov     ebp, esp
0x004128b3  push    ebx
0x004128b4  push    edi
0x004128b5  push    esi
0x004128b6  sub     esp, 0x40
0x004128b9  mov     eax, dword ptr [ebp + 0xc]
0x004128bc  mov     dword ptr [ebp - 0x1c], esp
0x004128bf  mov     dword ptr [ebp - 0x10], 0xffffffff
0x004128c6  lea     ecx, [ebp - 0x18]
0x004128c9  mov     dword ptr [ebp - 0x14], 0x413cd0
0x004128d0  mov     edx, dword ptr fs:[0]
0x004128d7  mov     dword ptr [ebp - 0x18], edx
0x004128da  mov     dword ptr fs:[0], ecx
0x004128e1  lea     esi, [ebp - 0x4c]
0x004128e4  push    eax
0x004128e5  push    esi
0x004128e6  call    0x4101c0
0x004128eb  add     esp, 8
0x004128ee  mov     eax, dword ptr [ebp - 0x3c]
0x004128f1  test    eax, eax
0x004128f3  je      0x412911
0x004128f5  mov     edi, dword ptr [ebp + 8]
0x004128f8  mov     bl, 1
0x004128fa  test    edi, 0xfffffffd
0x00412900  jne     0x4129ed
0x00412906  cmp     dword ptr [ebp - 0x38], 0x10
0x0041290a  jb      0x412918
0x0041290c  mov     ecx, dword ptr [ebp - 0x4c]
0x0041290f  jmp     0x41291b
0x00412911  xor     ebx, ebx
0x00412913  jmp     0x412ae9
0x00412918  lea     ecx, [ebp - 0x4c]
0x0041291b  mov     dword ptr [ebp - 0x34], 0
0x00412922  mov     dword ptr [ebp - 0x30], 0
0x00412929  mov     dword ptr [ebp - 0x2c], 0
0x00412930  test    eax, eax
0x00412932  js      0x412b47
0x00412938  mov     dword ptr [ebp - 0x20], ecx
0x0041293b  cmp     eax, 0x1000
0x00412940  mov     dword ptr [ebp - 0x28], eax
0x00412943  jb      0x41296d
0x00412945  add     eax, 0x23
0x00412948  mov     dword ptr [ebp - 0x10], 0
0x0041294f  push    eax
0x00412950  call    0x44c6f4
0x00412955  add     esp, 4
0x00412958  test    eax, eax
0x0041295a  je      0x412b30
0x00412960  mov     ecx, eax
0x00412962  add     ecx, 0x23
0x00412965  and     ecx, 0xffffffe0
0x00412968  mov     dword ptr [ecx - 4], eax
0x0041296b  jmp     0x41297f
0x0041296d  mov     dword ptr [ebp - 0x10], 0
0x00412974  push    eax
0x00412975  call    0x44c6f4
0x0041297a  add     esp, 4
0x0041297d  mov     ecx, eax
0x0041297f  mov     eax, dword ptr [ebp - 0x28]
0x00412982  mov     dword ptr [ebp - 0x24], ecx
0x00412985  mov     dword ptr [ebp - 0x34], ecx
0x00412988  lea     esi, [ecx + eax]
0x0041298b  mov     dword ptr [ebp - 0x2c], esi
0x0041298e  push    eax
0x0041298f  push    dword ptr [ebp - 0x20]
0x00412992  push    ecx
0x00412993  call    0x485720
0x00412998  add     esp, 0xc
0x0041299b  mov     dword ptr [ebp - 0x30], esi
0x0041299e  mov     dword ptr [ebp - 0x10], 2
0x004129a5  lea     eax, [ebp - 0x34]
0x004129a8  push    eax
0x004129a9  push    0
0x004129ab  call    0x412d30
0x004129b0  add     esp, 8
0x004129b3  mov     ebx, eax
0x004129b5  mov     edx, dword ptr [ebp - 0x24]
0x004129b8  test    edx, edx
0x004129ba  lea     esi, [ebp - 0x4c]
0x004129bd  mov     edi, dword ptr [ebp + 8]
0x004129c0  je      0x4129ed
0x004129c2  mov     ecx, dword ptr [ebp - 0x28]
0x004129c5  cmp     ecx, 0x1000
0x004129cb  jb      0x4129e3
0x004129cd  mov     eax, dword ptr [edx - 4]
0x004129d0  add     edx, -4
0x004129d3  sub     edx, eax
0x004129d5  cmp     edx, 0x20
0x004129d8  jae     0x412b30
0x004129de  add     ecx, 0x23
0x004129e1  mov     edx, eax
0x004129e3  push    ecx
0x004129e4  push    edx
0x004129e5  call    0x44c724
0x004129ea  add     esp, 8
0x004129ed  dec     edi
0x004129ee  cmp     edi, 1
0x004129f1  ja      0x412ae9
0x004129f7  mov     eax, dword ptr [ebp - 0x3c]
0x004129fa  cmp     dword ptr [ebp - 0x38], 0x10
0x004129fe  jb      0x412a03
0x00412a00  mov     esi, dword ptr [ebp - 0x4c]
0x00412a03  mov     dword ptr [ebp - 0x34], 0
0x00412a0a  mov     dword ptr [ebp - 0x30], 0
0x00412a11  mov     dword ptr [ebp - 0x2c], 0
0x00412a18  test    eax, eax
0x00412a1a  mov     dword ptr [ebp - 0x28], ebx
0x00412a1d  je      0x412a5f
0x00412a1f  js      0x412b53
0x00412a25  mov     dword ptr [ebp - 0x20], esi
0x00412a28  mov     dword ptr [ebp - 0x10], 0
0x00412a2f  cmp     eax, 0x1000
0x00412a34  mov     dword ptr [ebp - 0x24], eax
0x00412a37  jb      0x412a6f
0x00412a39  add     eax, 0x23
0x00412a3c  push    eax
0x00412a3d  call    0x44c6f4
0x00412a42  add     esp, 4
0x00412a45  test    eax, eax
0x00412a47  mov     ecx, dword ptr [ebp - 0x20]
0x00412a4a  je      0x412b30
0x00412a50  mov     edx, eax
0x00412a52  add     edx, 0x23
0x00412a55  and     edx, 0xffffffe0
0x00412a58  mov     dword ptr [edx - 4], eax
0x00412a5b  mov     eax, edx
0x00412a5d  jmp     0x412a7b
0x00412a5f  mov     dword ptr [ebp - 0x24], 0
0x00412a66  mov     dword ptr [ebp - 0x20], 0
0x00412a6d  jmp     0x412a9b
0x00412a6f  push    eax
0x00412a70  call    0x44c6f4
0x00412a75  add     esp, 4
0x00412a78  mov     ecx, dword ptr [ebp - 0x20]
0x00412a7b  mov     dword ptr [ebp - 0x34], eax
0x00412a7e  mov     edx, dword ptr [ebp - 0x24]
0x00412a81  lea     esi, [eax + edx]
0x00412a84  mov     dword ptr [ebp - 0x2c], esi
0x00412a87  push    edx
0x00412a88  push    ecx
0x00412a89  mov     dword ptr [ebp - 0x20], eax
0x00412a8c  push    eax
0x00412a8d  call    0x485720
0x00412a92  add     esp, 0xc
0x00412a95  mov     dword ptr [ebp - 0x24], esi
0x00412a98  mov     dword ptr [ebp - 0x30], esi
0x00412a9b  mov     dword ptr [ebp - 0x10], 1
0x00412aa2  lea     eax, [ebp - 0x34]
0x00412aa5  push    eax
0x00412aa6  push    1
0x00412aa8  call    0x412d30
0x00412aad  add     esp, 8
0x00412ab0  mov     ebx, eax
0x00412ab2  mov     ecx, dword ptr [ebp - 0x20]
0x00412ab5  test    ecx, ecx
0x00412ab7  mov     edx, dword ptr [ebp - 0x24]
0x00412aba  je      0x412ae2
0x00412abc  sub     edx, ecx
0x00412abe  cmp     edx, 0x1000
0x00412ac4  jb      0x412ad8
0x00412ac6  mov     eax, dword ptr [ecx - 4]
0x00412ac9  add     ecx, -4
0x00412acc  sub     ecx, eax
0x00412ace  cmp     ecx, 0x20
0x00412ad1  jae     0x412b30
0x00412ad3  add     edx, 0x23
0x00412ad6  mov     ecx, eax
0x00412ad8  push    edx
0x00412ad9  push    ecx
0x00412ada  call    0x44c724
0x00412adf  add     esp, 8
0x00412ae2  mov     eax, dword ptr [ebp - 0x28]
0x00412ae5  and     al, bl
0x00412ae7  mov     ebx, eax
0x00412ae9  mov     eax, dword ptr [ebp - 0x38]
0x00412aec  cmp     eax, 0x10
0x00412aef  jb      0x412b1d
0x00412af1  mov     ecx, dword ptr [ebp - 0x4c]
0x00412af4  lea     esi, [eax + 1]
0x00412af7  cmp     esi, 0x1000
0x00412afd  jb      0x412b13
0x00412aff  mov     edx, dword ptr [ecx - 4]
0x00412b02  add     ecx, -4
0x00412b05  sub     ecx, edx
0x00412b07  cmp     ecx, 0x20
0x00412b0a  jae     0x412b30
0x00412b0c  add     eax, 0x24
0x00412b0f  mov     esi, eax
0x00412b11  mov     ecx, edx
0x00412b13  push    esi
0x00412b14  push    ecx
0x00412b15  call    0x44c724
0x00412b1a  add     esp, 8
0x00412b1d  mov     eax, dword ptr [ebp - 0x18]
0x00412b20  mov     dword ptr fs:[0], eax
0x00412b26  mov     eax, ebx
0x00412b28  add     esp, 0x40
0x00412b2b  pop     esi
0x00412b2c  pop     edi
0x00412b2d  pop     ebx
0x00412b2e  pop     ebp
0x00412b2f  ret     
0x00412b30  sub     esp, 0x14
0x00412b33  xorps   xmm0, xmm0
0x00412b36  movups  xmmword ptr [esp], xmm0
0x00412b3a  mov     dword ptr [esp + 0x10], 0
0x00412b42  call    0x495efa
0x00412b47  mov     dword ptr [ebp - 0x10], 0
0x00412b4e  call    0x405450
0x00412b53  mov     dword ptr [ebp - 0x10], 0
0x00412b5a  call    0x405450
0x00412b5f  nop     
0x00412b60  push    ebp
0x00412b61  sub     esp, 0x14
0x00412b64  add     ebp, 0xc
0x00412b67  lea     ecx, [ebp - 0x34]
0x00412b6a  call    0x401110
0x00412b6f  add     esp, 0x14
0x00412b72  pop     ebp
0x00412b73  ret     
0x00412b74  nop     word ptr cs:[eax + eax]
0x00412b80  push    ebp
0x00412b81  sub     esp, 0x14
0x00412b84  add     ebp, 0xc
0x00412b87  lea     ecx, [ebp - 0x4c]
0x00412b8a  call    0x402c20
0x00412b8f  add     esp, 0x14
0x00412b92  pop     ebp
0x00412b93  ret     
0x00412b94  nop     word ptr cs:[eax + eax]
0x00412ba0  push    ebp
0x00412ba1  sub     esp, 0x14
0x00412ba4  add     ebp, 0xc
0x00412ba7  lea     ecx, [ebp - 0x34]
0x00412baa  call    0x401110
0x00412baf  add     esp, 0x14
0x00412bb2  pop     ebp
0x00412bb3  ret     
```

---

## Counts

- **helpers_carved**: 4
- **seh_wrapped**: 2
- **iat_calls_total**: 1
- **string_refs_total**: 28
- **tlv_class_ids_handled**: 0
