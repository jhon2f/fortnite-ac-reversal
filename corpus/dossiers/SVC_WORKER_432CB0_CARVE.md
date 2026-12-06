# svc.exe — fn `0x00432cb0` WORKER-thread carve (Stage 101)

## 1. Carve bounds and provenance

- Binary: `EasyAntiCheat_EOS.exe` (svc.exe)
- Arch: I386, ImageBase = `0x00400000`
- Fn head VA: `0x00432cb0`
- Carved end VA (next-prolog or +0x600): `0x00432d10`
- Size: **96 B** / **39 insns**
- CreateThread call-site using it: `0x0043251c` (inside caller fn `0x00432194`; push of lpStartAddress at `0x00432513`)
- CFG guard slot (NOT a WinAPI): `0x004cb9d8` = __guard_dispatch_icall_fptr
- ReadFile IAT slot (reference): `0x004cc0f4`

## 2. Full line-by-line disassembly

```asm
0x00432cb0  push     ebp
0x00432cb1  mov      ebp, esp
0x00432cb3  push     ebx
0x00432cb4  push     edi
0x00432cb5  push     esi
0x00432cb6  sub      esp, 8
0x00432cb9  mov      esi, dword ptr [ebp + 8]
0x00432cbc  mov      eax, dword ptr [0x4d2340]
0x00432cc1  xor      eax, ebp
0x00432cc3  mov      dword ptr [ebp - 0x10], eax
0x00432cc6  mov      edi, dword ptr [esi]
0x00432cc8  mov      ecx, dword ptr [esi + 4]
0x00432ccb  lea      ebx, [esi + 8]
0x00432cce  call     dword ptr [0x4cb9d8]
0x00432cd4  lea      eax, [ebp - 0x14]
0x00432cd7  push     eax
0x00432cd8  push     0x200
0x00432cdd  push     ebx
0x00432cde  push     1
0x00432ce0  push     edi
0x00432ce1  call     ecx
0x00432ce3  mov      dword ptr [esi + 0x208], eax
0x00432ce9  mov      eax, dword ptr [ebp - 0x10]
0x00432cec  xor      eax, ebp
0x00432cee  mov      ecx, dword ptr [0x4d2340]
0x00432cf4  cmp      ecx, eax
0x00432cf6  jne      0x432d04
0x00432cf8  xor      eax, eax
0x00432cfa  add      esp, 8
0x00432cfd  pop      esi
0x00432cfe  pop      edi
0x00432cff  pop      ebx
0x00432d00  pop      ebp
0x00432d01  ret      4
0x00432d04  mov      ecx, dword ptr [ebp - 0x10]
0x00432d07  xor      ecx, ebp
0x00432d09  call     0x44c771
0x00432d0e  int3     
0x00432d0f  int3     
```

Raw function bytes (hex):

```
0x00432cb0  55 89 e5 53 57 56 83 ec 08 8b 75 08 a1 40 23 4d
0x00432cc0  00 31 e8 89 45 f0 8b 3e 8b 4e 04 8d 5e 08 ff 15
0x00432cd0  d8 b9 4c 00 8d 45 ec 50 68 00 02 00 00 53 6a 01
0x00432ce0  57 ff d1 89 86 08 02 00 00 8b 45 f0 31 e8 8b 0d
0x00432cf0  40 23 4d 00 39 c1 75 0c 31 c0 83 c4 08 5e 5f 5b
0x00432d00  5d c2 04 00 8b 4d f0 31 e9 e8 63 9a 01 00 cc cc
```

## 3. IAT calls `call dword ptr [imm32]`

| call VA | slot | name |
|---|---|---|
| `0x00432cce` | `0x004cb9d8` | <__guard_dispatch_icall_fptr>  (MSVC /guard:cf, NOT a real IAT) |

## 4. Register-indirect calls

| call VA | register |
|---|---|
| `0x00432ce1` | `ecx` |

## 5. Direct call-graph (E8 rel32 → svc fns)

| call VA | target |
|---|---|
| `0x00432d09` | `0x0044c771` — `__report_gsfailure` (/GS cookie mismatch) |

## 6. String references

_None decoded in the fn body._

## 7. Cross-ref vs. 6 Stage-23 ReadFile callers

The 6 confirmed `ReadFile` callers in svc.exe are:

- `0x004329c0`
- `0x00480940`
- `0x00496341`
- `0x004968a1`
- `0x004969f4`
- `0x0049a7f5`

**No direct (depth-1) call into any of the 6 ReadFile-caller fns.** → fn 0x432cb0 is NOT the IPC consumer that drains the pipe — any dispatch to a reader fn must happen **through the caller-supplied indirect `ecx` target**, not via an E8-rel32 edge.

## 8. Role classification

Scores against candidate archetypes:

| archetype | score |
|---|---:|
| work-queue consumer | -2 |
| pipe reader | 0 |
| telemetry sender | 0 |
| state synchronizer | -1 |
| CFG-guarded callback trampoline | 2 |

**Verdict: `CFG-guarded callback trampoline`**

Feature flags used for classification:

- `has_loop_backedge` = `False`
- `has_sleep_cv` = `False`
- `has_readfile` = `False`
- `has_winhttp` = `False`
- `has_devio` = `False`
- `has_interlocked` = `False`
- `cfg_guarded_indirects` = `0`
- `reaches_reader_fn` = `False`
- `telemetry_strings` = `0`
- `pipe_strings` = `0`

## 9. Narrative: what fn 0x432cb0 actually does

Structure, decoded line-by-line:

```
432cb0  push ebp / mov ebp,esp / push ebx,edi,esi / sub esp,8
432cb9  esi = ctx = ebp+8                         ; CreateThread lpParameter
432cbc  /GS cookie load:  eax = [0x4d2340] ^ ebp
432cc3  [ebp-0x10] = cookie
432cc6  edi = ctx[0]                              ; handle / context
432cc8  ecx = ctx[4]                              ; indirect target fn ptr
432ccb  ebx = ctx + 8                             ; 0x200-byte inline buffer
432cce  CALL [0x4cb9d8]   = __guard_dispatch_icall_fptr(ecx)   (MSVC CFG)
432cd4  push &local[-0x14]      ; arg5 out: bytes_processed
432cd8  push 0x200              ; arg4 : buffer length
432cdd  push ebx                ; arg3 : &ctx[8] (I/O buffer)
432cde  push 1                  ; arg2 : flag (write/opcode/flags=1)
432ce0  push edi                ; arg1 : ctx[0] handle
432ce1  CALL ecx                ; validated indirect dispatch
432ce3  ctx[0x208] = eax        ; store status/return into ctx
432ce9  /GS cookie check, epilog, ret 4 (stdcall @4)
```

**Role summary.**  Fn 0x432cb0 is **not** a work-queue consumer, pipe reader, telemetry sender, or state synchroniser in its own body.  It is a **CFG-guarded single-shot callback trampoline** designed to be used as `CreateThread.lpStartAddress`: the thread entry-point loads a worker-callback function-pointer out of a caller-supplied context struct, CFG-validates it, invokes it with a fixed 5-arg shape `(ctx[0], 1, &ctx[8], 0x200, &outlen)`, stores the return-value at `ctx[0x208]`, and exits the thread with eax=0.  The entire semantics is **delegated** through the function-pointer stored at `ctx[4]` by the caller (0x00432194 / near the CreateThread call at 0x0043251c), so whichever of the four candidate archetypes applies is determined by *that* callback — not by fn 0x432cb0 itself.

**Stage-97 label caveat.**  The Stage-97 watchdog pattern table rolled `SleepConditionVariableSRW` into the API list for fn 0x432cb0, but that API is not called inside its body (only two calls occur: `call [0x4cb9d8]` = CFG guard, and `call ecx` = validated indirect).  The Sleep* annotation is a transitive attribution from the containing orchestrator fn 0x00432194, not a feature of the thread fn itself.

**Readability note on 0x4cb9d8.**  The slot `[0x4cb9d8]` is the process-wide MSVC `__guard_dispatch_icall_fptr` value, initialised by the loader to `ntdll!LdrpValidateUserCallTarget` when /guard:cf is honoured by the OS, or to a pass-through stub otherwise.  It is NOT an entry of the static import table, which is why `SVC_FULL_IMPORT_TABLE.md` has no row for it.

## 10. Reproducibility

```bash
python C:/Users/user/Downloads/eac/extract/svc_worker_432cb0_carve.py
```
