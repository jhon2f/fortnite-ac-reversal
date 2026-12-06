# Devirtualized pseudocode — chain driver_1403d4ddb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d4ddb` |
| seed | `0x121fc96c962e36ed` |
| insns_emulated | `4000` |
| expected_insns | `625` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3279b9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 605 |
| raw mem_writes | 7501 |
| stmts after lifting | 8106 |
| constant-only writes before fold | 7578 |
| constant-only writes after fold  | 7578 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 7058 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3279bb
```

## CSE common sub-expressions

```
    t1 = (v3509 ^ v3507)
    t2 = (v3513 * v3507)
    t3 = (v3524 >> 0x3c)
    t4 = (v3533 >> 0x20)
    t5 = (v3535 >> (zext<64>(extract<7:0>(v3526)) & 0x3f))
    t6 = (v3542 ^ v3520)
    t7 = (v3557 * v3507)
    t8 = (v3570 ^ v3568)
    t9 = (v3572 * v3568)
   t10 = (v3583 >> 0x3c)
   t11 = (v3592 >> 0x20)
   t12 = (v3594 >> (zext<64>(extract<7:0>(v3585)) & 0x3f))
   t13 = (v3601 ^ v3579)
   t14 = (v3608 * v3568)
   t15 = (v3564 ^ v3615)
   t16 = (v3626 ^ v3619)
   t17 = (v3648 ^ v3646)
   t18 = (v3661 * v3646)
   t19 = (v3672 >> 0x3c)
   t20 = (v3681 >> 0x20)
   t21 = (v3683 >> (zext<64>(extract<7:0>(v3674)) & 0x3f))
   t22 = (v3690 ^ v3668)
   t23 = (v3697 * v3646)
   t24 = (v3704 ^ v3615)
   t25 = (v3717 ^ v3715)
   t26 = (v3719 * v3715)
   t27 = (v3730 >> 0x3c)
   t28 = (v3739 >> 0x20)
   t29 = (v3741 >> (zext<64>(extract<7:0>(v3732)) & 0x3f))
   t30 = (v3755 ^ v3708)
   t31 = (v3748 ^ v3726)
   t32 = (v3775 * v3715)
   t33 = (v3782 ^ v3615)
   t34 = (v3793 ^ v3786)
   t35 = concat(0x0, ((v3807 == 1) ? 0x1 : 0x0))
   t36 = (v4161 | v3628)
   t37 = (v4215 + v4205)
   t38 = (v3802 | v4163)
   t39 = concat(0x0, ((v4285 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, (((v4285 == 0) ? 0x1 : 0x0) | 0x1))
   t41 = concat(0x0, ((((v4285 == 0) ? 0x1 : 0x0) | 0x1) & 0x5d))
   t42 = zext<?>(v4304)
   t43 = (v4325 * v4307)
   t44 = (v4331 + v4327)
   t45 = (v4333 * v2053)
   t46 = (v4658 * v4656)
   t47 = (v4399 + v4660)
   t48 = concat(0x0, ((v4854 == 1) ? 0x1 : 0x0))
   t49 = (v4889 ^ v4887)
   t50 = (v4891 * v4887)
   t51 = (v4902 >> 0x3c)
   t52 = (v4911 >> 0x20)
   t53 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
   t54 = (v4920 ^ v4898)
   t55 = (v4927 * v4887)
   t56 = (v4934 ^ v3615)
   t57 = (v4963 + v4955)
   t58 = (v4205 + v5161)
   t59 = (v5309 * v5311)
   t60 = (v5317 + v5313)
   t61 = (v5319 * v5161)
   t62 = (v5491 * v5493)
   t63 = (v5501 * v5493)
   t64 = (v5508 * v5311)
   t65 = (v5512 + v5495)
   t66 = (v5495 + v5553)
   t67 = (v5350 - v5553)
   t68 = (v5551 - v5553)
   t69 = (v4938 - v4691)
   t70 = (v5636 + v5628)
   t71 = extract<63:56>(v2048)
   t72 = extract<55:48>(v2048)
   t73 = extract<47:40>(v2048)
   t74 = extract<39:32>(v2048)
   t75 = extract<31:24>(v2048)
   t76 = extract<23:16>(v2048)
   t77 = extract<15:8>(v2048)
   t78 = extract<63:56>(v2050)
   t79 = extract<55:48>(v2050)
   t80 = extract<47:40>(v2050)
   t81 = extract<39:32>(v2050)
   t82 = extract<31:24>(v2050)
   t83 = extract<23:16>(v2050)
   t84 = extract<15:8>(v2050)
   t85 = extract<63:56>(v2054)
   t86 = extract<55:48>(v2054)
   t87 = extract<47:40>(v2054)
   t88 = extract<39:32>(v2054)
   t89 = extract<31:24>(v2054)
   t90 = extract<23:16>(v2054)
   t91 = extract<15:8>(v2054)
   t92 = extract<63:56>(v2058)
   t93 = extract<55:48>(v2058)
   t94 = extract<47:40>(v2058)
   t95 = extract<39:32>(v2058)
   t96 = extract<31:24>(v2058)
   t97 = extract<23:16>(v2058)
   t98 = extract<15:8>(v2058)
   t99 = extract<63:56>(v2056)
  t100 = extract<55:48>(v2056)
  t101 = extract<47:40>(v2056)
  t102 = extract<39:32>(v2056)
  t103 = extract<31:24>(v2056)
  t104 = extract<23:16>(v2056)
  t105 = extract<15:8>(v2056)
  t106 = extract<63:56>(v2051)
  t107 = extract<55:48>(v2051)
  t108 = extract<47:40>(v2051)
  t109 = extract<39:32>(v2051)
  t110 = extract<31:24>(v2051)
  t111 = extract<23:16>(v2051)
  t112 = extract<15:8>(v2051)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2055)
  t121 = extract<55:48>(v2055)
  t122 = extract<47:40>(v2055)
  t123 = extract<39:32>(v2055)
  t124 = extract<31:24>(v2055)
  t125 = extract<23:16>(v2055)
  t126 = extract<15:8>(v2055)
  t127 = extract<63:56>(v2057)
  t128 = extract<55:48>(v2057)
  t129 = extract<47:40>(v2057)
  t130 = extract<39:32>(v2057)
  t131 = extract<31:24>(v2057)
  t132 = extract<23:16>(v2057)
  t133 = extract<15:8>(v2057)
  t134 = extract<63:56>(v2403)
  t135 = extract<55:48>(v2403)
  t136 = extract<47:40>(v2403)
  t137 = extract<39:32>(v2403)
  t138 = extract<31:24>(v2403)
  t139 = extract<23:16>(v2403)
  t140 = extract<15:8>(v2403)
  t141 = extract<63:56>(v2059)
  t142 = extract<55:48>(v2059)
  t143 = extract<47:40>(v2059)
  t144 = extract<39:32>(v2059)
  t145 = extract<31:24>(v2059)
  t146 = extract<23:16>(v2059)
  t147 = extract<15:8>(v2059)
  t148 = extract<63:56>(v2049)
  t149 = extract<55:48>(v2049)
  t150 = extract<47:40>(v2049)
  t151 = extract<39:32>(v2049)
  t152 = extract<31:24>(v2049)
  t153 = extract<23:16>(v2049)
  t154 = extract<15:8>(v2049)
  t155 = extract<63:56>(v3628)
  t156 = extract<55:48>(v3628)
  t157 = extract<47:40>(v3628)
  t158 = extract<39:32>(v3628)
  t159 = extract<31:24>(v3628)
  t160 = extract<23:16>(v3628)
  t161 = extract<15:8>(v3628)
  t162 = extract<63:56>(v3511)
  t163 = extract<55:48>(v3511)
  t164 = extract<47:40>(v3511)
  t165 = extract<39:32>(v3511)
  t166 = extract<31:24>(v3511)
  t167 = extract<23:16>(v3511)
  t168 = extract<15:8>(v3511)
  t169 = extract<63:56>(v3757)
  t170 = extract<55:48>(v3757)
  t171 = extract<47:40>(v3757)
  t172 = extract<39:32>(v3757)
  t173 = extract<31:24>(v3757)
  t174 = extract<23:16>(v3757)
  t175 = extract<15:8>(v3757)
  t176 = extract<63:56>(v4163)
  t177 = extract<55:48>(v4163)
  t178 = extract<47:40>(v4163)
  t179 = extract<39:32>(v4163)
  t180 = extract<31:24>(v4163)
  t181 = extract<23:16>(v4163)
  t182 = extract<15:8>(v4163)
  t183 = ((((v4285 == 0) ? 0x1 : 0x0) | 0x1) & 0x5d)
  t184 = zext<?>(v4303)
  t185 = extract<63:56>(v4307)
  t186 = extract<55:48>(v4307)
  t187 = extract<47:40>(v4307)
  t188 = extract<39:32>(v4307)
  t189 = extract<31:24>(v4304)
  t190 = extract<23:16>(v4304)
  t191 = extract<15:8>(v4304)
  t192 = extract<63:56>(v4343)
  t193 = extract<55:48>(v4343)
  t194 = extract<47:40>(v4343)
  t195 = extract<39:32>(v4343)
  t196 = extract<31:24>(v4343)
  t197 = extract<23:16>(v4343)
  t198 = extract<15:8>(v4343)
  t199 = extract<63:56>(v4373)
  t200 = extract<55:48>(v4373)
  t201 = extract<47:40>(v4373)
  t202 = extract<39:32>(v4373)
  t203 = extract<31:24>(v4373)
  t204 = extract<23:16>(v4373)
  t205 = extract<15:8>(v4373)
  t206 = extract<63:56>(v4386)
  t207 = extract<55:48>(v4386)
  t208 = extract<47:40>(v4386)
  t209 = extract<39:32>(v4386)
  t210 = extract<31:24>(v4386)
  t211 = extract<23:16>(v4386)
  t212 = extract<15:8>(v4386)
  t213 = extract<63:56>(v4664)
  t214 = extract<55:48>(v4664)
  t215 = extract<47:40>(v4664)
  t216 = extract<39:32>(v4664)
  t217 = extract<31:24>(v4664)
  t218 = extract<23:16>(v4664)
  t219 = extract<15:8>(v4664)
  t220 = extract<63:56>(v5327)
  t221 = extract<55:48>(v5327)
  t222 = extract<47:40>(v5327)
  t223 = extract<39:32>(v5327)
  t224 = extract<31:24>(v5327)
  t225 = extract<23:16>(v5327)
  t226 = extract<15:8>(v5327)
  t227 = extract<63:56>(v5478)
  t228 = extract<55:48>(v5478)
  t229 = extract<47:40>(v5478)
  t230 = extract<39:32>(v5478)
  t231 = extract<31:24>(v5478)
  t232 = extract<23:16>(v5478)
  t233 = extract<15:8>(v5478)
  t234 = extract<63:56>(v5516)
  t235 = extract<55:48>(v5516)
  t236 = extract<47:40>(v5516)
  t237 = extract<39:32>(v5516)
  t238 = extract<31:24>(v5516)
  t239 = extract<23:16>(v5516)
  t240 = extract<15:8>(v5516)
  t241 = extract<63:56>(v5609)
  t242 = extract<55:48>(v5609)
  t243 = extract<47:40>(v5609)
  t244 = extract<39:32>(v5609)
  t245 = extract<31:24>(v5609)
  t246 = extract<23:16>(v5609)
  t247 = extract<15:8>(v5609)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009c058: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142249de3: mov rbp, rsp
    rbp = v2770;

    // 0x142249ded: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142249df5: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x142249e37: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142249e70: imul rdx, rsi
    rdx = v2825;

    // 0x142249ebd: sub rdx, rsi
    rdx = v2992;

    // 0x142249ed4: add r13, rsi
    r13 = v3022;

    // 0x142249ed7: add r13, r8
    r13 = v3030;

    // 0x142249edf: mov rax, r9
    rax = v2852;

    // 0x142249ee2: mov rbx, r9
    rbx = v2852;

    // 0x142249eef: mov r14, r9
    r14 = v2852;

    // 0x142249f00: mov r9, r10
    r9 = v3079;

    // 0x142249f07: add r9, rdx
    r9 = v3059;

    // 0x142249f11: mov r11, r8
    r11 = v3100;

    // 0x142249f18: add r11, r9
    r11 = v3092;

    // 0x142249f28: add r15, r15
    r15 = v3123;

    // 0x142249f35: add rcx, r11
    rcx = v3138;

    // 0x142249f38: mov rsi, rcx
    rsi = v3140;

    // 0x142249f3b: sub rcx, r15
    rcx = v3140;

    // 0x142249f55: mov rbx, rax
    rbx = v3048;

    // 0x142249f6c: mov rbx, r9
    rbx = v3092;

    // 0x142249f8f: mov r15, r9
    r15 = v3236;

    // 0x142249fc7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142249ff4: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x14224a02a: sub rcx, rsi
    rcx = v3473;

    // 0x14224a03a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14224a042: lea rdx, [r15 + rsi]
    rdx = v3405;

    // 0x14224a054: mov r9, rcx
    r9 = v3499;

    // 0x14224a057: mov r10, rcx
    r10 = v3499;

    // 0x14224a05a: xor r9, r8
    r9 = t1;

    // 0x14224a05d: imul r9, r8
    r9 = t2;

    // 0x14224a061: mov rcx, r9
    rcx = v3520;

    // 0x14224a064: shr rcx, 0x3c
    rcx = t3;

    // 0x14224a068: mov rsi, r9
    rsi = v3520;

    // 0x14224a06b: shr rsi, 0x20
    rsi = t4;

    // 0x14224a06f: shr rsi, cl
    rsi = t5;

    // 0x14224a072: add rbx, rdx
    rbx = v3501;

    // 0x14224a075: xor rsi, r9
    rsi = t6;

    // 0x14224a078: imul rsi, r8
    rsi = t7;

    // 0x14224a086: mov r8, r10
    r8 = v3511;

    // 0x14224a089: xor r8, rdx
    r8 = t8;

    // 0x14224a08c: imul r8, rdx
    r8 = t9;

    // 0x14224a090: mov rcx, r8
    rcx = v3579;

    // 0x14224a093: shr rcx, 0x3c
    rcx = t10;

    // 0x14224a097: mov r11, r8
    r11 = v3579;

    // 0x14224a09a: shr r11, 0x20
    r11 = t11;

    // 0x14224a09e: shr r11, cl
    r11 = t12;

    // 0x14224a0a1: xor r11, r8
    r11 = t13;

    // 0x14224a0a4: imul r11, rdx
    r11 = t14;

    // 0x14224a0a8: xor rsi, r11
    rsi = t15;

    // 0x14224a0b5: xor rcx, rsi
    rcx = t16;

    // 0x14224a0c6: mov r9, r10
    r9 = v3511;

    // 0x14224a0d0: xor r9, r8
    r9 = t17;

    // 0x14224a0d3: imul r9, r8
    r9 = t18;

    // 0x14224a0d7: mov rcx, r9
    rcx = v3668;

    // 0x14224a0da: shr rcx, 0x3c
    rcx = t19;

    // 0x14224a0de: mov rsi, r9
    rsi = v3668;

    // 0x14224a0e1: shr rsi, 0x20
    rsi = t20;

    // 0x14224a0e5: shr rsi, cl
    rsi = t21;

    // 0x14224a0e8: xor rsi, r9
    rsi = t22;

    // 0x14224a0eb: imul rsi, r8
    rsi = t23;

    // 0x14224a0ef: xor rsi, r11
    rsi = t24;

    // 0x14224a0fc: mov r9, r10
    r9 = v3511;

    // 0x14224a0ff: xor r9, r8
    r9 = t25;

    // 0x14224a102: imul r9, r8
    r9 = t26;

    // 0x14224a106: mov rcx, r9
    rcx = v3726;

    // 0x14224a109: shr rcx, 0x3c
    rcx = t27;

    // 0x14224a10d: mov r10, r9
    r10 = v3726;

    // 0x14224a110: shr r10, 0x20
    r10 = t28;

    // 0x14224a114: shr r10, cl
    r10 = t29;

    // 0x14224a121: xor rcx, rsi
    rcx = t30;

    // 0x14224a128: xor r10, r9
    r10 = t31;

    // 0x14224a12b: imul r10, r8
    r10 = t32;

    // 0x14224a12f: xor r10, r11
    r10 = t33;

    // 0x14224a13e: xor r14, r10
    r14 = t34;

    // 0x14224a141: sete cl
    rcx = t35;

    // 0x14224a152: mov r9, rax
    r9 = v3048;

    // 0x14224a155: xor r9, r8
    r9 = v3822;

    // 0x14224a15c: mov rcx, r9
    rcx = v3833;

    // 0x14224a163: mov rsi, r9
    rsi = v3833;

    // 0x14224a17b: mov r12, rax
    r12 = v3048;

    // 0x14224a17e: xor r12, r10
    r12 = v3862;

    // 0x14224a185: mov rcx, r12
    rcx = v3884;

    // 0x14224a18c: mov r15, r12
    r15 = v3884;

    // 0x14224a1c2: mov r9, rax
    r9 = v3048;

    // 0x14224a1c5: xor r9, rsi
    r9 = v3951;

    // 0x14224a1cc: mov rcx, r9
    rcx = v3973;

    // 0x14224a1d3: mov r10, r9
    r10 = v3973;

    // 0x14224a1fb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x14224a213: mov r9, rax
    r9 = v3048;

    // 0x14224a216: xor r9, r8
    r9 = v4060;

    // 0x14224a21d: mov rcx, r9
    rcx = v4071;

    // 0x14224a224: mov r12, r9
    r12 = v4071;

    // 0x14224a22b: shr r12, cl
    r12 = v4086;

    // 0x14224a256: mov rcx, rax
    rcx = v4141;

    // 0x14224a25d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3757;

    // 0x14224a261: or rdi, qword ptr [rbp - 0x18]
    rdi = t36;

    // 0x14224a273: mov rsi, rdx
    rsi = v4042;

    // 0x14224a28a: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x14224a28e: mov r15, qword ptr [r9 + 8]
    r15 = v2048;

    // 0x14224a292: add r15, r8
    r15 = t37;

    // 0x14224a29d: mov rdx, rcx
    rdx = v4148;

    // 0x14224a2a0: or rdx, rax
    rdx = v4225;

    // 0x14224a2b8: or r14, rdi
    r14 = t38;

    // 0x14224a2bb: setne cl
    rcx = t39;

    // 0x14224a2be: or cl, sil
    rcx = t40;

    // 0x14224a2c1: and cl, al
    rcx = t41;

    // 0x14224a2c3: movzx eax, cl
    rax = t42;

    // 0x14224a2c6: or rax, rdx
    rax = v4305;

    // 0x14224a2d7: imul rcx, rax
    rcx = t43;

    // 0x14224a2e5: add rax, rcx
    rax = t44;

    // 0x14224a2e8: mov rcx, r9
    rcx = v4213;

    // 0x14224a2eb: imul rax, qword ptr [r9 + 0xf8]
    rax = t45;

    // 0x14224a2fa: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x14224a305: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x14224a310: mov r9, qword ptr [r9 + 0x150]
    r9 = v2403;

    // 0x14224a31b: mov r14, qword ptr [rcx + 0x170]
    r14 = v2049;

    // 0x14224a32c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2913;

    // 0x14224a34c: mov rdx, rax
    rdx = v4371;

    // 0x14224a356: mov rcx, rdx
    rcx = v4431;

    // 0x14224a35d: mov rbx, rdx
    rbx = v4431;

    // 0x14224a371: mov r13, rax
    r13 = v4371;

    // 0x14224a37b: mov rcx, r13
    rcx = v4471;

    // 0x14224a382: mov r10, r13
    r10 = v4471;

    // 0x14224a3a4: mov rdx, rax
    rdx = v4371;

    // 0x14224a3ae: mov rcx, rdx
    rcx = v4533;

    // 0x14224a3b5: mov rsi, rdx
    rsi = v4533;

    // 0x14224a3d3: mov rdx, rax
    rdx = v4371;

    // 0x14224a3dd: mov rcx, rdx
    rcx = v4591;

    // 0x14224a3e4: mov r13, rdx
    r13 = v4591;

    // 0x14224a41c: mov r13, r9
    r13 = v4386;

    // 0x14224a41f: imul r13, rdx
    r13 = t46;

    // 0x14224a423: add r14, r13
    r14 = t47;

    // 0x14224a42a: add r12, r8
    r12 = v4205;

    // 0x14224a456: mov rcx, rax
    rcx = v4733;

    // 0x14224a45d: mov r14, rax
    r14 = v4733;

    // 0x14224a485: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2871;

    // 0x14224a49c: sub rax, rdi
    rax = v4821;

    // 0x14224a4af: sete cl
    rcx = t48;

    // 0x14224a4b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3809;

    // 0x14224a4cb: mov r9, qword ptr [rbp - 0x88]
    r9 = v3511;

    // 0x14224a4d2: xor r9, rdx
    r9 = t49;

    // 0x14224a4d5: imul r9, rdx
    r9 = t50;

    // 0x14224a4d9: mov rcx, r9
    rcx = v4898;

    // 0x14224a4dc: shr rcx, 0x3c
    rcx = t51;

    // 0x14224a4e0: mov r14, r9
    r14 = v4898;

    // 0x14224a4e3: shr r14, 0x20
    r14 = t52;

    // 0x14224a4e7: shr r14, cl
    r14 = t53;

    // 0x14224a4ea: xor r14, r9
    r14 = t54;

    // 0x14224a4ed: imul r14, rdx
    r14 = t55;

    // 0x14224a4f1: xor r14, r11
    r14 = t56;

    // 0x14224a4f4: add rax, rdi
    rax = v4817;

    // 0x14224a4f7: mov rcx, r14
    rcx = v4938;

    // 0x14224a4fa: sub rcx, rax
    rcx = v4953;

    // 0x14224a507: add rdx, rcx
    rdx = t57;

    // 0x14224a518: sub rsi, rax
    rsi = v4977;

    // 0x14224a51b: sub rsi, rdx
    rsi = v4979;

    // 0x14224a528: mov r11, qword ptr [rbp - 0x50]
    r11 = v3048;

    // 0x14224a52c: xor r11, r9
    r11 = v4995;

    // 0x14224a533: mov rcx, r11
    rcx = v5006;

    // 0x14224a53a: mov rdi, r11
    rdi = v5006;

    // 0x14224a54f: mov r11, qword ptr [rbp - 0x18]
    r11 = v4225;

    // 0x14224a557: mov rcx, rdi
    rcx = v5046;

    // 0x14224a55a: sub rcx, rax
    rcx = v5059;

    // 0x14224a55d: sub rcx, rdx
    rcx = v5061;

    // 0x14224a560: sub rcx, rsi
    rcx = v5069;

    // 0x14224a570: add rax, qword ptr [rbp - 0x20]
    rax = v4358;

    // 0x14224a574: add rax, rdx
    rax = v5095;

    // 0x14224a577: add rax, rsi
    rax = v5103;

    // 0x14224a587: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4141;

    // 0x14224a58f: add rcx, r9
    rcx = v5121;

    // 0x14224a592: mov rax, r15
    rax = v4217;

    // 0x14224a599: sub r12, rax
    r12 = v4683;

    // 0x14224a5a1: mov r9, qword ptr [rbp - 0x60]
    r9 = v4373;

    // 0x14224a5a5: add r8, r9
    r8 = t58;

    // 0x14224a5a8: sub r8, rax
    r8 = v5163;

    // 0x14224a5ab: add rax, r12
    rax = v5157;

    // 0x14224a5ae: sub r8, r12
    r8 = v5171;

    // 0x14224a5b1: sub r15, rax
    r15 = v4217;

    // 0x14224a5b4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4185;

    // 0x14224a5b8: add rsi, rax
    rsi = v5203;

    // 0x14224a5bb: mov rax, r15
    rax = v5195;

    // 0x14224a5c3: sub r8, rax
    r8 = v5187;

    // 0x14224a5c6: sub r15, rax
    r15 = v5195;

    // 0x14224a5c9: add rsi, rax
    rsi = v5205;

    // 0x14224a5d0: sub r15, r8
    r15 = v5227;

    // 0x14224a5d3: add rsi, r8
    rsi = v5235;

    // 0x14224a5e7: add rax, r15
    rax = v5265;

    // 0x14224a5ea: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x14224a601: mov r15, qword ptr [rbp - 0x78]
    r15 = v4307;

    // 0x14224a605: imul rax, r15
    rax = t59;

    // 0x14224a613: add rdx, rax
    rdx = t60;

    // 0x14224a616: imul rdx, r9
    rdx = t61;

    // 0x14224a62c: mov r8, qword ptr [rbp - 0x50]
    r8 = v3048;

    // 0x14224a634: add r13, r8
    r13 = v4660;

    // 0x14224a64f: add rdx, rsi
    rdx = v5364;

    // 0x14224a652: mov r9, qword ptr [rbp - 0x10]
    r9 = v4831;

    // 0x14224a65a: or r9, rbx
    r9 = v4799;

    // 0x14224a65d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3405;

    // 0x14224a66e: add r11, r9
    r11 = v5387;

    // 0x14224a671: sub rax, r9
    rax = v5401;

    // 0x14224a674: sub r8, r9
    r8 = v5389;

    // 0x14224a677: mov r9, qword ptr [rbp - 0x28]
    r9 = v4869;

    // 0x14224a67f: add r11, rax
    r11 = v5409;

    // 0x14224a682: sub r8, rax
    r8 = v5425;

    // 0x14224a68d: add r8, r11
    r8 = v5439;

    // 0x14224a698: mov rax, qword ptr [rbp - 0x90]
    rax = v4343;

    // 0x14224a6b1: mov r8, qword ptr [rbp - 0x80]
    r8 = v4386;

    // 0x14224a6b5: imul rax, r8
    rax = t62;

    // 0x14224a6c6: imul r11, r8
    r11 = t63;

    // 0x14224a6ca: imul r11, r15
    r11 = t64;

    // 0x14224a6ce: add r11, rax
    r11 = t65;

    // 0x14224a6e2: or r8, r9
    r8 = v5537;

    // 0x14224a6e5: mov r11, qword ptr [rbp - 0x30]
    r11 = v4664;

    // 0x14224a6e9: imul r8, r11
    r8 = v5551;

    // 0x14224a6ed: add rax, r8
    rax = t66;

    // 0x14224a6f0: sub r13, r8
    r13 = t67;

    // 0x14224a6f3: sub r11, r8
    r11 = t68;

    // 0x14224a6f6: mov r15, qword ptr [rbp - 0x18]
    r15 = v4225;

    // 0x14224a6fe: add rax, r13
    rax = v5557;

    // 0x14224a701: sub r11, r13
    r11 = v5573;

    // 0x14224a704: mov r13, qword ptr [rbp - 0x40]
    r13 = v4141;

    // 0x14224a70c: add r11, rax
    r11 = v5587;

    // 0x14224a717: sub r14, r10
    r14 = t69;

    // 0x14224a724: add rax, r14
    rax = t70;

    // 0x14224a72e: sub rdi, rax
    rdi = v5650;

    // 0x14224a742: add r10, rax
    r10 = v5676;

    // 0x14224a756: add rax, r8
    rax = v5694;

    // 0x14224a76f: sub rsi, rdx
    rsi = v5360;

    // 0x14224a77c: add rdi, rsi
    rdi = v5739;

    // 0x14224a783: sub rsi, rdi
    rsi = v5731;

    // 0x14224a790: add r8, rsi
    r8 = v5761;

    // 0x14224a797: sub rsi, r8
    rsi = v5753;

    // 0x14224a7a4: add r9, rsi
    r9 = v5783;

    // 0x14224a7ab: add rax, qword ptr [rbp - 0xa8]
    rax = v3361;

    // 0x14224a7b2: add rax, rdx
    rax = v5797;

    // 0x14224a7b5: add rax, rdi
    rax = v5805;

    // 0x14224a7b8: add rax, r8
    rax = v5813;

    // 0x14224a7bb: add rax, r9
    rax = v5821;

    // 0x14224a7d5: pop rbp
    rbp = v2057;

    // 0x14038f31e: mov rsp, r12
    rsp = v5285;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5277;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v5327;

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
    rax = v5459;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5478;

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
    rbx = v5516;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5609;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038f32e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t71;
    *(uint8_t*)0x7fff001fee4e = t72;
    *(uint8_t*)0x7fff001fee4d = t73;
    *(uint8_t*)0x7fff001fee4c = t74;
    *(uint8_t*)0x7fff001fee4b = t75;
    *(uint8_t*)0x7fff001fee4a = t76;
    *(uint8_t*)0x7fff001fee49 = t77;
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
    *(uint8_t*)0x7fff001fee77 = t78;
    *(uint8_t*)0x7fff001fee76 = t79;
    *(uint8_t*)0x7fff001fee75 = t80;
    *(uint8_t*)0x7fff001fee74 = t81;
    *(uint8_t*)0x7fff001fee73 = t82;
    *(uint8_t*)0x7fff001fee72 = t83;
    *(uint8_t*)0x7fff001fee71 = t84;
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
    *(uint8_t*)0x7fff001fee97 = t85;
    *(uint8_t*)0x7fff001fee96 = t86;
    *(uint8_t*)0x7fff001fee95 = t87;
    *(uint8_t*)0x7fff001fee94 = t88;
    *(uint8_t*)0x7fff001fee93 = t89;
    *(uint8_t*)0x7fff001fee92 = t90;
    *(uint8_t*)0x7fff001fee91 = t91;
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
    *(uint8_t*)0x7fff001feecf = t92;
    *(uint8_t*)0x7fff001feece = t93;
    *(uint8_t*)0x7fff001feecd = t94;
    *(uint8_t*)0x7fff001feecc = t95;
    *(uint8_t*)0x7fff001feecb = t96;
    *(uint8_t*)0x7fff001feeca = t97;
    *(uint8_t*)0x7fff001feec9 = t98;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t99;
    *(uint8_t*)0x7fff001fee26 = t100;
    *(uint8_t*)0x7fff001fee25 = t101;
    *(uint8_t*)0x7fff001fee24 = t102;
    *(uint8_t*)0x7fff001fee23 = t103;
    *(uint8_t*)0x7fff001fee22 = t104;
    *(uint8_t*)0x7fff001fee21 = t105;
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
    *(uint8_t*)0x7fff001fef2f = t106;
    *(uint8_t*)0x7fff001fef2e = t107;
    *(uint8_t*)0x7fff001fef2d = t108;
    *(uint8_t*)0x7fff001fef2c = t109;
    *(uint8_t*)0x7fff001fef2b = t110;
    *(uint8_t*)0x7fff001fef2a = t111;
    *(uint8_t*)0x7fff001fef29 = t112;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t113;
    *(uint8_t*)0x7fff001fef3e = t114;
    *(uint8_t*)0x7fff001fef3d = t115;
    *(uint8_t*)0x7fff001fef3c = t116;
    *(uint8_t*)0x7fff001fef3b = t117;
    *(uint8_t*)0x7fff001fef3a = t118;
    *(uint8_t*)0x7fff001fef39 = t119;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t120;
    *(uint8_t*)0x7fff001fef46 = t121;
    *(uint8_t*)0x7fff001fef45 = t122;
    *(uint8_t*)0x7fff001fef44 = t123;
    *(uint8_t*)0x7fff001fef43 = t124;
    *(uint8_t*)0x7fff001fef42 = t125;
    *(uint8_t*)0x7fff001fef41 = t126;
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
    *(uint8_t*)0x7fff001fef67 = t127;
    *(uint8_t*)0x7fff001fef66 = t128;
    *(uint8_t*)0x7fff001fef65 = t129;
    *(uint8_t*)0x7fff001fef64 = t130;
    *(uint8_t*)0x7fff001fef63 = t131;
    *(uint8_t*)0x7fff001fef62 = t132;
    *(uint8_t*)0x7fff001fef61 = t133;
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
    *(uint8_t*)0x7fff001fef97 = t134;
    *(uint8_t*)0x7fff001fef96 = t135;
    *(uint8_t*)0x7fff001fef95 = t136;
    *(uint8_t*)0x7fff001fef94 = t137;
    *(uint8_t*)0x7fff001fef93 = t138;
    *(uint8_t*)0x7fff001fef92 = t139;
    *(uint8_t*)0x7fff001fef91 = t140;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t141;
    *(uint8_t*)0x7fff001fef9e = t142;
    *(uint8_t*)0x7fff001fef9d = t143;
    *(uint8_t*)0x7fff001fef9c = t144;
    *(uint8_t*)0x7fff001fef9b = t145;
    *(uint8_t*)0x7fff001fef9a = t146;
    *(uint8_t*)0x7fff001fef99 = t147;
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
    *(uint8_t*)0x7fff001fefb7 = t148;
    *(uint8_t*)0x7fff001fefb6 = t149;
    *(uint8_t*)0x7fff001fefb5 = t150;
    *(uint8_t*)0x7fff001fefb4 = t151;
    *(uint8_t*)0x7fff001fefb3 = t152;
    *(uint8_t*)0x7fff001fefb2 = t153;
    *(uint8_t*)0x7fff001fefb1 = t154;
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

    // 0x1403d4df2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009c069: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009c07a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142249de2: push rbp
    *(uint8_t*)0x7fff001fee37 = t127;
    *(uint8_t*)0x7fff001fee36 = t128;
    *(uint8_t*)0x7fff001fee35 = t129;
    *(uint8_t*)0x7fff001fee34 = t130;
    *(uint8_t*)0x7fff001fee33 = t131;
    *(uint8_t*)0x7fff001fee32 = t132;
    *(uint8_t*)0x7fff001fee31 = t133;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142249e30: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x812e913bda12d43e;

    // 0x142249e4c: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe92be53f06c1bdf8;

    // 0x142249e53: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2871;

    // 0x142249e61: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe92be53f06c1bdf7;

    // 0x142249e77: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2913;

    // 0x142249e95: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x142249f99: cmp rdx, rbx
    *(bytes<0>*)<sym> = v3059;

    // 0x142249fa0: cmp r9, rbx
    *(bytes<0>*)<sym> = v3236;

    // 0x142249fbe: cmp rsi, r11
    *(bytes<0>*)<sym> = v3252;

    // 0x142249fcf: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3361;

    // 0x142249fd6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142249ffe: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0xeb;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x40;
    *(uint8_t*)0x7fff001fed94 = 0x64;
    *(uint8_t*)0x7fff001fed93 = 0x2f;
    *(uint8_t*)0x7fff001fed92 = 0x32;
    *(uint8_t*)0x7fff001fed91 = 0x5f;
    *(uint64_t*)0x7fff001fed90 = v3405;

    // 0x14224a0b8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t155;
    *(uint8_t*)0x7fff001fee1e = t156;
    *(uint8_t*)0x7fff001fee1d = t157;
    *(uint8_t*)0x7fff001fee1c = t158;
    *(uint8_t*)0x7fff001fee1b = t159;
    *(uint8_t*)0x7fff001fee1a = t160;
    *(uint8_t*)0x7fff001fee19 = t161;
    *(uint64_t*)0x7fff001fee18 = v3628;

    // 0x14224a0c9: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t162;
    *(uint8_t*)0x7fff001fedae = t163;
    *(uint8_t*)0x7fff001fedad = t164;
    *(uint8_t*)0x7fff001fedac = t165;
    *(uint8_t*)0x7fff001fedab = t166;
    *(uint8_t*)0x7fff001fedaa = t167;
    *(uint8_t*)0x7fff001feda9 = t168;
    *(uint64_t*)0x7fff001feda8 = v3511;

    // 0x14224a124: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t169;
    *(uint8_t*)0x7fff001fedfe = t170;
    *(uint8_t*)0x7fff001fedfd = t171;
    *(uint8_t*)0x7fff001fedfc = t172;
    *(uint8_t*)0x7fff001fedfb = t173;
    *(uint8_t*)0x7fff001fedfa = t174;
    *(uint8_t*)0x7fff001fedf9 = t175;
    *(uint64_t*)0x7fff001fedf8 = v3757;

    // 0x14224a144: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3809;

    // 0x14224a177: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x14224a1be: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3048;

    // 0x14224a1e7: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x82;
    *(uint8_t*)0x7fff001fedce = 0x28;
    *(uint8_t*)0x7fff001fedcd = 0x1c;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0x32;
    *(uint8_t*)0x7fff001fedca = 0x3a;
    *(uint8_t*)0x7fff001fedc9 = 0x80;
    *(uint64_t*)0x7fff001fedc8 = v3931;

    // 0x14224a245: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6084a454e3c1bd0a;

    // 0x14224a259: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4141;

    // 0x14224a265: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t176;
    *(uint8_t*)0x7fff001fedfe = t177;
    *(uint8_t*)0x7fff001fedfd = t178;
    *(uint8_t*)0x7fff001fedfc = t179;
    *(uint8_t*)0x7fff001fedfb = t180;
    *(uint8_t*)0x7fff001fedfa = t181;
    *(uint8_t*)0x7fff001fedf9 = t182;
    *(uint64_t*)0x7fff001fedf8 = v4163;

    // 0x14224a279: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x61;
    *(uint8_t*)0x7fff001fedc6 = 0xba;
    *(uint8_t*)0x7fff001fedc5 = 0x2f;
    *(uint8_t*)0x7fff001fedc4 = 0x4f;
    *(uint8_t*)0x7fff001fedc3 = 0xb5;
    *(uint8_t*)0x7fff001fedc2 = 0x58;
    *(uint8_t*)0x7fff001fedc1 = 0x9e;
    *(uint64_t*)0x7fff001fedc0 = v4185;

    // 0x14224a299: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4225;

    // 0x14224a2a3: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4240;

    // 0x14224a2b5: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x5d;

    // 0x14224a2c3: movzx eax, cl
    *(bytes<0>*)<sym> = t183;
    *(bytes<0>*)<sym> = t184;

    // 0x14224a2c9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t185;
    *(uint8_t*)0x7fff001fedbe = t186;
    *(uint8_t*)0x7fff001fedbd = t187;
    *(uint8_t*)0x7fff001fedbc = t188;
    *(uint8_t*)0x7fff001fedbb = t189;
    *(uint8_t*)0x7fff001fedba = t190;
    *(uint8_t*)0x7fff001fedb9 = t191;
    *(uint64_t*)0x7fff001fedb8 = v4307;

    // 0x14224a2f3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t192;
    *(uint8_t*)0x7fff001feda6 = t193;
    *(uint8_t*)0x7fff001feda5 = t194;
    *(uint8_t*)0x7fff001feda4 = t195;
    *(uint8_t*)0x7fff001feda3 = t196;
    *(uint8_t*)0x7fff001feda2 = t197;
    *(uint8_t*)0x7fff001feda1 = t198;
    *(uint64_t*)0x7fff001feda0 = v4343;

    // 0x14224a2fd: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x68;
    *(uint8_t*)0x7fff001fee16 = 0xc5;
    *(uint8_t*)0x7fff001fee15 = 0x25;
    *(uint8_t*)0x7fff001fee14 = 0x75;
    *(uint8_t*)0x7fff001fee13 = 0x73;
    *(uint8_t*)0x7fff001fee12 = 0xab;
    *(uint8_t*)0x7fff001fee11 = 0x8b;
    *(uint64_t*)0x7fff001fee10 = v4358;

    // 0x14224a30c: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t199;
    *(uint8_t*)0x7fff001fedd6 = t200;
    *(uint8_t*)0x7fff001fedd5 = t201;
    *(uint8_t*)0x7fff001fedd4 = t202;
    *(uint8_t*)0x7fff001fedd3 = t203;
    *(uint8_t*)0x7fff001fedd2 = t204;
    *(uint8_t*)0x7fff001fedd1 = t205;
    *(uint64_t*)0x7fff001fedd0 = v4373;

    // 0x14224a317: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t206;
    *(uint8_t*)0x7fff001fedb6 = t207;
    *(uint8_t*)0x7fff001fedb5 = t208;
    *(uint8_t*)0x7fff001fedb4 = t209;
    *(uint8_t*)0x7fff001fedb3 = t210;
    *(uint8_t*)0x7fff001fedb2 = t211;
    *(uint8_t*)0x7fff001fedb1 = t212;
    *(uint64_t*)0x7fff001fedb0 = v4386;

    // 0x14224a33e: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v3549;

    // 0x14224a426: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t213;
    *(uint8_t*)0x7fff001fee06 = t214;
    *(uint8_t*)0x7fff001fee05 = t215;
    *(uint8_t*)0x7fff001fee04 = t216;
    *(uint8_t*)0x7fff001fee03 = t217;
    *(uint8_t*)0x7fff001fee02 = t218;
    *(uint8_t*)0x7fff001fee01 = t219;
    *(uint64_t*)0x7fff001fee00 = v4664;

    // 0x14224a47d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5f31509bd3e7ceec;

    // 0x14224a4a2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4831;

    // 0x14224a4aa: cmp qword ptr [rbp - 0x38], 0
    *(bytes<0>*)<sym> = v4163;

    // 0x14224a4bd: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4869;

    // 0x14224a5ee: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x11;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0xf2;
    *(uint8_t*)0x7fff001fee44 = 0x9a;
    *(uint8_t*)0x7fff001fee43 = 0x97;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xf1;
    *(uint64_t*)0x7fff001fee40 = v5135;

    // 0x14224a5f2: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0xeb;
    *(uint8_t*)0x7fff001fee4e = 0x4b;
    *(uint8_t*)0x7fff001fee4d = 0x40;
    *(uint8_t*)0x7fff001fee4c = 0x64;
    *(uint8_t*)0x7fff001fee4b = 0x2f;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0x5f;
    *(uint64_t*)0x7fff001fee48 = v5277;

    // 0x14224a61a: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
    *(uint64_t*)0x7fff001feec8 = v5327;

    // 0x14224a690: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xeb;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0x40;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0x2f;
    *(uint8_t*)0x7fff001fef32 = 0x32;
    *(uint8_t*)0x7fff001fef31 = 0x5f;
    *(uint64_t*)0x7fff001fef30 = v5459;

    // 0x14224a69f: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t227;
    *(uint8_t*)0x7fff001fef3e = t228;
    *(uint8_t*)0x7fff001fef3d = t229;
    *(uint8_t*)0x7fff001fef3c = t230;
    *(uint8_t*)0x7fff001fef3b = t231;
    *(uint8_t*)0x7fff001fef3a = t232;
    *(uint8_t*)0x7fff001fef39 = t233;
    *(uint64_t*)0x7fff001fef38 = v5478;

    // 0x14224a6d1: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t234;
    *(uint8_t*)0x7fff001fef96 = t235;
    *(uint8_t*)0x7fff001fef95 = t236;
    *(uint8_t*)0x7fff001fef94 = t237;
    *(uint8_t*)0x7fff001fef93 = t238;
    *(uint8_t*)0x7fff001fef92 = t239;
    *(uint8_t*)0x7fff001fef91 = t240;
    *(uint64_t*)0x7fff001fef90 = v5516;

    // 0x14224a70f: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
    *(uint64_t*)0x7fff001fefb0 = v5609;

    // 0x14224a759: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x4c;
    *(uint8_t*)0x7fff001fefde = 0x13;
    *(uint8_t*)0x7fff001fefdd = 0x57;
    *(uint8_t*)0x7fff001fefdc = 0x39;
    *(uint8_t*)0x7fff001fefdb = 0xc4;
    *(uint8_t*)0x7fff001fefda = 0xf3;
    *(uint8_t*)0x7fff001fefd9 = 0x21;
    *(uint64_t*)0x7fff001fefd8 = v5706;

    // 0x14038f321: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x38;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x14038f326;

    // 0x14038f32e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x38;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x14038f332;

    // 0xeb4b40642f3279b9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = 0x3e;
```
