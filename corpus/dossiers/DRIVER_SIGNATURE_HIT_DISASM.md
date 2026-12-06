# EAC Signature DB — Validated Hit Disassembly

Each listing starts at the PE-converted RVA whose bytes passed the DB
pattern/mask check. Direct call targets use the same matched public PDB.
Wildcard bytes can make call destinations build-specific. These are static
code locations, not proof of execution or a detection trigger.

## Subpattern 1 — `MiDeleteFinalPageTables+0xEF`

File offset `0x23E3AB`; RVA `0x2EA1AB`; section `.text`.

```asm
0x2EA1AB: xor edx, edx
0x2EA1AD: lea rcx, [rsp + 0x60]
0x2EA1B2: call 0x140206fc0  ; -> KiUnstackDetachProcess (RVA 0x206FC0)
0x2EA1B7: lock bts dword ptr [rbx + 0x278], 0xa
```

## Subpattern 4 — `MmCreateProcessAddressSpace+0x0`

File offset `0x651AD4`; RVA `0x6FDCD4`; section `PAGE`.

```asm
0x6FDCD4: mov rax, rsp
0x6FDCD7: mov qword ptr [rax + 8], rbx
0x6FDCDB: mov qword ptr [rax + 0x20], rbp
0x6FDCDF: mov qword ptr [rax + 0x18], r8
0x6FDCE3: mov qword ptr [rax + 0x10], rdx
0x6FDCE7: push rsi
0x6FDCE8: push rdi
0x6FDCE9: push r13
```

## Subpattern 6 — `PspProcessRundownWorker+0x68`

File offset `0x85EF08`; RVA `0x90B108`; section `PAGE`.

```asm
0x90B108: mov edx, 0x77537350
0x90B10D: mov rcx, rbx
0x90B110: call 0x1402cb850  ; -> ObfDereferenceObjectWithTag (RVA 0x2CB850)
0x90B115: cmp qword ptr [rip + 0x422054], rdi  ; [RIP] -> PspRundownProcessCache (RVA 0xD2D170)
```

## Subpattern 6 — `PspProcessRundownWorkerSingle+0x32`

File offset `0x85EF82`; RVA `0x90B182`; section `PAGE`.

```asm
0x90B182: mov edx, 0x77537350
0x90B187: mov rcx, rbx
0x90B18A: call 0x1402cb850  ; -> ObfDereferenceObjectWithTag (RVA 0x2CB850)
0x90B18F: cmp qword ptr [rip + 0x421fda], rdi  ; [RIP] -> PspRundownProcessCache (RVA 0xD2D170)
```

## Subpattern 13 — `HalGetAdapterV2+0x155`

File offset `0x6B7CA5`; RVA `0x763EA5`; section `PAGE`.

```asm
0x763EA5: mov rbp, rax
0x763EA8: test rax, rax
0x763EAB: jne 0x14083830c
0x763EB1: mov r9b, byte ptr [rdi + 5]
```

## Subpattern 16 — `RtlDecompressBufferXpressLzProgress+0x0`

File offset `0x4E66E8`; RVA `0x5924E8`; section `.text`.

```asm
0x5924E8: mov qword ptr [rsp + 0x10], rbx
0x5924ED: mov qword ptr [rsp + 0x18], rbp
0x5924F2: mov qword ptr [rsp + 0x20], rsi
0x5924F7: mov qword ptr [rsp + 8], rcx
```

## Subpattern 22 — `KdpReport+0x0`

File offset `0x465B24`; RVA `0x511924`; section `.text`.

```asm
0x511924: mov rax, rsp
0x511927: mov qword ptr [rax + 8], rbx
0x51192B: mov qword ptr [rax + 0x10], rbp
0x51192F: mov qword ptr [rax + 0x18], rsi
0x511933: mov qword ptr [rax + 0x20], rdi
0x511937: push r13
0x511939: push r14
0x51193B: push r15
0x51193D: sub rsp, 0x20
0x511941: mov r10d, dword ptr [r8]
```

## Subpattern 23 — `KdInitSystem+0xC8`

File offset `0x908428`; RVA `0x9B5228`; section `PAGEKD`.

```asm
0x9B5228: mov byte ptr [rip + 0x28dede], r13b  ; [RIP] -> KdBreakAfterSymbolLoad (RVA 0xC4310D)
0x9B522F: je 0x1409b523d
```

## Subpattern 26 — `WmipFindSMBiosStructure+0x76`

File offset `0x8855DE`; RVA `0x9317DE`; section `PAGE`.

```asm
0x9317DE: mov dword ptr [r14], eax
0x9317E1: mov rcx, qword ptr [rsi]
0x9317E4: jmp 0x1409317f9
0x9317E6: mov edi, 0xc000009a
```

## Subpattern 27 — `PopUpdateSmbiosData+0x1E`

File offset `0x6CE08E`; RVA `0x77A28E`; section `PAGE`.

```asm
0x77A28E: mov byte ptr [rip + 0x5b2dd4], r9b  ; [RIP] -> WmipSMBiosVersionInfo (RVA 0xD2D069)
0x77A295: mov qword ptr [rip + 0x5b2e64], rax  ; [RIP] -> WmipSMBiosTablePhysicalAddress (RVA 0xD2D100)
```

## Subpattern 31 — `HalpEfiBugCheckAddPagesCallback+0xB3`

File offset `0x4181F3`; RVA `0x4C3FF3`; section `.text`.

```asm
0x4C3FF3: mov dword ptr [rbx + 8], 0x80000001
0x4C3FFA: mov rax, qword ptr [rcx + rax*8]
```

## Subpattern 34 — `KeBugCheck2+0x79A`

File offset `0x46B3AA`; RVA `0x5171AA`; section `.text`.

```asm
0x5171AA: call 0x140228520  ; -> KeIsEmptyAffinityEx (RVA 0x228520)
0x5171AF: test eax, eax
0x5171B1: mov ecx, edi
0x5171B3: mov rax, qword ptr [rip + 0x6e94de]  ; [RIP] -> HalPrivateDispatchTable (RVA 0xC00698)
```

## Subpattern 35 — `KiGetInterruptObjectAddress+0x0`

File offset `0x2CD0B0`; RVA `0x378EB0`; section `.text`.

```asm
0x378EB0: mov rdx, qword ptr gs:[0x20]
0x378EB9: add rdx, 0x3140
0x378EC0: mov eax, ecx
```

## Subpattern 36 — `PnpGetSystemPdoList+0x0`

File offset `0x5EF240`; RVA `0x69B440`; section `PAGE`.

```asm
0x69B440: mov qword ptr [rsp + 8], rbx
0x69B445: mov qword ptr [rsp + 0x10], rsi
0x69B44A: push rdi
0x69B44B: sub rsp, 0x30
0x69B44F: xor ebx, ebx
0x69B451: mov rdi, rdx
0x69B454: mov dword ptr [rsp + 0x24], ebx
0x69B458: test rdx, rdx
```

## Subpattern 38 — `PpResetProblemDevices+0x38`

File offset `0x7F6698`; RVA `0x8A2898`; section `PAGE`.

```asm
0x8A2898: lea r8, [rsp + 0x20]
0x8A289D: mov rcx, rbx
0x8A28A0: lea rdx, [rip - 0x134047]  ; [RIP] -> PiResetProblemDevicesWorker (RVA 0x76E860)
```

## Subpattern 40 — `KeDeregisterBugCheckCallback+0x75`

File offset `0x46BA95`; RVA `0x517895`; section `.text`.

```asm
0x517895: call 0x140229570  ; -> KeAcquireSpinLockAtDpcLevel (RVA 0x229570)
0x51789A: xor sil, sil
0x51789D: cmp byte ptr [rbx + 0x38], 1
```

## Subpattern 41 — `IoWriteCrashDump+0x28B`

File offset `0x456DDB`; RVA `0x502BDB`; section `.text`.

```asm
0x502BDB: mov rax, qword ptr [rip + 0x74e116]  ; [RIP] -> CrashdmpDumpBlock (RVA 0xC50CF8)
0x502BE2: mov qword ptr [rax + 0x10], rcx
0x502BE6: lea rcx, [rip + 0x72f5b3]  ; [RIP] -> KeBugCheckTriageDumpDataArrayListHead (RVA 0xC321A0)
```
