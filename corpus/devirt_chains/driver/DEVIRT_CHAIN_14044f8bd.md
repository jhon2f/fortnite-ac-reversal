# Devirtualized pseudocode — chain driver_14044f8bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044f8bd` |
| seed | `0x2808efbe582c9947` |
| insns_emulated | `4000` |
| expected_insns | `427` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1b6e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 421 |
| raw mem_writes | 7828 |
| stmts after lifting | 8249 |
| constant-only writes before fold | 7738 |
| constant-only writes after fold  | 7738 |
| byte-stores coalesced | 73 |
| stmts killed by DCE | 7286 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff058
   rdx = 0x20006
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1b70
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3029)
    t2 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t3 = (v3314 - v3290)
    t4 = (v3330 + v3322)
    t5 = (v3356 ^ v3352)
    t6 = (v3358 * v3352)
    t7 = (v3369 >> 0x3c)
    t8 = (v3378 >> 0x20)
    t9 = (v3380 >> (zext<64>(extract<7:0>(v3371)) & 0x3f))
   t10 = (v3396 ^ v3394)
   t11 = (v3398 * v3394)
   t12 = (v3409 >> 0x3c)
   t13 = (v3418 >> 0x20)
   t14 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t15 = (v3387 ^ v3365)
   t16 = (v3434 * v3352)
   t17 = (v3427 ^ v3405)
   t18 = (v3445 * v3394)
   t19 = (v3458 ^ v3456)
   t20 = (v3460 * v3456)
   t21 = (v3471 >> 0x3c)
   t22 = (v3480 >> 0x20)
   t23 = (v3482 >> (zext<64>(extract<7:0>(v3473)) & 0x3f))
   t24 = (v3489 ^ v3467)
   t25 = (v3496 * v3456)
   t26 = (v3503 ^ v3441)
   t27 = (v3516 ^ v3514)
   t28 = (v3518 * v3514)
   t29 = (v3529 >> 0x3c)
   t30 = (v3538 >> 0x20)
   t31 = (v3540 >> (zext<64>(extract<7:0>(v3531)) & 0x3f))
   t32 = (v3554 ^ v3507)
   t33 = (v3547 ^ v3525)
   t34 = (v3563 * v3514)
   t35 = (v3570 ^ v3441)
   t36 = (v3581 ^ v3574)
   t37 = (v3452 ^ v3441)
   t38 = (v3608 + v3590)
   t39 = (v3583 | v3556)
   t40 = concat(0x0, ((v3630 == 1) ? 0x1 : 0x0))
   t41 = (v3354 ^ v3634)
   t42 = (v3636 * v3634)
   t43 = (v3647 >> 0x3c)
   t44 = (v3656 >> 0x20)
   t45 = (v3658 >> (zext<64>(extract<7:0>(v3649)) & 0x3f))
   t46 = (v3665 ^ v3643)
   t47 = (v3672 * v3634)
   t48 = (v3679 ^ v3441)
   t49 = concat(0x0, ((v3705 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3749)
   t51 = (v3610 * v3750)
   t52 = (v3917 - v3902)
   t53 = (v4108 - v3902)
   t54 = (v4131 + v4123)
   t55 = (v3902 + v2792)
   t56 = (v4157 + v4149)
   t57 = zext<?>(v4198)
   t58 = zext<?>(v4201)
   t59 = (v4202 + v4202)
   t60 = (v4217 + v4196)
   t61 = (v4227 - v4209)
   t62 = (v4239 & v4237)
   t63 = (v4229 & v4237)
   t64 = (v4255 - v4188)
   t65 = (v4257 + v4265)
   t66 = (v4275 * v4267)
   t67 = (v4281 >> 0x21)
   t68 = (v4196 >> 0x20)
   t69 = zext<?>(v4297)
   t70 = (v4219 >> 0x1)
   t71 = concat(0x0, (((~(v4321) & ~(v4325)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v4329)
   t73 = zext<?>(v4345)
   t74 = zext<?>(v4354)
   t75 = zext<?>(v4363)
   t76 = (v4364 << 0x21)
   t77 = (v4248 - v4188)
   t78 = (v4379 + v4372)
   t79 = (v4387 - v4277)
   t80 = (v4395 + v4265)
   t81 = (v4267 - v4277)
   t82 = (v4277 + v4188)
   t83 = (v4449 + v4441)
   t84 = (v4502 - v4504)
   t85 = (v4514 - v4495)
   t86 = (v4516 + v4524)
   t87 = (v4534 * v3750)
   t88 = (v4542 * v3750)
   t89 = (v4548 * v3750)
   t90 = (v4506 * v4561)
   t91 = (v4568 + v4504)
   t92 = (v4591 * v4561)
   t93 = (v4561 * v2954)
   t94 = (v4641 - v4538)
   t95 = (v4643 - v4495)
   t96 = (v4651 + v4524)
   t97 = (v4536 - v4538)
   t98 = (v4538 + v4495)
   t99 = (v4703 + v4695)
  t100 = (v4738 + v3590)
  t101 = (v4765 + v4550)
  t102 = (v4787 + v4779)
  t103 = (v4544 + v3001)
  t104 = (v4817 + v4171)
  t105 = (v4833 + v4825)
  t106 = extract<63:56>(v2048)
  t107 = extract<55:48>(v2048)
  t108 = extract<47:40>(v2048)
  t109 = extract<39:32>(v2048)
  t110 = extract<31:24>(v2048)
  t111 = extract<23:16>(v2048)
  t112 = extract<15:8>(v2048)
  t113 = extract<63:56>(v2050)
  t114 = extract<55:48>(v2050)
  t115 = extract<47:40>(v2050)
  t116 = extract<39:32>(v2050)
  t117 = extract<31:24>(v2050)
  t118 = extract<23:16>(v2050)
  t119 = extract<15:8>(v2050)
  t120 = extract<63:56>(v2054)
  t121 = extract<55:48>(v2054)
  t122 = extract<47:40>(v2054)
  t123 = extract<39:32>(v2054)
  t124 = extract<31:24>(v2054)
  t125 = extract<23:16>(v2054)
  t126 = extract<15:8>(v2054)
  t127 = extract<63:56>(v2058)
  t128 = extract<55:48>(v2058)
  t129 = extract<47:40>(v2058)
  t130 = extract<39:32>(v2058)
  t131 = extract<31:24>(v2058)
  t132 = extract<23:16>(v2058)
  t133 = extract<15:8>(v2058)
  t134 = extract<63:56>(v2056)
  t135 = extract<55:48>(v2056)
  t136 = extract<47:40>(v2056)
  t137 = extract<39:32>(v2056)
  t138 = extract<31:24>(v2056)
  t139 = extract<23:16>(v2056)
  t140 = extract<15:8>(v2056)
  t141 = extract<63:56>(v2051)
  t142 = extract<55:48>(v2051)
  t143 = extract<47:40>(v2051)
  t144 = extract<39:32>(v2051)
  t145 = extract<31:24>(v2051)
  t146 = extract<23:16>(v2051)
  t147 = extract<15:8>(v2051)
  t148 = extract<63:56>(v2053)
  t149 = extract<55:48>(v2053)
  t150 = extract<47:40>(v2053)
  t151 = extract<39:32>(v2053)
  t152 = extract<31:24>(v2053)
  t153 = extract<23:16>(v2053)
  t154 = extract<15:8>(v2053)
  t155 = extract<63:56>(v2055)
  t156 = extract<55:48>(v2055)
  t157 = extract<47:40>(v2055)
  t158 = extract<39:32>(v2055)
  t159 = extract<31:24>(v2055)
  t160 = extract<23:16>(v2055)
  t161 = extract<15:8>(v2055)
  t162 = extract<63:56>(v2057)
  t163 = extract<55:48>(v2057)
  t164 = extract<47:40>(v2057)
  t165 = extract<39:32>(v2057)
  t166 = extract<31:24>(v2057)
  t167 = extract<23:16>(v2057)
  t168 = extract<15:8>(v2057)
  t169 = extract<63:56>(v2403)
  t170 = extract<55:48>(v2403)
  t171 = extract<47:40>(v2403)
  t172 = extract<39:32>(v2403)
  t173 = extract<31:24>(v2403)
  t174 = extract<23:16>(v2403)
  t175 = extract<15:8>(v2403)
  t176 = extract<63:56>(v2059)
  t177 = extract<55:48>(v2059)
  t178 = extract<47:40>(v2059)
  t179 = extract<39:32>(v2059)
  t180 = extract<31:24>(v2059)
  t181 = extract<23:16>(v2059)
  t182 = extract<15:8>(v2059)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v2805)
  t191 = extract<55:48>(v2805)
  t192 = extract<47:40>(v2805)
  t193 = extract<39:32>(v2805)
  t194 = extract<31:24>(v2805)
  t195 = extract<23:16>(v2805)
  t196 = extract<15:8>(v2805)
  t197 = extract<63:56>(v2935)
  t198 = extract<55:48>(v2935)
  t199 = extract<47:40>(v2935)
  t200 = extract<39:32>(v2935)
  t201 = extract<31:24>(v2935)
  t202 = extract<23:16>(v2935)
  t203 = extract<15:8>(v2935)
  t204 = extract<63:56>(v2954)
  t205 = extract<55:48>(v2954)
  t206 = extract<47:40>(v2954)
  t207 = extract<39:32>(v2954)
  t208 = extract<31:24>(v2954)
  t209 = extract<23:16>(v2954)
  t210 = extract<15:8>(v2954)
  t211 = extract<63:56>(v2973)
  t212 = extract<55:48>(v2973)
  t213 = extract<47:40>(v2973)
  t214 = extract<39:32>(v2973)
  t215 = extract<31:24>(v2973)
  t216 = extract<23:16>(v2973)
  t217 = extract<15:8>(v2973)
  t218 = extract<63:56>(v2988)
  t219 = extract<55:48>(v2988)
  t220 = extract<47:40>(v2988)
  t221 = extract<39:32>(v2988)
  t222 = extract<31:24>(v2988)
  t223 = extract<23:16>(v2988)
  t224 = extract<15:8>(v2988)
  t225 = extract<63:56>(v3016)
  t226 = extract<55:48>(v3016)
  t227 = extract<47:40>(v3016)
  t228 = extract<39:32>(v3016)
  t229 = extract<31:24>(v3016)
  t230 = extract<23:16>(v3016)
  t231 = extract<15:8>(v3016)
  t232 = extract<31:0>(v2057)
  t233 = extract<63:56>(v3032)
  t234 = extract<55:48>(v3032)
  t235 = extract<47:40>(v3032)
  t236 = extract<39:32>(v3032)
  t237 = extract<31:24>(v3032)
  t238 = extract<23:16>(v3032)
  t239 = extract<15:8>(v3032)
  t240 = extract<7:0>(v2057)
  t241 = extract<63:56>(v3590)
  t242 = extract<55:48>(v3590)
  t243 = extract<47:40>(v3590)
  t244 = extract<39:32>(v3590)
  t245 = extract<31:24>(v3590)
  t246 = extract<23:16>(v3590)
  t247 = extract<15:8>(v3590)
  t248 = (v3683 - v3690)
  t249 = (extract<31:0>(v3707) & extract<31:0>(v3632))
  t250 = extract<31:0>(v4196)
  t251 = (v4198 & 0x85ed37c2)
  t252 = (extract<31:0>(v4290) & 0x4eb7021c)
  t253 = (v4248 - v4241)
  t254 = (extract<31:0>(v4327) | v4297)
  t255 = (extract<31:0>(v4305) - 0x42f69be1)
  t256 = (extract<31:0>(v4283) + zext<?>(v4339))
  t257 = (v4345 - v4329)
  t258 = (v4354 + 0x675b810e)
  t259 = extract<63:56>(v4171)
  t260 = extract<55:48>(v4171)
  t261 = extract<47:40>(v4171)
  t262 = extract<39:32>(v4171)
  t263 = extract<31:24>(v4171)
  t264 = extract<23:16>(v4171)
  t265 = extract<15:8>(v4171)
  t266 = extract<63:56>(v4463)
  t267 = extract<55:48>(v4463)
  t268 = extract<47:40>(v4463)
  t269 = extract<39:32>(v4463)
  t270 = extract<31:24>(v4463)
  t271 = extract<23:16>(v4463)
  t272 = extract<15:8>(v4463)
  t273 = extract<63:56>(v4572)
  t274 = extract<55:48>(v4572)
  t275 = extract<47:40>(v4572)
  t276 = extract<39:32>(v4572)
  t277 = extract<31:24>(v4572)
  t278 = extract<23:16>(v4572)
  t279 = extract<15:8>(v4572)
  t280 = extract<63:56>(v4599)
  t281 = extract<55:48>(v4599)
  t282 = extract<47:40>(v4599)
  t283 = extract<39:32>(v4599)
  t284 = extract<31:24>(v4599)
  t285 = extract<23:16>(v4599)
  t286 = extract<15:8>(v4599)
  t287 = extract<63:56>(v4622)
  t288 = extract<55:48>(v4622)
  t289 = extract<47:40>(v4622)
  t290 = extract<39:32>(v4622)
  t291 = extract<31:24>(v4622)
  t292 = extract<23:16>(v4622)
  t293 = extract<15:8>(v4622)
  t294 = extract<63:56>(v4717)
  t295 = extract<55:48>(v4717)
  t296 = extract<47:40>(v4717)
  t297 = extract<39:32>(v4717)
  t298 = extract<31:24>(v4717)
  t299 = extract<23:16>(v4717)
  t300 = extract<15:8>(v4717)
  t301 = extract<63:56>(v4746)
  t302 = extract<55:48>(v4746)
  t303 = extract<47:40>(v4746)
  t304 = extract<39:32>(v4746)
  t305 = extract<31:24>(v4746)
  t306 = extract<23:16>(v4746)
  t307 = extract<15:8>(v4746)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14146338c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413b032a: mov rbp, rsp
    rbp = v2770;

    // 0x1413b0334: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413b033c: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1413b0345: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1413b034d: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1413b037b: mov rcx, r15
    rcx = v2850;

    // 0x1413b0381: mov rsi, rcx
    rsi = v2854;

    // 0x1413b039b: add rdx, rdi
    rdx = v2886;

    // 0x1413b03b8: mov r8, rdi
    r8 = v2913;

    // 0x1413b03c8: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1413b03cd: add rsi, rdi
    rsi = v2933;

    // 0x1413b03d4: add rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1413b03e0: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1413b03ee: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1413b03fa: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1413b0406: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1413b040e: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1413b041a: mov esi, dword ptr [r12 + 0x120]
    rsi = t1;

    // 0x1413b0422: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1413b044d: mov r9, rcx
    r9 = v2854;

    // 0x1413b0467: add rdx, r10
    rdx = v3102;

    // 0x1413b04a0: add rdx, rsi
    rdx = v3169;

    // 0x1413b04e2: add r10, rdx
    r10 = v3238;

    // 0x1413b04f0: mov rdx, rax
    rdx = v2848;

    // 0x1413b04f7: mov rax, qword ptr [r15 + r11]
    rax = t2;

    // 0x1413b0508: mov r14, rbx
    r14 = v2820;

    // 0x1413b0512: sub rcx, rax
    rcx = t3;

    // 0x1413b051f: add r15, rcx
    r15 = t4;

    // 0x1413b0526: add r15, rax
    r15 = v3290;

    // 0x1413b0533: mov r8, qword ptr [rbp - 8]
    r8 = v2988;

    // 0x1413b0537: mov rsi, r8
    rsi = v3354;

    // 0x1413b053a: xor rsi, rdx
    rsi = t5;

    // 0x1413b053d: imul rsi, rdx
    rsi = t6;

    // 0x1413b0541: mov rcx, rsi
    rcx = v3365;

    // 0x1413b0544: shr rcx, 0x3c
    rcx = t7;

    // 0x1413b0548: mov rax, rsi
    rax = v3365;

    // 0x1413b054b: shr rax, 0x20
    rax = t8;

    // 0x1413b054f: shr rax, cl
    rax = t9;

    // 0x1413b055c: mov rbx, r8
    rbx = v3354;

    // 0x1413b055f: xor rbx, r11
    rbx = t10;

    // 0x1413b0562: imul rbx, r11
    rbx = t11;

    // 0x1413b0566: mov rcx, rbx
    rcx = v3405;

    // 0x1413b0569: shr rcx, 0x3c
    rcx = t12;

    // 0x1413b056d: mov rdi, rbx
    rdi = v3405;

    // 0x1413b0570: shr rdi, 0x20
    rdi = t13;

    // 0x1413b0574: shr rdi, cl
    rdi = t14;

    // 0x1413b0577: xor rax, rsi
    rax = t15;

    // 0x1413b057a: imul rax, rdx
    rax = t16;

    // 0x1413b057e: xor rdi, rbx
    rdi = t17;

    // 0x1413b0581: imul rdi, r11
    rdi = t18;

    // 0x1413b058f: mov r11, r8
    r11 = v3354;

    // 0x1413b0592: xor r11, rsi
    r11 = t19;

    // 0x1413b0595: imul r11, rsi
    r11 = t20;

    // 0x1413b0599: mov rcx, r11
    rcx = v3467;

    // 0x1413b059c: shr rcx, 0x3c
    rcx = t21;

    // 0x1413b05a0: mov rdx, r11
    rdx = v3467;

    // 0x1413b05a3: shr rdx, 0x20
    rdx = t22;

    // 0x1413b05a7: shr rdx, cl
    rdx = t23;

    // 0x1413b05aa: xor rdx, r11
    rdx = t24;

    // 0x1413b05ad: imul rdx, rsi
    rdx = t25;

    // 0x1413b05b1: xor rdx, rax
    rdx = t26;

    // 0x1413b05be: mov r11, r8
    r11 = v3354;

    // 0x1413b05c1: xor r11, rsi
    r11 = t27;

    // 0x1413b05c4: imul r11, rsi
    r11 = t28;

    // 0x1413b05c8: mov rcx, r11
    rcx = v3525;

    // 0x1413b05cb: shr rcx, 0x3c
    rcx = t29;

    // 0x1413b05cf: mov rbx, r11
    rbx = v3525;

    // 0x1413b05d2: shr rbx, 0x20
    rbx = t30;

    // 0x1413b05d6: shr rbx, cl
    rbx = t31;

    // 0x1413b05e3: xor rcx, rdx
    rcx = t32;

    // 0x1413b05e6: xor rbx, r11
    rbx = t33;

    // 0x1413b05e9: imul rbx, rsi
    rbx = t34;

    // 0x1413b05ed: xor rbx, rax
    rbx = t35;

    // 0x1413b05fa: xor r11, rbx
    r11 = t36;

    // 0x1413b05fd: xor rdi, rax
    rdi = t37;

    // 0x1413b060e: add rsi, rdi
    rsi = t38;

    // 0x1413b0613: or r11, rcx
    r11 = t39;

    // 0x1413b0616: sete dl
    rdx = t40;

    // 0x1413b0623: xor r8, r11
    r8 = t41;

    // 0x1413b0626: imul r8, r11
    r8 = t42;

    // 0x1413b062a: mov rcx, r8
    rcx = v3643;

    // 0x1413b062d: shr rcx, 0x3c
    rcx = t43;

    // 0x1413b0631: mov rbx, r8
    rbx = v3643;

    // 0x1413b0634: shr rbx, 0x20
    rbx = t44;

    // 0x1413b0638: shr rbx, cl
    rbx = t45;

    // 0x1413b063b: xor rbx, r8
    rbx = t46;

    // 0x1413b063e: imul rbx, r11
    rbx = t47;

    // 0x1413b0642: xor rbx, rax
    rbx = t48;

    // 0x1413b0655: sete r11b
    r11 = t49;

    // 0x1413b0663: mov rbx, r13
    rbx = v3014;

    // 0x1413b0666: xor rbx, r8
    rbx = v3709;

    // 0x1413b066d: mov rcx, rbx
    rcx = v3720;

    // 0x1413b0674: mov rax, rbx
    rax = v3720;

    // 0x1413b067e: and r11d, edx
    r11 = t50;

    // 0x1413b0692: mov rbx, r13
    rbx = v3014;

    // 0x1413b0695: xor rbx, r8
    rbx = v3768;

    // 0x1413b069c: mov rcx, rbx
    rcx = v3779;

    // 0x1413b06a3: mov rdx, rbx
    rdx = v3779;

    // 0x1413b06c1: mov rdi, r13
    rdi = v3014;

    // 0x1413b06c4: xor rdi, r8
    rdi = v3826;

    // 0x1413b06cb: mov rcx, rdi
    rcx = v3837;

    // 0x1413b06d2: mov rbx, rdi
    rbx = v3837;

    // 0x1413b0700: imul rsi, r11
    rsi = t51;

    // 0x1413b0704: mov r9, qword ptr [rbp - 0x28]
    r9 = v2848;

    // 0x1413b0718: sub rdx, rsi
    rdx = t52;

    // 0x1413b0737: mov r14, r13
    r14 = v3014;

    // 0x1413b073a: xor r14, rdi
    r14 = v3953;

    // 0x1413b0741: mov rcx, r14
    rcx = v3964;

    // 0x1413b0748: mov r8, r14
    r8 = v3964;

    // 0x1413b078b: xor r13, rdi
    r13 = v4050;

    // 0x1413b0792: mov rcx, r13
    rcx = v4059;

    // 0x1413b0799: mov r8, r13
    r8 = v4059;

    // 0x1413b07b3: sub r8, rsi
    r8 = t53;

    // 0x1413b07b6: sub r8, rdx
    r8 = v4115;

    // 0x1413b07c3: add rax, r8
    rax = t54;

    // 0x1413b07c6: add rsi, qword ptr [rbp - 0x18]
    rsi = t55;

    // 0x1413b07ca: add rsi, rdx
    rsi = v4141;

    // 0x1413b07d7: add r15, rsi
    r15 = t56;

    // 0x1413b07de: add r15, rax
    r15 = v4159;

    // 0x1413b07f3: mov r13, qword ptr [rbp - 8]
    r13 = v2988;

    // 0x1413b07f7: mov esi, r13d
    rsi = t57;

    // 0x1413b07fa: and esi, 0x85ed37c2
    rsi = t58;

    // 0x1413b0800: add rsi, rsi
    rsi = t59;

    // 0x1413b0808: add rdi, r13
    rdi = t60;

    // 0x1413b080b: mov rdx, rdi
    rdx = v4219;

    // 0x1413b080e: sub rdx, rsi
    rdx = t61;

    // 0x1413b081b: mov r8, rdi
    r8 = v4219;

    // 0x1413b081e: and r8, rsi
    r8 = t62;

    // 0x1413b0821: and rdx, rsi
    rdx = t63;

    // 0x1413b0824: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1413b0828: sub rcx, rax
    rcx = t64;

    // 0x1413b0835: add rcx, r10
    rcx = t65;

    // 0x1413b0838: mov rsi, r11
    rsi = v3750;

    // 0x1413b083b: imul rsi, rcx
    rsi = t66;

    // 0x1413b083f: mov rbx, r13
    rbx = v4196;

    // 0x1413b0842: shr rbx, 0x21
    rbx = t67;

    // 0x1413b0846: shr r13, 0x20
    r13 = t68;

    // 0x1413b084a: and r13d, 0x4eb7021c
    r13 = t69;

    // 0x1413b0851: shr rdi, 1
    rdi = t70;

    // 0x1413b085a: seta r14b
    r14 = t71;

    // 0x1413b085e: or r14d, r13d
    r14 = t72;

    // 0x1413b0867: adc ebx, 0
    rbx = t73;

    // 0x1413b086a: sub ebx, r14d
    rbx = t74;

    // 0x1413b086d: add ebx, 0x675b810e
    rbx = t75;

    // 0x1413b0873: shl rbx, 0x21
    rbx = t76;

    // 0x1413b0877: sub rdx, rax
    rdx = t77;

    // 0x1413b087a: add rdx, rbx
    rdx = t78;

    // 0x1413b087d: sub rdx, rsi
    rdx = t79;

    // 0x1413b0880: add rdx, r10
    rdx = t80;

    // 0x1413b0883: sub rcx, rsi
    rcx = t81;

    // 0x1413b0886: add rsi, rax
    rsi = t82;

    // 0x1413b0889: mov r13, qword ptr [rbp - 0x20]
    r13 = v3927;

    // 0x1413b0891: sub rcx, rdx
    rcx = v4411;

    // 0x1413b0894: add rsi, rdx
    rsi = v4419;

    // 0x1413b08a1: add rax, rsi
    rax = t83;

    // 0x1413b08a8: add rax, rcx
    rax = v4451;

    // 0x1413b08c2: mov r10, qword ptr [rbp - 0x60]
    r10 = v2973;

    // 0x1413b08c6: mov r14, qword ptr [rbp - 0x58]
    r14 = v3016;

    // 0x1413b08ca: sub r10, r14
    r10 = t84;

    // 0x1413b08cd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3032;

    // 0x1413b08d1: sub rsi, rax
    rsi = t85;

    // 0x1413b08de: add rsi, rdi
    rsi = t86;

    // 0x1413b08e1: mov rdx, rsi
    rdx = v4526;

    // 0x1413b08e4: mov rbx, rsi
    rbx = v4526;

    // 0x1413b08e7: imul rdx, r11
    rdx = t87;

    // 0x1413b08f5: imul rsi, r11
    rsi = t88;

    // 0x1413b0903: imul r8, r11
    r8 = t89;

    // 0x1413b0907: or r11, r13
    r11 = v3750;

    // 0x1413b090a: or r11, r9
    r11 = v4554;

    // 0x1413b090d: imul r10, r11
    r10 = t90;

    // 0x1413b0911: add r10, r14
    r10 = t91;

    // 0x1413b0919: mov r14, qword ptr [rbp - 0x78]
    r14 = v2935;

    // 0x1413b091d: imul r14, r11
    r14 = t92;

    // 0x1413b0921: mov r10, qword ptr [rbp - 0x68]
    r10 = v2921;

    // 0x1413b0925: add r14, r10
    r14 = v4593;

    // 0x1413b092d: imul r11, qword ptr [rbp - 0x80]
    r11 = t93;

    // 0x1413b0932: add r11, r10
    r11 = v4618;

    // 0x1413b093d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2986;

    // 0x1413b0941: sub r10, rdx
    r10 = t94;

    // 0x1413b0944: sub r10, rax
    r10 = t95;

    // 0x1413b0947: add r10, rdi
    r10 = t96;

    // 0x1413b094a: sub rbx, rdx
    rbx = t97;

    // 0x1413b094d: add rdx, rax
    rdx = t98;

    // 0x1413b0954: sub rbx, r10
    rbx = v4667;

    // 0x1413b0957: add rdx, r10
    rdx = v4675;

    // 0x1413b0964: add rax, rdx
    rax = t99;

    // 0x1413b096b: add rax, rbx
    rax = v4705;

    // 0x1413b0984: add rax, qword ptr [rbp - 0x38]
    rax = t100;

    // 0x1413b099a: add rax, r8
    rax = t101;

    // 0x1413b09a1: sub r8, rax
    r8 = v4550;

    // 0x1413b09ae: add rdx, r8
    rdx = t102;

    // 0x1413b09b5: add rsi, qword ptr [rbp - 0x70]
    rsi = t103;

    // 0x1413b09b9: add rsi, rax
    rsi = v4801;

    // 0x1413b09bc: add rsi, rdx
    rsi = v4809;

    // 0x1413b09bf: add rsi, r15
    rsi = t104;

    // 0x1413b09cc: add rax, rsi
    rax = t105;

    // 0x1413b09d6: pop rbp
    rbp = v2057;

    // 0x14039b312: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4463;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4572;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v4599;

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
    r9 = v4622;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v4717;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039b322: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t106;
    *(uint8_t*)0x7fff001fee4e = t107;
    *(uint8_t*)0x7fff001fee4d = t108;
    *(uint8_t*)0x7fff001fee4c = t109;
    *(uint8_t*)0x7fff001fee4b = t110;
    *(uint8_t*)0x7fff001fee4a = t111;
    *(uint8_t*)0x7fff001fee49 = t112;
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
    *(uint8_t*)0x7fff001fee77 = t113;
    *(uint8_t*)0x7fff001fee76 = t114;
    *(uint8_t*)0x7fff001fee75 = t115;
    *(uint8_t*)0x7fff001fee74 = t116;
    *(uint8_t*)0x7fff001fee73 = t117;
    *(uint8_t*)0x7fff001fee72 = t118;
    *(uint8_t*)0x7fff001fee71 = t119;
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
    *(uint8_t*)0x7fff001fee97 = t120;
    *(uint8_t*)0x7fff001fee96 = t121;
    *(uint8_t*)0x7fff001fee95 = t122;
    *(uint8_t*)0x7fff001fee94 = t123;
    *(uint8_t*)0x7fff001fee93 = t124;
    *(uint8_t*)0x7fff001fee92 = t125;
    *(uint8_t*)0x7fff001fee91 = t126;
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
    *(uint8_t*)0x7fff001feecf = t127;
    *(uint8_t*)0x7fff001feece = t128;
    *(uint8_t*)0x7fff001feecd = t129;
    *(uint8_t*)0x7fff001feecc = t130;
    *(uint8_t*)0x7fff001feecb = t131;
    *(uint8_t*)0x7fff001feeca = t132;
    *(uint8_t*)0x7fff001feec9 = t133;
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
    *(uint8_t*)0x7fff001fee27 = t134;
    *(uint8_t*)0x7fff001fee26 = t135;
    *(uint8_t*)0x7fff001fee25 = t136;
    *(uint8_t*)0x7fff001fee24 = t137;
    *(uint8_t*)0x7fff001fee23 = t138;
    *(uint8_t*)0x7fff001fee22 = t139;
    *(uint8_t*)0x7fff001fee21 = t140;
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
    *(uint8_t*)0x7fff001fef2f = t141;
    *(uint8_t*)0x7fff001fef2e = t142;
    *(uint8_t*)0x7fff001fef2d = t143;
    *(uint8_t*)0x7fff001fef2c = t144;
    *(uint8_t*)0x7fff001fef2b = t145;
    *(uint8_t*)0x7fff001fef2a = t146;
    *(uint8_t*)0x7fff001fef29 = t147;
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
    *(uint8_t*)0x7fff001fef3f = t148;
    *(uint8_t*)0x7fff001fef3e = t149;
    *(uint8_t*)0x7fff001fef3d = t150;
    *(uint8_t*)0x7fff001fef3c = t151;
    *(uint8_t*)0x7fff001fef3b = t152;
    *(uint8_t*)0x7fff001fef3a = t153;
    *(uint8_t*)0x7fff001fef39 = t154;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t155;
    *(uint8_t*)0x7fff001fef46 = t156;
    *(uint8_t*)0x7fff001fef45 = t157;
    *(uint8_t*)0x7fff001fef44 = t158;
    *(uint8_t*)0x7fff001fef43 = t159;
    *(uint8_t*)0x7fff001fef42 = t160;
    *(uint8_t*)0x7fff001fef41 = t161;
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
    *(uint8_t*)0x7fff001fef67 = t162;
    *(uint8_t*)0x7fff001fef66 = t163;
    *(uint8_t*)0x7fff001fef65 = t164;
    *(uint8_t*)0x7fff001fef64 = t165;
    *(uint8_t*)0x7fff001fef63 = t166;
    *(uint8_t*)0x7fff001fef62 = t167;
    *(uint8_t*)0x7fff001fef61 = t168;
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
    *(uint8_t*)0x7fff001fef97 = t169;
    *(uint8_t*)0x7fff001fef96 = t170;
    *(uint8_t*)0x7fff001fef95 = t171;
    *(uint8_t*)0x7fff001fef94 = t172;
    *(uint8_t*)0x7fff001fef93 = t173;
    *(uint8_t*)0x7fff001fef92 = t174;
    *(uint8_t*)0x7fff001fef91 = t175;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t176;
    *(uint8_t*)0x7fff001fef9e = t177;
    *(uint8_t*)0x7fff001fef9d = t178;
    *(uint8_t*)0x7fff001fef9c = t179;
    *(uint8_t*)0x7fff001fef9b = t180;
    *(uint8_t*)0x7fff001fef9a = t181;
    *(uint8_t*)0x7fff001fef99 = t182;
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
    *(uint8_t*)0x7fff001fefb7 = t183;
    *(uint8_t*)0x7fff001fefb6 = t184;
    *(uint8_t*)0x7fff001fefb5 = t185;
    *(uint8_t*)0x7fff001fefb4 = t186;
    *(uint8_t*)0x7fff001fefb3 = t187;
    *(uint8_t*)0x7fff001fefb2 = t188;
    *(uint8_t*)0x7fff001fefb1 = t189;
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

    // 0x14044f8d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14146339d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414633ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413b0329: push rbp
    *(uint8_t*)0x7fff001fee37 = t162;
    *(uint8_t*)0x7fff001fee36 = t163;
    *(uint8_t*)0x7fff001fee35 = t164;
    *(uint8_t*)0x7fff001fee34 = t165;
    *(uint8_t*)0x7fff001fee33 = t166;
    *(uint8_t*)0x7fff001fee32 = t167;
    *(uint8_t*)0x7fff001fee31 = t168;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413b0338: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xec;
    *(uint8_t*)0x7fff001fee1e = 0xcf;
    *(uint8_t*)0x7fff001fee1d = 0xf;
    *(uint8_t*)0x7fff001fee1c = 0xc2;
    *(uint8_t*)0x7fff001fee1b = 0x16;
    *(uint8_t*)0x7fff001fee1a = 0xe5;
    *(uint8_t*)0x7fff001fee19 = 0x15;
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x1413b0341: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t190;
    *(uint8_t*)0x7fff001fedf6 = t191;
    *(uint8_t*)0x7fff001fedf5 = t192;
    *(uint8_t*)0x7fff001fedf4 = t193;
    *(uint8_t*)0x7fff001fedf3 = t194;
    *(uint8_t*)0x7fff001fedf2 = t195;
    *(uint8_t*)0x7fff001fedf1 = t196;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1413b036e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb0ea3ae8f75ee9dc;

    // 0x1413b03d0: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t197;
    *(uint8_t*)0x7fff001fedbe = t198;
    *(uint8_t*)0x7fff001fedbd = t199;
    *(uint8_t*)0x7fff001fedbc = t200;
    *(uint8_t*)0x7fff001fedbb = t201;
    *(uint8_t*)0x7fff001fedba = t202;
    *(uint8_t*)0x7fff001fedb9 = t203;
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x1413b03dc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t204;
    *(uint8_t*)0x7fff001fedb6 = t205;
    *(uint8_t*)0x7fff001fedb5 = t206;
    *(uint8_t*)0x7fff001fedb4 = t207;
    *(uint8_t*)0x7fff001fedb3 = t208;
    *(uint8_t*)0x7fff001fedb2 = t209;
    *(uint8_t*)0x7fff001fedb1 = t210;
    *(uint64_t*)0x7fff001fedb0 = v2954;

    // 0x1413b03e5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t211;
    *(uint8_t*)0x7fff001fedd6 = t212;
    *(uint8_t*)0x7fff001fedd5 = t213;
    *(uint8_t*)0x7fff001fedd4 = t214;
    *(uint8_t*)0x7fff001fedd3 = t215;
    *(uint8_t*)0x7fff001fedd2 = t216;
    *(uint8_t*)0x7fff001fedd1 = t217;
    *(uint64_t*)0x7fff001fedd0 = v2973;

    // 0x1413b03f6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t218;
    *(uint8_t*)0x7fff001fee2e = t219;
    *(uint8_t*)0x7fff001fee2d = t220;
    *(uint8_t*)0x7fff001fee2c = t221;
    *(uint8_t*)0x7fff001fee2b = t222;
    *(uint8_t*)0x7fff001fee2a = t223;
    *(uint8_t*)0x7fff001fee29 = t224;
    *(uint64_t*)0x7fff001fee28 = v2988;

    // 0x1413b0402: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3001;

    // 0x1413b0416: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t225;
    *(uint8_t*)0x7fff001fedde = t226;
    *(uint8_t*)0x7fff001feddd = t227;
    *(uint8_t*)0x7fff001feddc = t228;
    *(uint8_t*)0x7fff001feddb = t229;
    *(uint8_t*)0x7fff001fedda = t230;
    *(uint8_t*)0x7fff001fedd9 = t231;
    *(uint64_t*)0x7fff001fedd8 = v3016;

    // 0x1413b041a: mov esi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t232;

    // 0x1413b042a: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t233;
    *(uint8_t*)0x7fff001fede6 = t234;
    *(uint8_t*)0x7fff001fede5 = t235;
    *(uint8_t*)0x7fff001fede4 = t236;
    *(uint8_t*)0x7fff001fede3 = t237;
    *(uint8_t*)0x7fff001fede2 = t238;
    *(uint8_t*)0x7fff001fede1 = t239;
    *(uint64_t*)0x7fff001fede0 = v3032;

    // 0x1413b0438: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v2921;

    // 0x1413b043c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2921;

    // 0x1413b0474: mov dword ptr [r9 + rdx], esi
    *(uint8_t*)0x7fff001ff02b = t166;
    *(uint8_t*)0x7fff001ff02a = t167;
    *(uint8_t*)0x7fff001ff029 = t168;
    *(uint8_t*)0x7fff001ff028 = t240;
    *(uint32_t*)0x7fff001ff028 = v3029;

    // 0x1413b0499: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1413b04ad: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v2921;

    // 0x1413b04e5: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v2986;

    // 0x1413b04f3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x1413b050b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x3d;
    *(uint8_t*)0x7fff001fee26 = 0x96;
    *(uint8_t*)0x7fff001fee25 = 0x9;
    *(uint8_t*)0x7fff001fee24 = 0x20;
    *(uint8_t*)0x7fff001fee23 = 0xf5;
    *(uint8_t*)0x7fff001fee22 = 0x89;
    *(uint8_t*)0x7fff001fee21 = 0x3c;
    *(uint64_t*)0x7fff001fee20 = v2820;

    // 0x1413b0600: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t241;
    *(uint8_t*)0x7fff001fedfe = t242;
    *(uint8_t*)0x7fff001fedfd = t243;
    *(uint8_t*)0x7fff001fedfc = t244;
    *(uint8_t*)0x7fff001fedfb = t245;
    *(uint8_t*)0x7fff001fedfa = t246;
    *(uint8_t*)0x7fff001fedf9 = t247;
    *(uint64_t*)0x7fff001fedf8 = v3590;

    // 0x1413b0652: cmp rbx, rax
    *(bytes<0>*)<sym> = t248;

    // 0x1413b067e: and r11d, edx
    *(bytes<0>*)<sym> = t249;

    // 0x1413b071f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3927;

    // 0x1413b075c: mov qword ptr [rcx + r10], r15
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v3344;

    // 0x1413b077a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc6599046492a6a70;

    // 0x1413b07f7: mov esi, r13d
    *(bytes<0>*)<sym> = t250;

    // 0x1413b07fa: and esi, 0x85ed37c2
    *(bytes<0>*)<sym> = t251;

    // 0x1413b084a: and r13d, 0x4eb7021c
    *(bytes<0>*)<sym> = t252;

    // 0x1413b0857: cmp rdx, r8
    *(bytes<0>*)<sym> = t253;

    // 0x1413b085e: or r14d, r13d
    *(bytes<0>*)<sym> = t254;

    // 0x1413b0861: cmp edi, 0x42f69be1
    *(bytes<0>*)<sym> = t255;

    // 0x1413b0867: adc ebx, 0
    *(bytes<0>*)<sym> = t256;

    // 0x1413b086a: sub ebx, r14d
    *(bytes<0>*)<sym> = t257;

    // 0x1413b086d: add ebx, 0x675b810e
    *(bytes<0>*)<sym> = t258;

    // 0x1413b08ab: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t259;
    *(uint8_t*)0x7fff001fee46 = t260;
    *(uint8_t*)0x7fff001fee45 = t261;
    *(uint8_t*)0x7fff001fee44 = t262;
    *(uint8_t*)0x7fff001fee43 = t263;
    *(uint8_t*)0x7fff001fee42 = t264;
    *(uint8_t*)0x7fff001fee41 = t265;
    *(uint64_t*)0x7fff001fee40 = v4171;

    // 0x1413b08af: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t266;
    *(uint8_t*)0x7fff001fee4e = t267;
    *(uint8_t*)0x7fff001fee4d = t268;
    *(uint8_t*)0x7fff001fee4c = t269;
    *(uint8_t*)0x7fff001fee4b = t270;
    *(uint8_t*)0x7fff001fee4a = t271;
    *(uint8_t*)0x7fff001fee49 = t272;
    *(uint64_t*)0x7fff001fee48 = v4463;

    // 0x1413b0914: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
    *(uint64_t*)0x7fff001fee70 = v4572;

    // 0x1413b0928: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t280;
    *(uint8_t*)0x7fff001fee96 = t281;
    *(uint8_t*)0x7fff001fee95 = t282;
    *(uint8_t*)0x7fff001fee94 = t283;
    *(uint8_t*)0x7fff001fee93 = t284;
    *(uint8_t*)0x7fff001fee92 = t285;
    *(uint8_t*)0x7fff001fee91 = t286;
    *(uint64_t*)0x7fff001fee90 = v4599;

    // 0x1413b0935: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v4622;

    // 0x1413b096e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
    *(uint64_t*)0x7fff001fefb0 = v4717;

    // 0x1413b0988: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t301;
    *(uint8_t*)0x7fff001fefde = t302;
    *(uint8_t*)0x7fff001fefdd = t303;
    *(uint8_t*)0x7fff001fefdc = t304;
    *(uint8_t*)0x7fff001fefdb = t305;
    *(uint8_t*)0x7fff001fefda = t306;
    *(uint8_t*)0x7fff001fefd9 = t307;
    *(uint64_t*)0x7fff001fefd8 = v4746;

    // 0x14039b315: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14039b31a;

    // 0x14039b322: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14039b326;

    // 0x1b6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
