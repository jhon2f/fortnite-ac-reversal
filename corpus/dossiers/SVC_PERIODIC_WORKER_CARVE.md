# svc.exe - 0x413df0 deep carve (Stage 100)

Binary: `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe`  (I386, ImageBase 0x00400000)
Target function: **0x00413df0**  (claimed PERIODIC_WORKER by Stage 97)

## A. Verdict on Stage 97 label

REJECTED: fn 0x413df0 does **not** itself call `WaitForSingleObject`,
`SleepConditionVariableSRW`, or `SHGetFolderPathW`. It is a
**CreateThread entry-point trampoline** (a.k.a. `thread_start_shim`).

- Trampoline is passed as `lpStartAddress` via wrapper `0x00413e20` (`spawn_thread(fn, arg, out_handle, flags)`).
- Wrapper is invoked from **3** call sites in svc.
- Those sites pass **3** distinct real worker function pointers that the trampoline dispatches into via `call ecx`.

## B. fn 0x413df0 disasm skeleton

Extent: `0x00413df0..0x00413e20` (48 bytes, 22 instructions).

```x86asm
0x00413df0: push ebp
0x00413df1: mov ebp, esp
0x00413df3: push edi
0x00413df4: push esi
0x00413df5: mov esi, dword ptr [ebp + 8]
0x00413df8: test esi, esi
0x00413dfa: je 0x413e18
0x00413dfc: mov ecx, dword ptr [esi]
0x00413dfe: mov edi, dword ptr [esi + 4]
0x00413e01: call dword ptr [0x4cb9d8]   ; <indirect @ 0x004cb9d8>
0x00413e07: push edi
0x00413e08: call ecx
0x00413e0a: add esp, 4
0x00413e0d: push 8
0x00413e0f: push esi
0x00413e10: call 0x44c724   ; direct call
0x00413e15: add esp, 8
0x00413e18: xor eax, eax
0x00413e1a: pop esi
0x00413e1b: pop edi
0x00413e1c: pop ebp
0x00413e1d: ret 4
```

Key indirection: `call dword ptr [0x004cb9d8]` -> `0x00439b50` (section `.text`).

`0x00439b50` is a `ret 0` stub (a CFG-style indirect-call-guard slot in disabled state); i.e. a no-op guard before the real callback dispatch.

## C. Main-loop structure and exit condition

**No backward edges**: fn 0x413df0 is linear - NOT a loop body itself.
The `je 0x413e18` at the top is a one-shot early-exit (desc==NULL). Control
falls through: guard call -> `call ecx` (dispatch) -> free(desc) -> `ret 4`.

Returns: 0x00413e1d (`ret 4` -> stdcall with one 32-bit arg).

## D. IAT / indirect / direct calls inside fn 0x413df0

### IAT / IAT-thunk calls

| site | API | preceding `push imm32`s | purpose |
|---|---|---|---|
| `0x00413e01` | `<indirect @ 0x004cb9d8>` | ?, ? | - |

### Indirect calls (register / data-slot)

| site | target | preceding pushes |
|---|---|---|
| `0x00413e08` | `ecx` | ?, ? |

### Direct relative calls

| site | target |
|---|---|
| `0x00413e10` | `0x0044c724` |

## E. .data / .rdata globals touched (fn 0x413df0)

| kind | VA | section |
|---|---|---|
| read | `0x004cb9d8` | .rdata |

## F. Trampoline narrative (what fn 0x413df0 actually is)

Decompiled in C:

```c
// __stdcall thread entry; arg = descriptor pointer (fn,arg)
DWORD WINAPI thread_start_shim(void* desc) {
    if (!desc) return 0;
    typedef void (__cdecl *userfn_t)(void*);
    userfn_t fn  = ((userfn_t*)desc)[0];
    void*    arg = ((void**)desc)[1];
    (*(void(__cdecl**)(void))0x004cb9d8)();  // CFG-guard no-op (ret 0 stub)
    fn(arg);                                  // real worker
    free_sized(desc, 8);                      // sub_44c724(desc, 8)
    return 0;
}
```

## G. Spawn wrapper 0x00413e20 and its callers

The wrapper allocates an 8-byte `{fn,arg}` descriptor and calls
`CreateThread(NULL, 0, &thread_start_shim, desc, 0, NULL)`. On failure it
frees the descriptor; on success it stores the thread handle to `*out`.

Direct callers of the wrapper: **3**

| caller site | pushed args (recent-first) | worker fn candidate |
|---|---|---|
| `0x00423b75` | 0x423d50 | `0x00423d50` |
| `0x00424365` | ?, ?, 0x1, 0x0, 0x0, 0x423fd0 | `0x00423fd0` |
| `0x00424655` | 0x0, 0x101000, 0x1, 0x0, 0x0, 0x4253c0 | `0x004253c0` |

## H. Carved real worker functions (spawned via the trampoline)

### worker fn `0x00423d50` (529 bytes, 128 insns, 0 back-edges)

Globals touched: R `0x004beb36`(.rdata), R `0x004beb46`(.rdata), R `0x004beb56`(.rdata), R `0x004beb66`(.rdata), R `0x004beb76`(.rdata), R `0x004beb86`(.rdata), R `0x004beb90`(.rdata), R `0x004beba2`(.rdata), R `0x004bebb2`(.rdata), R `0x004bebc2`(.rdata), R `0x004bebd2`(.rdata), R `0x004bebe2`(.rdata)

### worker fn `0x00423fd0` (296 bytes, 83 insns, 0 back-edges)

| site | API | purpose | preceding pushes |
|---|---|---|---|
| `0x0042400c` | `KERNEL32.dll!LoadLibraryW` | io | ? |
| `0x00424030` | `KERNEL32.dll!GetProcAddress` | io | ?, ? |
| `0x00424043` | `<indirect @ 0x004cb9d8>` | io | ?, ? |
| `0x0042408a` | `KERNEL32.dll!LoadLibraryW` | io | ? |
| `0x004240ae` | `KERNEL32.dll!GetProcAddress` | io | ?, ? |
| `0x004240c1` | `<indirect @ 0x004cb9d8>` | io | ?, ? |
| `0x004240d7` | `KERNEL32.dll!FreeLibrary` | io | ? |
| `0x004240e1` | `KERNEL32.dll!FreeLibrary` | io | ?, ? |

Globals touched: R `0x004b1792`(.rdata), R `0x004b17a2`(.rdata), R `0x004b17b6`(.rdata), R `0x004b17c6`(.rdata), R `0x004b17d6`(.rdata), R `0x004b17e6`(.rdata), R `0x004b17ef`(.rdata), R `0x004cb9d8`(.rdata), R `0x004cbfa8`(.rdata), R `0x004cc028`(.rdata), R `0x004cc0b8`(.rdata)

### worker fn `0x004253c0` (373 bytes, 127 insns, 1 back-edge)

| site | API | purpose | preceding pushes |
|---|---|---|---|
| `0x004253c8` | `KERNEL32.dll!Sleep` | wait/sleep | ?, 0x7530 |
| `0x0042542a` | `KERNEL32.dll!K32GetProcessImageFileNameW` | file | 0x104, ?, ? |
| `0x00425441` | `KERNEL32.dll!WaitForMultipleObjects` | wait/sleep | -0x1, 0x0, ?, 0x2 |
| `0x004254e8` | `KERNEL32.dll!CloseHandle` | io | ?, ?, ? |
| `0x004254fb` | `KERNEL32.dll!WaitForMultipleObjects` | wait/sleep | ?, -0x1, 0x0, ?, 0x2 |
| `0x0042551b` | `KERNEL32.dll!CloseHandle` | io | ? |

Globals touched: R `0x004cbf30`(.rdata), R `0x004cc128`(.rdata), R `0x004cc164`(.rdata)

## I. Timeouts and folder targets found across spawned workers

_No WaitForSingleObject call with a resolvable timeout found in the spawned workers._

### Sleep() durations

| worker fn | call site | ms |
|---|---|---|
| `0x004253c0` | `0x004253c8` | 30000 |

_No SHGetFolderPathW invocation with identifiable CSIDL found in spawned workers._

## J. Counts

- **fn_size_bytes** = 48
- **iat_calls** = 1
- **indirect_calls** = 1
- **direct_calls** = 1
- **back_edges_in_main_fn** = 0
- **spawn_wrapper_callers** = 3
- **distinct_real_workers** = 3
- **wait_timeouts_found** = 0
- **sleep_calls_found** = 1
- **shgetfolderpathw_found** = 0

## Reproducibility

```
python extract/svc_periodic_worker_carve.py
```
