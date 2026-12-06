# Stage 77 — svc installer verb enumeration

`EasyAntiCheat_EOS.exe` (I386, ImageBase `0x400000`) is **dual-mode**:
when invoked by the SCM it is the anti-cheat service (`EasyAntiCheat_EOS.exe`);
when renamed/invoked as `EasyAntiCheat_EOS_Setup.exe` it enters the CLI-installer path,
parsing `GetCommandLineW()` output against a static **option table** and dispatching
to one of six setup-action handlers (plus three modifier flags).

`CommandLineToArgvW` is **not** imported — the binary walks `GetCommandLineW` output
with its own wide-string tokenizer (quote/`-`/whitespace-aware).

## Six setup verbs (byte-verified)

| option_id | verb (UTF-16LE in .rdata) | setup_action | requires product-id arg | admin? |
|-----------|--------------------------|--------------|--------------------------|--------|
| 1 | `install` @ `0x4bd5a8` | 1 | yes | yes |
| 2 | `uninstall` @ `0x4bd57e` | 2 | yes | yes |
| 3 | `repair` @ `0x4bd354` | 4 | no | yes |
| 6 | `qa-factory-reset` @ `0x4bd1e2` | 3 | no | no |
| 4 | `verify-installation` @ `0x4bd48c` | 5 | yes | no |
| 5 | `verify-and-install` @ `0x4bd592` | 6 | yes | maybe |
| 7 | `--version` @ `0x4bd4b4` | — (modifier) | no | no |
| 8 | `--help` @ `0x4bd436` | — (modifier) | no | no |
| 9 | `--elevated` @ `0x4bdeea` | — (modifier) | no | no |

**Six concrete verbs** = `install`, `uninstall`, `repair`, `verify-installation`, `verify-and-install`, `qa-factory-reset`.
**Three modifier flags** = `--help`, `--version`, `--elevated` (self-re-launch elevated via UAC).

## Option table (parser input)

Static table at `0x4b19ac`, stride **12 bytes** = `{DWORD flagA; DWORD option_id; LPCWSTR verb_str;}`.
Terminated by a `{0,0,0}` sentinel. Loaded into parser state at `0x42b16a`
(`mov dword ptr [ebp-0x9c], 0x4b19b0`), consumed by lookup helper `0x42b9e0`.

| # | entry VA | flagA | option_id | str_va | verb |
|---|----------|-------|-----------|--------|------|
| 0 | `0x4b19ac` | `0` | `1` | `0x4bd5a8` | `install` |
| 1 | `0x4b19b8` | `1` | `2` | `0x4bd57e` | `uninstall` |
| 2 | `0x4b19c4` | `1` | `3` | `0x4bd354` | `repair` |
| 3 | `0x4b19d0` | `0` | `6` | `0x4bd1e2` | `qa-factory-reset` |
| 4 | `0x4b19dc` | `0` | `4` | `0x4bd48c` | `verify-installation` |
| 5 | `0x4b19e8` | `1` | `5` | `0x4bd592` | `verify-and-install` |
| 6 | `0x4b19f4` | `1` | `7` | `0x4bd4b4` | `--version` |
| 7 | `0x4b1a00` | `0` | `8` | `0x4bd436` | `--help` |
| 8 | `0x4b1a0c` | `0` | `9` | `0x4bdeea` | `--elevated` |

## Argv parser structure

Parser fn body spans `0x42b0f0 .. ~0x42b5ab` (ends in a tail-call cleanup).

**Control flow:**
1. Read command line (via `GetCommandLineW` elsewhere in init); split to argv-like array (custom tokenizer).
2. `[ebp-0x9c] = 0x4b19b0` — store table base ptr into parser state struct.
3. Outer loop (header `0x42b1d3`): call lookup `0x42b9e0(state)` — walks the option table,
   does `lstrcmpiW`-equivalent of current token against each `verb_str`, on match writes
   `[ebp-0x90] = option_id` and advances cursor; returns 1 on match, 0 on exhaustion.
4. If matched, read matched `option_id` into edx and dispatch (cmp/jne cascade at `0x42b1ec..0x42b4ea`):

| option_id | matched verb | effect in parser |
|-----------|--------------|------------------|
| 1 | `install` | setup_action := 1; read product-id via 0x42c190 |
| 2 | `uninstall` | setup_action := 2; read product-id via 0x42c190 |
| 3 | `repair` | setup_action := 4; NO product-id read (reuses most recent) |
| 4 | `verify-installation` | setup_action := 5; read product-id via 0x42c190 |
| 5 | `verify-and-install` | setup_action := 6; read product-id via 0x42c190 |
| 6 | `qa-factory-reset` | setup_action := 3; NO product-id read |
| 7 | `--version` | modifier flag; call 0x41e4f0 (print version) |
| 8 | `--help` | modifier flag; call 0x41e070 (print help) |
| 9 | `--elevated` | modifier flag; set [ebp-0x48].bit0 (modifier); re-enter lookup loop |

5. Reject-duplicates check at `0x42b2fa`: "SetupAction already specified. New OptionId: %i; Existing SetupAction: %i."
6. After argv exhausted, if `setup_action != 0`, validate with `0x41e540(setup_action)`
   (tiny bitmask check `~(0x61 >> setup_action) & 1` — allows actions 1,2,3,4) and
   fall into the handler dispatcher `0x41aa00`.

### Parser disasm (first ~0x300 bytes starting at `0x42b140`)

```
0x0042b140  mov     ecx, dword ptr [ebp + 0xc]
0x0042b143  test    ecx, ecx
0x0042b145  je      0x42b390
0x0042b14b  cmp     dword ptr [ecx], 0
0x0042b14e  je      0x42b390
0x0042b154  mov     dword ptr [ebp - 0x64], 0
0x0042b15b  mov     dword ptr [ebp - 0x84], eax
0x0042b161  mov     dword ptr [ebp - 0x88], eax
0x0042b167  mov     dword ptr [ebp - 0x80], ecx
0x0042b16a  mov     dword ptr [ebp - 0x9c], 0x4b19b0
0x0042b174  mov     dword ptr [ebp - 0x68], 0
0x0042b17b  mov     dword ptr [ebp - 0x7c], 0
0x0042b182  mov     dword ptr [ebp - 0x78], 0
0x0042b189  mov     word ptr [ebp - 0x70], 0x2d
0x0042b18f  mov     word ptr [ebp - 0x6c], 0
0x0042b195  movaps  xmm0, xmmword ptr [0x4b1a30]
0x0042b19c  movups  xmmword ptr [ebp - 0x98], xmm0
0x0042b1a3  mov     dword ptr [ebp - 0x74], 0
0x0042b1aa  cmp     eax, 0x33
0x0042b1ad  jb      0x42b1be
0x0042b1af  shl     eax, 2
0x0042b1b2  push    eax
0x0042b1b3  call    0x49b3e0
0x0042b1b8  add     esp, 4
0x0042b1bb  mov     dword ptr [ebp - 0x64], eax
0x0042b1be  mov     dword ptr [ebp - 0x24], 0
0x0042b1c5  mov     dword ptr [ebp - 0x48], 0
0x0042b1cc  mov     dword ptr [ebp - 0x2c], 0
0x0042b1d3  mov     eax, dword ptr [ebp - 0x48]
0x0042b1d6  mov     ecx, eax
0x0042b1d8  mov     eax, ecx
0x0042b1da  mov     dword ptr [ebp - 0x48], eax
0x0042b1dd  mov     dword ptr [ebp - 0x10], 5
0x0042b1e4  nop     word ptr cs:[eax + eax]
0x0042b1f0  lea     ecx, [ebp - 0x9c]
0x0042b1f6  call    0x42b9e0
0x0042b1fb  test    al, al
0x0042b1fd  je      0x42b2f7
0x0042b203  mov     edx, dword ptr [ebp - 0x68]
0x0042b206  test    edx, edx
0x0042b208  mov     ecx, dword ptr [ebp - 0x24]
0x0042b20b  jne     0x42b314
0x0042b211  mov     edx, dword ptr [ebp - 0x90]
0x0042b217  cmp     edx, 6
0x0042b21a  jg      0x42b233
0x0042b21c  test    ecx, ecx
0x0042b21e  je      0x42b233
0x0042b220  push    ecx
0x0042b221  push    edx
0x0042b222  push    0x4be798
0x0042b227  push    1
0x0042b229  call    0x41cc30
0x0042b22e  add     esp, 0x10
0x0042b231  jmp     0x42b1f0
0x0042b233  mov     cl, 1
0x0042b235  cmp     edx, 9
0x0042b238  je      0x42b1d8
0x0042b23a  cmp     edx, 4
0x0042b23d  jg      0x42b26c
0x0042b23f  cmp     edx, 2
0x0042b242  jg      0x42b28f
0x0042b244  cmp     edx, 1
0x0042b247  je      0x42b2b7
0x0042b249  cmp     edx, 2
0x0042b24c  jne     0x42b54d
0x0042b252  mov     dword ptr [ebp - 0x24], 2
0x0042b259  mov     ecx, dword ptr [ebp - 0x78]
0x0042b25c  lea     edx, [ebp - 0x60]
0x0042b25f  call    0x42c190
0x0042b264  mov     dword ptr [ebp - 0x2c], eax
0x0042b267  jmp     0x42b1d3
0x0042b26c  cmp     edx, 6
0x0042b26f  jg      0x42b4e2
0x0042b275  cmp     edx, 5
0x0042b278  je      0x42b2d1
0x0042b27a  cmp     edx, 6
0x0042b27d  jne     0x42b54d
0x0042b283  mov     dword ptr [ebp - 0x24], 3
0x0042b28a  jmp     0x42b1d3
0x0042b28f  cmp     edx, 3
0x0042b292  je      0x42b2eb
0x0042b294  cmp     edx, 4
0x0042b297  jne     0x42b54d
0x0042b29d  mov     dword ptr [ebp - 0x24], 5
0x0042b2a4  mov     ecx, dword ptr [ebp - 0x78]
0x0042b2a7  lea     edx, [ebp - 0x60]
0x0042b2aa  call    0x42c190
0x0042b2af  mov     dword ptr [ebp - 0x2c], eax
0x0042b2b2  jmp     0x42b1d3
0x0042b2b7  mov     dword ptr [ebp - 0x24], 1
0x0042b2be  mov     ecx, dword ptr [ebp - 0x78]
0x0042b2c1  lea     edx, [ebp - 0x60]
0x0042b2c4  call    0x42c190
0x0042b2c9  mov     dword ptr [ebp - 0x2c], eax
0x0042b2cc  jmp     0x42b1d3
0x0042b2d1  mov     dword ptr [ebp - 0x24], 6
0x0042b2d8  mov     ecx, dword ptr [ebp - 0x78]
0x0042b2db  lea     edx, [ebp - 0x60]
0x0042b2de  call    0x42c190
0x0042b2e3  mov     dword ptr [ebp - 0x2c], eax
0x0042b2e6  jmp     0x42b1d3
0x0042b2eb  mov     dword ptr [ebp - 0x24], 4
0x0042b2f2  jmp     0x42b1d3
0x0042b2f7  push    dword ptr [ebp - 0x24]
0x0042b2fa  push    0x4be432
0x0042b2ff  push    3
0x0042b301  mov     byte ptr [ebp - 0x1d], al
0x0042b304  call    0x41cc30
0x0042b309  movzx   ebx, byte ptr [ebp - 0x1d]
0x0042b30d  add     esp, 0xc
0x0042b310  xor     edi, edi
0x0042b312  jmp     0x42b330
0x0042b314  push    edx
0x0042b315  push    0x4bf09c
0x0042b31a  push    1
0x0042b31c  mov     byte ptr [ebp - 0x1d], al
0x0042b31f  call    0x41cc30
0x0042b324  movzx   ebx, byte ptr [ebp - 0x1d]
0x0042b328  mov     edi, 1
0x0042b32d  add     esp, 0xc
0x0042b330  mov     eax, dword ptr [ebp - 0x64]
0x0042b333  test    eax, eax
0x0042b335  je      0x42b340
0x0042b337  push    eax
0x0042b338  call    0x49a370
0x0042b33d  add     esp, 4
0x0042b340  test    bl, bl
0x0042b342  jne     0x42b3ab
0x0042b344  mov     ecx, dword ptr [ebp - 0x24]
0x0042b347  test    ecx, ecx
0x0042b349  je      0x42b390
0x0042b34b  cmp     byte ptr [ebp - 0x28], 0
0x0042b34f  jne     0x42b448
0x0042b355  mov     dword ptr [ebp - 0x10], 4
0x0042b35c  push    ecx
0x0042b35d  call    0x41e540
0x0042b362  add     esp, 4
0x0042b365  test    al, al
0x0042b367  mov     ecx, dword ptr [ebp - 0x24]
0x0042b36a  je      0x42b448
```

## Setup-action handler dispatcher

**VA: `0x41aa00`** — reads `edx = [ebp+8]` (setup_action), dispatches to per-verb handler.

| setup_action | verb(s) | handler VA | SCM APIs used |
|--------------|---------|------------|---------------|
| 1 | `install` | `0x41ab80` | `OpenSCManagerW`, `CreateServiceW`, `ChangeServiceConfig2W` |
| 2 | `uninstall` | `0x41acef` | `OpenSCManagerW`, `OpenServiceW`, `ControlService`, `DeleteService` |
| 3 | `qa-factory-reset` | `0x41bb70` | *(launches child + self-exec)* |
| 4 | `repair` | `0x41ab8f` | `OpenSCManagerW`, `OpenServiceW`, `ControlService`, `DeleteService`, `CreateServiceW`, `StartServiceW` |
| 5 | `verify-installation` | `0x41acff` | `OpenSCManagerW`, `OpenServiceW`, `QueryServiceStatus`, `QueryServiceObjectSecurity` |
| 6 | `verify-and-install` | `0x41c3b0` | `OpenSCManagerW`, `CreateServiceW`, `QueryServiceStatus` |

### Dispatcher disasm (`0x41aa00`)

```
0x0041aa00  push    ebp
0x0041aa01  mov     ebp, esp
0x0041aa03  push    ebx
0x0041aa04  push    edi
0x0041aa05  push    esi
0x0041aa06  sub     esp, 0xd4
0x0041aa0c  mov     ebx, ecx
0x0041aa0e  mov     eax, dword ptr [ebp + 0xc]
0x0041aa11  mov     dword ptr [ebp - 0x1c], esp
0x0041aa14  mov     dword ptr [ebp - 0x10], 0xffffffff
0x0041aa1b  lea     ecx, [ebp - 0x18]
0x0041aa1e  mov     dword ptr [ebp - 0x14], 0x4236f0
0x0041aa25  mov     edx, dword ptr fs:[0]
0x0041aa2c  mov     dword ptr [ebp - 0x18], edx
0x0041aa2f  mov     dword ptr fs:[0], ecx
0x0041aa36  cmp     ebx, eax
0x0041aa38  je      0x41aa8a
0x0041aa3a  mov     esi, dword ptr [eax + 0x10]
0x0041aa3d  cmp     dword ptr [eax + 0x14], 8
0x0041aa41  jb      0x41aa45
0x0041aa43  mov     eax, dword ptr [eax]
0x0041aa45  mov     ecx, dword ptr [ebx + 0x14]
0x0041aa48  cmp     esi, ecx
0x0041aa4a  jbe     0x41aa6a
0x0041aa4c  sub     esp, 0xc
0x0041aa4f  movzx   ecx, byte ptr [ebp - 0xe0]
0x0041aa56  mov     byte ptr [esp + 4], cl
0x0041aa5a  mov     dword ptr [esp + 8], eax
0x0041aa5e  mov     dword ptr [esp], esi
0x0041aa61  mov     ecx, ebx
0x0041aa63  call    0x40b4b0
0x0041aa68  jmp     0x41aa8a
0x0041aa6a  mov     edi, ebx
0x0041aa6c  cmp     ecx, 8
0x0041aa6f  jb      0x41aa73
0x0041aa71  mov     edi, dword ptr [ebx]
0x0041aa73  mov     dword ptr [ebx + 0x10], esi
0x0041aa76  lea     ecx, [esi + esi]
0x0041aa79  push    ecx
0x0041aa7a  push    eax
0x0041aa7b  push    edi
0x0041aa7c  call    0x485720
0x0041aa81  add     esp, 0xc
0x0041aa84  mov     word ptr [edi + esi*2], 0
0x0041aa8a  mov     dword ptr [ebp - 0x20], ebx
0x0041aa8d  xorps   xmm0, xmm0
0x0041aa90  movups  xmmword ptr [ebp - 0x48], xmm0
0x0041aa94  mov     dword ptr [ebp - 0x38], 0
0x0041aa9b  mov     dword ptr [ebp - 0x34], 7
0x0041aaa2  mov     dword ptr [ebp - 0x10], 0
0x0041aaa9  call    0x41ae50
0x0041aaae  mov     edx, dword ptr [ebp + 8]
0x0041aab1  mov     ecx, dword ptr [ebp - 0x20]
0x0041aab4  mov     byte ptr [ecx + 0x18], al
0x0041aab7  mov     edi, 1
0x0041aabc  cmp     edx, 3
0x0041aabf  jg      0x41aaef
0x0041aac1  cmp     edx, 1
0x0041aac4  je      0x41ab80
0x0041aaca  cmp     edx, 2
0x0041aacd  je      0x41acef
0x0041aad3  cmp     edx, 3
0x0041aad6  jne     0x41ad31
0x0041aadc  lea     eax, [ebp - 0x48]
0x0041aadf  push    eax
0x0041aae0  push    1
0x0041aae2  push    0
0x0041aae4  push    ecx
0x0041aae5  call    0x41bb70
0x0041aaea  jmp     0x41ad2f
0x0041aaef  cmp     edx, 4
0x0041aaf2  je      0x41ab8f
0x0041aaf8  cmp     edx, 5
0x0041aafb  je      0x41acff
0x0041ab01  cmp     edx, 6
0x0041ab04  jne     0x41ad31
0x0041ab0a  lea     eax, [ebp - 0x48]
0x0041ab0d  push    eax
0x0041ab0e  push    ecx
0x0041ab0f  call    0x41c3b0
0x0041ab14  mov     esi, eax
0x0041ab16  test    eax, eax
0x0041ab18  je      0x41ad83
0x0041ab1e  mov     dword ptr [ebp - 0xe0], 0
0x0041ab28  call    dword ptr [0x4cbfcc]    ; KERNEL32.dll!GetCurrentProcess
0x0041ab2e  lea     edi, [ebp - 0xe0]
0x0041ab34  push    edi
0x0041ab35  push    8
0x0041ab37  push    eax
0x0041ab38  call    dword ptr [0x4cc1e4]    ; ADVAPI32.dll!OpenProcessToken
```

## SCM-API call sites (all handler fan-out)

| API | IAT | call site | containing fn |
|-----|-----|-----------|----------------|
| `CreateServiceW` | `0x4cc1b0` | `0x41eda5` | `0x41ed00` |
| `CreateServiceW` | `0x4cc1b0` | `0x428549` | `0x428513` |
| `DeleteService` | `0x4cc1d0` | `0x428799` | `0x42876b` |
| `DeleteService` | `0x4cc1d0` | `0x4311bb` | `0x431186` |
| `StartServiceW` | `0x4cc230` | `0x42855e` | `0x428513` |
| `ControlService` | `0x4cc1a4` | `0x4311b4` | `0x431186` |
| `QueryServiceStatus` | `0x4cc1f4` | `0x430d38` | `0x430d1c` |
| `QueryServiceStatus` | `0x4cc1f4` | `0x430d70` | `0x430d1c` |
| `OpenServiceW` | `0x4cc1ec` | `0x430bf4` | `0x430bc6` |
| `OpenServiceW` | `0x4cc1ec` | `0x430f4d` | `0x430f06` |
| `OpenServiceW` | `0x4cc1ec` | `0x4313b6` | `0x431306` |
| `OpenSCManagerW` | `0x4cc1e8` | `0x41b292` | `0x41b106` |
| `OpenSCManagerW` | `0x4cc1e8` | `0x4284f8` | `0x4284d6` |
| `OpenSCManagerW` | `0x4cc1e8` | `0x430bd8` | `0x430bc6` |
| `OpenSCManagerW` | `0x4cc1e8` | `0x430f31` | `0x430f06` |
| `OpenSCManagerW` | `0x4cc1e8` | `0x431397` | `0x431306` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x41b766` | `0x41b106` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x41eeae` | `0x41eea8` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x4242a9` | `0x4241e6` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x4287a0` | `0x42876b` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x4287a9` | `0x42876b` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x430c4f` | `0x430bc6` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x430f6a` | `0x430f06` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x43114c` | `0x430f7f` |
| `CloseServiceHandle` | `0x4cc1a0` | `0x4316b9` | `0x4315bf` |
| `ChangeServiceConfig2W` | `0x4cc19c` | `0x41eea2` | `0x41ee81` |
| `QueryServiceObjectSecurity` | `0x4cc1f0` | `0x4313d4` | `0x431306` |
| `QueryServiceObjectSecurity` | `0x4cc1f0` | `0x4315ff` | `0x4315bf` |
| `SetServiceObjectSecurity` | `0x4cc224` | `0x4319c4` | `0x43173b` |
| `GetCommandLineW` | `0x4cbfbc` | `0x488e0b` | `0x488df2` |

`CommandLineToArgvW` is **not imported** (confirmed via IAT walk).
`GetCommandLineW` IAT `0x4cbfbc` is called once at `0x488e0b` (CRT startup wrapper).

## Flag-only handlers

- `--version` → fn `0x41e4f0`
- `--help` → fn `0x41e070`
- `--elevated` → sets `--elevated` flag bit; no handler (self-relaunch under UAC via `ShellExecuteW runas` in the post-loop phase)

## Product ID string `95e760e6a6a447c28dc50db3e78d060f`

Found **4** reference(s) in the PE:

| VA | section | encoding | context |
|----|---------|----------|---------|
| `0x4bc6ad` | `.rdata` | ASCII | `ct identifier Example: EasyAntiCheat_EOS_Setup.exe install 95e760e6a6a447c28dc50db3e78d060f uninstall: (requires admin privileges) Uninstalls the Ea` |
| `0x4bc911` | `.rdata` | ASCII | `identifier Example: EasyAntiCheat_EOS_Setup.exe uninstall 95e760e6a6a447c28dc50db3e78d060f repair: (requires admin privileges) Repairs the Easy Ant` |
| `0x4bcdb8` | `.rdata` | ASCII | `r Example: EasyAntiCheat_EOS_Setup.exe verify-installation 95e760e6a6a447c28dc50db3e78d060f verify-and-install: (may require admin privileges) Verif` |
| `0x4bd0b9` | `.rdata` | ASCII | `er Example: EasyAntiCheat_EOS_Setup.exe verify-and-install 95e760e6a6a447c28dc50db3e78d060f Universal args: --version: Display the version of the se` |

### Direct .text xrefs to each Product-ID hit (32-bit absolute refs)

- `0x4bc6ad` (ASCII): *(no 32-bit abs-ptr xref in .text)*
- `0x4bc911` (ASCII): *(no 32-bit abs-ptr xref in .text)*
- `0x4bcdb8` (ASCII): *(no 32-bit abs-ptr xref in .text)*
- `0x4bd0b9` (ASCII): *(no 32-bit abs-ptr xref in .text)*

### Interpretation

All four Product-ID hits are **ASCII** in `.rdata`, embedded verbatim inside the
fixed `--help` usage text (format: `    Example: EasyAntiCheat_EOS_Setup.exe <verb> 95e760e6...`).
No .text pointer references any of them — the Product ID is **help-text literal only**
(an EOS placeholder/example Product ID), not a hard-coded runtime constant. The
product-id consumed at runtime is `argv[2]` captured by `0x42c190` and threaded into the
setup-action handlers via `ecx` (state struct offset holding a wide-string buffer).

## Summary

- Option table has **9** entries = **6** setup verbs + **3** modifier flags.
- Setup-action handler fns: **6** (one per verb).
- SCM API call sites: **30** total across **12** distinct APIs.
- Product-ID string references: **4** (all ASCII, all inside help-text; 0 runtime consumers).
