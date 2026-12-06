# Devirtualized pseudocode — chain driver_14045df98

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045df98` |
| seed | `0x61f289f6a83cf3b6` |
| insns_emulated | `4000` |
| expected_insns | `548` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xea233464a2156d84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 537 |
| raw mem_writes | 7589 |
| stmts after lifting | 8126 |
| constant-only writes before fold | 7694 |
| constant-only writes after fold  | 7694 |
| byte-stores coalesced | 76 |
| stmts killed by DCE | 7173 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xea233464a2155308
   rcx = 0x14032df60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xea233464a2156d86
```

## CSE common sub-expressions

```
    t1 = (v3314 ^ v3312)
    t2 = (v3316 * v3312)
    t3 = (v3327 >> 0x3c)
    t4 = (v3336 >> 0x20)
    t5 = (v3338 >> (zext<64>(extract<7:0>(v3329)) & 0x3f))
    t6 = (v3354 ^ v3352)
    t7 = (v3356 * v3352)
    t8 = (v3367 >> 0x3c)
    t9 = (v3376 >> 0x20)
   t10 = (v3378 >> (zext<64>(extract<7:0>(v3369)) & 0x3f))
   t11 = (v3345 ^ v3323)
   t12 = (v3392 * v3312)
   t13 = (v3385 ^ v3363)
   t14 = (v3403 * v3352)
   t15 = (v3410 ^ v3399)
   t16 = (v3421 ^ v3414)
   t17 = (v3443 ^ v3441)
   t18 = (v3445 * v3441)
   t19 = (v3456 >> 0x3c)
   t20 = (v3465 >> 0x20)
   t21 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t22 = (v3474 ^ v3452)
   t23 = (v3481 * v3441)
   t24 = (v3488 ^ v3399)
   t25 = (v3499 ^ v3492)
   t26 = (v3510 ^ v3508)
   t27 = (v3512 * v3508)
   t28 = (v3523 >> 0x3c)
   t29 = (v3532 >> 0x20)
   t30 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t31 = (v3541 ^ v3519)
   t32 = (v3548 * v3508)
   t33 = (v3555 ^ v3399)
   t34 = (v3566 ^ v3559)
   t35 = concat(0x0, ((v3580 == 1) ? 0x1 : 0x0))
   t36 = (v3575 | v3423)
   t37 = (v3981 | v3501)
   t38 = concat(0x0, ((v3993 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, (((v3993 == 0) ? 0x1 : 0x0) | 0x1))
   t40 = concat(0x0, ((((v3993 == 0) ? 0x1 : 0x0) | 0x1) & 0x41))
   t41 = zext<?>(v4012)
   t42 = (v4022 * v4015)
   t43 = (v4028 + v4024)
   t44 = (v4038 * v4015)
   t45 = (v4044 + v4040)
   t46 = (v4030 * v2050)
   t47 = (v4054 * v2049)
   t48 = (v3501 | v3423)
   t49 = concat(0xc509077cbfce25, ((v4535 == 1) ? 0x1 : 0x0))
   t50 = (v3259 ^ v4557)
   t51 = (v4559 * v4557)
   t52 = (v4570 >> 0x3c)
   t53 = (v4579 >> 0x20)
   t54 = (v4581 >> (zext<64>(extract<7:0>(v4572)) & 0x3f))
   t55 = (v4588 ^ v4566)
   t56 = (v4595 * v4557)
   t57 = (v4602 ^ v3399)
   t58 = (v4621 + v4606)
   t59 = (v4639 + v4631)
   t60 = (v4849 * v4851)
   t61 = (v4851 - v4841)
   t62 = (v4857 + v4865)
   t63 = (v4853 - v4841)
   t64 = (v4889 + v4865)
   t65 = extract<63:56>(v2048)
   t66 = extract<55:48>(v2048)
   t67 = extract<47:40>(v2048)
   t68 = extract<39:32>(v2048)
   t69 = extract<31:24>(v2048)
   t70 = extract<23:16>(v2048)
   t71 = extract<15:8>(v2048)
   t72 = extract<63:56>(v2050)
   t73 = extract<55:48>(v2050)
   t74 = extract<47:40>(v2050)
   t75 = extract<39:32>(v2050)
   t76 = extract<31:24>(v2050)
   t77 = extract<23:16>(v2050)
   t78 = extract<15:8>(v2050)
   t79 = extract<63:56>(v2054)
   t80 = extract<55:48>(v2054)
   t81 = extract<47:40>(v2054)
   t82 = extract<39:32>(v2054)
   t83 = extract<31:24>(v2054)
   t84 = extract<23:16>(v2054)
   t85 = extract<15:8>(v2054)
   t86 = extract<63:56>(v2058)
   t87 = extract<55:48>(v2058)
   t88 = extract<47:40>(v2058)
   t89 = extract<39:32>(v2058)
   t90 = extract<31:24>(v2058)
   t91 = extract<23:16>(v2058)
   t92 = extract<15:8>(v2058)
   t93 = extract<63:56>(v2056)
   t94 = extract<55:48>(v2056)
   t95 = extract<47:40>(v2056)
   t96 = extract<39:32>(v2056)
   t97 = extract<31:24>(v2056)
   t98 = extract<23:16>(v2056)
   t99 = extract<15:8>(v2056)
  t100 = extract<63:56>(v2051)
  t101 = extract<55:48>(v2051)
  t102 = extract<47:40>(v2051)
  t103 = extract<39:32>(v2051)
  t104 = extract<31:24>(v2051)
  t105 = extract<23:16>(v2051)
  t106 = extract<15:8>(v2051)
  t107 = extract<63:56>(v2053)
  t108 = extract<55:48>(v2053)
  t109 = extract<47:40>(v2053)
  t110 = extract<39:32>(v2053)
  t111 = extract<31:24>(v2053)
  t112 = extract<23:16>(v2053)
  t113 = extract<15:8>(v2053)
  t114 = extract<63:56>(v2055)
  t115 = extract<55:48>(v2055)
  t116 = extract<47:40>(v2055)
  t117 = extract<39:32>(v2055)
  t118 = extract<31:24>(v2055)
  t119 = extract<23:16>(v2055)
  t120 = extract<15:8>(v2055)
  t121 = extract<63:56>(v2057)
  t122 = extract<55:48>(v2057)
  t123 = extract<47:40>(v2057)
  t124 = extract<39:32>(v2057)
  t125 = extract<31:24>(v2057)
  t126 = extract<23:16>(v2057)
  t127 = extract<15:8>(v2057)
  t128 = extract<63:56>(v2403)
  t129 = extract<55:48>(v2403)
  t130 = extract<47:40>(v2403)
  t131 = extract<39:32>(v2403)
  t132 = extract<31:24>(v2403)
  t133 = extract<23:16>(v2403)
  t134 = extract<15:8>(v2403)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v3423)
  t150 = extract<55:48>(v3423)
  t151 = extract<47:40>(v3423)
  t152 = extract<39:32>(v3423)
  t153 = extract<31:24>(v3423)
  t154 = extract<23:16>(v3423)
  t155 = extract<15:8>(v3423)
  t156 = ((((v3993 == 0) ? 0x1 : 0x0) | 0x1) & 0x41)
  t157 = zext<?>(v4011)
  t158 = extract<63:56>(v4295)
  t159 = extract<55:48>(v4295)
  t160 = extract<47:40>(v4295)
  t161 = extract<39:32>(v4295)
  t162 = extract<31:24>(v4295)
  t163 = extract<23:16>(v4295)
  t164 = extract<15:8>(v4295)
  t165 = extract<63:56>(v4310)
  t166 = extract<55:48>(v4310)
  t167 = extract<47:40>(v4310)
  t168 = extract<39:32>(v4310)
  t169 = extract<31:24>(v4310)
  t170 = extract<23:16>(v4310)
  t171 = extract<15:8>(v4310)
  t172 = extract<63:56>(v4412)
  t173 = extract<55:48>(v4412)
  t174 = extract<47:40>(v4412)
  t175 = extract<39:32>(v4412)
  t176 = extract<31:24>(v4412)
  t177 = extract<23:16>(v4412)
  t178 = extract<15:8>(v4412)
  t179 = extract<63:56>(v4996)
  t180 = extract<55:48>(v4996)
  t181 = extract<47:40>(v4996)
  t182 = extract<39:32>(v4996)
  t183 = extract<31:24>(v4996)
  t184 = extract<23:16>(v4996)
  t185 = extract<15:8>(v4996)
  t186 = extract<63:56>(v5122)
  t187 = extract<55:48>(v5122)
  t188 = extract<47:40>(v5122)
  t189 = extract<39:32>(v5122)
  t190 = extract<31:24>(v5122)
  t191 = extract<23:16>(v5122)
  t192 = extract<15:8>(v5122)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14229a71c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142461045: mov rbp, rsp
    rbp = v2770;

    // 0x14246104f: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14246109f: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1424610c2: add rdx, rax
    rdx = v2858;

    // 0x1424610ce: mov rsi, r11
    rsi = v2877;

    // 0x1424610df: mov r8, r11
    r8 = v2877;

    // 0x1424610f4: mov r15, rdx
    r15 = v2975;

    // 0x1424610fb: add r15, rdi
    r15 = v2933;

    // 0x142461105: mov rcx, rbx
    rcx = v2996;

    // 0x14246110c: add rcx, r15
    rcx = v2988;

    // 0x142461129: mov rax, rcx
    rax = v3009;

    // 0x14246112f: add rax, rax
    rax = v3037;

    // 0x142461132: add rcx, rdi
    rcx = v3033;

    // 0x142461135: mov r10, rcx
    r10 = v3052;

    // 0x142461138: sub rcx, rax
    rcx = v3052;

    // 0x142461148: mov r9, r13
    r9 = v3026;

    // 0x1424611be: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2673;

    // 0x1424611c2: mov r15, qword ptr [rdi + 0x88]
    r15 = v2058;

    // 0x1424611ee: mov rdx, r15
    rdx = v3259;

    // 0x1424611f1: xor rdx, rax
    rdx = t1;

    // 0x1424611f4: imul rdx, rax
    rdx = t2;

    // 0x1424611f8: mov rcx, rdx
    rcx = v3323;

    // 0x1424611fb: shr rcx, 0x3c
    rcx = t3;

    // 0x1424611ff: mov r13, rdx
    r13 = v3323;

    // 0x142461202: shr r13, 0x20
    r13 = t4;

    // 0x142461206: shr r13, cl
    r13 = t5;

    // 0x142461213: mov rdi, r15
    rdi = v3259;

    // 0x142461216: xor rdi, rsi
    rdi = t6;

    // 0x142461219: imul rdi, rsi
    rdi = t7;

    // 0x14246121d: mov rcx, rdi
    rcx = v3363;

    // 0x142461220: shr rcx, 0x3c
    rcx = t8;

    // 0x142461224: mov r8, rdi
    r8 = v3363;

    // 0x142461227: shr r8, 0x20
    r8 = t9;

    // 0x14246122b: shr r8, cl
    r8 = t10;

    // 0x14246122e: xor r13, rdx
    r13 = t11;

    // 0x142461231: imul r13, rax
    r13 = t12;

    // 0x142461235: xor r8, rdi
    r8 = t13;

    // 0x142461238: imul r8, rsi
    r8 = t14;

    // 0x14246123c: xor r8, r13
    r8 = t15;

    // 0x142461249: xor rax, r8
    rax = t16;

    // 0x14246125a: mov rdx, r15
    rdx = v3259;

    // 0x14246125d: xor rdx, rax
    rdx = t17;

    // 0x142461260: imul rdx, rax
    rdx = t18;

    // 0x142461264: mov rcx, rdx
    rcx = v3452;

    // 0x142461267: shr rcx, 0x3c
    rcx = t19;

    // 0x14246126b: mov rsi, rdx
    rsi = v3452;

    // 0x14246126e: shr rsi, 0x20
    rsi = t20;

    // 0x142461272: shr rsi, cl
    rsi = t21;

    // 0x142461275: xor rsi, rdx
    rsi = t22;

    // 0x142461278: imul rsi, rax
    rsi = t23;

    // 0x14246127c: xor rsi, r13
    rsi = t24;

    // 0x142461289: xor r14, rsi
    r14 = t25;

    // 0x142461296: mov rdx, r15
    rdx = v3259;

    // 0x142461299: xor rdx, rax
    rdx = t26;

    // 0x14246129c: imul rdx, rax
    rdx = t27;

    // 0x1424612a0: mov rcx, rdx
    rcx = v3519;

    // 0x1424612a3: shr rcx, 0x3c
    rcx = t28;

    // 0x1424612a7: mov rsi, rdx
    rsi = v3519;

    // 0x1424612aa: shr rsi, 0x20
    rsi = t29;

    // 0x1424612ae: shr rsi, cl
    rsi = t30;

    // 0x1424612b1: xor rsi, rdx
    rsi = t31;

    // 0x1424612b4: imul rsi, rax
    rsi = t32;

    // 0x1424612b8: xor rsi, r13
    rsi = t33;

    // 0x1424612c7: xor rdx, rsi
    rdx = t34;

    // 0x1424612ca: sete al
    rax = t35;

    // 0x1424612dd: mov r11, qword ptr [rbp - 0x28]
    r11 = v2792;

    // 0x1424612f2: mov r12, qword ptr [rbp - 0x20]
    r12 = v2877;

    // 0x1424612f6: mov r8, r12
    r8 = v3618;

    // 0x1424612f9: xor r8, rsi
    r8 = v3616;

    // 0x142461300: mov rcx, r8
    rcx = v3629;

    // 0x142461307: mov rax, r8
    rax = v3629;

    // 0x14246131b: mov r10, r12
    r10 = v3618;

    // 0x14246131e: xor r10, r9
    r10 = v3658;

    // 0x142461325: mov rcx, r10
    rcx = v3669;

    // 0x14246132c: mov rbx, r10
    rbx = v3669;

    // 0x14246135e: mov r8, r12
    r8 = v3618;

    // 0x142461361: xor r8, rax
    r8 = v3736;

    // 0x142461368: mov rcx, r8
    rcx = v3747;

    // 0x14246136f: mov r9, r8
    r9 = v3747;

    // 0x142461397: mov r10, r11
    r10 = v3604;

    // 0x1424613ad: mov r9, r12
    r9 = v3618;

    // 0x1424613b0: xor r9, r8
    r9 = v3834;

    // 0x1424613b7: mov rcx, r9
    rcx = v3845;

    // 0x1424613be: mov r11, r9
    r11 = v3845;

    // 0x1424613fc: mov rcx, rsi
    rcx = v3915;

    // 0x1424613ff: or rcx, rax
    rcx = v3933;

    // 0x142461402: mov rsi, rcx
    rsi = v3948;

    // 0x142461413: or rdx, qword ptr [rbp - 0x38]
    rdx = t36;

    // 0x142461417: or rdx, r14
    rdx = t37;

    // 0x14246141a: setne cl
    rcx = t38;

    // 0x14246141d: or cl, bl
    rcx = t39;

    // 0x14246141f: and cl, al
    rcx = t40;

    // 0x142461421: movzx eax, cl
    rax = t41;

    // 0x142461424: or rax, rsi
    rax = v4013;

    // 0x142461431: imul rcx, rax
    rcx = t42;

    // 0x14246143f: add rbx, rcx
    rbx = t43;

    // 0x14246144c: imul rcx, rax
    rcx = t44;

    // 0x14246145a: add rax, rcx
    rax = t45;

    // 0x14246145d: mov r11, rax
    r11 = v4046;

    // 0x14246146a: mov rdi, r12
    rdi = v3618;

    // 0x14246146d: xor rdi, rdx
    rdi = v4056;

    // 0x142461474: mov rcx, rdi
    rcx = v4067;

    // 0x14246147b: mov rsi, rdi
    rsi = v4067;

    // 0x14246148f: mov r9, r12
    r9 = v3618;

    // 0x142461492: xor r9, r8
    r9 = v4096;

    // 0x142461499: mov rcx, r9
    rcx = v4107;

    // 0x1424614a0: mov rax, r9
    rax = v4107;

    // 0x1424614d2: mov rdi, r12
    rdi = v3618;

    // 0x1424614d5: xor rdi, rsi
    rdi = v4175;

    // 0x1424614dc: mov rcx, rdi
    rcx = v4186;

    // 0x1424614e3: mov r8, rdi
    r8 = v4186;

    // 0x14246150e: mov r8, r12
    r8 = v3618;

    // 0x142461511: xor r8, rsi
    r8 = v4242;

    // 0x142461518: mov rcx, r8
    rcx = v4253;

    // 0x14246151f: mov r9, r8
    r9 = v4253;

    // 0x142461530: mov r10, qword ptr [rbp - 0x18]
    r10 = v2673;

    // 0x142461534: imul rbx, qword ptr [r10 + 0x30]
    rbx = t46;

    // 0x14246153d: imul r11, qword ptr [r10 + 0x170]
    r11 = t47;

    // 0x14246156c: mov r8, r12
    r8 = v3618;

    // 0x14246156f: xor r8, rdi
    r8 = v4357;

    // 0x142461576: mov rcx, r8
    rcx = v4368;

    // 0x14246157d: mov r9, r8
    r9 = v4368;

    // 0x142461587: mov rcx, r10
    rcx = v4293;

    // 0x14246158a: mov r10, qword ptr [r10]
    r10 = v2710;

    // 0x142461591: mov r10, qword ptr [rcx + 8]
    r10 = v2048;

    // 0x142461599: mov r10, qword ptr [rcx + 0xc0]
    r10 = v2390;

    // 0x1424615ae: mov r11, qword ptr [rbp - 0x40]
    r11 = v3294;

    // 0x1424615b2: mov r10, qword ptr [rbp - 0x80]
    r10 = v2903;

    // 0x1424615dd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x1424615e4: mov rax, qword ptr [rbp - 0x88]
    rax = v2845;

    // 0x1424615f8: sub r11, rdx
    r11 = v4516;

    // 0x1424615ff: or r14, qword ptr [rbp - 0x38]
    r14 = t48;

    // 0x142461603: sete cl
    rcx = t49;

    // 0x14246160b: mov rax, qword ptr [rbp - 8]
    rax = v3582;

    // 0x14246161b: xor r15, rsi
    r15 = t50;

    // 0x14246161e: imul r15, rsi
    r15 = t51;

    // 0x142461622: mov rcx, r15
    rcx = v4566;

    // 0x142461625: shr rcx, 0x3c
    rcx = t52;

    // 0x142461629: mov r14, r15
    r14 = v4566;

    // 0x14246162c: shr r14, 0x20
    r14 = t53;

    // 0x142461630: shr r14, cl
    r14 = t54;

    // 0x142461633: xor r14, r15
    r14 = t55;

    // 0x142461636: imul r14, rsi
    r14 = t56;

    // 0x14246163a: xor r14, r13
    r14 = t57;

    // 0x14246163d: add r11, rdx
    r11 = v4499;

    // 0x14246164a: add rdx, r14
    rdx = t58;

    // 0x14246164d: sub r14, r11
    r14 = v4606;

    // 0x14246165a: add rsi, r14
    rsi = t59;

    // 0x14246166f: mov r15, r12
    r15 = v3618;

    // 0x142461672: xor r15, r9
    r15 = v4664;

    // 0x142461679: mov rcx, r15
    rcx = v4675;

    // 0x142461680: mov r14, r15
    r14 = v4675;

    // 0x142461694: sub r13, r11
    r13 = v4704;

    // 0x142461697: sub r13, rsi
    r13 = v4706;

    // 0x1424616a5: mov r12, qword ptr [rbp - 0x60]
    r12 = v3933;

    // 0x1424616ad: mov rcx, r14
    rcx = v4733;

    // 0x1424616b0: sub rcx, r11
    rcx = v4746;

    // 0x1424616b3: sub rcx, rsi
    rcx = v4748;

    // 0x1424616b6: sub rcx, r13
    rcx = v4756;

    // 0x1424616c6: add r11, qword ptr [rbp - 0x10]
    r11 = v4399;

    // 0x1424616ca: add r11, rsi
    r11 = v4782;

    // 0x1424616cd: add r11, r13
    r11 = v4790;

    // 0x1424616dd: mov r8, qword ptr [rbp - 0x70]
    r8 = v3915;

    // 0x1424616e5: add rcx, r9
    rcx = v4808;

    // 0x1424616f2: mov r13, rbx
    r13 = v4503;

    // 0x142461706: mov r11, qword ptr [rbp - 0x48]
    r11 = v4412;

    // 0x14246170a: imul r9, r11
    r9 = t60;

    // 0x14246170e: sub r11, rsi
    r11 = t61;

    // 0x14246171b: add r11, rbx
    r11 = t62;

    // 0x14246171e: mov r15, rdi
    r15 = v4492;

    // 0x142461725: sub r9, rsi
    r9 = t63;

    // 0x142461728: sub r9, r15
    r9 = v4881;

    // 0x14246172b: add r9, rbx
    r9 = t64;

    // 0x14246172e: sub r11, r15
    r11 = v4867;

    // 0x142461731: add r15, rsi
    r15 = v4841;

    // 0x142461734: or r10, rax
    r10 = v4550;

    // 0x14246173b: sub r11, r9
    r11 = v4905;

    // 0x14246173e: add r15, r9
    r15 = v4913;

    // 0x14246174e: mov r15, qword ptr [rbp - 0x78]
    r15 = v3948;

    // 0x142461756: add rsi, r11
    rsi = v4950;

    // 0x142461759: mov r11, qword ptr [rbp - 0x18]
    r11 = v2673;

    // 0x142461764: mov rax, qword ptr [rbp - 0x50]
    rax = v4295;

    // 0x14246176c: or rdi, r10
    rdi = v4921;

    // 0x14246176f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3294;

    // 0x142461773: mov rax, qword ptr [rbp - 0x20]
    rax = v2877;

    // 0x14246178e: sub rsi, rdi
    rsi = v5041;

    // 0x14246179e: lea rsi, [rdi + rbx]
    rsi = v5016;

    // 0x1424617a2: sub rax, rdi
    rax = v5020;

    // 0x1424617a9: add rsi, r9
    rsi = v5067;

    // 0x1424617ac: sub rax, r9
    rax = v5069;

    // 0x1424617af: mov rdi, r8
    rdi = v4816;

    // 0x1424617b6: add rax, rsi
    rax = v5081;

    // 0x1424617c0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4310;

    // 0x1424617dd: mov r8, qword ptr [rbp - 0x10]
    r8 = v4399;

    // 0x1424617e1: add rdx, r8
    rdx = v5148;

    // 0x1424617e4: mov r9, qword ptr [rbp - 0x30]
    r9 = v4425;

    // 0x14246180c: add rax, rsi
    rax = v5192;

    // 0x142461826: mov rsi, r8
    rsi = v5148;

    // 0x14246182c: mov r8, r9
    r8 = v5158;

    // 0x142461840: add rdx, rax
    rdx = v5251;

    // 0x142461877: add rdx, rsi
    rdx = v5302;

    // 0x14246187e: sub rsi, rdx
    rsi = v5298;

    // 0x142461881: mov r9, rsi
    r9 = v5316;

    // 0x14246188e: add rsi, r9
    rsi = v5326;

    // 0x142461895: add rax, r8
    rax = v5247;

    // 0x142461898: add rax, rdx
    rax = v5340;

    // 0x14246189b: add rax, rsi
    rax = v5348;

    // 0x1424618ae: mov r12, r11
    r12 = v4972;

    // 0x1424618b8: pop rbp
    rbp = v2057;

    // 0x14040f5c6: mov rsp, r12
    rsp = v5382;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4964;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4996;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5103;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5122;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040f5d6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t65;
    *(uint8_t*)0x7fff001fee4e = t66;
    *(uint8_t*)0x7fff001fee4d = t67;
    *(uint8_t*)0x7fff001fee4c = t68;
    *(uint8_t*)0x7fff001fee4b = t69;
    *(uint8_t*)0x7fff001fee4a = t70;
    *(uint8_t*)0x7fff001fee49 = t71;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t72;
    *(uint8_t*)0x7fff001fee76 = t73;
    *(uint8_t*)0x7fff001fee75 = t74;
    *(uint8_t*)0x7fff001fee74 = t75;
    *(uint8_t*)0x7fff001fee73 = t76;
    *(uint8_t*)0x7fff001fee72 = t77;
    *(uint8_t*)0x7fff001fee71 = t78;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t79;
    *(uint8_t*)0x7fff001fee96 = t80;
    *(uint8_t*)0x7fff001fee95 = t81;
    *(uint8_t*)0x7fff001fee94 = t82;
    *(uint8_t*)0x7fff001fee93 = t83;
    *(uint8_t*)0x7fff001fee92 = t84;
    *(uint8_t*)0x7fff001fee91 = t85;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t86;
    *(uint8_t*)0x7fff001feece = t87;
    *(uint8_t*)0x7fff001feecd = t88;
    *(uint8_t*)0x7fff001feecc = t89;
    *(uint8_t*)0x7fff001feecb = t90;
    *(uint8_t*)0x7fff001feeca = t91;
    *(uint8_t*)0x7fff001feec9 = t92;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t93;
    *(uint8_t*)0x7fff001fee26 = t94;
    *(uint8_t*)0x7fff001fee25 = t95;
    *(uint8_t*)0x7fff001fee24 = t96;
    *(uint8_t*)0x7fff001fee23 = t97;
    *(uint8_t*)0x7fff001fee22 = t98;
    *(uint8_t*)0x7fff001fee21 = t99;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t100;
    *(uint8_t*)0x7fff001fef2e = t101;
    *(uint8_t*)0x7fff001fef2d = t102;
    *(uint8_t*)0x7fff001fef2c = t103;
    *(uint8_t*)0x7fff001fef2b = t104;
    *(uint8_t*)0x7fff001fef2a = t105;
    *(uint8_t*)0x7fff001fef29 = t106;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t107;
    *(uint8_t*)0x7fff001fef3e = t108;
    *(uint8_t*)0x7fff001fef3d = t109;
    *(uint8_t*)0x7fff001fef3c = t110;
    *(uint8_t*)0x7fff001fef3b = t111;
    *(uint8_t*)0x7fff001fef3a = t112;
    *(uint8_t*)0x7fff001fef39 = t113;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t114;
    *(uint8_t*)0x7fff001fef46 = t115;
    *(uint8_t*)0x7fff001fef45 = t116;
    *(uint8_t*)0x7fff001fef44 = t117;
    *(uint8_t*)0x7fff001fef43 = t118;
    *(uint8_t*)0x7fff001fef42 = t119;
    *(uint8_t*)0x7fff001fef41 = t120;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t121;
    *(uint8_t*)0x7fff001fef66 = t122;
    *(uint8_t*)0x7fff001fef65 = t123;
    *(uint8_t*)0x7fff001fef64 = t124;
    *(uint8_t*)0x7fff001fef63 = t125;
    *(uint8_t*)0x7fff001fef62 = t126;
    *(uint8_t*)0x7fff001fef61 = t127;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t128;
    *(uint8_t*)0x7fff001fef96 = t129;
    *(uint8_t*)0x7fff001fef95 = t130;
    *(uint8_t*)0x7fff001fef94 = t131;
    *(uint8_t*)0x7fff001fef93 = t132;
    *(uint8_t*)0x7fff001fef92 = t133;
    *(uint8_t*)0x7fff001fef91 = t134;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t135;
    *(uint8_t*)0x7fff001fef9e = t136;
    *(uint8_t*)0x7fff001fef9d = t137;
    *(uint8_t*)0x7fff001fef9c = t138;
    *(uint8_t*)0x7fff001fef9b = t139;
    *(uint8_t*)0x7fff001fef9a = t140;
    *(uint8_t*)0x7fff001fef99 = t141;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t142;
    *(uint8_t*)0x7fff001fefb6 = t143;
    *(uint8_t*)0x7fff001fefb5 = t144;
    *(uint8_t*)0x7fff001fefb4 = t145;
    *(uint8_t*)0x7fff001fefb3 = t146;
    *(uint8_t*)0x7fff001fefb2 = t147;
    *(uint8_t*)0x7fff001fefb1 = t148;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045dfaf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14229a72d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14229a73e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142461044: push rbp
    *(uint8_t*)0x7fff001fee37 = t121;
    *(uint8_t*)0x7fff001fee36 = t122;
    *(uint8_t*)0x7fff001fee35 = t123;
    *(uint8_t*)0x7fff001fee34 = t124;
    *(uint8_t*)0x7fff001fee33 = t125;
    *(uint8_t*)0x7fff001fee32 = t126;
    *(uint8_t*)0x7fff001fee31 = t127;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142461057: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x49;
    *(uint8_t*)0x7fff001fee0e = 0x70;
    *(uint8_t*)0x7fff001fee0d = 0x35;
    *(uint8_t*)0x7fff001fee0c = 0x61;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0x40;
    *(uint8_t*)0x7fff001fee09 = 0x70;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142461072: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xccff8216683e3941;

    // 0x142461085: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xccff8216683e3942;

    // 0x14246108c: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2845;

    // 0x14246109b: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1424610c5: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xf7;
    *(uint8_t*)0x7fff001fedb6 = 0xba;
    *(uint8_t*)0x7fff001fedb5 = 0xc2;
    *(uint8_t*)0x7fff001fedb4 = 0xbe;
    *(uint8_t*)0x7fff001fedb3 = 0x33;
    *(uint8_t*)0x7fff001fedb2 = 0x5b;
    *(uint8_t*)0x7fff001fedb1 = 0x6d;
    *(uint64_t*)0x7fff001fedb0 = v2903;

    // 0x1424610db: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2933;

    // 0x1424610e2: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x142461177: cmp qword ptr [rbp - 8], r15
    *(bytes<0>*)<sym> = v2933;

    // 0x142461198: cmp r13, r15
    *(bytes<0>*)<sym> = v3026;

    // 0x1424611a5: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424611bb: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424611e0: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xea;
    *(uint8_t*)0x7fff001fedf6 = 0x23;
    *(uint8_t*)0x7fff001fedf5 = 0x34;
    *(uint8_t*)0x7fff001fedf4 = 0x64;
    *(uint8_t*)0x7fff001fedf3 = 0xa2;
    *(uint8_t*)0x7fff001fedf2 = 0x15;
    *(uint8_t*)0x7fff001fedf1 = 0x53;
    *(uint64_t*)0x7fff001fedf0 = v3294;

    // 0x14246124c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t149;
    *(uint8_t*)0x7fff001fedfe = t150;
    *(uint8_t*)0x7fff001fedfd = t151;
    *(uint8_t*)0x7fff001fedfc = t152;
    *(uint8_t*)0x7fff001fedfb = t153;
    *(uint8_t*)0x7fff001fedfa = t154;
    *(uint8_t*)0x7fff001fedf9 = t155;
    *(uint64_t*)0x7fff001fedf8 = v3423;

    // 0x1424612cd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3582;

    // 0x1424612e1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5ae48552e836c1aa;

    // 0x142461383: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x56;
    *(uint8_t*)0x7fff001fedce = 0xcf;
    *(uint8_t*)0x7fff001fedcd = 0x71;
    *(uint8_t*)0x7fff001fedcc = 0xce;
    *(uint8_t*)0x7fff001fedcb = 0x5a;
    *(uint8_t*)0x7fff001fedca = 0xb6;
    *(uint8_t*)0x7fff001fedc9 = 0x6f;
    *(uint64_t*)0x7fff001fedc8 = v3716;

    // 0x1424613df: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b7a1f17001fd68d;

    // 0x1424613f1: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3915;

    // 0x1424613f8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3933;

    // 0x142461405: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3948;

    // 0x142461421: movzx eax, cl
    *(bytes<0>*)<sym> = t156;
    *(bytes<0>*)<sym> = t157;

    // 0x142461539: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t158;
    *(uint8_t*)0x7fff001fede6 = t159;
    *(uint8_t*)0x7fff001fede5 = t160;
    *(uint8_t*)0x7fff001fede4 = t161;
    *(uint8_t*)0x7fff001fede3 = t162;
    *(uint8_t*)0x7fff001fede2 = t163;
    *(uint8_t*)0x7fff001fede1 = t164;
    *(uint64_t*)0x7fff001fede0 = v4295;

    // 0x142461545: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t165;
    *(uint8_t*)0x7fff001fedde = t166;
    *(uint8_t*)0x7fff001feddd = t167;
    *(uint8_t*)0x7fff001feddc = t168;
    *(uint8_t*)0x7fff001feddb = t169;
    *(uint8_t*)0x7fff001fedda = t170;
    *(uint8_t*)0x7fff001fedd9 = t171;
    *(uint64_t*)0x7fff001fedd8 = v4310;

    // 0x14246158d: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x3a;
    *(uint8_t*)0x7fff001fee26 = 0xbc;
    *(uint8_t*)0x7fff001fee25 = 0xa4;
    *(uint8_t*)0x7fff001fee24 = 0x87;
    *(uint8_t*)0x7fff001fee23 = 0x8c;
    *(uint8_t*)0x7fff001fee22 = 0xcd;
    *(uint8_t*)0x7fff001fee21 = 0x65;
    *(uint64_t*)0x7fff001fee20 = v4399;

    // 0x142461595: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t172;
    *(uint8_t*)0x7fff001fedee = t173;
    *(uint8_t*)0x7fff001feded = t174;
    *(uint8_t*)0x7fff001fedec = t175;
    *(uint8_t*)0x7fff001fedeb = t176;
    *(uint8_t*)0x7fff001fedea = t177;
    *(uint8_t*)0x7fff001fede9 = t178;
    *(uint64_t*)0x7fff001fede8 = v4412;

    // 0x1424615a0: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v4425;

    // 0x1424615b6: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0xea;
    *(uint8_t*)0x7fff001ff00e = 0x23;
    *(uint8_t*)0x7fff001ff00d = 0x34;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v4440;

    // 0x1424615d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc4bec3482a5eedeb;

    // 0x14246165d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4550;

    // 0x14246175d: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = 0x67;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0xf7;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0xd5;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0xa2;
    *(uint64_t*)0x7fff001fee40 = v4822;

    // 0x142461760: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xdf;
    *(uint64_t*)0x7fff001fee48 = v4964;

    // 0x142461768: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
    *(uint64_t*)0x7fff001fee70 = v4996;

    // 0x1424617b9: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xea;
    *(uint8_t*)0x7fff001fef36 = 0x23;
    *(uint8_t*)0x7fff001fef35 = 0x34;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0xa2;
    *(uint8_t*)0x7fff001fef32 = 0x15;
    *(uint8_t*)0x7fff001fef31 = 0x53;
    *(uint64_t*)0x7fff001fef30 = v5103;

    // 0x1424617c4: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t186;
    *(uint8_t*)0x7fff001fefb6 = t187;
    *(uint8_t*)0x7fff001fefb5 = t188;
    *(uint8_t*)0x7fff001fefb4 = t189;
    *(uint8_t*)0x7fff001fefb3 = t190;
    *(uint8_t*)0x7fff001fefb2 = t191;
    *(uint8_t*)0x7fff001fefb1 = t192;
    *(uint64_t*)0x7fff001fefb0 = v5122;

    // 0x14246180f: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x7c;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x95;
    *(uint8_t*)0x7fff001fefdc = 0x3f;
    *(uint8_t*)0x7fff001fefdb = 0xb1;
    *(uint8_t*)0x7fff001fefda = 0x70;
    *(uint8_t*)0x7fff001fefd9 = 0xc1;
    *(uint64_t*)0x7fff001fefd8 = v5200;

    // 0x142461843: mov qword ptr [r11 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0x94;
    *(uint64_t*)0x7fff001fefe0 = v5263;

    // 0x14040f5c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x14040f5ce;

    // 0x14040f5d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xf5;
    *(uint64_t*)0x7fff001feff8 = 0x14040f5da;

    // 0xea233464a2156d84: add byte ptr [rax], al
    *(uint8_t*)0xea233464a2155308 = 0xf8;
```
