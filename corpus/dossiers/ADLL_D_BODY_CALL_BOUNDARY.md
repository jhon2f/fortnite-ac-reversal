# adll export d real-body call boundary

**Pinned adll SHA-256:** `28B0756D2BE21386AE826511DEAFEC906976CF7E10DB6E34856AD3B863ECD6E7`

## Real-body and call site

Export `d` has an entry `c3 cc` trap. The following real body starts at +2 and
reaches its first computed indirect call after 38 instructions:

```asm
0x18002DE34  mov r9, qword ptr [rip+0xCC705]  ; global RVA 0xFA540
0x18002DE3B  sub r9, rax                       ; RAX already includes imul by r12
...
0x18002DE46  call r9
```

`tools/resolve_adll_d_call.py` verifies the arithmetic against the captured offline
trace. However, an offline-to-live arithmetic probe produces a target outside loaded
modules and is not used as a resolution.

## VEH capture

`tools/adll_d_breakpoint.cpp` uses a one-shot `int3` at the call site in a disposable
Python-free native host. It captures the actual R9/RAX/R12/global values, restores
the original byte, and skips only the captured indirect call. No game process is
accessed and the target is not invoked.

Verified capture:

```text
call_address      = 0x7FF985E7DE46
R9 target         = 0xE5B368916AC9D0D6
RAX               = 0x189BA8AADFD5BEA2
R12               = 0x202CF8C74AF738EF
qword[global]     = 0xFE4F113C4A9F8F78
target module     = none
```

Machine output: `extract/adll_d_live_breakpoint.json`.

The target is outside loaded modules. The host subsequently exited with code 2816;
this is **not** reported as a clean body return. The captured call is therefore
unresolved, not evidence for a named API or a natural blob consumer.

## Build and reproduce

```powershell
cmd.exe /c C:\Users\user\Downloads\eac\tools\build_adll_d_breakpoint.bat
C:\Users\user\Downloads\eac\tools\adll_d_breakpoint.exe
```

The C++ probe builds with MSVC v143-compatible VS18 `/W4 /WX`. It uses `fopen_s`
instead of suppressing a CRT warning. The run may terminate after the capture;
the JSON is written before the indirect call is skipped.

## Boundary

Direct invocation past the entry trap reaches the call but does not yield a valid
target. A natural internal caller or a same-epoch valid runtime state is required
before assigning semantics. Do not use the arithmetic resolver's guessed target
or claim that this probe completed the preflight pipeline.
