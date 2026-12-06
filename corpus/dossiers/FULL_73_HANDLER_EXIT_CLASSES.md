# EAC Driver — complete 73 handler-exit classes

Every handler-exit signature class across 2,173 driver trampolines.

| # | Count | % | Signature | Sample VA |
|---|---|---|---|---|
| 1 | 900 | 41.417% | `jmp->jmp->mov->call->lea->call` | `0x14038d8d9` |
| 2 | 622 | 28.624% | `sub->jmp->mov->call->lea->call` | `0x14038d6b2` |
| 3 | 267 | 12.287% | `mov->jmp->mov->call->lea->call` | `0x14038d8a6` |
| 4 | 60 | 2.761% | `call->movabs->mov->and->sub->jmp` | `0x1403906a5` |
| 5 | 41 | 1.887% | `lea->ret->mov->call->lea->call` | `0x140394222` |
| 6 | 36 | 1.657% | `movabs->mov->and->sub->jmp->jmp` | `0x1403a5c24` |
| 7 | 28 | 1.289% | `mov->and->sub->jmp->jmp->jmp` | `0x14038d582` |
| 8 | 24 | 1.104% | `ret->jmp->mov->call->lea->call` | `0x1403993de` |
| 9 | 18 | 0.828% | `and->sub->jmp->jmp->jmp->jmp` | `0x1403c3c39` |
| 10 | 16 | 0.736% | `call->lea->call->and->sub->jmp` | `0x1403979b1` |
| 11 | 14 | 0.644% | `add->add->in->mov->jmp->jmp` | `0x14038e64b` |
| 12 | 13 | 0.598% | `xor->mov->mov->jmp->mov->jmp` | `0x1403a8668` |
| 13 | 11 | 0.506% | `jmp->jmp->jmp->jmp->jmp->jmp` | `0x140395c48` |
| 14 | 11 | 0.506% | `int->jmp->mov->call->lea->call` | `0x1403aefef` |
| 15 | 9 | 0.414% | `sub->jmp->jmp->jmp->jmp->jmp` | `0x1403985a4` |
| 16 | 8 | 0.368% | `add->in->mov->jmp->jmp->jmp` | `0x140397fa6` |
| 17 | 8 | 0.368% | `jmp->jmp->mov->call->lea->ret` | `0x14039a763` |
| 18 | 6 | 0.276% | `pause->jmp->mov->call->lea->call` | `0x14038ec1d` |
| 19 | 6 | 0.276% | `lea->call->and->sub->jmp->jmp` | `0x1403a41bb` |
| 20 | 5 | 0.23% | `mov->jmp->jmp->jmp->jmp->jmp` | `0x1403aa399` |
| 21 | 4 | 0.184% | `sub->jmp->lea->mov->jmp->jmp` | `0x1403919c0` |
| 22 | 3 | 0.138% | `mov->mov->pushfq->pop->mov->jmp` | `0x14039c097` |
| 23 | 3 | 0.138% | `mov->call->lea->ret->jmp->jmp` | `0x1403f6086` |
| 24 | 3 | 0.138% | `jmp->mov->call->lea->ret->jmp` | `0x140426b63` |
| 25 | 2 | 0.092% | `in->mov->jmp->jmp->jmp->jmp` | `0x140391a2f` |
| 26 | 2 | 0.092% | `wrmsr->jmp->mov->call->lea->call` | `0x14039aa91` |
| 27 | 2 | 0.092% | `jmp->mov->jmp->jmp->jmp->jmp` | `0x1403d5e4f` |
| 28 | 2 | 0.092% | `pop->mov->jmp->jmp->jmp->jmp` | `0x1403e4647` |
| 29 | 2 | 0.092% | `test->add->add->in->mov->jmp` | `0x1403f63d0` |
| 30 | 2 | 0.092% | `mov->xor->mov->jmp->mov->jmp` | `0x14041e060` |
| 31 | 2 | 0.092% | `jmp->lea->mov->jmp->jmp->jmp` | `0x14044f32b` |
| 32 | 2 | 0.092% | `add->in->mov->call->lea->call` | `0x140482dba` |
| 33 | 1 | 0.046% | `movups->ret->mov->call->lea->call` | `0x14038d4cf` |
| 34 | 1 | 0.046% | `lock inc->pushfq->pop->mov->jmp->jmp` | `0x14038dc83` |
| 35 | 1 | 0.046% | `push->dec->pop->xor->pop->pop` | `0x140396635` |
| 36 | 1 | 0.046% | `mov->pushfq->pop->mov->jmp->jmp` | `0x140398ec7` |
| 37 | 1 | 0.046% | `jmp->lea->call->and->sub->jmp` | `0x1403ab7b2` |
| 38 | 1 | 0.046% | `dec->pop->pushfq->js->rep movsb->movsd` | `0x1403acce7` |
| 39 | 1 | 0.046% | `jmp->mov->mov->mov->jmp->jmp` | `0x1403af3e6` |
| 40 | 1 | 0.046% | `lea->mov->jmp->jmp->jmp->jmp` | `0x1403b46d8` |
| 41 | 1 | 0.046% | `int3->jmp->mov->call->lea->call` | `0x1403ba416` |
| 42 | 1 | 0.046% | `invlpg->jmp->mov->call->lea->call` | `0x1403c0aeb` |
| 43 | 1 | 0.046% | `mov->int->jmp->jmp->jmp->jmp` | `0x1403c3191` |
| 44 | 1 | 0.046% | `cli->jmp->mov->call->lea->call` | `0x1403c7d30` |
| 45 | 1 | 0.046% | `pushfq->pop->mov->jmp->jmp->jmp` | `0x1403cbaf4` |
| 46 | 1 | 0.046% | `mov->jmp->mov->mov->mov->jmp` | `0x1403de415` |
| 47 | 1 | 0.046% | `add->xchg->and->add->add->in` | `0x1403e414e` |
| 48 | 1 | 0.046% | `add->add->in->add->in->push` | `0x1403ed592` |
| 49 | 1 | 0.046% | `call->and->sub->jmp->jmp->jmp` | `0x1403f0cfe` |
| 50 | 1 | 0.046% | `in->scasd->sbb->add->movsb->and` | `0x1403fee9d` |
| 51 | 1 | 0.046% | `lock or->jmp->mov->call->lea->call` | `0x140406104` |
| 52 | 1 | 0.046% | `movups->jmp->mov->call->lea->call` | `0x14040faab` |
| 53 | 1 | 0.046% | `in->or->add->call->lea->call` | `0x140416b6c` |
| 54 | 1 | 0.046% | `sub->jmp->mov->call->lea->ret` | `0x140416e5c` |
| 55 | 1 | 0.046% | `pop->add->retf->add->movsb->and` | `0x14041d04f` |
| 56 | 1 | 0.046% | `sub->jmp->mov->call->lea->jmp` | `0x14042114d` |
| 57 | 1 | 0.046% | `cmpxchg->mov->pushfq->pop->mov->jmp` | `0x140427b44` |
| 58 | 1 | 0.046% | `ret->jmp->jmp->jmp->jmp->jmp` | `0x14042e67a` |
| 59 | 1 | 0.046% | `mov->jmp->mov->jmp->jmp->jmp` | `0x14043e659` |
| 60 | 1 | 0.046% | `cmpsb->pop->cdq->add->movsb->and` | `0x1404412e7` |
| 61 | 1 | 0.046% | `mov->mov->mov->xchg->mov->jmp` | `0x140441c32` |
| 62 | 1 | 0.046% | `add->sbb->cmpsb->add->movsb->and` | `0x1404458e0` |
| 63 | 1 | 0.046% | `sub->jmp->mov->mov->int->jmp` | `0x14044b6c4` |
| 64 | 1 | 0.046% | `cpuid->mov->mov->mov->mov->jmp` | `0x14044dd5d` |
| 65 | 1 | 0.046% | `mov->dec->cdq->pop->ror->jp` | `0x140451a0a` |
| 66 | 1 | 0.046% | `add->test->add->add->in->cli` | `0x1404625a5` |
| 67 | 1 | 0.046% | `add->mov->mov->jmp->mov->jmp` | `0x140462c5d` |
| 68 | 1 | 0.046% | `ficom->add->cwde->ficom->add->mov` | `0x1404739d3` |
| 69 | 1 | 0.046% | `mov->jmp->mov->pause->jmp->jmp` | `0x14047801a` |
| 70 | 1 | 0.046% | `xor->mov->jmp->mov->jmp->jmp` | `0x140485241` |
| 71 | 1 | 0.046% | `pop->out->dec->pop->int1->fdivr` | `0x140497356` |
| 72 | 1 | 0.046% | `and->sub->jmp->lea->mov->jmp` | `0x140497eb2` |
| 73 | 1 | 0.046% | `ret->jmp->mov->call->lea->jmp` | `0x140499fa3` |

## Sample tails per class (first 10 classes)

### Class #1 — `jmp->jmp->mov->call->lea->call`

Sample tail disasm:

```asm
jmp 0x1400605f3
jmp 0x14000b4d9
mov rsp, r12
call 0x14038d3d8
lea rsp, [rsp + 0x1c0]
call qword ptr [rsp + 8]
```

### Class #2 — `sub->jmp->mov->call->lea->call`

Sample tail disasm:

```asm
sub rsp, 8
jmp rbx
mov rsp, r12
call 0x14038d3d8
lea rsp, [rsp + 0x1c0]
call qword ptr [rsp + 8]
```

### Class #3 — `mov->jmp->mov->call->lea->call`

Sample tail disasm:

```asm
mov rbx, 1
jmp 0x14038d874
mov rsp, r12
call 0x14038d3d8
lea rsp, [rsp + 0x1c0]
call qword ptr [rsp + 8]
```

### Class #4 — `call->movabs->mov->and->sub->jmp`

Sample tail disasm:

```asm
call 0x14038d063
movabs rax, 0x1171dcd6963948c5
mov qword ptr [r12], rax
and rsp, 0xfffffffffffffff0
sub rsp, 8
jmp 0x141f8bf64
```

### Class #5 — `lea->ret->mov->call->lea->call`

Sample tail disasm:

```asm
lea rsp, [rsp + 0x1c0]
ret 
mov rsp, r12
call 0x14038d3d8
lea rsp, [rsp + 0x1c0]
call qword ptr [rsp + 8]
```

### Class #6 — `movabs->mov->and->sub->jmp->jmp`

Sample tail disasm:

```asm
movabs rax, 0xcbb621b58c3e979a
mov qword ptr [r12], rax
and rsp, 0xfffffffffffffff0
sub rsp, 8
jmp 0x1411477ee
jmp 0x14075f8ab
```

### Class #7 — `mov->and->sub->jmp->jmp->jmp`

Sample tail disasm:

```asm
mov r12, rsp
and rsp, 0xfffffffffffffff0
sub rsp, 8
jmp rbx
jmp 0x14000ae9c
jmp 0x14000aedd
```

### Class #8 — `ret->jmp->mov->call->lea->call`

Sample tail disasm:

```asm
ret 
jmp 0x1405b53b1
mov rsp, r12
call 0x14038d3d8
lea rsp, [rsp + 0x1c0]
call qword ptr [rsp + 8]
```

### Class #9 — `and->sub->jmp->jmp->jmp->jmp`

Sample tail disasm:

```asm
and rsp, 0xfffffffffffffff0
sub rsp, 8
jmp 0x1429c8fef
jmp 0x1401674eb
jmp 0x14019ef83
jmp 0x14019efe9
```

### Class #10 — `call->lea->call->and->sub->jmp`

Sample tail disasm:

```asm
call qword ptr [rsp + 8]
lea rsp, [rsp - 0x1c0]
call 0x14038d2b0
and rsp, 0xfffffffffffffff0
sub rsp, 8
jmp 0x14003a5de
```

