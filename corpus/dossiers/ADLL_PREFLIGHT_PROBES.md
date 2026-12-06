# a.dll Preflight Environment-Probe Enumeration (Stage 65)

Scan starts at preflight orchestrator `0x18008f1b6` and covers `0x8000` bytes of linearly-disassembled code (6266 instructions).

## 0. Counts

| category | count |
|---|---:|
| total probes | 7 |
| mutex / event | 1 |
| timing | 0 |
| anti-debug | 1 |
| VM / hypervisor detect | 0 |
| path | 1 |
| registry | 0 |
| cpu-feature | 0 |
| module-presence | 2 |
| env-var | 1 |
| service | 0 |
| other | 1 |

## 1. Mutex / event probes

| probe VA | api / insn | argument | comparison | action |
|---|---|---|---|---|
| `0x180092117` | `KERNEL32.dll!CreateEventW` | rcx=imm=0x1; rdx=imm=0x1; r8=imm=0x1ca4bc; r9=imm=0x18 | test rax, rax @0x180092124 | je -> 0x1800923e2 @0x180092127 |

## 2. Timing probes

_(none observed)_

## 3. Anti-debug probes

| probe VA | api / insn | argument | comparison | action |
|---|---|---|---|---|
| `0x180092420` | `KERNEL32.dll!GetLastError` | rcx="launcher_error.error_debugger"@0x1800fe872; rdx="(CreateThread: {0})"@0x1800ff57b; r8="Debugger has been detected. Please unload it and try again"@0x1800f75e0; r9=imm=0x18 | - | - |

## 4. VM / hypervisor detect (CPUID / RDTSC / SIDT / SGDT)

_(none observed)_

## 5. Path probes

| probe VA | api / insn | argument | comparison | action |
|---|---|---|---|---|
| `0x180091c99` | `KERNEL32.dll!GetTempPathW` | rcx=imm=0x105; rdx="]..{7...x.....y..8+.;..L.6$'.f}o...".."@0x1800f8fc0; r8="launcher_error.error_set_environment_variables"@0x1800fe743; r9=".......rNko.....136Z7..V4.^..9.....".....R.X.U.9......y..t..I.+51E<%^.7?Kh.....<.......-X6h.&C#ZZS.g.7-../..s1...B..........T..."@0x181640b40 | cmp eax, ecx @0x180091ca6 | ja -> 0x180096479 @0x180091ca8 |

## 6. Registry probes

_(none observed)_

## 7. CPU-feature probes

_(none observed)_

## 8. Module-presence probes (LoadLibrary / GetModuleHandle)

| probe VA | api / insn | argument | comparison | action |
|---|---|---|---|---|
| `0x18008f629` | `KERNEL32.dll!LoadLibraryW` | rcx="gdi32.dll"@0x1800ffbec; rdx="8.@....1...S...`.\..UF..pX.\"....5#./6.>.`..........8....$.w..I.........y...~..h.Q..V...pj.Osi.r."@0x1800f55c5; r8=imm=0xc634ab7f; r9=[0x1821d08a8 .data] | - | - |
| `0x180090ca1` | `KERNEL32.dll!GetModuleHandleW` | rcx="ntdll.dll"@0x1800ffb5e; rdx="kernelbase.dll"@0x1800ffb88; r8="launcher_error.error_failed_path_query"@0x1800fe4fa; r9=imm=0x1 | test rax, rax @0x180090ca7 | je -> 0x1800910f4 @0x180090cb4 |

## 9. Env-var probes

| probe VA | api / insn | argument | comparison | action |
|---|---|---|---|---|
| `0x1800918e5` | `KERNEL32.dll!SetEnvironmentVariableW` | rcx=imm=0xe; rdx="]..{7...x.....y..8+.;..L.6$'.f}o...".."@0x1800f8fc0; r8=imm=0x8; r9=imm=0x9eb6373 | test eax, eax @0x1800918eb | jne -> 0x180091aa8 @0x1800918fb |

## 10. Service probes

_(none observed)_

## 11. Other IAT calls in the preflight window

| probe VA | api / insn | argument | comparison | action |
|---|---|---|---|---|
| `0x18009667f` | `KERNEL32.dll!DeleteFileW` | rcx=imm=0x2; rdx=imm=0x40000000; r8=imm=0x2; r9=imm=0x4 | - | - |

## 12. Notes

- Most suspicious check: `KERNEL32.dll!GetLastError` at `0x180092420` (arg: rcx="launcher_error.error_debugger"@0x1800fe872; rdx="(CreateThread: {0})"@0x1800ff57b; r8="Debugger has been detected. Please unload it and try again"@0x1800f75e0; r9=imm=0x18, comparison: -, action: -).
- The preflight orchestrator is one RUNTIME_FUNCTION of 0x77fe bytes (0x18008f1b6 .. 0x1800969b4).  This script linearly disassembles 0x8000 bytes; branches inside the orchestrator are followed by the linear decoder as long as they fall in-range.
- Mutex / event naming resolved via the `lea rcx, [rip+disp]` preceding each `call CreateEventW` / `OpenEventW` call; strings read from `.rdata` in wide-char form.
- The CreateEventW call at `0x180092117` creates a *named* event whose name begins with `Global\EasyAntiCheat_…` – this is the primary anti-multi-instance / service handshake rendezvous and the most defensible single detection vector of the preflight.
