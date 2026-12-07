# EAC Signature DB — Newly Recovered Hit Disassembly

These eight rules had no listed ntoskrnl offset before the full scan.
Each listing starts at the first current RVA and passes the DB pattern/mask
check. Direct call and RIP-relative targets use the matched public PDB.
Static locations are not proof of execution or a detection trigger.

## Subpattern 15 — `MiMigratePfn+0x0`

RVA `0x2185B0`; section `.text`; status `weak_generic`.

```asm
0x2185B0: mov qword ptr [rsp + 0x18], rbx
0x2185B5: mov qword ptr [rsp + 0x20], r9
```

## Subpattern 17 — `RtlpFreeHeapInternal+0x0`

RVA `0x2FEBC4`; section `.text`; status `mapped`.

```asm
0x2FEBC4: mov rax, rsp
0x2FEBC7: mov qword ptr [rax + 8], rbx
0x2FEBCB: mov qword ptr [rax + 0x10], rsi
0x2FEBCF: mov qword ptr [rax + 0x18], rdi
0x2FEBD3: mov qword ptr [rax + 0x20], r9
```

## Subpattern 18 — `MiInsertInSystemSpace+0x5`

RVA `0x27B465`; section `.text`; status `mapped`.

```asm
0x27B465: mov qword ptr [rsp + 0x20], r9
0x27B46A: mov qword ptr [rsp + 8], rcx
```

## Subpattern 19 — `KiForwardTick+0x0`

RVA `0x227F90`; section `.text`; status `weak_generic`.

```asm
0x227F90: mov qword ptr [rsp + 0x10], rbx
0x227F95: mov qword ptr [rsp + 0x18], rsi
0x227F9A: mov qword ptr [rsp + 0x20], rdi
0x227F9F: push rbp
0x227FA0: push r12
```

## Subpattern 25 — `PspChargeQuota+0x13B`

RVA `0x21AEDB`; section `.text`; status `section_mismatch`.

```asm
0x21AEDB: test al, al
0x21AEDD: je 0x14021aefa
0x21AEDF: mov rax, qword ptr [rsp + 0x60]
```

## Subpattern 28 — `MiResolveDemandZeroFault+0x1D3`

RVA `0x20FCE3`; section `.text`; status `weak_generic`.

```asm
0x20FCE3: mov rdx, qword ptr [rsi + 0x10]
0x20FCE7: mov rax, rcx
```

## Subpattern 29 — `MiWalkPageTablesRecursively+0x3DB`

RVA `0x20C13B`; section `.text`; status `weak_generic`.

```asm
0x20C13B: lea r8, [rsp + 0xa0]
```

## Subpattern 30 — `MiCompleteProtoPteFault+0x1590`

RVA `0x2152E0`; section `.text`; status `weak_generic`.

```asm
0x2152E0: cmp word ptr [rcx + 0xa], 0
```
