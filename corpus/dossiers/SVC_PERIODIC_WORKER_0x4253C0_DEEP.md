# svc.exe - 0x4253c0 deep carve (Stage 109)

Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`  (I386, ImageBase 0x00400000)

Targets:
- `0x004253c0` claimed periodic worker (per Stage 100 hand-off)
- `0x004250a0` tail-call target of the stub
- `0x004253e0` the function Stage 100 **conflated** with the stub
- `0x004283d0` the actual comparison site reached from the watcher
- `0x00424520` the enclosing dispatcher that calls all three

## A. Verdict on the Stage 100 label

**REFINED (not a periodic worker).** The Stage 100 disassembler walked the
20-byte stub at `0x004253c0` through its trailing int3 padding
and merged it with the separate function at `0x004253e0`. The
single `Sleep(30000)` seen by Stage 100 is NOT a periodic loop - it is a
one-shot sleep inside a thin **tail-call stub** that delays and then jumps
to `0x004250a0` (the HKLM TPM `EacQuoteKey` registry writer).

The function Stage 100 mistook for the worker body is actually the
**process-exit watcher / respawn detector** at `0x4253e0`, which is
INVOKED SYNCHRONOUSLY FROM THE DISPATCHER (not spawned on a thread). The
two `WaitForMultipleObjects` calls inside it block on `{shutdown_event,
hProcess}` with `nCount=2` and `dwMilliseconds=INFINITE`, i.e. wait for
either service shutdown OR the watched process to die.

## B. `0x004253c0` disasm (the thin stub)

Extent: `0x004253c0..0x004253d4` (20 bytes, 6 instructions).

```x86asm
0x004253c0: push ebp
0x004253c1: mov ebp, esp
0x004253c3: push 0x7530
0x004253c8: call dword ptr [0x4cc128]   ; KERNEL32.dll!Sleep
0x004253ce: pop ebp
0x004253cf: jmp 0x4250a0   ; -> 0x004250a0
```

Semantics (C):

```c
DWORD __stdcall sleep_then_retry_tpm_reg(void* unused) {
    Sleep(30000);              // 0x7530 ms = 30 s
    return reg_write_eac_quote_key_HKLM();   // tail call -> 0x004250a0
}
```

Callers:

- `push 0x004253c0` sites: 0x00424650
- direct `call 0x004253c0` sites: none

The only reference is a `push imm32` at `0x00424650` inside the dispatcher
`0x00424520`, used as `lpStartAddress` to the `CreateThread`
wrapper `0x00413e20` (verified Stage 100). So it is launched
**once per dispatcher iteration, only when the HKLM reg write at 0x4250a0
returned 2** (retry condition - most likely TPM transient error). Not
spawned at svc init; spawned on-demand as a delayed retry.

## C. `0x004253e0` disasm (process-exit watcher) - 341 bytes, 109 insns

```x86asm
0x004253e0: push ebp
0x004253e1: mov ebp, esp
0x004253e3: push ebx
0x004253e4: push edi
0x004253e5: push esi
0x004253e6: sub esp, 0x240
0x004253ec: mov edi, dword ptr [ebp + 0xc]
0x004253ef: mov eax, dword ptr [ebp + 8]
0x004253f2: mov dword ptr [ebp - 0x1c], esp
0x004253f5: mov dword ptr [ebp - 0x10], 0xffffffff
0x004253fc: lea ecx, [ebp - 0x18]
0x004253ff: mov dword ptr [ebp - 0x14], 0x42a160
0x00425406: mov edx, dword ptr fs:[0]
0x0042540d: mov dword ptr [ebp - 0x18], edx
0x00425410: mov dword ptr fs:[0], ecx
0x00425417: mov dword ptr [ebp - 0x24], eax
0x0042541a: mov dword ptr [ebp - 0x20], edi
0x0042541d: lea eax, [ebp - 0x24c]
0x00425423: push 0x104
0x00425428: push eax
0x00425429: push edi
0x0042542a: call 0x4afe08   ; thunk -> KERNEL32.dll!K32GetProcessImageFileNameW
0x0042542f: mov dword ptr [ebp - 0x28], eax
0x00425432: test eax, eax
0x00425434: sete bl
0x00425437: lea eax, [ebp - 0x24]
0x0042543a: push -1
0x0042543c: push 0
0x0042543e: push eax
0x0042543f: push 2
0x00425441: call dword ptr [0x4cc164]   ; KERNEL32.dll!WaitForMultipleObjects
0x00425447: cmp eax, 1
0x0042544a: setne al
0x0042544d: or al, bl
0x0042544f: je 0x425460
0x00425451: mov esi, edi
0x00425453: jmp 0x425516   ; -> 0x00425516
0x00425458: nop dword ptr [eax + eax]
0x00425460: mov dword ptr [ebp - 0x2c], edi
0x00425463: xorps xmm0, xmm0
0x00425466: movsd qword ptr [ebp - 0x34], xmm0
0x0042546b: xorps xmm0, xmm0
0x0042546e: movups xmmword ptr [ebp - 0x44], xmm0
0x00425472: lea esi, [ebp - 0x24c]
0x00425478: push esi
0x00425479: call 0x49d3e0   ; -> 0x0049d3e0
0x0042547e: add esp, 4
0x00425481: mov dword ptr [ebp - 0x10], 0xffffffff
0x00425488: lea edi, [ebp - 0x44]
0x0042548b: mov ecx, edi
0x0042548d: push eax
0x0042548e: push esi
0x0042548f: call 0x405940   ; -> 0x00405940
0x00425494: mov dword ptr [ebp - 0x10], 0
0x0042549b: push edi
0x0042549c: call 0x4283d0   ; -> 0x004283d0
0x004254a1: add esp, 4
0x004254a4: mov esi, eax
0x004254a6: mov eax, dword ptr [ebp - 0x30]
0x004254a9: cmp eax, 8
0x004254ac: jb 0x4254e0
0x004254ae: mov ecx, dword ptr [ebp - 0x44]
0x004254b1: lea edi, [eax*2 + 2]
0x004254b8: cmp edi, 0x1000
0x004254be: jb 0x4254d6
0x004254c0: mov edx, dword ptr [ecx - 4]
0x004254c3: add ecx, -4
0x004254c6: sub ecx, edx
0x004254c8: cmp ecx, 0x20
0x004254cb: jae 0x425535
0x004254cd: add eax, eax
0x004254cf: add eax, 0x25
0x004254d2: mov edi, eax
0x004254d4: mov ecx, edx
0x004254d6: push edi
0x004254d7: push ecx
0x004254d8: call 0x44c724   ; -> 0x0044c724
0x004254dd: add esp, 8
0x004254e0: test esi, esi
0x004254e2: mov eax, dword ptr [ebp - 0x2c]
0x004254e5: je 0x425514
0x004254e7: push eax
0x004254e8: call dword ptr [0x4cbf30]   ; KERNEL32.dll!CloseHandle
0x004254ee: mov dword ptr [ebp - 0x20], esi
0x004254f1: push -1
0x004254f3: push 0
0x004254f5: lea eax, [ebp - 0x24]
0x004254f8: push eax
0x004254f9: push 2
0x004254fb: call dword ptr [0x4cc164]   ; KERNEL32.dll!WaitForMultipleObjects
0x00425501: cmp eax, 1
0x00425504: jne 0x425516
0x00425506: mov edi, esi
0x00425508: cmp dword ptr [ebp - 0x28], 0
0x0042550c: jne 0x425460
0x00425512: jmp 0x425516   ; -> 0x00425516
0x00425514: mov esi, eax
0x00425516: test esi, esi
0x00425518: je 0x425521
0x0042551a: push esi
0x0042551b: call dword ptr [0x4cbf30]   ; KERNEL32.dll!CloseHandle
0x00425521: mov eax, dword ptr [ebp - 0x18]
0x00425524: mov dword ptr fs:[0], eax
0x0042552a: add esp, 0x240
0x00425530: pop esi
0x00425531: pop edi
0x00425532: pop ebx
0x00425533: pop ebp
0x00425534: ret 
```

Back edges: 1; forward branches: 7; rets: 1; cmp/test: 9; conditional jumps: 8.

## D. IAT / thunk calls inside `0x4253e0`

| site | kind | API / target | preceding `push imm32`s |
|---|---|---|---|
| `0x0042542a` | call thunk | `KERNEL32.dll!K32GetProcessImageFileNameW` | 0x104, ?, ? |
| `0x00425441` | call iat | `KERNEL32.dll!WaitForMultipleObjects` | -0x1, 0x0, ?, 0x2 |
| `0x004254e8` | call iat | `KERNEL32.dll!CloseHandle` | ?, ?, ? |
| `0x004254fb` | call iat | `KERNEL32.dll!WaitForMultipleObjects` | ?, -0x1, 0x0, ?, 0x2 |
| `0x0042551b` | call iat | `KERNEL32.dll!CloseHandle` | ? |

Direct intra-text calls:

| site | target | role |
|---|---|---|
| `0x00425453` | `0x00425516` | ? |
| `0x00425479` | `0x0049d3e0` | wcslen / wide-string-length |
| `0x0042548f` | `0x00405940` | std::wstring ctor (buf, len) |
| `0x0042549c` | `0x004283d0` | respawn scan (K32EnumProcesses + path compare) |
| `0x004254d8` | `0x0044c724` | msvcrt-style free_sized(ptr, cap) |
| `0x00425512` | `0x00425516` | ? |

## E. `K32GetProcessImageFileNameW` - which process?

The watcher is called from the dispatcher as

```x86asm
;; inside 0x424520 - WFMO returned 2 (new-process event)
0x00424617: mov eax, [ebp - 0x20]            ; eax = pCtx
0x0042461a: mov eax, [eax + 8]               ; eax = pCtx->field_08 (ring/slot?)
0x0042461d: mov eax, [eax + 0x10]            ; eax = target PID
0x00424620: test eax, eax                    ; bail on pid==0
0x00424622: je  0x42466e
0x00424624: push eax                         ; dwProcessId = target PID
0x00424625: push 0                           ; bInheritHandle = FALSE
0x00424627: push 0x101000                    ; dwDesiredAccess =
;;                                              PROCESS_QUERY_LIMITED_INFORMATION
;;                                            | SYNCHRONIZE
0x0042462c: call [0x4cc0d8]                  ; OpenProcess(0x101000, 0, pid)
0x00424632: mov [ebp - 0x24], eax            ; hProcess saved
;; ... TPM reg-write / retry-thread spawn ...
0x0042465d: push [ebp - 0x24]                ; arg1 = hProcess  (opened above)
0x00424660: mov eax, [ebp - 0x20]
0x00424663: push [eax + 0xc]                 ; arg0 = pCtx->field_0C (shutdown evt #1)
0x00424666: call 0x4253e0
```

Inside `0x4253e0`:

```x86asm
0x004253ec: mov edi, [ebp + 0xc]             ; edi = hProcess (arg1)
0x004253ef: mov eax, [ebp + 8]               ; eax = shutdown_event (arg0)
0x004253f5: mov [ebp - 0x10], 0xffffffff     ; SEH trampoline cookie
0x00425417: mov [ebp - 0x24], eax            ; WFMO handles[0] = shutdown_evt
0x0042541a: mov [ebp - 0x20], edi            ; WFMO handles[1] = hProcess
0x0042541d: lea eax, [ebp - 0x24c]           ; &path_buf[260]
0x00425423: push 0x104                       ; nSize = 260 (chars)
0x00425428: push eax                         ; lpImageFileName
0x00425429: push edi                         ; hProcess = arg1
0x0042542a: call 0x4afe08                    ; thunk -> KERNEL32!K32GetProcessImageFileNameW
0x0042542f: mov [ebp - 0x28], eax            ; path_len (0 on failure)
```

**Target process answer:** `hProcess` is **NOT** the service's own process.
It is a freshly `OpenProcess`-opened handle to a **third-party PID** supplied
by the dispatcher's event queue. The dispatcher receives PIDs via
`pCtx->field_08->field_10` after WaitForMultipleObjects reports
`WAIT_OBJECT_0+2` (the "new process enrolled" slot). This is the PID of a
**client/game process the service was asked to monitor** (through its IPC
from the per-game bdll/adll loader). K32GetProcessImageFileNameW therefore
captures the Win32 image path (`\\Device\\HarddiskVolumeN\\...\\game.exe`)
of that external process so it can be checked later.

## F. Comparison performed on the returned path

The watcher does **not** compare the path itself at capture time. It
captures the path, blocks until the process dies, and then enumerates ALL
live PIDs and compares each one's image path against the captured
(now-dead process) path.

```x86asm
;; immediately after K32GetProcessImageFileNameW
0x00425432: test eax, eax                    ; eax = captured path len
0x00425434: sete bl                          ; bl = (len == 0) ? 1 : 0
0x00425437: lea eax, [ebp - 0x24]            ; &{shutdown_evt, hProcess}
0x0042543a: push -1                          ; dwMilliseconds = INFINITE
0x0042543c: push 0                           ; bWaitAll = FALSE
0x0042543e: push eax                         ; lpHandles
0x0042543f: push 2                           ; nCount = 2
0x00425441: call [0x4cc164]                  ; WaitForMultipleObjects
0x00425447: cmp eax, 1                       ; expect WAIT_OBJECT_0+1 = proc died
0x0042544a: setne al                         ; al = (proc did NOT die first)
0x0042544d: or   al, bl                      ; OR (path-capture failed)
0x0042544f: je   0x425460                    ; both good -> scan respawns
0x00425451: mov  esi, edi                    ; else: esi = hProcess (will CloseHandle)
0x00425453: jmp  0x425516                    ;        and exit
```

When both `(path != NULL)` and `(WFMO == WAIT_OBJECT_0+1, i.e. target exited)`
hold, the watcher builds a `std::wstring` from the captured path buffer and
passes that string object to `0x4283d0`:

```x86asm
0x00425472: lea esi, [ebp - 0x24c]           ; path buffer
0x00425478: push esi
0x00425479: call 0x49d3e0                    ; wcslen-ish
0x0042547e: add esp, 4
0x00425488: lea edi, [ebp - 0x44]            ; &wstring
0x0042548b: mov ecx, edi
0x0042548d: push eax                         ; len
0x0042548e: push esi                         ; buf
0x0042548f: call 0x405940                    ; wstring::assign(buf, len)
0x0042549b: push edi                         ; &wstring
0x0042549c: call 0x4283d0                    ; <--- COMPARE: respawn scan
0x004254a1: add esp, 4
0x004254a4: mov esi, eax                     ; esi = matching hProcess or NULL
```

### Inside `0x004283d0` (237 B) - the actual compare

```x86asm
0x004283d0: push ebp
0x004283d1: mov ebp, esp
0x004283d3: push ebx
0x004283d4: push edi
0x004283d5: push esi
0x004283d6: sub esp, 0x210
0x004283dc: mov eax, dword ptr [0x4d2340]
0x004283e1: xor eax, ebp
0x004283e3: mov dword ptr [ebp - 0x10], eax
0x004283e6: mov dword ptr [ebp - 0x21c], 0
0x004283f0: push 0x2000
0x004283f5: call 0x44c763   ; -> 0x0044c763
0x004283fa: add esp, 4
0x004283fd: test eax, eax
0x004283ff: je 0x428492
0x00428405: mov esi, eax
0x00428407: lea eax, [ebp - 0x21c]
0x0042840d: push eax
0x0042840e: push 0x2000
0x00428413: push esi
0x00428414: call 0x4afe0e   ; thunk -> KERNEL32.dll!K32EnumProcesses
0x00428419: xor edi, edi
0x0042841b: test eax, eax
0x0042841d: je 0x428498
0x0042841f: cmp dword ptr [ebp - 0x21c], 4
0x00428426: jb 0x428498
0x00428428: xor ebx, ebx
0x0042842a: jmp 0x428459   ; -> 0x00428459
0x0042842c: nop dword ptr [eax]
0x00428430: push eax
0x00428431: lea eax, [ebp - 0x218]
0x00428437: push eax
0x00428438: call 0x497830   ; -> 0x00497830
0x0042843d: add esp, 8
0x00428440: test eax, eax
0x00428442: je 0x428498
0x00428444: push edi
0x00428445: call dword ptr [0x4cbf30]   ; KERNEL32.dll!CloseHandle
0x0042844b: inc ebx
0x0042844c: mov eax, dword ptr [ebp - 0x21c]
0x00428452: shr eax, 2
0x00428455: cmp ebx, eax
0x00428457: jae 0x428496
0x00428459: push dword ptr [esi + ebx*4]
0x0042845c: push 0
0x0042845e: push 0x101000
0x00428463: call dword ptr [0x4cc0d8]   ; KERNEL32.dll!OpenProcess
0x00428469: test eax, eax
0x0042846b: je 0x42844b
0x0042846d: mov edi, eax
0x0042846f: push 0x104
0x00428474: lea eax, [ebp - 0x218]
0x0042847a: push eax
0x0042847b: push edi
0x0042847c: call 0x4afe08   ; thunk -> KERNEL32.dll!K32GetProcessImageFileNameW
0x00428481: test eax, eax
0x00428483: je 0x428444
0x00428485: mov eax, dword ptr [ebp + 8]
0x00428488: cmp dword ptr [eax + 0x14], 8
0x0042848c: jb 0x428430
0x0042848e: mov eax, dword ptr [eax]
0x00428490: jmp 0x428430   ; -> 0x00428430
0x00428492: xor edi, edi
0x00428494: jmp 0x4284a1   ; -> 0x004284a1
0x00428496: xor edi, edi
0x00428498: push esi
0x00428499: call 0x44c76c   ; -> 0x0044c76c
0x0042849e: add esp, 4
0x004284a1: mov eax, dword ptr [ebp - 0x10]
0x004284a4: xor eax, ebp
0x004284a6: mov ecx, dword ptr [0x4d2340]
0x004284ac: cmp ecx, eax
0x004284ae: jne 0x4284bd
0x004284b0: mov eax, edi
0x004284b2: add esp, 0x210
0x004284b8: pop esi
0x004284b9: pop edi
0x004284ba: pop ebx
0x004284bb: pop ebp
0x004284bc: ret 
```

Decompiled:

```c
HANDLE find_respawn_by_path(std::wstring* needle) {
    DWORD* pids = (DWORD*)heap_alloc(0x2000);  // 0x4afdf0+_ = bcrypt etc.
    if (!pids) return NULL;
    DWORD bytes_used = 0;
    if (!K32EnumProcesses(pids, 0x2000, &bytes_used)) goto fail;
    if (bytes_used < 4) goto fail;
    for (DWORD i = 0; i < bytes_used/4; ++i) {
        HANDLE h = OpenProcess(0x101000, FALSE, pids[i]);
        if (!h) continue;
        WCHAR cand[0x104];
        if (K32GetProcessImageFileNameW(h, cand, 0x104) == 0) {
            CloseHandle(h);
            continue;
        }
        // compare cand[] against needle's buffer using 0x497830
        //   (heap-promoted when needle->len >= 8, else inline buf)
        if (wstring_equals(needle, cand)) return h;   // keep handle!
        CloseHandle(h);
    }
fail:
    free(pids);
    return NULL;
}
```

The compare is **wide-string equality of the full Win32 image file path**,
done via `0x497830` (inlined fast path for short strings, falls through to
the heap buffer when `needle->len >= 8`). It is NOT a hash, NOT a static
whitelist, NOT a signature check - it is literally "does any currently
running process have the same `K32GetProcessImageFileNameW` string as the
process that just died?"

## G. Action when a respawn is detected vs when it isn't

Back in `0x4253e0` after `0x4283d0` returns:

```x86asm
0x004254a4: mov esi, eax                     ; esi = matching hProcess (NULL if none)
;; free the std::wstring's heap buffer if long
0x004254a6: mov eax, [ebp - 0x30]
0x004254a9: cmp eax, 8
0x004254ac: jb  0x4254e0                     ; skip free for SSO
;; ... heap free via 0x44c724(ptr, cap) ...
0x004254e0: test esi, esi
0x004254e2: mov eax, [ebp - 0x2c]            ; eax = saved original hProcess
0x004254e5: je  0x425514                     ; no respawn -> fall through
;; -------- respawn found: ADOPT the new handle --------
0x004254e7: push eax                         ; eax = old (dead) hProcess
0x004254e8: call [0x4cbf30]                  ; CloseHandle(old hProcess)
0x004254ee: mov [ebp - 0x20], esi            ; WFMO handles[1] = NEW hProcess
0x004254f1: push -1
0x004254f3: push 0
0x004254f5: lea eax, [ebp - 0x24]
0x004254f8: push eax
0x004254f9: push 2
0x004254fb: call [0x4cc164]                  ; WFMO(shutdown_evt, NEW_hProcess, INFINITE)
0x00425501: cmp eax, 1                       ; wait for NEW process to die too
0x00425504: jne 0x425516                     ; shutdown -> exit chain
0x00425506: mov edi, esi                     ; edi = new hProcess (will be freed by next iter)
0x00425508: cmp [ebp - 0x28], 0              ; was the initial path-capture valid?
0x0042550c: jne 0x425460                     ; yes -> LOOP BACK, rescan respawns
0x00425512: jmp 0x425516
;; -------- no respawn: tear down and exit --------
0x00425514: mov esi, eax                     ; esi = old hProcess
0x00425516: test esi, esi
0x00425518: je  0x425521
0x0042551a: push esi
0x0042551b: call [0x4cbf30]                  ; CloseHandle(whatever we're holding)
0x00425521: ... SEH unwind & ret ...
```

Behavioural summary:

- **No respawn found** - watcher closes the (already dead) process handle
  and returns. The dispatcher's outer loop goes back to WFMO on the queue.
- **Respawn found** - watcher closes the dead handle, **adopts the newly
  found live process as the next monitoring target**, waits for IT to die,
  then rescans. Repeats until shutdown_event fires (`cmp eax, 1 / jne`) or
  until no more respawn is seen.

Critically there is **no "kill", "report", "BSOD", "terminate", or network
send-telemetry" branch here**. The watcher's only observable side-effects
are `OpenProcess`, `K32GetProcessImageFileNameW`, `CloseHandle`, and
`WaitForMultipleObjects`. The decision of whether the respawn is
"suspicious" is taken OUTSIDE this function - the fact that a respawn
happened is signalled implicitly by the watcher continuing to hold a live
handle to `found_pid` until the next iteration. Any policy on top of that
(e.g. a telemetry pipe write, a session kick) lives in the enclosing
dispatcher `0x424520`, not here.

## H. The two handles WaitForMultipleObjects waits on

Both `WaitForMultipleObjects` calls inside `0x4253e0` have `nCount=2`:

| index | handle | source | role |
|---|---|---|---|
| 0 | `[ebp - 0x24]` | arg0 to 0x4253e0 = `pCtx->field_0c` | **shutdown event** (dispatcher's cancel signal) |
| 1 | `[ebp - 0x20]` | arg1 to 0x4253e0 = `OpenProcess(pid, 0x101000)` | **hProcess** - the watched process itself, signalled when it exits |

So the 2 handles are **not two shutdown events** (Stage 100's wording was
imprecise); they are `{shutdown, target_process}`. The target-process
handle counts as waitable because `0x101000` includes `SYNCHRONIZE`.

The caller `pCtx->field_0c` is loaded in `0x424520` at `0x00424562` as the
FIRST-position handle of the dispatcher's own 3-element WFMO, so it IS
one of the dispatcher's own shutdown events (`pCtx->shutdown[0]`).
The OTHER dispatcher shutdown event (`pCtx[0x00]`) is not forwarded into
the watcher - the watcher only honours one of them.

## I. `0x004250a0` - tail-call target of the stub (TPM reg writer)

Extent: `0x004250a0..0x00425370` (720 bytes, 201 insns).

Wide-string literals referenced by this function:

| VA | content |
|---|---|
| `0x004bd3aa` | `'Microsoft Platform Crypto Provider'` |
| `0x004be094` | `'PcpTpmPersistentKeyBlob'` |
| `0x004be0c4` | `'OpaqueKeyBlob'` |
| `0x004b1880` | `'SYSTEM\\CurrentControlSet\\Services\\Tpm\\PlatformQuoteKeys'` |
| `0x004b18f0` | `'EacQuoteKey'` |
| `0x004b1900` | `'Key'` |

IAT / thunk calls:

| site | kind | API | role |
|---|---|---|---|
| `0x00425113` | call thunk | `ncrypt.dll!NCryptOpenStorageProvider` | TPM-backed key operation via Platform Crypto Provider |
| `0x00425178` | call thunk | `ncrypt.dll!NCryptImportKey` | TPM-backed key operation via Platform Crypto Provider |
| `0x00425186` | call thunk | `ncrypt.dll!NCryptFreeObject` | TPM-backed key operation via Platform Crypto Provider |
| `0x004251b4` | call thunk | `ncrypt.dll!NCryptExportKey` | TPM-backed key operation via Platform Crypto Provider |
| `0x0042520d` | call thunk | `ncrypt.dll!NCryptExportKey` | TPM-backed key operation via Platform Crypto Provider |
| `0x00425225` | call thunk | `ncrypt.dll!NCryptFreeObject` | TPM-backed key operation via Platform Crypto Provider |
| `0x0042522d` | call thunk | `ncrypt.dll!NCryptFreeObject` | TPM-backed key operation via Platform Crypto Provider |
| `0x004252d6` | call iat | `ADVAPI32.dll!RegOpenKeyExW` | HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys |
| `0x00425300` | call iat | `ADVAPI32.dll!RegSetValueExW` | REG_BINARY write of 'EacQuoteKey' / 'Key' value |
| `0x0042531a` | call iat | `ADVAPI32.dll!RegCloseKey` | close reg handle |

Reads of `.rdata` strings include `'Microsoft Platform Crypto Provider'`,
`'PcpTpmPersistentKeyBlob'`, `'OpaqueKeyBlob'`, the reg-path assembled from
a 128-byte chunk at `0x4b1880..0x4b1900`, the value name `'EacQuoteKey'`
at `0x4b18f0`, and `'Key'` at `0x4b1900`. The function

1. opens the NCrypt storage provider `'Microsoft Platform Crypto Provider'`,
2. imports (or opens) the persistent TPM key `'PcpTpmPersistentKeyBlob'`,
3. exports it as `'OpaqueKeyBlob'`,
4. opens `HKLM\SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys`
   with `KEY_ALL_ACCESS (0xf003f)`,
5. writes the blob under value `'EacQuoteKey'` / `'Key'` as `REG_BINARY` (3),
6. closes the reg key.

Return codes: `0` on success, `2..7` on various failure stages. The
specific value `2` (the branch at `0x00424645: cmp eax, 2 / jne`) is the
one that triggers the stub re-launch at `0x4253c0` via `CreateThread`,
so `0x004253c0` is specifically a **TPM-provider-transient-retry**
helper, not a periodic worker.

## J. Enclosing dispatcher `0x00424520` and the spawn site

The dispatcher is thiscall-like (`pCtx` passed in `ecx`). It holds:

- `pCtx[0x00]` - shutdown event handle 1
- `pCtx[0x0c]` - shutdown event handle 2 (forwarded into 0x4253e0)
- `pCtx[0x10]` - new-process-arrival event (initial queue)
- `pCtx[0x18]` - new-process-arrival event (post-init queue)
- `pCtx[0x08]->[0x10]` - current PID to monitor

Main shape:

```c
DWORD __thiscall svc_pid_monitor_dispatcher(pCtx) {
    // --- phase 1: initial drain, cap 0x31 iters ---
    for (int i = 0; i <= 0x31; ++i) {
        DWORD r = WaitForMultipleObjects(3, {pCtx[0xc],pCtx[0],pCtx[0x10]},
                                         FALSE, INFINITE);
        if (r == 2) {
            // 0x4246f0 = drain/queue-advance; returns false on queue-empty
            if (!queue_pop(pCtx, &slot)) goto done;
            break;  // phase 2 below
        }
        if (r >= 2) Sleep(100);   // retry
        else        goto done;    // shutdown
    }
    // --- phase 2: swap in pCtx[0x18] as the new-process slot ---
    handles[2] = pCtx[0x18];
    for (int j = 0; j <= 0x30; ++j) {
        DWORD r = WaitForMultipleObjects(3, {pCtx[0xc],pCtx[0],pCtx[0x18]},
                                         FALSE, INFINITE);
        if      (r <  2) goto done;      // shutdown
        else if (r == 2) {               // new PID event
            DWORD pid = pCtx->field_08->field_10;
            if (!pid) goto done;
            HANDLE h = OpenProcess(0x101000, FALSE, pid);
            if (!h) goto done;
            int rc = reg_write_eac_quote_key_HKLM(); // 0x004250a0
            if (rc == 2) {
                // transient TPM failure -> schedule 30s retry
                spawn_thread(&sleep_then_retry_tpm_reg, NULL, NULL, 1);
                                                        // 0x00413e20
            }
            process_exit_watcher(pCtx[0xc], h);        // 0x004253e0
            goto done;
        } else Sleep(100);                              // retry
    }
done: ... SEH unwind & ret ...
}
```

Callers of each sub-function:

- `0x004253c0` push-site(s): 0x00424650
- `0x004253c0` direct call(s): none
- `0x004250a0` direct call(s): 0x00424640
- `0x004250a0` tail-jmp(s): 0x004253cf (the stub)
- `0x004253e0` direct call(s): 0x00424666
- `0x004283d0` direct call(s): 0x0042549c

So `0x4253c0` is reached from EXACTLY ONE site - the
`CreateThread(..., 0x4253c0, ...)` inside the dispatcher's `rc == 2` branch.
It is **not** spawned at service init. It is spawned on-demand, at most
once per monitored process, only when the HKLM reg write returned the
retry code `2`.

## K. Classification

| question | answer |
|---|---|
| Is `0x004253c0` a periodic worker? | **No.** It runs exactly once per spawn; there is no back-edge. |
| Is it a heartbeat? | **No.** It does not touch an in-memory liveness counter or produce a signal. It writes an HKLM TPM key registry value as a side effect. |
| Is it a driver-liveness check? | **No.** It touches TPM (ncrypt / Platform Crypto Provider) and HKLM registry only - no `DeviceIoControl`, no `NtDeviceIoControlFile`, no file-handle probe of `\\?\\EasyAntiCheat_EOS`. |
| Is it an anti-impersonation / process-rename detector? | **No**, `0x004253c0` itself is not. However the SEPARATE function `0x004253e0` that Stage 100 conflated with it **is** a process-respawn detector - it holds the image path of a monitored client process, waits for it to die, then scans all live PIDs for one with an identical `K32GetProcessImageFileNameW` string and adopts it as the next target. |
| Correct label for `0x004253c0` | **delayed-retry TPM registry writer stub** (`sleep_then_retry_tpm_reg`). Thread entry invoked when `reg_write_eac_quote_key_HKLM` returned `2`. |
| Correct label for `0x004253e0` | **process-exit respawn watcher** (`watch_target_exit_then_hunt_respawn`). Not spawned on a thread by itself; invoked synchronously by the dispatcher inside a per-PID handling block. |

## L. Counts

- **stub_fn_insns** = 6
- **stub_fn_size** = 20
- **watcher_fn_insns** = 109
- **watcher_fn_size** = 341
- **fn_insns_combined** = 115
- **iat_calls_combined** = 6
- **watcher_cmp_sites** = 9
- **watcher_cond_branches** = 8
- **data_globals_touched** = 14
- **scan_fn_size** = 237
- **scan_fn_insns** = 80
- **callers_of_stub** = 1
- **callers_of_watcher** = 1
- **callers_of_reg_writer** = 2

## Reproducibility

```
python extract/svc_periodic_worker_deep.py
```
