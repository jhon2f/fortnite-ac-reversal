# svc.exe — broker 0x4d4660 is a SERVICE_STATUS_HANDLE (Stage 38)

Binary: `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000)

## 1. API behind `[0x004cc218]`

Static IAT slot `0x004cc218` resolves to **`ADVAPI32.dll!RegisterServiceCtrlHandlerExW`**.

## 2. Semantic role of broker 0x4d4660

The call at `0x0042b68c`:

```
  push     0                       ; lpContext = NULL
  push     0x0042c430              ; lpHandlerProc (HandlerEx fn)
  push     0x004be14c              ; lpServiceName = L"EasyAntiCheat_EOS"
  call     dword ptr [0x4cc218]    ; ADVAPI32!RegisterServiceCtrlHandlerExW
  mov      [0x4d4660], eax         ; broker = SERVICE_STATUS_HANDLE
```

`RegisterServiceCtrlHandlerExW` returns a **SERVICE_STATUS_HANDLE**. The broker at `0x004d4660` is therefore the service's status handle, not a case_id and not an ETW/WER session handle. Every subsequent reader of the broker feeds the handle to `ADVAPI32!SetServiceStatus` (IAT `[0x004cc228]`) together with the mutable `SERVICE_STATUS` struct at `0x004d4670` (state field `[+0x04]=0x004d4674`, controls-accepted field `[+0x18]=0x004d4688` initialised to `0x1388`, wait-hint field, check-point, exit-code).

### Field layout of SERVICE_STATUS at 0x4d4670

| offset | field | VA | observed init value |
|---:|---|---|---|
| +0x00 | dwServiceType           | 0x4d4670 | movsd from `0x4b1a40` (SERVICE_WIN32_OWN_PROCESS=0x10 pattern) |
| +0x04 | dwCurrentState          | 0x4d4674 | 1=STOPPED / 4=RUNNING at 0x42b728 |
| +0x08 | dwControlsAccepted      | 0x4d4678 | 1 (SERVICE_ACCEPT_STOP) |
| +0x0c | dwWin32ExitCode         | 0x4d467c | updated with 0 or 0x42a |
| +0x10 | dwServiceSpecificExit   | 0x4d4680 | 0 by default, exc-code when stop reason |
| +0x14 | dwCheckPoint            | 0x4d4684 | incremented via `[0x4d2290]++` |
| +0x18 | dwWaitHint              | 0x4d4688 | 0x1388 ms (5000) at startup |

## 3. All READERS of broker 0x4d4660

Total readers: **3**  (unique enclosing fns: **2**)

| reader VA | encoding | enclosing fn | next consumer | IAT api |
|---|---|---|---|---|
| `0x0042b75f` | `push [broker]` | `0x0042b650` | feeds ADVAPI32.dll!SetServiceStatus | `ADVAPI32.dll!SetServiceStatus` |
| `0x0042b849` | `push [broker]` | `0x0042b650` | feeds ADVAPI32.dll!SetServiceStatus | `ADVAPI32.dll!SetServiceStatus` |
| `0x0042c480` | `push [broker]` | `0x0042c430` | feeds ADVAPI32.dll!SetServiceStatus | `ADVAPI32.dll!SetServiceStatus` |

## 4. Handle consumers by API category

### Service* (3 sites)

- `0x0042b75f` → `ADVAPI32.dll!SetServiceStatus`
- `0x0042b849` → `ADVAPI32.dll!SetServiceStatus`
- `0x0042c480` → `ADVAPI32.dll!SetServiceStatus`

The handle is **never** passed to `Evt*`, `Crypt*`, `Reg*`, or `WinHttp*`. Every consumer is `ADVAPI32!SetServiceStatus`, which confirms the SERVICE_STATUS_HANDLE semantic role.

## 5. Full disasm of writer-enclosing fn `0x0042b650`

(disassembled 0x300 bytes starting at the prolog; semantic role: **ServiceMain / SCM registration dispatcher**. The function's three stack args are `argc`, `argv`, and an opcode selector (`3`=start-with-arg, `2`=update-status).)

```
0x0042b650  push     ebp
0x0042b651  mov      ebp, esp
0x0042b653  push     ebx
0x0042b654  push     edi
0x0042b655  push     esi
0x0042b656  sub      esp, 0x24c
0x0042b65c  mov      dword ptr [ebp - 0x1c], esp
0x0042b65f  mov      dword ptr [ebp - 0x10], 0xffffffff
0x0042b666  lea      eax, [ebp - 0x18]
0x0042b669  mov      dword ptr [ebp - 0x14], 0x42c6c0
0x0042b670  mov      ecx, dword ptr fs:[0]
0x0042b677  mov      dword ptr [ebp - 0x18], ecx
0x0042b67a  mov      dword ptr fs:[0], eax
0x0042b680  push     0
0x0042b682  push     0x42c430
0x0042b687  push     0x4be14c
0x0042b68c  call     dword ptr [0x4cc218]
0x0042b692  mov      dword ptr [0x4d4660], eax
0x0042b697  test     eax, eax
0x0042b699  je       0x42b855
0x0042b69f  mov      esi, dword ptr [ebp + 0xc]
0x0042b6a2  mov      ebx, dword ptr [ebp + 8]
0x0042b6a5  mov      dword ptr [0x4d4680], 0
0x0042b6af  mov      dword ptr [0x4d4688], 0x1388
0x0042b6b9  movsd    xmm0, qword ptr [0x4b1a40]
0x0042b6c1  movaps   xmmword ptr [0x4d4670], xmm0
0x0042b6c8  mov      ecx, dword ptr [0x4d2290]
0x0042b6ce  lea      edx, [ecx + 1]
0x0042b6d1  mov      dword ptr [0x4d2290], edx
0x0042b6d7  mov      dword ptr [0x4d4684], ecx
0x0042b6dd  push     0x4d4670
0x0042b6e2  push     eax
0x0042b6e3  call     dword ptr [0x4cc228]
0x0042b6e9  mov      edi, 0x57
0x0042b6ee  cmp      ebx, 3
0x0042b6f1  je       0x42b781
0x0042b6f7  cmp      ebx, 2
0x0042b6fa  jne      0x42b7a8
0x0042b700  push     dword ptr [esi + 4]
0x0042b703  call     0x4985b2
0x0042b708  add      esp, 4
0x0042b70b  xor      edi, edi
0x0042b70d  test     eax, eax
0x0042b70f  je       0x42b7a8
0x0042b715  mov      ecx, 0x4d45e0
0x0042b71a  push     eax
0x0042b71b  call     0x424350
0x0042b720  test     al, al
0x0042b722  je       0x42b86b
0x0042b728  mov      dword ptr [0x4d4674], 4
0x0042b732  mov      dword ptr [0x4d467c], 0
0x0042b73c  mov      dword ptr [0x4d4688], 0
0x0042b746  mov      dword ptr [0x4d4678], 1
0x0042b750  mov      dword ptr [0x4d4684], 0
0x0042b75a  push     0x4d4670
0x0042b75f  push     dword ptr [0x4d4660]
0x0042b765  call     dword ptr [0x4cc228]
0x0042b76b  mov      ecx, 0x4d45e0
0x0042b770  call     0x425570
0x0042b775  mov      ecx, 0x4d45e0
0x0042b77a  call     0x424520
0x0042b77f  jmp      0x42b7a8
0x0042b781  mov      ebx, dword ptr [esi + 4]
0x0042b784  push     0x4bd1b8
0x0042b789  push     ebx
0x0042b78a  call     0x49d390
0x0042b78f  add      esp, 8
0x0042b792  test     eax, eax
0x0042b794  je       0x42b7ba
0x0042b796  push     0x4bdcc8
0x0042b79b  push     ebx
0x0042b79c  call     0x49d390
0x0042b7a1  add      esp, 8
0x0042b7a4  test     eax, eax
0x0042b7a6  je       0x42b7ba
0x0042b7a8  mov      dword ptr [0x4d4674], 1
0x0042b7b2  mov      dword ptr [0x4d467c], edi
0x0042b7b8  jmp      0x42b826
0x0042b7ba  push     0x4bdcc8
0x0042b7bf  push     ebx
0x0042b7c0  call     0x49d390
0x0042b7c5  add      esp, 8
0x0042b7c8  mov      ebx, eax
0x0042b7ca  lea      edi, [ebp - 0x258]
0x0042b7d0  push     0x208
0x0042b7d5  push     0
0x0042b7d7  push     edi
0x0042b7d8  call     0x485ca0
0x0042b7dd  add      esp, 0xc
0x0042b7e0  push     0x104
0x0042b7e5  push     edi
0x0042b7e6  push     0
0x0042b7e8  call     dword ptr [0x4cc014]
0x0042b7ee  test     eax, eax
0x0042b7f0  je       0x42b800
0x0042b7f2  call     dword ptr [0x4cc008]
0x0042b7f8  test     eax, eax
0x0042b7fa  je       0x42b889
0x0042b800  call     dword ptr [0x4cc008]
0x0042b806  mov      dword ptr [0x4d4674], 1
0x0042b810  test     eax, 0x20000000
0x0042b815  je       0x42b821
0x0042b817  mov      dword ptr [0x4d4680], eax
0x0042b81c  mov      eax, 0x42a
0x0042b821  mov      dword ptr [0x4d467c], eax
0x0042b826  mov      dword ptr [0x4d4688], 0
0x0042b830  mov      dword ptr [0x4d4678], 1
0x0042b83a  mov      dword ptr [0x4d4684], 0
0x0042b844  push     0x4d4670
0x0042b849  push     dword ptr [0x4d4660]
0x0042b84f  call     dword ptr [0x4cc228]
0x0042b855  mov      eax, dword ptr [ebp - 0x18]
0x0042b858  mov      dword ptr fs:[0], eax
0x0042b85e  add      esp, 0x24c
0x0042b864  pop      esi
0x0042b865  pop      edi
0x0042b866  pop      ebx
0x0042b867  pop      ebp
0x0042b868  ret      8
```

Disasm instructions emitted: **119**

### Narrative

- `0x0042b680-0x0042b68c`: prepare RegisterServiceCtrlHandlerExW args — service name `L"EasyAntiCheat_EOS"`, handler fn `0x0042c430`, context NULL.
- `0x0042b68c`: call `ADVAPI32!RegisterServiceCtrlHandlerExW`.
- `0x0042b692`: **WRITER** — store returned SERVICE_STATUS_HANDLE into broker `[0x004d4660]`.
- `0x0042b697-0x0042b699`: if the handle is NULL → fail path at 0x42b855 (restore SEH, return).
- `0x0042b6a5-0x0042b6dd`: initialise SERVICE_STATUS block at 0x4d4670 (state=START_PENDING, controls-accepted=0, wait-hint=0x1388, check-point sourced from counter `[0x004d2290]++`).
- `0x0042b6e3`: first `SetServiceStatus(handle, &status)` — publishes START_PENDING to the SCM.
- `0x0042b6ee-0x0042b76b`: if `argv[0] == 2` and child-init ok (`0x424350`), transition to RUNNING (state=4, controls=1, exit=0, wait-hint=0) and publish via `[0x4cc228]=SetServiceStatus` again (READER `0x0042b75f` — `push [broker]`).
- `0x0042b770`: `call 0x00425570` — the **public event-emit entry** noted in Stage 1b/1c; runs the service body.
- `0x0042b77a`: `call 0x00424520` — cleanup on exit.
- `0x0042b7a8-0x0042b853`: publish terminal status — state=STOPPED, exit code (either 0 / caller-supplied `edi` / 0x42a / `[0x4cc008]=GetLastError()`), followed by READER `0x0042b849` feeding `SetServiceStatus` for the final transition.
- `0x0042b855-0x0042b868`: SEH unlink + epilog + `ret 8` (stdcall ServiceMain signature `(dwNumServicesArgs, lpServiceArgVectors)`).

## 6. Verdict

Broker `0x004d4660` is an **ADVAPI32 SERVICE_STATUS_HANDLE** owned by the service's `ServiceMain` (fn `0x0042b650`). It is produced by `RegisterServiceCtrlHandlerExW(L"EasyAntiCheat_EOS", HandlerEx=0x42c430, NULL)` and consumed only by `SetServiceStatus` through IAT slot `[0x004cc228]`. It is **not** an ETW session handle, **not** a WER report handle, **not** a Crypt context handle, **not** a registry key handle, and **not** a detection case_id.

## Reproducibility

```bash
python svc_broker_handle_source.py
```
