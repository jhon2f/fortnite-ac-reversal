# Devirtualized pseudocode — chain driver_14046aa5d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046aa5d` |
| seed | `0x5dae768af872a6e2` |
| insns_emulated | `4000` |
| expected_insns | `11629` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142b0a1d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3424 |
| raw mem_writes | 3050 |
| stmts after lifting | 6474 |
| constant-only writes before fold | 5422 |
| constant-only writes after fold  | 5422 |
| byte-stores coalesced | 290 |
| stmts killed by DCE | 3126 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x4c758caa7531114d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x1
   r13 = 0x1
   rsp = 0x7fff001fe720
   rip = 0x142b0a1da
```

## CSE common sub-expressions

```
    t1 = (v3305 ^ v3303)
    t2 = (v3307 * v3303)
    t3 = (v3318 >> 0x3c)
    t4 = (v3327 >> 0x20)
    t5 = (v3329 >> (zext<64>(extract<7:0>(v3320)) & 0x3f))
    t6 = (v3336 ^ v3314)
    t7 = (v3352 ^ v3350)
    t8 = (v3354 * v3350)
    t9 = (v3365 >> 0x3c)
   t10 = (v3374 >> 0x20)
   t11 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t12 = (v3343 * v3303)
   t13 = (v3383 ^ v3361)
   t14 = (v3394 * v3350)
   t15 = (v3390 ^ v3401)
   t16 = concat(0x0, ((v3427 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3431)
   t18 = (v3443 ^ v3441)
   t19 = (v3456 * v3441)
   t20 = (v3467 >> 0x3c)
   t21 = (v3476 >> 0x20)
   t22 = (v3478 >> (zext<64>(extract<7:0>(v3469)) & 0x3f))
   t23 = (v3485 ^ v3463)
   t24 = (v3492 * v3441)
   t25 = (v3499 ^ v3401)
   t26 = concat(0x0, ((v3536 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3540)
   t28 = (v3301 ^ v3550)
   t29 = (v3552 * v3550)
   t30 = (v3563 >> 0x3c)
   t31 = (v3572 >> 0x20)
   t32 = (v3574 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t33 = (v3581 ^ v3559)
   t34 = (v3588 * v3550)
   t35 = concat(extract<63:8>(v3599), (((v3427 == 1) ? 0x1 : 0x0) & ((v3536 == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v3599), 0x0)
   t37 = (v3595 ^ v3401)
   t38 = concat(0x0, ((v3637 == 1) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v3599), 0x1)
   t40 = extract<63:56>(v2048)
   t41 = extract<55:48>(v2048)
   t42 = extract<47:40>(v2048)
   t43 = extract<39:32>(v2048)
   t44 = extract<31:24>(v2048)
   t45 = extract<23:16>(v2048)
   t46 = extract<15:8>(v2048)
   t47 = extract<63:56>(v2050)
   t48 = extract<55:48>(v2050)
   t49 = extract<47:40>(v2050)
   t50 = extract<39:32>(v2050)
   t51 = extract<31:24>(v2050)
   t52 = extract<23:16>(v2050)
   t53 = extract<15:8>(v2050)
   t54 = extract<63:56>(v2054)
   t55 = extract<55:48>(v2054)
   t56 = extract<47:40>(v2054)
   t57 = extract<39:32>(v2054)
   t58 = extract<31:24>(v2054)
   t59 = extract<23:16>(v2054)
   t60 = extract<15:8>(v2054)
   t61 = extract<63:56>(v2058)
   t62 = extract<55:48>(v2058)
   t63 = extract<47:40>(v2058)
   t64 = extract<39:32>(v2058)
   t65 = extract<31:24>(v2058)
   t66 = extract<23:16>(v2058)
   t67 = extract<15:8>(v2058)
   t68 = extract<63:56>(v2056)
   t69 = extract<55:48>(v2056)
   t70 = extract<47:40>(v2056)
   t71 = extract<39:32>(v2056)
   t72 = extract<31:24>(v2056)
   t73 = extract<23:16>(v2056)
   t74 = extract<15:8>(v2056)
   t75 = extract<63:56>(v2051)
   t76 = extract<55:48>(v2051)
   t77 = extract<47:40>(v2051)
   t78 = extract<39:32>(v2051)
   t79 = extract<31:24>(v2051)
   t80 = extract<23:16>(v2051)
   t81 = extract<15:8>(v2051)
   t82 = extract<63:56>(v2053)
   t83 = extract<55:48>(v2053)
   t84 = extract<47:40>(v2053)
   t85 = extract<39:32>(v2053)
   t86 = extract<31:24>(v2053)
   t87 = extract<23:16>(v2053)
   t88 = extract<15:8>(v2053)
   t89 = extract<63:56>(v2055)
   t90 = extract<55:48>(v2055)
   t91 = extract<47:40>(v2055)
   t92 = extract<39:32>(v2055)
   t93 = extract<31:24>(v2055)
   t94 = extract<23:16>(v2055)
   t95 = extract<15:8>(v2055)
   t96 = extract<63:56>(v2057)
   t97 = extract<55:48>(v2057)
   t98 = extract<47:40>(v2057)
   t99 = extract<39:32>(v2057)
  t100 = extract<31:24>(v2057)
  t101 = extract<23:16>(v2057)
  t102 = extract<15:8>(v2057)
  t103 = extract<63:56>(v2403)
  t104 = extract<55:48>(v2403)
  t105 = extract<47:40>(v2403)
  t106 = extract<39:32>(v2403)
  t107 = extract<31:24>(v2403)
  t108 = extract<23:16>(v2403)
  t109 = extract<15:8>(v2403)
  t110 = extract<63:56>(v2059)
  t111 = extract<55:48>(v2059)
  t112 = extract<47:40>(v2059)
  t113 = extract<39:32>(v2059)
  t114 = extract<31:24>(v2059)
  t115 = extract<23:16>(v2059)
  t116 = extract<15:8>(v2059)
  t117 = extract<63:56>(v2049)
  t118 = extract<55:48>(v2049)
  t119 = extract<47:40>(v2049)
  t120 = extract<39:32>(v2049)
  t121 = extract<31:24>(v2049)
  t122 = extract<23:16>(v2049)
  t123 = extract<15:8>(v2049)
  t124 = (v3405 - v3412)
  t125 = extract<31:0>(v3429)
  t126 = ((v3427 == 1) ? 0x1 : 0x0)
  t127 = extract<63:56>(v3301)
  t128 = extract<55:48>(v3301)
  t129 = extract<47:40>(v3301)
  t130 = extract<39:32>(v3301)
  t131 = extract<31:24>(v3301)
  t132 = extract<23:16>(v3301)
  t133 = extract<15:8>(v3301)
  t134 = extract<63:56>(v3401)
  t135 = extract<55:48>(v3401)
  t136 = extract<47:40>(v3401)
  t137 = extract<39:32>(v3401)
  t138 = extract<31:24>(v3401)
  t139 = extract<23:16>(v3401)
  t140 = extract<15:8>(v3401)
  t141 = (v3503 - v3521)
  t142 = extract<31:0>(v3538)
  t143 = ((v3536 == 1) ? 0x1 : 0x0)
  t144 = (v3615 - v3622)
  t145 = ((v3637 == 1) ? 0x1 : 0x0)
  t146 = extract<31:0>(v3639)
  t147 = extract<63:56>(v4177)
  t148 = extract<55:48>(v4177)
  t149 = extract<47:40>(v4177)
  t150 = extract<39:32>(v4177)
  t151 = extract<31:24>(v4177)
  t152 = extract<23:16>(v4177)
  t153 = extract<15:8>(v4177)
  t154 = extract<63:56>(v4192)
  t155 = extract<55:48>(v4192)
  t156 = extract<47:40>(v4192)
  t157 = extract<39:32>(v4192)
  t158 = extract<31:24>(v4192)
  t159 = extract<23:16>(v4192)
  t160 = extract<15:8>(v4192)
  t161 = extract<63:56>(v4635)
  t162 = extract<55:48>(v4635)
  t163 = extract<47:40>(v4635)
  t164 = extract<39:32>(v4635)
  t165 = extract<31:24>(v4635)
  t166 = extract<23:16>(v4635)
  t167 = extract<15:8>(v4635)
  t168 = extract<63:56>(v4648)
  t169 = extract<55:48>(v4648)
  t170 = extract<47:40>(v4648)
  t171 = extract<39:32>(v4648)
  t172 = extract<31:24>(v4648)
  t173 = extract<23:16>(v4648)
  t174 = extract<15:8>(v4648)
  t175 = extract<63:56>(v4702)
  t176 = extract<55:48>(v4702)
  t177 = extract<47:40>(v4702)
  t178 = extract<39:32>(v4702)
  t179 = extract<31:24>(v4702)
  t180 = extract<23:16>(v4702)
  t181 = extract<15:8>(v4702)
  t182 = extract<63:56>(v4806)
  t183 = extract<55:48>(v4806)
  t184 = extract<47:40>(v4806)
  t185 = extract<39:32>(v4806)
  t186 = extract<31:24>(v4806)
  t187 = extract<23:16>(v4806)
  t188 = extract<15:8>(v4806)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142126d23: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b067b6: mov rbp, rsp
    rbp = v2770;

    // 0x142b067b9: sub rsp, 0x710
    rsp = 0x7fff001fe720;

    // 0x142b067c0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142b067c8: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142b06839: imul rax, rdx
    rax = v2891;

    // 0x142b06886: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142b06898: mov r8, rcx
    r8 = v3009;

    // 0x142b0689b: mov rax, rcx
    rax = v3009;

    // 0x142b0689e: xor r8, rdi
    r8 = v3011;

    // 0x142b068a5: mov rcx, r8
    rcx = v3024;

    // 0x142b068ac: mov r9, r8
    r9 = v3024;

    // 0x142b068bd: mov r15, r9
    r15 = v3060;

    // 0x142b068ca: mov r8, rax
    r8 = v3015;

    // 0x142b068cd: xor r8, rdi
    r8 = v3066;

    // 0x142b068d4: mov rcx, r8
    rcx = v3077;

    // 0x142b068db: mov r10, r8
    r10 = v3077;

    // 0x142b068ef: mov r14, rax
    r14 = v3015;

    // 0x142b068f6: xor r14, r11
    r14 = v3106;

    // 0x142b068fd: mov rcx, r14
    rcx = v3128;

    // 0x142b06904: mov r9, r14
    r9 = v3128;

    // 0x142b06926: mov r8, rax
    r8 = v3015;

    // 0x142b06929: xor r8, rdi
    r8 = v3179;

    // 0x142b06930: mov rcx, r8
    rcx = v3190;

    // 0x142b06937: mov r11, r8
    r11 = v3190;

    // 0x142b0698b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142b0699d: mov r14, rax
    r14 = v3301;

    // 0x142b069a0: xor r14, r11
    r14 = t1;

    // 0x142b069a3: imul r14, r11
    r14 = t2;

    // 0x142b069a7: mov rcx, r14
    rcx = v3314;

    // 0x142b069aa: shr rcx, 0x3c
    rcx = t3;

    // 0x142b069ae: mov r10, r14
    r10 = v3314;

    // 0x142b069b1: shr r10, 0x20
    r10 = t4;

    // 0x142b069b5: shr r10, cl
    r10 = t5;

    // 0x142b069b8: xor r10, r14
    r10 = t6;

    // 0x142b069c5: mov r15, rax
    r15 = v3301;

    // 0x142b069c8: xor r15, r14
    r15 = t7;

    // 0x142b069cb: imul r15, r14
    r15 = t8;

    // 0x142b069cf: mov rcx, r15
    rcx = v3361;

    // 0x142b069d2: shr rcx, 0x3c
    rcx = t9;

    // 0x142b069d6: mov rdx, r15
    rdx = v3361;

    // 0x142b069d9: shr rdx, 0x20
    rdx = t10;

    // 0x142b069dd: shr rdx, cl
    rdx = t11;

    // 0x142b069e0: imul r10, r11
    r10 = t12;

    // 0x142b069e4: xor rdx, r15
    rdx = t13;

    // 0x142b069e7: imul rdx, r14
    rdx = t14;

    // 0x142b069eb: xor r10, rdx
    r10 = t15;

    // 0x142b069fe: sete r11b
    r11 = t16;

    // 0x142b06a02: mov r15d, r11d
    r15 = t17;

    // 0x142b06a16: mov r11, rax
    r11 = v3301;

    // 0x142b06a20: xor r11, r10
    r11 = t18;

    // 0x142b06a23: imul r11, r10
    r11 = t19;

    // 0x142b06a27: mov rcx, r11
    rcx = v3463;

    // 0x142b06a2a: shr rcx, 0x3c
    rcx = t20;

    // 0x142b06a2e: mov r14, r11
    r14 = v3463;

    // 0x142b06a31: shr r14, 0x20
    r14 = t21;

    // 0x142b06a35: shr r14, cl
    r14 = t22;

    // 0x142b06a38: xor r14, r11
    r14 = t23;

    // 0x142b06a3b: imul r14, r10
    r14 = t24;

    // 0x142b06a3f: xor r14, rdx
    r14 = t25;

    // 0x142b06a59: sete r10b
    r10 = t26;

    // 0x142b06a5d: mov r13d, r10d
    r13 = t27;

    // 0x142b06a71: xor rax, r10
    rax = t28;

    // 0x142b06a74: imul rax, r10
    rax = t29;

    // 0x142b06a78: mov rcx, rax
    rcx = v3559;

    // 0x142b06a7b: shr rcx, 0x3c
    rcx = t30;

    // 0x142b06a7f: mov r14, rax
    r14 = v3559;

    // 0x142b06a82: shr r14, 0x20
    r14 = t31;

    // 0x142b06a86: shr r14, cl
    r14 = t32;

    // 0x142b06a89: xor r14, rax
    r14 = t33;

    // 0x142b06a8c: imul r14, r10
    r14 = t34;

    // 0x142b06a90: mov ecx, r15d
    rcx = t17;

    // 0x142b06a93: and cl, r13b
    rcx = t35;

    // 0x142b06a96: and cl, bl
    rcx = t36;

    // 0x142b06a98: xor r14, rdx
    r14 = t37;

    // 0x142b06aab: sete r11b
    r11 = t38;

    // 0x142b06ab6: or r9, rdi
    r9 = v3264;

    // 0x142b06ac6: or r9, r8
    r9 = v3277;

    // 0x142b06ac9: setne cl
    rcx = t36;

    // 0x142b06acc: or cl, byte ptr [rbp - 0x10]
    rcx = t39;

    // 0x142b06ad2: or rcx, rdi
    rcx = v3691;

    // 0x142b06adf: imul rdi, rcx
    rdi = v3700;

    // 0x142b06afa: imul rdi, rcx
    rdi = v3716;

    // 0x142b06b0b: mov r10, rcx
    r10 = v3724;

    // 0x142b06b15: mov r9, qword ptr [rbp - 0x150]
    r9 = v2792;

    // 0x142b06b26: mov rdx, rax
    rdx = v3757;

    // 0x142b06b31: mov rcx, rdi
    rcx = v3767;

    // 0x142b06b42: mov rsi, rdi
    rsi = v3767;

    // 0x142b06b5f: mov rsi, rdi
    rsi = v3767;

    // 0x142b06b72: mov rcx, rdi
    rcx = v3767;

    // 0x142b06b75: mov r11, rdi
    r11 = v3767;

    // 0x142b06b8f: mov rcx, r11
    rcx = v3875;

    // 0x142b06ba1: or rcx, rsi
    rcx = v3911;

    // 0x142b06bb1: mov rax, r11
    rax = v3875;

    // 0x142b06bb8: or rax, rcx
    rax = v3954;

    // 0x142b06bc3: mov rcx, r15
    rcx = v3977;

    // 0x142b06be2: or rax, rcx
    rax = v3999;

    // 0x142b06be5: mov rcx, r11
    rcx = v3875;

    // 0x142b06bed: mov rbx, rcx
    rbx = v4024;

    // 0x142b06c01: or rax, rcx
    rax = v4033;

    // 0x142b06c0e: mov r8, rax
    r8 = v4049;

    // 0x142b06c11: xor r8, rdi
    r8 = v4056;

    // 0x142b06c18: mov rcx, r8
    rcx = v4067;

    // 0x142b06c1f: mov rsi, r8
    rsi = v4067;

    // 0x142b06c4e: mov rdi, rax
    rdi = v4049;

    // 0x142b06c51: mov r8, rax
    r8 = v4049;

    // 0x142b06c54: xor rdi, rdx
    rdi = v4128;

    // 0x142b06c5b: mov rcx, rdi
    rcx = v4141;

    // 0x142b06c62: mov rax, rdi
    rax = v4141;

    // 0x142b06c6f: imul r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x142b06c7f: imul r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x142b06c9d: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x142b06cab: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2862;

    // 0x142b06cc9: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v4245;

    // 0x142b06cef: mov rcx, r15
    rcx = v3977;

    // 0x142b06d41: mov rsi, r8
    rsi = v4132;

    // 0x142b06d4b: xor rsi, rdx
    rsi = v4403;

    // 0x142b06d52: mov rcx, rsi
    rcx = v4425;

    // 0x142b06d59: mov rdi, rsi
    rdi = v4425;

    // 0x142b06da5: xor r8, rdx
    r8 = v4531;

    // 0x142b06dac: mov rcx, r8
    rcx = v4540;

    // 0x142b06db3: mov rdi, r8
    rdi = v4540;

    // 0x142b06ddf: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142b06dea: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b06df6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142b06e28: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142b06e37: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142b06e9d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142b06eca: mov rax, qword ptr [rbp - 0x138]
    rax = v2935;

    // 0x142b06ed1: mov rcx, qword ptr [rbp - 8]
    rcx = v2910;

    // 0x142b06ef7: mov rcx, r11
    rcx = v3875;

    // 0x142b06f05: mov rax, r15
    rax = v3977;

    // 0x142b06f25: mov rcx, r11
    rcx = v3875;

    // 0x142b06f63: mov r11, r8
    r11 = v4700;

    // 0x142b06f80: mov r8, rsi
    r8 = v5087;

    // 0x142b06f83: mov r9, rsi
    r9 = v5087;

    // 0x142b06f91: or r8, rax
    r8 = v5046;

    // 0x142b06fb3: mov r14, r11
    r14 = v5055;

    // 0x142b06fc5: mov rbx, r13
    rbx = v4213;

    // 0x142b06ffb: mov rdi, r13
    rdi = v5271;

    // 0x142b0700f: or r8, rdi
    r8 = v5286;

    // 0x142b0702c: mov r15, r14
    r15 = v5171;

    // 0x142b07040: mov r14, rbx
    r14 = v5198;

    // 0x142b070af: or r8, rax
    r8 = v5539;

    // 0x142b070b2: mov rcx, r15
    rcx = v5348;

    // 0x142b070c5: mov r15, r10
    r15 = v5066;

    // 0x142b070c8: mov rcx, r10
    rcx = v5066;

    // 0x142b070db: mov rcx, rsi
    rcx = v5615;

    // 0x142b070ef: or r8, rcx
    r8 = v5630;

    // 0x142b07102: mov rcx, r10
    rcx = v5066;

    // 0x142b07124: mov rdi, r9
    rdi = v5728;

    // 0x142b07127: mov r11, r9
    r11 = v5728;

    // 0x142b07142: or r8, rdi
    r8 = v5745;

    // 0x142b07145: mov rdi, r10
    rdi = v5066;

    // 0x142b0718e: or r8, rax
    r8 = v5871;

    // 0x142b07191: mov r10, qword ptr [rbp - 0x98]
    r10 = v4687;

    // 0x142b071a2: mov rdx, rcx
    rdx = v5898;

    // 0x142b071a8: mov rax, rcx
    rax = v5910;

    // 0x142b071ab: mov rdi, rcx
    rdi = v5910;

    // 0x142b071bf: or r8, rax
    r8 = v5916;

    // 0x142b071c2: mov rcx, rdx
    rcx = v5908;

    // 0x142b071e2: mov r9, rcx
    r9 = v5939;

    // 0x142b07217: mov rdi, r11
    rdi = v6071;

    // 0x142b0721a: mov r14, r11
    r14 = v6071;

    // 0x142b07235: or r8, rdi
    r8 = v6088;

    // 0x142b0724f: mov r10, r15
    r10 = v5596;

    // 0x142b07271: mov r15, qword ptr [rbp - 0x18]
    r15 = v2794;

    // 0x142b072ce: or r8, rax
    r8 = v6326;

    // 0x142b072d1: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5171;

    // 0x142b072e1: mov rcx, r10
    rcx = v6146;

    // 0x142b072f5: mov rdx, rsi
    rdx = v6375;

    // 0x142b07309: or r8, rdx
    r8 = v6390;

    // 0x142b0731a: mov rdi, r10
    rdi = v6146;

    // 0x142b07342: mov rdi, r11
    rdi = v6497;

    // 0x142b07345: mov r14, r11
    r14 = v6497;

    // 0x142b07360: or r8, rdi
    r8 = v6514;

    // 0x142b07363: mov rdi, r10
    rdi = v6146;

    // 0x142b073ac: or r8, rax
    r8 = v6640;

    // 0x142b073b9: mov rdx, r8
    rdx = v6656;

    // 0x142b073bc: xor rdx, rax
    rdx = v6663;

    // 0x142b073c3: mov rcx, rdx
    rcx = v6674;

    // 0x142b073ca: mov rsi, rdx
    rsi = v6674;

    // 0x142b073db: mov rdi, rsi
    rdi = v6710;

    // 0x142b073e8: mov rdx, r8
    rdx = v6656;

    // 0x142b073eb: mov r11, r8
    r11 = v6656;

    // 0x142b073ee: xor rdx, rax
    rdx = v6716;

    // 0x142b073f5: mov rcx, rdx
    rcx = v6729;

    // 0x142b073fc: mov rsi, rdx
    rsi = v6729;

    // 0x142b07410: mov r8, rdi
    r8 = v6714;

    // 0x142b07443: mov rdx, r11
    rdx = v6720;

    // 0x142b0744d: xor rdx, rax
    rdx = v6826;

    // 0x142b07454: mov rcx, rdx
    rcx = v6848;

    // 0x142b0745b: mov rsi, rdx
    rsi = v6848;

    // 0x142b074af: mov rdx, r11
    rdx = v6720;

    // 0x142b074b2: xor rdx, rax
    rdx = v6963;

    // 0x142b074b9: mov rcx, rdx
    rcx = v6974;

    // 0x142b074c0: mov rsi, rdx
    rsi = v6974;

    // 0x142b07507: mov rax, qword ptr [rbp - 0x130]
    rax = v4289;

    // 0x142b0750e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4264;

    // 0x142b07519: mov r10, qword ptr [rbp - 0x50]
    r10 = v3977;

    // 0x142b07533: mov rcx, r10
    rcx = v7088;

    // 0x142b075f1: mov r14, rax
    r14 = v7460;

    // 0x142b07687: mov r14, qword ptr [rbp - 0x18]
    r14 = v2794;

    // 0x142b076cc: mov r10, qword ptr [rbp - 0x98]
    r10 = v4687;

    // 0x142b076d3: mov rdx, r10
    rdx = v7813;

    // 0x142b076fa: mov r13, qword ptr [rbp - 0x140]
    r13 = v5939;

    // 0x142b07701: mov rdx, r13
    rdx = v7869;

    // 0x142b07731: mov rdx, r13
    rdx = v7869;

    // 0x142b07756: mov r11, r8
    r11 = v7997;

    // 0x142b0776e: mov rsi, r13
    rsi = v7869;

    // 0x142b077c5: mov rdi, rdx
    rdi = v8185;

    // 0x142b078b7: mov r8, rax
    r8 = v8593;

    // 0x142b078ba: mov rsi, rax
    rsi = v8593;

    // 0x142b078c8: or r8, rcx
    r8 = v8560;

    // 0x142b078cb: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6146;

    // 0x142b078e5: mov rdx, r10
    rdx = v7813;

    // 0x142b078ec: mov rax, r9
    rax = v8624;

    // 0x142b078fa: mov rax, r13
    rax = v7869;

    // 0x142b0792e: mov rdi, rbx
    rdi = v8756;

    // 0x142b07942: or r8, rdi
    r8 = v8771;

    // 0x142b0795a: mov rbx, r9
    rbx = v8624;

    // 0x142b07968: mov rbx, r13
    rbx = v7869;

    // 0x142b07972: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x142b079d2: or r8, rax
    r8 = v9007;

    // 0x142b079d5: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5171;

    // 0x142b079dc: mov rcx, r14
    rcx = v9030;

    // 0x142b079ec: mov rcx, r9
    rcx = v8624;

    // 0x142b079ff: mov rcx, rsi
    rcx = v9066;

    // 0x142b07a13: or r8, rcx
    r8 = v9081;

    // 0x142b07a23: mov rcx, r9
    rcx = v8624;

    // 0x142b07a44: mov rsi, r11
    rsi = v9179;

    // 0x142b07a5f: or r8, rsi
    r8 = v9194;

    // 0x142b07a62: mov rsi, r9
    rsi = v8624;

    // 0x142b07aab: or r8, rax
    r8 = v9320;

    // 0x142b07ab4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7086;

    // 0x142b07ac8: mov rcx, rdx
    rcx = v9353;

    // 0x142b07adc: or r8, rcx
    r8 = v9368;

    // 0x142b07aee: mov r10, rsi
    r10 = v9349;

    // 0x142b07b0d: mov rdi, r11
    rdi = v9468;

    // 0x142b07b28: or r8, rdi
    r8 = v9483;

    // 0x142b07b73: or r8, rax
    r8 = v9609;

    // 0x142b07b76: mov r10, qword ptr [rbp - 0x98]
    r10 = v4687;

    // 0x142b07b7d: mov rax, r10
    rax = v9632;

    // 0x142b07b84: mov r15, qword ptr [rbp - 0x140]
    r15 = v5939;

    // 0x142b07b8b: mov rdx, r15
    rdx = v9643;

    // 0x142b07b99: mov rax, rcx
    rax = v9664;

    // 0x142b07b9c: mov r11, rcx
    r11 = v9664;

    // 0x142b07bb7: or r8, rax
    r8 = v9681;

    // 0x142b07bba: mov rcx, r15
    rcx = v9643;

    // 0x142b07bcd: mov rcx, r9
    rcx = v8624;

    // 0x142b07be0: mov r12, r14
    r12 = v9030;

    // 0x142b07be3: mov rdi, r14
    rdi = v9030;

    // 0x142b07c29: mov rdi, r11
    rdi = v9862;

    // 0x142b07c3d: or r8, rdi
    r8 = v9877;

    // 0x142b07c4c: mov rdi, r10
    rdi = v9632;

    // 0x142b07c53: mov r11, r15
    r11 = v9643;

    // 0x142b07c5a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6146;

    // 0x142b07c61: mov r14, r10
    r14 = v9942;

    // 0x142b07cdb: or r8, rax
    r8 = v10121;

    // 0x142b07ce8: mov rsi, r8
    rsi = v10137;

    // 0x142b07ceb: mov r11, r8
    r11 = v10137;

    // 0x142b07cee: xor rsi, rdx
    rsi = v10144;

    // 0x142b07cf5: mov rcx, rsi
    rcx = v10157;

    // 0x142b07cfc: mov rax, rsi
    rax = v10157;

    // 0x142b07d10: xor r8, rdi
    r8 = v10186;

    // 0x142b07d17: mov rcx, r8
    rcx = v10195;

    // 0x142b07d1e: mov rbx, r8
    rbx = v10195;

    // 0x142b07d70: mov rdx, r11
    rdx = v10148;

    // 0x142b07d73: xor rdx, rax
    rdx = v10303;

    // 0x142b07d7a: mov rcx, rdx
    rcx = v10325;

    // 0x142b07d81: mov rsi, rdx
    rsi = v10325;

    // 0x142b07dca: mov rdx, r11
    rdx = v10148;

    // 0x142b07dcd: xor rdx, rax
    rdx = v10429;

    // 0x142b07dd4: mov rcx, rdx
    rcx = v10440;

    // 0x142b07ddb: mov rsi, rdx
    rsi = v10440;

    // 0x142b07ea5: mov r10, qword ptr [rbp - 0x98]
    r10 = v4687;

    // 0x142b07eeb: mov r9, r15
    r9 = v9643;

    // 0x142b07fa9: mov rax, r10
    rax = v10780;

    // 0x142b07fb0: mov rdx, r9
    rdx = v10883;

    // 0x142b07fd7: mov rsi, r10
    rsi = v10780;

    // 0x142b07fde: mov rax, r9
    rax = v10883;

    // 0x142b0802c: mov r8, r10
    r8 = v10780;

    // 0x142b08033: mov r11, r9
    r11 = v10883;

    // 0x142b0809a: mov rax, r10
    rax = v10780;

    // 0x142b080a1: mov rsi, r9
    rsi = v10883;

    // 0x142b080ce: mov r11, r10
    r11 = v10780;

    // 0x142b080dc: mov rax, r9
    rax = v10883;

    // 0x142b08182: mov r14, qword ptr [rbp - 0xf8]
    r14 = v5171;

    // 0x142b0818c: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6146;

    // 0x142b081a7: mov r10, rsi
    r10 = v12003;

    // 0x142b081aa: mov rdx, rsi
    rdx = v12003;

    // 0x142b081b8: or r10, rcx
    r10 = v12023;

    // 0x142b081c0: mov rcx, rdi
    rcx = v11993;

    // 0x142b081c8: mov rsi, rcx
    rsi = v12078;

    // 0x142b08208: mov rax, rdi
    rax = v12166;

    // 0x142b0821c: or r10, rax
    r10 = v12181;

    // 0x142b0827b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3977;

    // 0x142b0829c: or r10, rcx
    r10 = v12391;

    // 0x142b0829f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7086;

    // 0x142b082c3: or r10, rcx
    r10 = v12437;

    // 0x142b082d5: mov r9, rsi
    r9 = v12414;

    // 0x142b082f4: mov rdi, r8
    rdi = v12535;

    // 0x142b0830f: or r10, rdi
    r10 = v12550;

    // 0x142b0832a: mov r15, qword ptr [rbp - 0x18]
    r15 = v2794;

    // 0x142b0835b: or r10, rax
    r10 = v12678;

    // 0x142b08372: mov rcx, rdx
    rcx = v12722;

    // 0x142b08375: mov rdi, rdx
    rdi = v12722;

    // 0x142b08390: or r10, rcx
    r10 = v12739;

    // 0x142b0839c: mov rdx, r14
    rdx = v11989;

    // 0x142b083c0: mov rdi, qword ptr [rbp - 0x200]
    rdi = v8668;

    // 0x142b083cd: mov r9, rdi
    r9 = v12841;

    // 0x142b083dc: mov rdx, rdi
    rdx = v12867;

    // 0x142b083f0: or r10, rdx
    r10 = v12882;

    // 0x142b083ff: mov rdx, r14
    rdx = v11989;

    // 0x142b08474: or r10, rcx
    r10 = v13086;

    // 0x142b08477: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9738;

    // 0x142b0848a: mov rcx, rdx
    rcx = v13119;

    // 0x142b0849e: or r10, rcx
    r10 = v13134;

    // 0x142b084c0: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9791;

    // 0x142b084cd: mov r8, rsi
    r8 = v13209;

    // 0x142b084da: mov rdx, rsi
    rdx = v13227;

    // 0x142b084ee: or r10, rdx
    r10 = v13242;

    // 0x142b08533: or r10, rax
    r10 = v13359;

    // 0x142b08540: mov rdx, r10
    rdx = v13375;

    // 0x142b08543: mov r11, r10
    r11 = v13375;

    // 0x142b08546: xor rdx, rax
    rdx = v13382;

    // 0x142b0854d: mov rcx, rdx
    rcx = v13395;

    // 0x142b08554: mov r10, rdx
    r10 = v13395;

    // 0x142b08568: mov rdi, r11
    rdi = v13386;

    // 0x142b0856b: xor rdi, rsi
    rdi = v13424;

    // 0x142b08572: mov rcx, rdi
    rcx = v13435;

    // 0x142b08579: mov r8, rdi
    r8 = v13435;

    // 0x142b085cb: mov rdx, r11
    rdx = v13386;

    // 0x142b085ce: xor rdx, rax
    rdx = v13541;

    // 0x142b085d5: mov rcx, rdx
    rcx = v13563;

    // 0x142b085dc: mov rsi, rdx
    rsi = v13563;

    // 0x142b08627: mov rdx, r11
    rdx = v13386;

    // 0x142b0862a: xor rdx, rax
    rdx = v13669;

    // 0x142b08631: mov rcx, rdx
    rcx = v13680;

    // 0x142b08638: mov rsi, rdx
    rsi = v13680;

    // 0x142b08682: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v10290;

    // 0x142b086a4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4674;

    // 0x142b086a8: mov rcx, rsi
    rcx = v13822;

    // 0x142b086b9: mov r15, qword ptr [rbp - 0x440]
    r15 = v4661;

    // 0x142b086c0: mov rdx, r15
    rdx = v13851;

    // 0x142b086dd: mov rdx, r15
    rdx = v13851;

    // 0x142b086f7: mov rdx, r15
    rdx = v13851;

    // 0x142b08712: mov rdx, rsi
    rdx = v13822;

    // 0x142b08724: or rdx, rcx
    rdx = v13975;

    // 0x142b08737: or rdx, rcx
    rdx = v14018;

    // 0x142b0873a: mov rcx, r15
    rcx = v13851;

    // 0x142b08748: mov rdi, rcx
    rdi = v14041;

    // 0x142b0874f: or rdi, rdx
    rdi = v14032;

    // 0x142b08752: mov rcx, r15
    rcx = v13851;

    // 0x142b08767: or rdi, rcx
    rdi = v14095;

    // 0x142b08774: mov rsi, rdi
    rsi = v14109;

    // 0x142b08777: mov r9, rdi
    r9 = v14109;

    // 0x142b08781: xor rsi, r12
    rsi = v14116;

    // 0x142b08788: mov rcx, rsi
    rcx = v14140;

    // 0x142b0878f: mov rdx, rsi
    rdx = v14140;

    // 0x142b087a3: xor r9, r13
    r9 = v14169;

    // 0x142b087aa: mov rcx, r9
    rcx = v14178;

    // 0x142b087b1: mov r11, r9
    r11 = v14178;

    // 0x142b087c9: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4098;

    // 0x142b087d0: imul rdi, r8
    rdi = v14225;

    // 0x142b087d4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2891;

    // 0x142b087e5: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2836;

    // 0x142b087ec: imul rcx, r14
    rcx = v14233;

    // 0x142b087f0: movdqu xmm0, xmmword ptr [rcx + rdi]
    zmm0 = 0x0;

    // 0x142b087f5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3738;

    // 0x142b0880d: imul rcx, r8
    rcx = v14269;

    // 0x142b08811: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4245;

    // 0x142b08830: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2794;

    // 0x142b08837: mov r10, qword ptr [rbp - 0x148]
    r10 = v2862;

    // 0x142b08852: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2792;

    // 0x142b0885c: add r8, rax
    r8 = v14347;

    // 0x142b08866: mov rax, rcx
    rax = v14345;

    // 0x142b088a0: imul r8, r14
    r8 = v14405;

    // 0x142b088d2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3015;

    // 0x142b088f3: mov r10, qword ptr [rbp - 0x110]
    r10 = v2996;

    // 0x142b088fe: add rcx, r8
    rcx = v14510;

    // 0x142b0890f: mov r12, rdx
    r12 = v14550;

    // 0x142b08920: mov r9, qword ptr [rbp - 0x68]
    r9 = v4674;

    // 0x142b08924: mov rax, r9
    rax = v14578;

    // 0x142b08947: mov rdx, r15
    rdx = v13851;

    // 0x142b08963: mov rdx, r15
    rdx = v13851;

    // 0x142b08966: mov rsi, r15
    rsi = v13851;

    // 0x142b08979: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x142b0897e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4767;

    // 0x142b0899a: mov r15, rax
    r15 = v14745;

    // 0x142b0899d: mov r8, rax
    r8 = v14745;

    // 0x142b089ab: or r15, rdx
    r15 = v14706;

    // 0x142b089ae: imul rdi, qword ptr [rbp - 0xa0]
    rdi = v14283;

    // 0x142b089c8: mov rax, r9
    rax = v14578;

    // 0x142b089d6: mov rax, rsi
    rax = v14679;

    // 0x142b089e4: mov rax, qword ptr [rbp - 0xb8]
    rax = v14077;

    // 0x142b08a04: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x142b08a1e: mov rdx, r13
    rdx = v14715;

    // 0x142b08a21: mov r10, r13
    r10 = v14715;

    // 0x142b08a28: mov r13, rbx
    r13 = v14726;

    // 0x142b08a2b: mov rax, rbx
    rax = v14726;

    // 0x142b08a5f: mov rsi, rdi
    rsi = v15010;

    // 0x142b08a73: or r15, rsi
    r15 = v15025;

    // 0x142b08a87: mov rsi, r10
    rsi = v14929;

    // 0x142b08a8e: mov rdi, r13
    rdi = v14938;

    // 0x142b08af9: or r15, rax
    r15 = v15247;

    // 0x142b08b0d: mov rax, rdx
    rax = v15296;

    // 0x142b08b10: mov rsi, rdx
    rsi = v15296;

    // 0x142b08b2b: or r15, rax
    r15 = v15313;

    // 0x142b08b6c: mov rsi, rdi
    rsi = v15430;

    // 0x142b08b80: or r15, rsi
    r15 = v15445;

    // 0x142b08be9: mov rcx, r10
    rcx = v14929;

    // 0x142b08bf5: mov rcx, rdx
    rcx = v15648;

    // 0x142b08c09: or r15, rcx
    r15 = v15678;

    // 0x142b08c0c: mov rcx, r13
    rcx = v14938;

    // 0x142b08c21: mov rcx, rdx
    rcx = v15720;

    // 0x142b08c35: or r15, rcx
    r15 = v15735;

    // 0x142b08c44: mov rdi, r13
    rdi = v14938;

    // 0x142b08c64: mov rsi, rdi
    rsi = v15831;

    // 0x142b08c7f: or r15, rsi
    r15 = v15846;

    // 0x142b08c82: mov rsi, r13
    rsi = v14938;

    // 0x142b08c9b: mov r12, qword ptr [rbp - 0x18]
    r12 = v2794;

    // 0x142b08ccc: or r15, rax
    r15 = v15974;

    // 0x142b08ccf: mov rax, r10
    rax = v14929;

    // 0x142b08cd6: mov rsi, r13
    rsi = v14938;

    // 0x142b08ce3: mov rax, rcx
    rax = v16023;

    // 0x142b08ce6: mov rdi, rcx
    rdi = v16023;

    // 0x142b08d01: or r15, rax
    r15 = v16040;

    // 0x142b08d0b: mov rdx, r10
    rdx = v14929;

    // 0x142b08d12: mov rax, r13
    rax = v14938;

    // 0x142b08d46: mov rsi, rdi
    rsi = v16157;

    // 0x142b08d5a: or r15, rsi
    r15 = v16172;

    // 0x142b08d72: mov rdi, r13
    rdi = v14938;

    // 0x142b08dd6: or r15, rax
    r15 = v16388;

    // 0x142b08de3: mov rdx, r15
    rdx = v16404;

    // 0x142b08de6: mov rdi, r15
    rdi = v16404;

    // 0x142b08df0: xor rdx, rax
    rdx = v16411;

    // 0x142b08df7: mov rcx, rdx
    rcx = v16435;

    // 0x142b08dfe: mov r10, rdx
    r10 = v16435;

    // 0x142b08e12: xor rdi, rsi
    rdi = v16464;

    // 0x142b08e19: mov rcx, rdi
    rcx = v16473;

    // 0x142b08e20: mov r8, rdi
    r8 = v16473;

    // 0x142b08e49: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4754;

    // 0x142b08e61: mov r8, rcx
    r8 = v16564;

    // 0x142b08e66: mov r10, rsi
    r10 = v16553;

    // 0x142b08e72: mov r9, r13
    r9 = v14938;

    // 0x142b08e88: mov r13, r8
    r13 = v16593;

    // 0x142b08f2a: mov rax, qword ptr [rbp - 0x60]
    rax = v14291;

    // 0x142b08f2e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v14776;

    // 0x142b08f38: mov r11, qword ptr [rbp - 0x68]
    r11 = v4674;

    // 0x142b08f60: mov r12, rax
    r12 = v16997;

    // 0x142b08f66: mov r13, r11
    r13 = v16942;

    // 0x142b0902d: mov r9, qword ptr [rbp - 0x78]
    r9 = v4754;

    // 0x142b09031: mov rax, r9
    rax = v17347;

    // 0x142b0903e: mov r11, qword ptr [rbp - 0x50]
    r11 = v16593;

    // 0x142b09042: mov rdi, r11
    rdi = v17367;

    // 0x142b09072: mov r8, r9
    r8 = v17347;

    // 0x142b0907f: mov rax, r11
    rax = v17367;

    // 0x142b090d3: mov r8, r11
    r8 = v17367;

    // 0x142b09124: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4767;

    // 0x142b0912b: mov rdx, r12
    rdx = v17741;

    // 0x142b09145: mov r14, qword ptr [rbp - 0x120]
    r14 = v14938;

    // 0x142b0914c: mov rdx, r14
    rdx = v17783;

    // 0x142b0917c: mov rdx, r14
    rdx = v17783;

    // 0x142b091b6: mov rsi, r14
    rsi = v17783;

    // 0x142b091f9: mov r10, qword ptr [rbp - 0x78]
    r10 = v4754;

    // 0x142b091fd: mov rax, r10
    rax = v18071;

    // 0x142b09204: mov r15, r11
    r15 = v17367;

    // 0x142b09207: mov rsi, r11
    rsi = v17367;

    // 0x142b09214: mov r8, rax
    r8 = v18101;

    // 0x142b09217: mov rdi, rax
    rdi = v18101;

    // 0x142b09225: or r8, rcx
    r8 = v18064;

    // 0x142b09228: mov rcx, r11
    rcx = v17367;

    // 0x142b09237: mov rcx, r14
    rcx = v17783;

    // 0x142b0924c: mov r13, r12
    r13 = v17741;

    // 0x142b0924f: mov rdx, r12
    rdx = v17741;

    // 0x142b09257: mov rcx, r14
    rcx = v17783;

    // 0x142b09292: mov rsi, r9
    rsi = v18284;

    // 0x142b092a6: or r8, rsi
    r8 = v18299;

    // 0x142b092b7: mov rsi, r13
    rsi = v18192;

    // 0x142b092bf: mov rdi, r15
    rdi = v18082;

    // 0x142b092c6: mov r10, r14
    r10 = v17783;

    // 0x142b0933d: or r8, rax
    r8 = v18541;

    // 0x142b09351: mov rax, rdx
    rax = v18590;

    // 0x142b09354: mov rdi, rdx
    rdi = v18590;

    // 0x142b0936f: or r8, rax
    r8 = v18607;

    // 0x142b0937a: mov r12, r13
    r12 = v18192;

    // 0x142b09383: mov r13, r14
    r13 = v17783;

    // 0x142b093b4: mov rsi, r15
    rsi = v18728;

    // 0x142b093c8: or r8, rsi
    r8 = v18743;

    // 0x142b093ee: mov r13, qword ptr [rbp - 0x18]
    r13 = v2794;

    // 0x142b09436: mov rax, qword ptr [rbp - 0x78]
    rax = v4754;

    // 0x142b09448: mov rcx, rdx
    rcx = v18948;

    // 0x142b0945c: or r8, rcx
    r8 = v18982;

    // 0x142b0945f: mov r9, qword ptr [rbp - 0x50]
    r9 = v16593;

    // 0x142b09477: mov rcx, rdi
    rcx = v19026;

    // 0x142b0948b: or r8, rcx
    r8 = v19041;

    // 0x142b0949d: mov r10, r9
    r10 = v19005;

    // 0x142b094bc: mov rsi, rdi
    rsi = v19139;

    // 0x142b094bf: mov r9, rdi
    r9 = v19139;

    // 0x142b094da: or r8, rsi
    r8 = v19156;

    // 0x142b094f9: mov r14, r13
    r14 = v18826;

    // 0x142b09526: or r8, rax
    r8 = v19284;

    // 0x142b09529: mov r10, qword ptr [rbp - 0x68]
    r10 = v4674;

    // 0x142b09543: mov rax, rdx
    rax = v19337;

    // 0x142b09546: mov rsi, rdx
    rsi = v19337;

    // 0x142b09561: or r8, rax
    r8 = v19354;

    // 0x142b09569: mov rdx, r10
    rdx = v19307;

    // 0x142b095a3: mov rsi, r15
    rsi = v19473;

    // 0x142b095b7: or r8, rsi
    r8 = v19488;

    // 0x142b09631: or r8, rax
    r8 = v19702;

    // 0x142b0963e: mov rdx, r8
    rdx = v19718;

    // 0x142b09641: mov rdi, r8
    rdi = v19718;

    // 0x142b0964b: xor rdx, rax
    rdx = v19725;

    // 0x142b09652: mov rcx, rdx
    rcx = v19749;

    // 0x142b09659: mov r9, rdx
    r9 = v19749;

    // 0x142b0966d: xor rdi, rsi
    rdi = v19778;

    // 0x142b09674: mov rcx, rdi
    rcx = v19787;

    // 0x142b0967b: mov r10, rdi
    r10 = v19787;

    // 0x142b096ad: mov r10, qword ptr [rbp - 0x78]
    r10 = v4754;

    // 0x142b096bc: mov r13, qword ptr [rbp - 0x50]
    r13 = v16593;

    // 0x142b096d2: mov rdx, r13
    rdx = v19890;

    // 0x142b09733: mov r14, qword ptr [rbp - 0x68]
    r14 = v4674;

    // 0x142b098c1: mov r12, qword ptr [rbp - 0x18]
    r12 = v2794;

    // 0x142b098f6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v14938;

    // 0x142b099aa: mov rdx, rdi
    rdx = v21129;

    // 0x142b099b1: or rdx, rcx
    rdx = v21096;

    // 0x142b099f4: mov rdi, r10
    rdi = v21244;

    // 0x142b09a08: or rdx, rdi
    rdx = v21259;

    // 0x142b09a72: mov r11, qword ptr [rbp - 0x78]
    r11 = v4754;

    // 0x142b09a76: mov rcx, r11
    rcx = v21471;

    // 0x142b09a93: mov rcx, rsi
    rcx = v21458;

    // 0x142b09a9a: or rdx, rcx
    rdx = v21501;

    // 0x142b09a9d: mov rcx, r13
    rcx = v19890;

    // 0x142b09ab0: mov rcx, rdi
    rcx = v21532;

    // 0x142b09ac4: or rdx, rcx
    rdx = v21547;

    // 0x142b09ad7: mov rcx, r13
    rcx = v19890;

    // 0x142b09af9: mov rsi, r9
    rsi = v21645;

    // 0x142b09afc: mov r15, r9
    r15 = v21645;

    // 0x142b09b17: or rdx, rsi
    rdx = v21662;

    // 0x142b09b1a: mov rsi, r13
    rsi = v19890;

    // 0x142b09b52: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4767;

    // 0x142b09b74: or rdx, rcx
    rdx = v21812;

    // 0x142b09b77: mov rcx, qword ptr [rbp - 0x310]
    rcx = v18159;

    // 0x142b09b8a: mov rcx, rdi
    rcx = v21836;

    // 0x142b09b9e: or rdx, rcx
    rdx = v21851;

    // 0x142b09bbf: mov rdi, qword ptr [rbp - 0x190]
    rdi = v18205;

    // 0x142b09bcc: mov r10, rdi
    r10 = v21924;

    // 0x142b09bd9: mov rdi, rbx
    rdi = v21942;

    // 0x142b09bed: or rdx, rdi
    rdx = v21957;

    // 0x142b09c36: or rdx, rax
    rdx = v22081;

    // 0x142b09c39: mov rax, r11
    rax = v21471;

    // 0x142b09c40: mov rsi, r13
    rsi = v19890;

    // 0x142b09c4d: mov rax, rcx
    rax = v22121;

    // 0x142b09c50: mov rdi, rcx
    rdi = v22121;

    // 0x142b09c6b: or rdx, rax
    rdx = v22138;

    // 0x142b09c75: mov rbx, r11
    rbx = v21471;

    // 0x142b09c78: mov r10, r11
    r10 = v21471;

    // 0x142b09c7f: mov rax, r13
    rax = v19890;

    // 0x142b09cad: mov rdi, r15
    rdi = v22253;

    // 0x142b09cc1: or rdx, rdi
    rdx = v22268;

    // 0x142b09d3c: or rdx, rax
    rdx = v22489;

    // 0x142b09d49: mov rsi, rdx
    rsi = v22496;

    // 0x142b09d4c: xor rsi, rax
    rsi = v22503;

    // 0x142b09d53: mov rcx, rsi
    rcx = v22514;

    // 0x142b09d5a: mov r15, rsi
    r15 = v22514;

    // 0x142b09d6e: mov rdi, rdx
    rdi = v22496;

    // 0x142b09d71: xor rdi, r11
    rdi = v22543;

    // 0x142b09d78: mov rcx, rdi
    rcx = v22554;

    // 0x142b09d7f: mov r9, rdi
    r9 = v22554;

    // 0x142b09d8c: imul r15, rax
    r15 = 0xcf220c72a80a5a17;

    // 0x142b09da1: mov r14d, dword ptr [rbp - 0x188]
    r14 = 0x8d6a47a5;

    // 0x142b09db8: mov r12, r9
    r12 = v22636;

    // 0x142b09dc5: mov r13, qword ptr [rbp - 0x90]
    r13 = v7086;

    // 0x142b09dcc: mov r11, r13
    r11 = v22644;

    // 0x142b09dcf: xor r11, rdi
    r11 = v22642;

    // 0x142b09dd2: imul r11, rdi
    r11 = 0xbfdf0d951b0221f9;

    // 0x142b09dd6: mov rcx, r11
    rcx = v22655;

    // 0x142b09ddd: mov rsi, r11
    rsi = v22655;

    // 0x142b09df1: mov rbx, r13
    rbx = v22644;

    // 0x142b09df4: xor rbx, r9
    rbx = v22684;

    // 0x142b09dfb: mov rcx, rbx
    rcx = v22695;

    // 0x142b09e02: mov rax, rbx
    rax = v22695;

    // 0x142b09e53: mov rdi, r13
    rdi = v22644;

    // 0x142b09e61: xor rdi, rsi
    rdi = v22803;

    // 0x142b09e68: mov rcx, rdi
    rcx = v22820;

    // 0x142b09e6f: mov r9, rdi
    r9 = v22820;

    // 0x142b09ea3: mov r9, r13
    r9 = v22644;

    // 0x142b09ea6: xor r9, rsi
    r9 = v22877;

    // 0x142b09ead: mov rcx, r9
    rcx = v22894;

    // 0x142b09eb4: mov rdi, r9
    rdi = v22894;

    // 0x142b09ee2: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v14109;

    // 0x142b09ee9: mov rsi, r10
    rsi = v22960;

    // 0x142b09ef4: xor rsi, rax
    rsi = v22958;

    // 0x142b09efb: mov rcx, rsi
    rcx = v22977;

    // 0x142b09f02: mov rdi, rsi
    rdi = v22977;

    // 0x142b09f13: or bl, r9b
    rbx = 0xfbace5eec7d8a401;

    // 0x142b09f16: mov r9, qword ptr [rbp - 0x1a8]
    r9 = v14550;

    // 0x142b09f37: mov rsi, r10
    rsi = v22960;

    // 0x142b09f41: xor rsi, rax
    rsi = v23043;

    // 0x142b09f48: mov rcx, rsi
    rcx = v23058;

    // 0x142b09f4f: mov rdi, rsi
    rdi = v23058;

    // 0x142b09f81: mov rdi, r10
    rdi = v22960;

    // 0x142b09f84: xor rdi, rsi
    rdi = v23115;

    // 0x142b09f8b: mov rcx, rdi
    rcx = v23130;

    // 0x142b09f92: mov rax, rdi
    rax = v23130;

    // 0x142b09fbd: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v16404;

    // 0x142b09fc4: mov rsi, r9
    rsi = v23189;

    // 0x142b09fce: xor rsi, rax
    rsi = v23187;

    // 0x142b09fd5: mov rcx, rsi
    rcx = v23204;

    // 0x142b09fdc: mov rdi, rsi
    rdi = v23204;

    // 0x142b09fed: mov r10, qword ptr [rbp - 0x288]
    r10 = v16520;

    // 0x142b0a00e: mov rsi, r9
    rsi = v23189;

    // 0x142b0a018: xor rsi, rax
    rsi = v23263;

    // 0x142b0a01f: mov rcx, rsi
    rcx = v23278;

    // 0x142b0a026: mov rdi, rsi
    rdi = v23278;

    // 0x142b0a055: mov rdi, r9
    rdi = v23189;

    // 0x142b0a058: xor rdi, rax
    rdi = v23335;

    // 0x142b0a05f: mov rcx, rdi
    rcx = v23350;

    // 0x142b0a066: mov rsi, rdi
    rsi = v23350;

    // 0x142b0a091: mov r8, qword ptr [rbp - 0x278]
    r8 = v19718;

    // 0x142b0a098: mov rsi, r8
    rsi = v23409;

    // 0x142b0a09b: sete r13b
    r13 = 0x1;

    // 0x142b0a0a3: xor rsi, rax
    rsi = v23407;

    // 0x142b0a0aa: mov rcx, rsi
    rcx = v23426;

    // 0x142b0a0b1: mov rdi, rsi
    rdi = v23426;

    // 0x142b0a0c2: mov r9, qword ptr [rbp - 0x280]
    r9 = v19823;

    // 0x142b0a0dc: sete r12b
    r12 = 0x1;

    // 0x142b0a0ee: mov rsi, r8
    rsi = v23409;

    // 0x142b0a0f1: xor rsi, rax
    rsi = v23505;

    // 0x142b0a0f8: mov rcx, rsi
    rcx = v23516;

    // 0x142b0a0ff: mov rdi, rsi
    rdi = v23516;

    // 0x142b0a123: sete r10b
    r10 = 0x1;

    // 0x142b0a138: mov rdi, r8
    rdi = v23409;

    // 0x142b0a13b: xor rdi, rax
    rdi = v23589;

    // 0x142b0a142: mov rcx, rdi
    rcx = v23600;

    // 0x142b0a149: mov rsi, rdi
    rsi = v23600;

    // 0x142b0a17f: mov rsi, rdx
    rsi = v22496;

    // 0x142b0a182: xor rsi, rax
    rsi = v23673;

    // 0x142b0a189: mov rcx, rsi
    rcx = v23684;

    // 0x142b0a190: mov rdi, rsi
    rdi = v23684;

    // 0x142b0a1a1: xor rdi, r15
    rdi = 0x84b89e2de2348c32;

    // 0x142b0a1b4: sete r9b
    r9 = 0x1;

    // 0x142b0a1bf: movabs rax, 0x4c758caa7531114d
    rax = 0x4c758caa7531114d;

    // 0x142b0a1c9: mov rsi, rdx
    rsi = v22496;

    // 0x142b0a1cc: xor rsi, rax
    rsi = v23757;

    // 0x142b0a1cf: imul rsi, rax
    rsi = 0xe1f157c02a55129;

    // 0x142b0a1d3: mov rcx, rsi
    rcx = v23768;

    // 0x142b0a1d6: shr rcx, 0x3c
    rcx = 0x0;

    // 0x14046aa65: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x14046aa6a;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t40;
    *(uint8_t*)0x7fff001fee4e = t41;
    *(uint8_t*)0x7fff001fee4d = t42;
    *(uint8_t*)0x7fff001fee4c = t43;
    *(uint8_t*)0x7fff001fee4b = t44;
    *(uint8_t*)0x7fff001fee4a = t45;
    *(uint8_t*)0x7fff001fee49 = t46;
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
    *(uint8_t*)0x7fff001fee77 = t47;
    *(uint8_t*)0x7fff001fee76 = t48;
    *(uint8_t*)0x7fff001fee75 = t49;
    *(uint8_t*)0x7fff001fee74 = t50;
    *(uint8_t*)0x7fff001fee73 = t51;
    *(uint8_t*)0x7fff001fee72 = t52;
    *(uint8_t*)0x7fff001fee71 = t53;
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
    *(uint8_t*)0x7fff001fee97 = t54;
    *(uint8_t*)0x7fff001fee96 = t55;
    *(uint8_t*)0x7fff001fee95 = t56;
    *(uint8_t*)0x7fff001fee94 = t57;
    *(uint8_t*)0x7fff001fee93 = t58;
    *(uint8_t*)0x7fff001fee92 = t59;
    *(uint8_t*)0x7fff001fee91 = t60;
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
    *(uint8_t*)0x7fff001feecf = t61;
    *(uint8_t*)0x7fff001feece = t62;
    *(uint8_t*)0x7fff001feecd = t63;
    *(uint8_t*)0x7fff001feecc = t64;
    *(uint8_t*)0x7fff001feecb = t65;
    *(uint8_t*)0x7fff001feeca = t66;
    *(uint8_t*)0x7fff001feec9 = t67;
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
    *(uint8_t*)0x7fff001fee27 = t68;
    *(uint8_t*)0x7fff001fee26 = t69;
    *(uint8_t*)0x7fff001fee25 = t70;
    *(uint8_t*)0x7fff001fee24 = t71;
    *(uint8_t*)0x7fff001fee23 = t72;
    *(uint8_t*)0x7fff001fee22 = t73;
    *(uint8_t*)0x7fff001fee21 = t74;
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
    *(uint8_t*)0x7fff001fef2f = t75;
    *(uint8_t*)0x7fff001fef2e = t76;
    *(uint8_t*)0x7fff001fef2d = t77;
    *(uint8_t*)0x7fff001fef2c = t78;
    *(uint8_t*)0x7fff001fef2b = t79;
    *(uint8_t*)0x7fff001fef2a = t80;
    *(uint8_t*)0x7fff001fef29 = t81;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t82;
    *(uint8_t*)0x7fff001fef3e = t83;
    *(uint8_t*)0x7fff001fef3d = t84;
    *(uint8_t*)0x7fff001fef3c = t85;
    *(uint8_t*)0x7fff001fef3b = t86;
    *(uint8_t*)0x7fff001fef3a = t87;
    *(uint8_t*)0x7fff001fef39 = t88;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t89;
    *(uint8_t*)0x7fff001fef46 = t90;
    *(uint8_t*)0x7fff001fef45 = t91;
    *(uint8_t*)0x7fff001fef44 = t92;
    *(uint8_t*)0x7fff001fef43 = t93;
    *(uint8_t*)0x7fff001fef42 = t94;
    *(uint8_t*)0x7fff001fef41 = t95;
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
    *(uint8_t*)0x7fff001fef67 = t96;
    *(uint8_t*)0x7fff001fef66 = t97;
    *(uint8_t*)0x7fff001fef65 = t98;
    *(uint8_t*)0x7fff001fef64 = t99;
    *(uint8_t*)0x7fff001fef63 = t100;
    *(uint8_t*)0x7fff001fef62 = t101;
    *(uint8_t*)0x7fff001fef61 = t102;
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
    *(uint8_t*)0x7fff001fef97 = t103;
    *(uint8_t*)0x7fff001fef96 = t104;
    *(uint8_t*)0x7fff001fef95 = t105;
    *(uint8_t*)0x7fff001fef94 = t106;
    *(uint8_t*)0x7fff001fef93 = t107;
    *(uint8_t*)0x7fff001fef92 = t108;
    *(uint8_t*)0x7fff001fef91 = t109;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t110;
    *(uint8_t*)0x7fff001fef9e = t111;
    *(uint8_t*)0x7fff001fef9d = t112;
    *(uint8_t*)0x7fff001fef9c = t113;
    *(uint8_t*)0x7fff001fef9b = t114;
    *(uint8_t*)0x7fff001fef9a = t115;
    *(uint8_t*)0x7fff001fef99 = t116;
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
    *(uint8_t*)0x7fff001fefb7 = t117;
    *(uint8_t*)0x7fff001fefb6 = t118;
    *(uint8_t*)0x7fff001fefb5 = t119;
    *(uint8_t*)0x7fff001fefb4 = t120;
    *(uint8_t*)0x7fff001fefb3 = t121;
    *(uint8_t*)0x7fff001fefb2 = t122;
    *(uint8_t*)0x7fff001fefb1 = t123;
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

    // 0x14046aa74: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142126d34: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x5a;
    *(uint8_t*)0x7fff001fee46 = 0xa8;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x47;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0x64;
    *(uint8_t*)0x7fff001fee41 = 0x3b;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142126d45: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0xb3;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0x50;
    *(uint8_t*)0x7fff001fefdb = 0x15;
    *(uint8_t*)0x7fff001fefda = 0xe6;
    *(uint8_t*)0x7fff001fefd9 = 0xe9;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b067b5: push rbp
    *(uint8_t*)0x7fff001fee37 = t96;
    *(uint8_t*)0x7fff001fee36 = t97;
    *(uint8_t*)0x7fff001fee35 = t98;
    *(uint8_t*)0x7fff001fee34 = t99;
    *(uint8_t*)0x7fff001fee33 = t100;
    *(uint8_t*)0x7fff001fee32 = t101;
    *(uint8_t*)0x7fff001fee31 = t102;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b067e7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x97d0c8b7664bbc5;

    // 0x142b067ea: setb byte ptr [rbp - 0x198]
    *(uint8_t*)0x7fff001fec98 = 0x0;

    // 0x142b067fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x97d0c8b7664bbc6;

    // 0x142b06803: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2836;

    // 0x142b06811: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x142b0681b: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v2862;

    // 0x142b06832: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v2891;

    // 0x142b0683d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2910;

    // 0x142b06851: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2935;

    // 0x142b06862: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x82;
    *(uint8_t*)0x7fff001fee1e = 0xb3;
    *(uint8_t*)0x7fff001fee1d = 0x1d;
    *(uint8_t*)0x7fff001fee1c = 0x50;
    *(uint8_t*)0x7fff001fee1b = 0x15;
    *(uint8_t*)0x7fff001fee1a = 0xe6;
    *(uint8_t*)0x7fff001fee19 = 0xe9;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x142b06866: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb8a42d4c78fa51db;

    // 0x142b06879: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb8a42d4c78fa51dc;

    // 0x142b0687f: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2996;

    // 0x142b068f2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3015;

    // 0x142b06948: mov qword ptr [rbp - 0x308], r15
    *(uint8_t*)0x7fff001feb2f = 0x69;
    *(uint8_t*)0x7fff001feb2e = 0xaf;
    *(uint8_t*)0x7fff001feb2d = 0xd0;
    *(uint8_t*)0x7fff001feb2c = 0xc1;
    *(uint8_t*)0x7fff001feb2b = 0x26;
    *(uint8_t*)0x7fff001feb2a = 0x2b;
    *(uint8_t*)0x7fff001feb29 = 0xce;
    *(uint64_t*)0x7fff001feb28 = v3064;

    // 0x142b06965: sete byte ptr [rbp - 0x23]
    *(uint8_t*)0x7fff001fee0d = 0x1;

    // 0x142b06976: sete byte ptr [rbp - 0x22]
    *(uint8_t*)0x7fff001fee0e = 0x1;

    // 0x142b06987: sete byte ptr [rbp - 0x21]
    *(uint8_t*)0x7fff001fee0f = 0x1;

    // 0x142b069fb: cmp r10, rcx
    *(bytes<0>*)<sym> = t124;

    // 0x142b06a02: mov r15d, r11d
    *(bytes<0>*)<sym> = t125;

    // 0x142b06a05: mov dword ptr [rbp - 0x384], r11d
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = t126;
    *(uint32_t*)0x7fff001feaac = t125;

    // 0x142b06a19: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t127;
    *(uint8_t*)0x7fff001fecde = t128;
    *(uint8_t*)0x7fff001fecdd = t129;
    *(uint8_t*)0x7fff001fecdc = t130;
    *(uint8_t*)0x7fff001fecdb = t131;
    *(uint8_t*)0x7fff001fecda = t132;
    *(uint8_t*)0x7fff001fecd9 = t133;
    *(uint64_t*)0x7fff001fecd8 = v3301;

    // 0x142b06a42: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = t134;
    *(uint8_t*)0x7fff001feb36 = t135;
    *(uint8_t*)0x7fff001feb35 = t136;
    *(uint8_t*)0x7fff001feb34 = t137;
    *(uint8_t*)0x7fff001feb33 = t138;
    *(uint8_t*)0x7fff001feb32 = t139;
    *(uint8_t*)0x7fff001feb31 = t140;
    *(uint64_t*)0x7fff001feb30 = v3401;

    // 0x142b06a56: cmp r14, rcx
    *(bytes<0>*)<sym> = t141;

    // 0x142b06a5d: mov r13d, r10d
    *(bytes<0>*)<sym> = t142;

    // 0x142b06a60: mov dword ptr [rbp - 0x380], r10d
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint8_t*)0x7fff001feab0 = t143;
    *(uint32_t*)0x7fff001feab0 = t142;

    // 0x142b06aa8: cmp r14, r10
    *(bytes<0>*)<sym> = t144;

    // 0x142b06aaf: mov dword ptr [rbp - 0x37c], r11d
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = t145;
    *(uint32_t*)0x7fff001feab4 = t146;

    // 0x142b06abf: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3657;

    // 0x142b06b1f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3738;

    // 0x142b06b38: mov qword ptr [rbp - 0x4b8], rcx
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v3771;

    // 0x142b06b49: mov qword ptr [rbp - 0x6d0], rsi
    *(uint8_t*)0x7fff001fe767 = 0x0;
    *(uint8_t*)0x7fff001fe766 = 0x0;
    *(uint8_t*)0x7fff001fe765 = 0x0;
    *(uint8_t*)0x7fff001fe764 = 0x0;
    *(uint8_t*)0x7fff001fe763 = 0x0;
    *(uint8_t*)0x7fff001fe762 = 0x0;
    *(uint8_t*)0x7fff001fe761 = 0x0;
    *(uint64_t*)0x7fff001fe760 = v3798;

    // 0x142b06b57: mov dword ptr [rbp - 0x2d8], esi
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0x0;
    *(uint32_t*)0x7fff001feb58 = 0x0;

    // 0x142b06b66: mov qword ptr [rbp - 0x498], rsi
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v3841;

    // 0x142b06b7c: mov qword ptr [rbp - 0x4a0], rcx
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v3877;

    // 0x142b06b96: mov qword ptr [rbp - 0x4b0], rcx
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v3920;

    // 0x142b06bca: mov qword ptr [rbp - 0x488], rcx
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v3981;

    // 0x142b06c36: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4098;

    // 0x142b06c78: mov qword ptr [rbp - 0x6e8], r14
    *(uint8_t*)0x7fff001fe74f = t147;
    *(uint8_t*)0x7fff001fe74e = t148;
    *(uint8_t*)0x7fff001fe74d = t149;
    *(uint8_t*)0x7fff001fe74c = t150;
    *(uint8_t*)0x7fff001fe74b = t151;
    *(uint8_t*)0x7fff001fe74a = t152;
    *(uint8_t*)0x7fff001fe749 = t153;
    *(uint64_t*)0x7fff001fe748 = v4177;

    // 0x142b06c88: mov qword ptr [rbp - 0x6f0], r10
    *(uint8_t*)0x7fff001fe747 = t154;
    *(uint8_t*)0x7fff001fe746 = t155;
    *(uint8_t*)0x7fff001fe745 = t156;
    *(uint8_t*)0x7fff001fe744 = t157;
    *(uint8_t*)0x7fff001fe743 = t158;
    *(uint8_t*)0x7fff001fe742 = t159;
    *(uint8_t*)0x7fff001fe741 = t160;
    *(uint64_t*)0x7fff001fe740 = v4192;

    // 0x142b06ca4: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4215;

    // 0x142b06cc2: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4245;

    // 0x142b06cd1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4264;

    // 0x142b06ce8: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4289;

    // 0x142b06cf6: mov qword ptr [rbp - 0x640], rcx
    *(uint8_t*)0x7fff001fe7f7 = 0x0;
    *(uint8_t*)0x7fff001fe7f6 = 0x0;
    *(uint8_t*)0x7fff001fe7f5 = 0x0;
    *(uint8_t*)0x7fff001fe7f4 = 0x0;
    *(uint8_t*)0x7fff001fe7f3 = 0x0;
    *(uint8_t*)0x7fff001fe7f2 = 0x0;
    *(uint8_t*)0x7fff001fe7f1 = 0x0;
    *(uint64_t*)0x7fff001fe7f0 = v4310;

    // 0x142b06d05: mov qword ptr [rbp - 0x6c0], rbx
    *(uint8_t*)0x7fff001fe777 = 0x0;
    *(uint8_t*)0x7fff001fe776 = 0x0;
    *(uint8_t*)0x7fff001fe775 = 0x0;
    *(uint8_t*)0x7fff001fe774 = 0x0;
    *(uint8_t*)0x7fff001fe773 = 0x0;
    *(uint8_t*)0x7fff001fe772 = 0x0;
    *(uint8_t*)0x7fff001fe771 = 0x0;
    *(uint64_t*)0x7fff001fe770 = v4330;

    // 0x142b06d1d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b06d24: mov qword ptr [rbp - 0x2f8], rdi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v4379;

    // 0x142b06d31: mov dword ptr [rbp - 0x374], edx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x1;
    *(uint32_t*)0x7fff001feabc = 0x1;

    // 0x142b06d44: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4132;

    // 0x142b06d6d: mov qword ptr [rbp - 0x2c8], rax
    *(uint8_t*)0x7fff001feb6f = 0xd;
    *(uint8_t*)0x7fff001feb6e = 0x80;
    *(uint8_t*)0x7fff001feb6d = 0x94;
    *(uint8_t*)0x7fff001feb6c = 0x86;
    *(uint8_t*)0x7fff001feb6b = 0xc3;
    *(uint8_t*)0x7fff001feb6a = 0x7b;
    *(uint8_t*)0x7fff001feb69 = 0x76;
    *(uint64_t*)0x7fff001feb68 = v4207;

    // 0x142b06d82: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b06d89: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v4507;

    // 0x142b06d95: mov dword ptr [rbp - 0x378], edx
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint8_t*)0x7fff001feab8 = 0x1;
    *(uint32_t*)0x7fff001feab8 = 0x1;

    // 0x142b06ddc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b06de3: mov qword ptr [rbp - 0x4c0], rcx
    *(uint8_t*)0x7fff001fe977 = 0x5a;
    *(uint8_t*)0x7fff001fe976 = 0xa8;
    *(uint8_t*)0x7fff001fe975 = 0x6a;
    *(uint8_t*)0x7fff001fe974 = 0x47;
    *(uint8_t*)0x7fff001fe973 = 0x7;
    *(uint8_t*)0x7fff001fe972 = 0x64;
    *(uint8_t*)0x7fff001fe971 = 0x3b;
    *(uint64_t*)0x7fff001fe970 = v4622;

    // 0x142b06def: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = t161;
    *(uint8_t*)0x7fff001feb86 = t162;
    *(uint8_t*)0x7fff001feb85 = t163;
    *(uint8_t*)0x7fff001feb84 = t164;
    *(uint8_t*)0x7fff001feb83 = t165;
    *(uint8_t*)0x7fff001feb82 = t166;
    *(uint8_t*)0x7fff001feb81 = t167;
    *(uint64_t*)0x7fff001feb80 = v4635;

    // 0x142b06dfb: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t168;
    *(uint8_t*)0x7fff001febc6 = t169;
    *(uint8_t*)0x7fff001febc5 = t170;
    *(uint8_t*)0x7fff001febc4 = t171;
    *(uint8_t*)0x7fff001febc3 = t172;
    *(uint8_t*)0x7fff001febc2 = t173;
    *(uint8_t*)0x7fff001febc1 = t174;
    *(uint64_t*)0x7fff001febc0 = v4648;

    // 0x142b06e07: mov qword ptr [rbp - 0x440], rax
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v4661;

    // 0x142b06e13: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4674;

    // 0x142b06e1c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4687;

    // 0x142b06e30: mov qword ptr [rbp - 0x5c0], rcx
    *(uint8_t*)0x7fff001fe877 = t175;
    *(uint8_t*)0x7fff001fe876 = t176;
    *(uint8_t*)0x7fff001fe875 = t177;
    *(uint8_t*)0x7fff001fe874 = t178;
    *(uint8_t*)0x7fff001fe873 = t179;
    *(uint8_t*)0x7fff001fe872 = t180;
    *(uint8_t*)0x7fff001fe871 = t181;
    *(uint64_t*)0x7fff001fe870 = v4702;

    // 0x142b06e3f: mov qword ptr [rbp - 0x4c8], rcx
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x0;
    *(uint8_t*)0x7fff001fe96c = 0x1;
    *(uint8_t*)0x7fff001fe96b = 0x40;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x3d;
    *(uint64_t*)0x7fff001fe968 = v4715;

    // 0x142b06e4e: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4728;

    // 0x142b06e5d: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v4741;

    // 0x142b06e6c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4754;

    // 0x142b06e78: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4767;

    // 0x142b06e87: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v4780;

    // 0x142b06e96: mov qword ptr [rbp - 0x430], rcx
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v4793;

    // 0x142b06ea5: mov qword ptr [rbp - 0x698], rcx
    *(uint8_t*)0x7fff001fe79f = t182;
    *(uint8_t*)0x7fff001fe79e = t183;
    *(uint8_t*)0x7fff001fe79d = t184;
    *(uint8_t*)0x7fff001fe79c = t185;
    *(uint8_t*)0x7fff001fe79b = t186;
    *(uint8_t*)0x7fff001fe79a = t187;
    *(uint8_t*)0x7fff001fe799 = t188;
    *(uint64_t*)0x7fff001fe798 = v4806;

    // 0x142b06eb4: mov qword ptr [rbp - 0x478], rcx
    *(uint8_t*)0x7fff001fe9bf = 0x0;
    *(uint8_t*)0x7fff001fe9be = 0x0;
    *(uint8_t*)0x7fff001fe9bd = 0x0;
    *(uint8_t*)0x7fff001fe9bc = 0x0;
    *(uint8_t*)0x7fff001fe9bb = 0x0;
    *(uint8_t*)0x7fff001fe9ba = 0x0;
    *(uint8_t*)0x7fff001fe9b9 = 0x0;
    *(uint64_t*)0x7fff001fe9b8 = v4819;

    // 0x142b06ec3: mov qword ptr [rbp - 0x470], rcx
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v4832;

    // 0x142b06ede: mov qword ptr [rbp - 0x5c8], rsi
    *(uint8_t*)0x7fff001fe86f = 0x0;
    *(uint8_t*)0x7fff001fe86e = 0x0;
    *(uint8_t*)0x7fff001fe86d = 0x0;
    *(uint8_t*)0x7fff001fe86c = 0x0;
    *(uint8_t*)0x7fff001fe86b = 0x0;
    *(uint8_t*)0x7fff001fe86a = 0x0;
    *(uint8_t*)0x7fff001fe869 = 0x0;
    *(uint64_t*)0x7fff001fe868 = v4851;

    // 0x142b06eea: mov dword ptr [rbp - 0x370], edx
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint8_t*)0x7fff001feac0 = 0x1;
    *(uint32_t*)0x7fff001feac0 = 0x1;

    // 0x142b06ef0: mov qword ptr [rbp - 0x490], r11
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v3875;

    // 0x142b06efe: mov qword ptr [rbp - 0x6d8], rcx
    *(uint8_t*)0x7fff001fe75f = 0x0;
    *(uint8_t*)0x7fff001fe75e = 0x0;
    *(uint8_t*)0x7fff001fe75d = 0x0;
    *(uint8_t*)0x7fff001fe75c = 0x0;
    *(uint8_t*)0x7fff001fe75b = 0x0;
    *(uint8_t*)0x7fff001fe75a = 0x0;
    *(uint8_t*)0x7fff001fe759 = 0x0;
    *(uint64_t*)0x7fff001fe758 = v4888;

    // 0x142b06f0c: mov qword ptr [rbp - 0x480], rax
    *(uint8_t*)0x7fff001fe9b7 = 0x0;
    *(uint8_t*)0x7fff001fe9b6 = 0x0;
    *(uint8_t*)0x7fff001fe9b5 = 0x0;
    *(uint8_t*)0x7fff001fe9b4 = 0x0;
    *(uint8_t*)0x7fff001fe9b3 = 0x0;
    *(uint8_t*)0x7fff001fe9b2 = 0x0;
    *(uint8_t*)0x7fff001fe9b1 = 0x0;
    *(uint64_t*)0x7fff001fe9b0 = v4908;

    // 0x142b06f1d: mov dword ptr [rbp - 0x2e0], ecx
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint8_t*)0x7fff001feb50 = 0x0;
    *(uint32_t*)0x7fff001feb50 = 0x0;

    // 0x142b06f2c: mov qword ptr [rbp - 0x4a8], rcx
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v4958;

    // 0x142b06f44: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3977;

    // 0x142b06f48: mov qword ptr [rbp - 0x6c8], r11
    *(uint8_t*)0x7fff001fe76f = 0x0;
    *(uint8_t*)0x7fff001fe76e = 0x0;
    *(uint8_t*)0x7fff001fe76d = 0x0;
    *(uint8_t*)0x7fff001fe76c = 0x0;
    *(uint8_t*)0x7fff001fe76b = 0x0;
    *(uint8_t*)0x7fff001fe76a = 0x0;
    *(uint8_t*)0x7fff001fe769 = 0x0;
    *(uint64_t*)0x7fff001fe768 = v4999;

    // 0x142b06f86: mov qword ptr [rbp - 0x650], rsi
    *(uint8_t*)0x7fff001fe7e7 = 0x0;
    *(uint8_t*)0x7fff001fe7e6 = 0x0;
    *(uint8_t*)0x7fff001fe7e5 = 0x0;
    *(uint8_t*)0x7fff001fe7e4 = 0x0;
    *(uint8_t*)0x7fff001fe7e3 = 0x0;
    *(uint8_t*)0x7fff001fe7e2 = 0x0;
    *(uint8_t*)0x7fff001fe7e1 = 0x0;
    *(uint64_t*)0x7fff001fe7e0 = v5087;

    // 0x142b06fa1: mov qword ptr [rbp - 0x2d0], r15
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5129;

    // 0x142b06fd0: mov dword ptr [rbp - 0x58], r11d
    *(uint8_t*)0x7fff001feddb = 0x15;
    *(uint8_t*)0x7fff001fedda = 0xe6;
    *(uint8_t*)0x7fff001fedd9 = 0xe9;
    *(uint8_t*)0x7fff001fedd8 = 0x4;
    *(uint32_t*)0x7fff001fedd8 = 0x15e6e904;

    // 0x142b06fd4: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b06fde: mov byte ptr [rbp - 0x41], r9b
    *(uint8_t*)0x7fff001fedef = 0x0;

    // 0x142b06fe2: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b06ff4: mov qword ptr [rbp - 0x240], r13
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v5271;

    // 0x142b0701b: mov qword ptr [rbp - 0x6e0], r12
    *(uint8_t*)0x7fff001fe757 = 0x0;
    *(uint8_t*)0x7fff001fe756 = 0x0;
    *(uint8_t*)0x7fff001fe755 = 0x7f;
    *(uint8_t*)0x7fff001fe754 = 0xff;
    *(uint8_t*)0x7fff001fe753 = 0x0;
    *(uint8_t*)0x7fff001fe752 = 0x1f;
    *(uint8_t*)0x7fff001fe751 = 0xee;
    *(uint64_t*)0x7fff001fe750 = v2673;

    // 0x142b0702f: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v5171;

    // 0x142b0704e: cmp sil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07067: cmp r12b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07078: cmp r11b, bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b0707e: cmp al, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07097: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v5526;

    // 0x142b070d4: mov qword ptr [rbp - 0x660], rsi
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint64_t*)0x7fff001fe7d0 = v5615;

    // 0x142b070fe: mov byte ptr [rbp - 0x43], r9b
    *(uint8_t*)0x7fff001feded = 0x0;

    // 0x142b07115: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0712a: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v5728;

    // 0x142b07159: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07166: cmp cl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07176: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v5858;

    // 0x142b071da: mov dword ptr [rbp - 0x220], eax
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x142b071e5: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v5939;

    // 0x142b071f1: cmp sil, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b071fb: mov qword ptr [rbp - 0x2a8], rdi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v6017;

    // 0x142b07202: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0721d: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6071;

    // 0x142b07259: mov dword ptr [rbp - 0x228], r11d
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x142b07267: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0727b: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07287: cmp r12b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b0729c: cmp r12b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b072b6: mov qword ptr [rbp - 0x628], rax
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint64_t*)0x7fff001fe808 = v6313;

    // 0x142b072ee: mov qword ptr [rbp - 0x658], rsi
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint64_t*)0x7fff001fe7d8 = v6375;

    // 0x142b07316: mov byte ptr [rbp - 0x42], r11b
    *(uint8_t*)0x7fff001fedee = 0x0;

    // 0x142b0731d: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v6146;

    // 0x142b07333: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07348: mov qword ptr [rbp - 0x250], r11
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v6497;

    // 0x142b07377: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07384: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07394: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v6627;

    // 0x142b07421: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07427: mov qword ptr [rbp - 0x5b8], rdx
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint64_t*)0x7fff001fe878 = v6802;

    // 0x142b07433: mov dword ptr [rbp - 0x36c], ecx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x1;
    *(uint32_t*)0x7fff001feac4 = 0x1;

    // 0x142b07446: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6720;

    // 0x142b07478: mov qword ptr [rbp - 0x2c0], r8
    *(uint8_t*)0x7fff001feb77 = 0xef;
    *(uint8_t*)0x7fff001feb76 = 0xee;
    *(uint8_t*)0x7fff001feb75 = 0xca;
    *(uint8_t*)0x7fff001feb74 = 0x67;
    *(uint8_t*)0x7fff001feb73 = 0xcd;
    *(uint8_t*)0x7fff001feb72 = 0xb7;
    *(uint8_t*)0x7fff001feb71 = 0xaa;
    *(uint64_t*)0x7fff001feb70 = v6776;

    // 0x142b0748d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07493: mov qword ptr [rbp - 0x5b0], rdx
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint64_t*)0x7fff001fe880 = v6939;

    // 0x142b0749f: mov dword ptr [rbp - 0x368], ecx
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint8_t*)0x7fff001feac8 = 0x1;
    *(uint32_t*)0x7fff001feac8 = 0x1;

    // 0x142b074e0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b074e6: mov qword ptr [rbp - 0x5a8], rcx
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x0;
    *(uint8_t*)0x7fff001fe88b = 0x0;
    *(uint8_t*)0x7fff001fe88a = 0x0;
    *(uint8_t*)0x7fff001fe889 = 0x0;
    *(uint64_t*)0x7fff001fe888 = v7038;

    // 0x142b074f5: mov dword ptr [rbp - 0x364], eax
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x1;
    *(uint32_t*)0x7fff001feacc = 0x1;

    // 0x142b07543: cmp dil, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b0754d: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07588: cmp bl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07592: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0759b: cmp r11b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b075b0: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b075f4: mov qword ptr [rbp - 0x618], rax
    *(uint8_t*)0x7fff001fe81f = 0x0;
    *(uint8_t*)0x7fff001fe81e = 0x0;
    *(uint8_t*)0x7fff001fe81d = 0x0;
    *(uint8_t*)0x7fff001fe81c = 0x0;
    *(uint8_t*)0x7fff001fe81b = 0x0;
    *(uint8_t*)0x7fff001fe81a = 0x0;
    *(uint8_t*)0x7fff001fe819 = 0x0;
    *(uint64_t*)0x7fff001fe818 = v7460;

    // 0x142b07604: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7086;

    // 0x142b0760e: cmp dil, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07617: mov dword ptr [rbp - 0x38c], ebx
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint32_t*)0x7fff001feaa4 = 0x0;

    // 0x142b0761d: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07624: mov qword ptr [rbp - 0x468], r11
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v7541;

    // 0x142b07645: mov qword ptr [rbp - 0x6b8], rcx
    *(uint8_t*)0x7fff001fe77f = 0x0;
    *(uint8_t*)0x7fff001fe77e = 0x0;
    *(uint8_t*)0x7fff001fe77d = 0x0;
    *(uint8_t*)0x7fff001fe77c = 0x0;
    *(uint8_t*)0x7fff001fe77b = 0x0;
    *(uint8_t*)0x7fff001fe77a = 0x0;
    *(uint8_t*)0x7fff001fe779 = 0x0;
    *(uint64_t*)0x7fff001fe778 = v7599;

    // 0x142b07658: mov dword ptr [rbp - 0x344], r12d
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint32_t*)0x7fff001feaec = 0x0;

    // 0x142b0767d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07692: cmp sil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b076a3: cmp r8b, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b076b5: cmp dil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b076e2: mov dword ptr [rbp - 0x388], esi
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint8_t*)0x7fff001feaa8 = 0x0;
    *(uint32_t*)0x7fff001feaa8 = 0x0;

    // 0x142b076eb: mov dword ptr [rbp - 0x340], esi
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint8_t*)0x7fff001feaf0 = 0x0;
    *(uint32_t*)0x7fff001feaf0 = 0x0;

    // 0x142b0770d: mov dword ptr [rbp - 0x348], esi
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint8_t*)0x7fff001feae8 = 0x0;
    *(uint32_t*)0x7fff001feae8 = 0x0;

    // 0x142b0772d: mov byte ptr [rbp - 0x3f], r8b
    *(uint8_t*)0x7fff001fedf1 = 0x0;

    // 0x142b07744: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07759: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7997;

    // 0x142b07782: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0778f: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0779f: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x142b077c8: mov qword ptr [rbp - 0x600], rdx
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint64_t*)0x7fff001fe830 = v8185;

    // 0x142b077ee: cmp sil, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b077f8: mov byte ptr [rbp - 0x3b], dil
    *(uint8_t*)0x7fff001fedf5 = 0x0;

    // 0x142b077fc: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07811: mov qword ptr [rbp - 0x410], r12
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v8315;

    // 0x142b07844: cmp r11b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07854: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07860: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07875: cmp r11b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07893: mov dword ptr [rbp - 0x17c], eax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x142b078bd: mov qword ptr [rbp - 0x610], rax
    *(uint8_t*)0x7fff001fe827 = 0x0;
    *(uint8_t*)0x7fff001fe826 = 0x0;
    *(uint8_t*)0x7fff001fe825 = 0x0;
    *(uint8_t*)0x7fff001fe824 = 0x0;
    *(uint8_t*)0x7fff001fe823 = 0x0;
    *(uint8_t*)0x7fff001fe822 = 0x0;
    *(uint8_t*)0x7fff001fe821 = 0x0;
    *(uint64_t*)0x7fff001fe820 = v8593;

    // 0x142b078d8: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x142b078f3: mov qword ptr [rbp - 0x200], rax
    *(uint64_t*)0x7fff001fec30 = v8668;

    // 0x142b07906: mov byte ptr [rbp - 0x3c], cl
    *(uint8_t*)0x7fff001fedf4 = 0x0;

    // 0x142b07909: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07913: cmp dil, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07927: mov qword ptr [rbp - 0x420], rbx
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v8756;

    // 0x142b07961: mov qword ptr [rbp - 0x208], rbx
    *(uint64_t*)0x7fff001fec28 = v8829;

    // 0x142b0797c: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07985: cmp r11b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0798f: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b079a0: cmp r11b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b079ba: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v8994;

    // 0x142b079f8: mov qword ptr [rbp - 0x648], rsi
    *(uint8_t*)0x7fff001fe7ef = 0x0;
    *(uint8_t*)0x7fff001fe7ee = 0x0;
    *(uint8_t*)0x7fff001fe7ed = 0x0;
    *(uint8_t*)0x7fff001fe7ec = 0x0;
    *(uint8_t*)0x7fff001fe7eb = 0x0;
    *(uint8_t*)0x7fff001fe7ea = 0x0;
    *(uint8_t*)0x7fff001fe7e9 = 0x0;
    *(uint64_t*)0x7fff001fe7e8 = v9066;

    // 0x142b07a20: mov byte ptr [rbp - 0x40], bl
    *(uint8_t*)0x7fff001fedf0 = 0x0;

    // 0x142b07a36: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07a47: mov qword ptr [rbp - 0x450], r11
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v9179;

    // 0x142b07a76: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07a83: cmp cl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07a93: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v9307;

    // 0x142b07ac1: mov qword ptr [rbp - 0x5e8], rdx
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint64_t*)0x7fff001fe848 = v9353;

    // 0x142b07ae9: mov byte ptr [rbp - 0x44], bl
    *(uint8_t*)0x7fff001fedec = 0x0;

    // 0x142b07aff: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07b10: mov qword ptr [rbp - 0x460], r11
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v9468;

    // 0x142b07b3e: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07b4b: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07b5b: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v9596;

    // 0x142b07b9f: mov qword ptr [rbp - 0x620], rcx
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint64_t*)0x7fff001fe810 = v9664;

    // 0x142b07bd4: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v9738;

    // 0x142b07bf4: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v9791;

    // 0x142b07c01: mov byte ptr [rbp - 0x3e], bl
    *(uint8_t*)0x7fff001fedf2 = 0x0;

    // 0x142b07c04: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07c0d: cmp dl, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07c22: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v9862;

    // 0x142b07c68: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v9946;

    // 0x142b07c6f: cmp cl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07c8b: cmp r13b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07c99: cmp dl, sil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07ca2: cmp al, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07cc3: mov qword ptr [rbp - 0x428], rax
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v10108;

    // 0x142b07d47: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07d4e: mov qword ptr [rbp - 0x598], rsi
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x0;
    *(uint8_t*)0x7fff001fe89c = 0x0;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x0;
    *(uint8_t*)0x7fff001fe899 = 0x0;
    *(uint64_t*)0x7fff001fe898 = v10277;

    // 0x142b07d58: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10290;

    // 0x142b07d69: mov qword ptr [rbp - 0x560], r11
    *(uint8_t*)0x7fff001fe8d7 = 0x0;
    *(uint8_t*)0x7fff001fe8d6 = 0x0;
    *(uint8_t*)0x7fff001fe8d5 = 0x0;
    *(uint8_t*)0x7fff001fe8d4 = 0x0;
    *(uint8_t*)0x7fff001fe8d3 = 0x0;
    *(uint8_t*)0x7fff001fe8d2 = 0x0;
    *(uint8_t*)0x7fff001fe8d1 = 0x0;
    *(uint64_t*)0x7fff001fe8d0 = v10148;

    // 0x142b07d95: mov qword ptr [rbp - 0x268], rbx
    *(uint8_t*)0x7fff001febcf = 0x3a;
    *(uint8_t*)0x7fff001febce = 0x14;
    *(uint8_t*)0x7fff001febcd = 0x98;
    *(uint8_t*)0x7fff001febcc = 0x94;
    *(uint8_t*)0x7fff001febcb = 0x17;
    *(uint8_t*)0x7fff001febca = 0x70;
    *(uint8_t*)0x7fff001febc9 = 0x5c;
    *(uint64_t*)0x7fff001febc8 = v10242;

    // 0x142b07daa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07db0: mov qword ptr [rbp - 0x588], rdx
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint64_t*)0x7fff001fe8a8 = v10407;

    // 0x142b07dba: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x1;
    *(uint32_t*)0x7fff001fecc0 = 0x1;

    // 0x142b07dfd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07e03: mov qword ptr [rbp - 0x580], rdx
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint64_t*)0x7fff001fe8b0 = v10511;

    // 0x142b07e0d: mov dword ptr [rbp - 0x16c], ecx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint32_t*)0x7fff001fecc4 = 0x1;

    // 0x142b07e2b: mov dword ptr [rbp - 0x34c], edx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint32_t*)0x7fff001feae4 = 0x0;

    // 0x142b07e4b: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07e60: mov qword ptr [rbp - 0x638], r11
    *(uint8_t*)0x7fff001fe7ff = 0x0;
    *(uint8_t*)0x7fff001fe7fe = 0x0;
    *(uint8_t*)0x7fff001fe7fd = 0x0;
    *(uint8_t*)0x7fff001fe7fc = 0x0;
    *(uint8_t*)0x7fff001fe7fb = 0xe1;
    *(uint8_t*)0x7fff001fe7fa = 0x52;
    *(uint8_t*)0x7fff001fe7f9 = 0x0;
    *(uint64_t*)0x7fff001fe7f8 = v10635;

    // 0x142b07e7d: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07e8a: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07e98: mov byte ptr [rbp - 0x30], dl
    *(uint8_t*)0x7fff001fee00 = 0x0;

    // 0x142b07ecd: mov qword ptr [rbp - 0x678], rax
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x0;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x0;
    *(uint8_t*)0x7fff001fe7b9 = 0x0;
    *(uint64_t*)0x7fff001fe7b8 = v10834;

    // 0x142b07ef6: mov dword ptr [rbp - 0x330], edi
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint8_t*)0x7fff001feb00 = 0x0;
    *(uint32_t*)0x7fff001feb00 = 0x0;

    // 0x142b07efc: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07f05: cmp sil, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07f1a: mov qword ptr [rbp - 0x5e0], rax
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint64_t*)0x7fff001fe850 = v10946;

    // 0x142b07f4b: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07f69: cmp bl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07f73: cmp sil, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b07f79: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b07f97: mov dword ptr [rbp - 0x32c], eax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint32_t*)0x7fff001feb04 = 0x0;

    // 0x142b07fc0: mov dword ptr [rbp - 0x33c], esi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint32_t*)0x7fff001feaf4 = 0x0;

    // 0x142b07fea: mov byte ptr [rbp - 0x38], bl
    *(uint8_t*)0x7fff001fedf8 = 0x0;

    // 0x142b07fed: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b07ff3: cmp dl, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08009: mov qword ptr [rbp - 0x3f8], r8
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v11352;

    // 0x142b0803a: cmp bl, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0804c: cmp sil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0805a: cmp bl, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b0806d: cmp dil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08088: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x142b080b2: mov dword ptr [rbp - 0x334], edi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint32_t*)0x7fff001feafc = 0x0;

    // 0x142b080e8: mov byte ptr [rbp - 0x37], bl
    *(uint8_t*)0x7fff001fedf9 = 0x0;

    // 0x142b080eb: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b080f0: cmp sil, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08104: mov qword ptr [rbp - 0x3e8], r11
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v11766;

    // 0x142b08131: cmp dil, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08146: cmp al, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08151: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0815e: cmp r11b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0817c: mov dword ptr [rbp - 0x174], edx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x142b081ad: mov qword ptr [rbp - 0x5f8], rsi
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint64_t*)0x7fff001fe838 = v12003;

    // 0x142b081d9: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b081e3: mov byte ptr [rbp - 0x39], dl
    *(uint8_t*)0x7fff001fedf7 = 0x0;

    // 0x142b081e6: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08201: mov qword ptr [rbp - 0x400], rdi
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v12166;

    // 0x142b08231: cmp al, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08244: cmp al, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0824f: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08258: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08274: mov qword ptr [rbp - 0x3f0], rcx
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v12361;

    // 0x142b082cf: mov byte ptr [rbp - 0x24], dil
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x142b082e6: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b082f7: mov qword ptr [rbp - 0x5d8], r8
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint64_t*)0x7fff001fe858 = v12535;

    // 0x142b08324: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08334: cmp cl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08343: mov qword ptr [rbp - 0x5d0], rax
    *(uint8_t*)0x7fff001fe867 = 0x0;
    *(uint8_t*)0x7fff001fe866 = 0x0;
    *(uint8_t*)0x7fff001fe865 = 0x0;
    *(uint8_t*)0x7fff001fe864 = 0x0;
    *(uint8_t*)0x7fff001fe863 = 0x0;
    *(uint8_t*)0x7fff001fe862 = 0x0;
    *(uint8_t*)0x7fff001fe861 = 0x0;
    *(uint64_t*)0x7fff001fe860 = v12665;

    // 0x142b08378: mov qword ptr [rbp - 0x608], rdx
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint64_t*)0x7fff001fe828 = v12722;

    // 0x142b083ad: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b083b8: mov byte ptr [rbp - 0x3a], bl
    *(uint8_t*)0x7fff001fedf6 = 0x0;

    // 0x142b083bb: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b083d5: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v12867;

    // 0x142b08406: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08420: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0842e: cmp bl, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08434: cmp sil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08452: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v13060;

    // 0x142b08483: mov qword ptr [rbp - 0x630], rdx
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint64_t*)0x7fff001fe800 = v13119;

    // 0x142b084ac: mov byte ptr [rbp - 0x3d], sil
    *(uint8_t*)0x7fff001fedf3 = 0x0;

    // 0x142b084ba: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b084d3: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v13227;

    // 0x142b084ff: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0850b: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0851b: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v13346;

    // 0x142b085a2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b085a8: mov qword ptr [rbp - 0x558], rdx
    *(uint8_t*)0x7fff001fe8df = 0x0;
    *(uint8_t*)0x7fff001fe8de = 0x0;
    *(uint8_t*)0x7fff001fe8dd = 0x0;
    *(uint8_t*)0x7fff001fe8dc = 0x0;
    *(uint8_t*)0x7fff001fe8db = 0x0;
    *(uint8_t*)0x7fff001fe8da = 0x0;
    *(uint8_t*)0x7fff001fe8d9 = 0x0;
    *(uint64_t*)0x7fff001fe8d8 = v13517;

    // 0x142b085b4: mov dword ptr [rbp - 0x358], ecx
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint8_t*)0x7fff001fead8 = 0x1;
    *(uint32_t*)0x7fff001fead8 = 0x1;

    // 0x142b085c4: mov qword ptr [rbp - 0x528], r11
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint64_t*)0x7fff001fe908 = v13386;

    // 0x142b085ed: mov qword ptr [rbp - 0x520], r10
    *(uint8_t*)0x7fff001fe917 = 0xbb;
    *(uint8_t*)0x7fff001fe916 = 0xf3;
    *(uint8_t*)0x7fff001fe915 = 0xbd;
    *(uint8_t*)0x7fff001fe914 = 0x4f;
    *(uint8_t*)0x7fff001fe913 = 0x2d;
    *(uint8_t*)0x7fff001fe912 = 0x1a;
    *(uint8_t*)0x7fff001fe911 = 0xb8;
    *(uint64_t*)0x7fff001fe910 = v13471;

    // 0x142b08605: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0860b: mov qword ptr [rbp - 0x550], rdx
    *(uint8_t*)0x7fff001fe8e7 = 0x0;
    *(uint8_t*)0x7fff001fe8e6 = 0x0;
    *(uint8_t*)0x7fff001fe8e5 = 0x0;
    *(uint8_t*)0x7fff001fe8e4 = 0x0;
    *(uint8_t*)0x7fff001fe8e3 = 0x0;
    *(uint8_t*)0x7fff001fe8e2 = 0x0;
    *(uint8_t*)0x7fff001fe8e1 = 0x0;
    *(uint64_t*)0x7fff001fe8e0 = v13645;

    // 0x142b08617: mov dword ptr [rbp - 0x354], ecx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x1;
    *(uint32_t*)0x7fff001feadc = 0x1;

    // 0x142b08658: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0865e: mov qword ptr [rbp - 0x548], rcx
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x0;
    *(uint8_t*)0x7fff001fe8eb = 0x0;
    *(uint8_t*)0x7fff001fe8ea = 0x0;
    *(uint8_t*)0x7fff001fe8e9 = 0x0;
    *(uint64_t*)0x7fff001fe8e8 = v13744;

    // 0x142b0866d: mov dword ptr [rbp - 0x350], ecx
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint8_t*)0x7fff001feae0 = 0x1;
    *(uint32_t*)0x7fff001feae0 = 0x1;

    // 0x142b086af: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v13826;

    // 0x142b086c7: mov qword ptr [rbp - 0x690], rdx
    *(uint8_t*)0x7fff001fe7a7 = 0x0;
    *(uint8_t*)0x7fff001fe7a6 = 0x0;
    *(uint8_t*)0x7fff001fe7a5 = 0x0;
    *(uint8_t*)0x7fff001fe7a4 = 0x0;
    *(uint8_t*)0x7fff001fe7a3 = 0x0;
    *(uint8_t*)0x7fff001fe7a2 = 0x0;
    *(uint8_t*)0x7fff001fe7a1 = 0x0;
    *(uint64_t*)0x7fff001fe7a0 = v13855;

    // 0x142b086d5: mov dword ptr [rbp - 0x328], edx
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint8_t*)0x7fff001feb08 = 0x0;
    *(uint32_t*)0x7fff001feb08 = 0x0;

    // 0x142b086e4: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13898;

    // 0x142b086ff: mov qword ptr [rbp - 0x680], rdx
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint64_t*)0x7fff001fe7b0 = v13941;

    // 0x142b08719: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v13984;

    // 0x142b08741: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v14041;

    // 0x142b08759: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v14077;

    // 0x142b0877a: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v14109;

    // 0x142b087c2: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14207;

    // 0x142b08822: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14291;

    // 0x142b0885f: mov qword ptr [rbp - 0x670], r8
    *(uint8_t*)0x7fff001fe7c7 = 0x6e;
    *(uint8_t*)0x7fff001fe7c6 = 0xd4;
    *(uint8_t*)0x7fff001fe7c5 = 0x94;
    *(uint8_t*)0x7fff001fe7c4 = 0xc7;
    *(uint8_t*)0x7fff001fe7c3 = 0x9f;
    *(uint8_t*)0x7fff001fe7c2 = 0xf0;
    *(uint8_t*)0x7fff001fe7c1 = 0x3e;
    *(uint64_t*)0x7fff001fe7c0 = v14355;

    // 0x142b088a7: mov qword ptr [rbp - 0x6b0], r10
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x7f;
    *(uint8_t*)0x7fff001fe784 = 0xff;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x1f;
    *(uint8_t*)0x7fff001fe781 = 0xf0;
    *(uint64_t*)0x7fff001fe780 = v14434;

    // 0x142b08901: mov qword ptr [rbp - 0x6a8], rcx
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x1;
    *(uint8_t*)0x7fff001fe78b = 0x40;
    *(uint8_t*)0x7fff001fe78a = 0x1;
    *(uint8_t*)0x7fff001fe789 = 0xab;
    *(uint64_t*)0x7fff001fe788 = v14524;

    // 0x142b08912: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x37;
    *(uint8_t*)0x7fff001fec8e = 0x8c;
    *(uint8_t*)0x7fff001fec8d = 0xe5;
    *(uint8_t*)0x7fff001fec8c = 0x69;
    *(uint8_t*)0x7fff001fec8b = 0x3f;
    *(uint8_t*)0x7fff001fec8a = 0x74;
    *(uint8_t*)0x7fff001fec89 = 0x68;
    *(uint64_t*)0x7fff001fec88 = v14550;

    // 0x142b0892b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v14582;

    // 0x142b0893f: mov dword ptr [rbp - 0x324], edx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint32_t*)0x7fff001feb0c = 0x0;

    // 0x142b0894e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14634;

    // 0x142b0896d: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14681;

    // 0x142b089a0: mov qword ptr [rbp - 0x5a0], rax
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint64_t*)0x7fff001fe890 = v14745;

    // 0x142b089b6: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v14776;

    // 0x142b089c1: mov qword ptr [rbp - 0x6a0], r14
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint64_t*)0x7fff001fe790 = v14791;

    // 0x142b089cf: mov qword ptr [rbp - 0x568], rax
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v14808;

    // 0x142b089dd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v14828;

    // 0x142b089f3: mov qword ptr [rbp - 0x688], rax
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x0;
    *(uint64_t*)0x7fff001fe7a8 = v14850;

    // 0x142b089fd: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x11;
    *(uint8_t*)0x7fff001fec76 = 0x79;
    *(uint8_t*)0x7fff001fec75 = 0xcd;
    *(uint8_t*)0x7fff001fec74 = 0x57;
    *(uint8_t*)0x7fff001fec73 = 0x99;
    *(uint8_t*)0x7fff001fec72 = 0x56;
    *(uint8_t*)0x7fff001fec71 = 0x4f;
    *(uint64_t*)0x7fff001fec70 = v14868;

    // 0x142b08a13: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x8d;
    *(uint8_t*)0x7fff001fecaa = 0x6a;
    *(uint8_t*)0x7fff001feca9 = 0x47;
    *(uint8_t*)0x7fff001feca8 = 0xa5;
    *(uint32_t*)0x7fff001feca8 = 0x8d6a47a5;

    // 0x142b08a38: mov byte ptr [rbp - 0x35], bl
    *(uint8_t*)0x7fff001fedfb = 0x0;

    // 0x142b08a3b: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08a44: cmp cl, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08a58: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15010;

    // 0x142b08a9d: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08aa5: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08aad: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08ac4: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08ae1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15234;

    // 0x142b08b13: mov qword ptr [rbp - 0x570], rdx
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v15296;

    // 0x142b08b44: mov byte ptr [rbp - 0x32], bl
    *(uint8_t*)0x7fff001fedfe = 0x0;

    // 0x142b08b47: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08b4c: cmp cl, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08b65: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v15430;

    // 0x142b08ba8: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08bb0: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08bb8: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08bc8: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08be2: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v15648;

    // 0x142b08c1a: mov qword ptr [rbp - 0x578], rdx
    *(uint8_t*)0x7fff001fe8bf = 0x0;
    *(uint8_t*)0x7fff001fe8be = 0x0;
    *(uint8_t*)0x7fff001fe8bd = 0x0;
    *(uint8_t*)0x7fff001fe8bc = 0x0;
    *(uint8_t*)0x7fff001fe8bb = 0x0;
    *(uint8_t*)0x7fff001fe8ba = 0x0;
    *(uint8_t*)0x7fff001fe8b9 = 0x0;
    *(uint64_t*)0x7fff001fe8b8 = v15720;

    // 0x142b08c41: mov byte ptr [rbp - 0x33], cl
    *(uint8_t*)0x7fff001fedfd = 0x0;

    // 0x142b08c55: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08c67: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15831;

    // 0x142b08c95: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08ca5: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08cb4: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v15961;

    // 0x142b08ce9: mov qword ptr [rbp - 0x590], rcx
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x0;
    *(uint64_t*)0x7fff001fe8a0 = v16023;

    // 0x142b08d1d: cmp sil, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08d28: mov byte ptr [rbp - 0x34], bl
    *(uint8_t*)0x7fff001fedfc = 0x0;

    // 0x142b08d2b: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08d3f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16157;

    // 0x142b08d81: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08d89: cmp r8b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08d91: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08da5: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08dbe: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v16375;

    // 0x142b08de9: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16404;

    // 0x142b08e38: mov qword ptr [rbp - 0x288], r8
    *(uint8_t*)0x7fff001febaf = 0xf0;
    *(uint8_t*)0x7fff001febae = 0xe6;
    *(uint8_t*)0x7fff001febad = 0x30;
    *(uint8_t*)0x7fff001febac = 0x5f;
    *(uint64_t*)0x7fff001feba8 = v16520;

    // 0x142b08e42: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x44;
    *(uint8_t*)0x7fff001fec7e = 0x28;
    *(uint8_t*)0x7fff001fec7d = 0x99;
    *(uint8_t*)0x7fff001fec7c = 0x87;
    *(uint8_t*)0x7fff001fec7b = 0x94;
    *(uint8_t*)0x7fff001fec7a = 0x9b;
    *(uint8_t*)0x7fff001fec79 = 0x41;
    *(uint64_t*)0x7fff001fec78 = v16535;

    // 0x142b08e75: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v14938;

    // 0x142b08e82: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142b08e8b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16593;

    // 0x142b08e92: cmp dl, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08e9b: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08ed6: cmp sil, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08eef: cmp sil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08efd: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08f04: cmp r13b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08f52: mov qword ptr [rbp - 0x5f0], rdx
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint64_t*)0x7fff001fe840 = v16975;

    // 0x142b08f71: mov dword ptr [rbp - 0x128], edi
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x142b08f7d: mov dword ptr [rbp - 0x360], ecx
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint8_t*)0x7fff001fead0 = 0x0;
    *(uint32_t*)0x7fff001fead0 = 0x0;

    // 0x142b08f83: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08f89: cmp sil, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b08f9d: mov qword ptr [rbp - 0x668], rdi
    *(uint8_t*)0x7fff001fe7cf = 0x0;
    *(uint8_t*)0x7fff001fe7ce = 0x0;
    *(uint8_t*)0x7fff001fe7cd = 0x0;
    *(uint8_t*)0x7fff001fe7cc = 0x0;
    *(uint8_t*)0x7fff001fe7cb = 0x0;
    *(uint8_t*)0x7fff001fe7ca = 0x0;
    *(uint8_t*)0x7fff001fe7c9 = 0x0;
    *(uint64_t*)0x7fff001fe7c8 = v17095;

    // 0x142b08fd2: cmp r8b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b08fe1: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b08fec: cmp r8b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09000: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09019: mov dword ptr [rbp - 0x35c], eax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint32_t*)0x7fff001fead4 = 0x0;

    // 0x142b0905a: mov dword ptr [rbp - 0x31c], eax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint32_t*)0x7fff001feb14 = 0x0;

    // 0x142b0906b: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17423;

    // 0x142b09086: cmp dil, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09090: mov byte ptr [rbp - 0x2c], dl
    *(uint8_t*)0x7fff001fee04 = 0x0;

    // 0x142b09093: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b090a7: mov qword ptr [rbp - 0x3d0], rdx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v17530;

    // 0x142b090da: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b090ef: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b090fc: cmp bl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09105: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0911e: mov dword ptr [rbp - 0x168], esi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x142b09158: mov dword ptr [rbp - 0x320], edi
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint8_t*)0x7fff001feb10 = 0x0;
    *(uint32_t*)0x7fff001feb10 = 0x0;

    // 0x142b09178: mov byte ptr [rbp - 0x31], r8b
    *(uint8_t*)0x7fff001fedff = 0x0;

    // 0x142b0918f: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b091a1: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v17911;

    // 0x142b091ca: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b091d7: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b091e7: mov dword ptr [rbp - 0x1d8], eax
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x142b0921a: mov qword ptr [rbp - 0x530], rax
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint64_t*)0x7fff001fe900 = v18101;

    // 0x142b0923e: mov qword ptr [rbp - 0x310], rcx
    *(uint64_t*)0x7fff001feb20 = v18159;

    // 0x142b0925e: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v18205;

    // 0x142b09269: cmp sil, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09274: mov byte ptr [rbp - 0x2d], bl
    *(uint8_t*)0x7fff001fee03 = 0x0;

    // 0x142b09277: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0928b: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18284;

    // 0x142b092cd: mov qword ptr [rbp - 0x298], r10
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v18366;

    // 0x142b092d4: cmp r12b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b092e3: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b092ee: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09305: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09325: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v18528;

    // 0x142b09357: mov qword ptr [rbp - 0x540], rdx
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint64_t*)0x7fff001fe8f0 = v18590;

    // 0x142b0938e: mov byte ptr [rbp - 0x2f], bl
    *(uint8_t*)0x7fff001fee01 = 0x0;

    // 0x142b09391: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09399: cmp cl, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b093ad: mov qword ptr [rbp - 0x3e0], r15
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v18728;

    // 0x142b093e5: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b093f8: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09403: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09416: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0942f: mov qword ptr [rbp - 0x3d8], rdx
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v18948;

    // 0x142b09470: mov qword ptr [rbp - 0x508], rdi
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint64_t*)0x7fff001fe928 = v19026;

    // 0x142b09497: mov byte ptr [rbp - 0x28], cl
    *(uint8_t*)0x7fff001fee08 = 0x0;

    // 0x142b094ad: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b094c2: mov qword ptr [rbp - 0x3c0], rdi
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v19139;

    // 0x142b094f0: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b094ff: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0950e: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v19271;

    // 0x142b09549: mov qword ptr [rbp - 0x510], rdx
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint64_t*)0x7fff001fe920 = v19337;

    // 0x142b0957d: mov byte ptr [rbp - 0x36], bl
    *(uint8_t*)0x7fff001fedfa = 0x0;

    // 0x142b09580: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09588: cmp cl, r13b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b0959c: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19473;

    // 0x142b095d2: cmp r9b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b095e1: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b095ec: cmp r9b, r13b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09600: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09619: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v19689;

    // 0x142b09644: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v19718;

    // 0x142b0968c: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0xe2;
    *(uint8_t*)0x7fff001febb6 = 0x32;
    *(uint8_t*)0x7fff001febb5 = 0x19;
    *(uint8_t*)0x7fff001febb4 = 0x6f;
    *(uint64_t*)0x7fff001febb0 = v19823;

    // 0x142b096a6: mov qword ptr [rbp - 0x290], r10
    *(uint8_t*)0x7fff001feba7 = 0x59;
    *(uint8_t*)0x7fff001feba6 = 0xf6;
    *(uint8_t*)0x7fff001feba5 = 0x64;
    *(uint8_t*)0x7fff001feba4 = 0x25;
    *(uint8_t*)0x7fff001feba3 = 0x80;
    *(uint8_t*)0x7fff001feba2 = 0x79;
    *(uint8_t*)0x7fff001feba1 = 0xab;
    *(uint64_t*)0x7fff001feba0 = v19858;

    // 0x142b096e4: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09707: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09714: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0972c: mov qword ptr [rbp - 0x3b0], rdx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v20103;

    // 0x142b09778: mov dword ptr [rbp - 0x318], esi
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint8_t*)0x7fff001feb18 = 0x0;
    *(uint32_t*)0x7fff001feb18 = 0x0;

    // 0x142b0977e: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09788: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b0979c: mov qword ptr [rbp - 0x500], r15
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x0;
    *(uint8_t*)0x7fff001fe934 = 0x0;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x0;
    *(uint8_t*)0x7fff001fe931 = 0x0;
    *(uint64_t*)0x7fff001fe930 = v20269;

    // 0x142b097cd: cmp al, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b097eb: cmp r9b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b097f9: cmp bl, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b097ff: cmp r12b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b0981b: mov dword ptr [rbp - 0x314], esi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint32_t*)0x7fff001feb1c = 0x0;

    // 0x142b09849: mov qword ptr [rbp - 0x4f0], rsi
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0x0;
    *(uint8_t*)0x7fff001fe942 = 0x0;
    *(uint8_t*)0x7fff001fe941 = 0x0;
    *(uint64_t*)0x7fff001fe940 = v20555;

    // 0x142b0986a: mov byte ptr [rbp - 0x26], r9b
    *(uint8_t*)0x7fff001fee0a = 0x0;

    // 0x142b09880: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09892: mov qword ptr [rbp - 0x3a8], r9
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v20668;

    // 0x142b098ba: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b098cb: cmp dl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b098db: mov dword ptr [rbp - 0x164], edx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint32_t*)0x7fff001feccc = 0x0;

    // 0x142b09902: mov qword ptr [rbp - 0x518], rdi
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v20846;

    // 0x142b09920: mov byte ptr [rbp - 0x29], dil
    *(uint8_t*)0x7fff001fee07 = 0x0;

    // 0x142b0992f: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09945: mov qword ptr [rbp - 0x3c8], r9
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v20952;

    // 0x142b09967: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09974: cmp r15b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09989: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x142b099c7: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b099d1: mov qword ptr [rbp - 0x4e0], rdi
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x0;
    *(uint8_t*)0x7fff001fe954 = 0x0;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x0;
    *(uint8_t*)0x7fff001fe951 = 0x0;
    *(uint64_t*)0x7fff001fe950 = v21190;

    // 0x142b099d8: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b099ed: mov qword ptr [rbp - 0x4d8], r10
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v21244;

    // 0x142b09a2c: cmp bl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09a35: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09a3f: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09a50: cmp dil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09a6b: mov qword ptr [rbp - 0x4d0], rsi
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v21458;

    // 0x142b09aa9: mov qword ptr [rbp - 0x4e8], rdi
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v21532;

    // 0x142b09ad3: mov byte ptr [rbp - 0x25], r9b
    *(uint8_t*)0x7fff001fee0b = 0x0;

    // 0x142b09aea: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09aff: mov qword ptr [rbp - 0x3a0], r9
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v21645;

    // 0x142b09b2e: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09b3b: cmp cl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09b4b: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v21775;

    // 0x142b09b83: mov qword ptr [rbp - 0x538], rdi
    *(uint8_t*)0x7fff001fe8ff = 0x0;
    *(uint8_t*)0x7fff001fe8fe = 0x0;
    *(uint8_t*)0x7fff001fe8fd = 0x0;
    *(uint8_t*)0x7fff001fe8fc = 0x0;
    *(uint8_t*)0x7fff001fe8fb = 0x0;
    *(uint8_t*)0x7fff001fe8fa = 0x0;
    *(uint8_t*)0x7fff001fe8f9 = 0x0;
    *(uint64_t*)0x7fff001fe8f8 = v21836;

    // 0x142b09baa: mov byte ptr [rbp - 0x2e], dil
    *(uint8_t*)0x7fff001fee02 = 0x0;

    // 0x142b09bb9: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09bd2: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21942;

    // 0x142b09bfc: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09c09: cmp r10b, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09c1e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v22059;

    // 0x142b09c53: mov qword ptr [rbp - 0x4f8], rcx
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x0;
    *(uint8_t*)0x7fff001fe93c = 0x0;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x0;
    *(uint8_t*)0x7fff001fe939 = 0x0;
    *(uint64_t*)0x7fff001fe938 = v22121;

    // 0x142b09c86: cmp sil, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09c90: mov byte ptr [rbp - 0x27], dil
    *(uint8_t*)0x7fff001fee09 = 0x0;

    // 0x142b09c94: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09ca9: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22253;

    // 0x142b09cdc: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09cec: cmp bl, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09cf8: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x142b09d0a: cmp dil, 3
    *(bytes<0>*)<sym> = 0x4;

    // 0x142b09d24: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v22467;

    // 0x142b09e13: mov qword ptr [rbp - 0x310], r12
    *(uint8_t*)0x7fff001feb27 = 0xaa;
    *(uint8_t*)0x7fff001feb26 = 0xc0;
    *(uint8_t*)0x7fff001feb25 = 0xc7;
    *(uint8_t*)0x7fff001feb24 = 0xad;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0xfc;
    *(uint8_t*)0x7fff001feb21 = 0x42;
    *(uint64_t*)0x7fff001feb20 = v22724;

    // 0x142b09e35: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x42;
    *(uint8_t*)0x7fff001fee2e = 0xe9;
    *(uint8_t*)0x7fff001fee2d = 0x9e;
    *(uint8_t*)0x7fff001fee2c = 0x61;
    *(uint8_t*)0x7fff001fee2b = 0xf5;
    *(uint8_t*)0x7fff001fee2a = 0xe3;
    *(uint8_t*)0x7fff001fee29 = 0xbc;
    *(uint64_t*)0x7fff001fee28 = v22767;

    // 0x142b09e46: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe30421a17ccfddd1;

    // 0x142b09e8d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb555925e868a5c93;

    // 0x142b09ed5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe652673fc2ae73f9;

    // 0x142b09ef0: mov byte ptr [rbp - 0x2b], r9b
    *(uint8_t*)0x7fff001fee05 = 0x1;

    // 0x142b09f2a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09f6d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b09fb0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a001: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a044: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a051: sete byte ptr [rbp - 0x80]
    *(uint8_t*)0x7fff001fedb0 = 0x1;

    // 0x142b0a084: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a09f: mov byte ptr [rbp - 0x2a], r13b
    *(uint8_t*)0x7fff001fee06 = 0x1;

    // 0x142b0a0d9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a0e0: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23492;

    // 0x142b0a120: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a127: mov dword ptr [rbp - 0x288], r10d
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x1;

    // 0x142b0a169: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a16f: mov dword ptr [rbp - 0x1a0], ecx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x142b0a1b1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b0a1b8: mov dword ptr [rbp - 0x280], r9d
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x1;
```
