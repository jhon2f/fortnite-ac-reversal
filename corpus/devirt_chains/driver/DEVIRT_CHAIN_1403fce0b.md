# Devirtualized pseudocode — chain driver_1403fce0b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fce0b` |
| seed | `0xe4b98c9eac103da8` |
| insns_emulated | `4000` |
| expected_insns | `636` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9b2435154ac07330` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 610 |
| raw mem_writes | 7588 |
| stmts after lifting | 8198 |
| constant-only writes before fold | 7590 |
| constant-only writes after fold  | 7590 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 7049 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x9b2435154ac05964
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9b2435154ac07332
```

## CSE common sub-expressions

```
    t1 = (v3372 ^ v3370)
    t2 = (v3374 * v3370)
    t3 = (v3385 >> 0x3c)
    t4 = (v3394 >> 0x20)
    t5 = (v3396 >> (zext<64>(extract<7:0>(v3387)) & 0x3f))
    t6 = (v3403 ^ v3381)
    t7 = (v3428 * v3370)
    t8 = (v3441 ^ v3439)
    t9 = (v3443 * v3439)
   t10 = (v3454 >> 0x3c)
   t11 = (v3463 >> 0x20)
   t12 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t13 = (v3472 ^ v3450)
   t14 = (v3479 * v3439)
   t15 = (v3486 ^ v3435)
   t16 = (v3510 ^ v3508)
   t17 = (v3512 * v3508)
   t18 = (v3523 >> 0x3c)
   t19 = (v3532 >> 0x20)
   t20 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t21 = (v3548 + v3490)
   t22 = (v3541 ^ v3519)
   t23 = (v3558 * v3508)
   t24 = (v3565 ^ v3435)
   t25 = (v3578 ^ v3576)
   t26 = (v3591 * v3576)
   t27 = (v3602 >> 0x3c)
   t28 = (v3611 >> 0x20)
   t29 = (v3613 >> (zext<64>(extract<7:0>(v3604)) & 0x3f))
   t30 = (v3627 ^ v3569)
   t31 = (v3620 ^ v3598)
   t32 = (v3636 * v3576)
   t33 = (v3643 ^ v3435)
   t34 = (v3654 ^ v3647)
   t35 = (v3656 | v3629)
   t36 = concat(0x0, ((v3754 == 1) ? 0x1 : 0x0))
   t37 = (v3760 ^ v3758)
   t38 = (v3762 * v3758)
   t39 = (v3773 >> 0x3c)
   t40 = (v3782 >> 0x20)
   t41 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t42 = (v3791 ^ v3769)
   t43 = (v3798 * v3758)
   t44 = (v3805 ^ v3435)
   t45 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3830)
   t47 = (v3831 * v3550)
   t48 = (v3970 - v3842)
   t49 = (v3972 + 0xce5bb)
   t50 = (v4001 + v3980)
   t51 = (v4449 - v4441)
   t52 = (v4461 ^ v4459)
   t53 = (v4463 * v4459)
   t54 = (v4474 >> 0x3c)
   t55 = (v4483 >> 0x20)
   t56 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t57 = (v4499 + v4451)
   t58 = (v4513 - v4441)
   t59 = (v4492 ^ v4470)
   t60 = (v4531 * v4459)
   t61 = (v4544 ^ v4542)
   t62 = (v4546 * v4542)
   t63 = (v4557 >> 0x3c)
   t64 = (v4566 >> 0x20)
   t65 = (v4568 >> (zext<64>(extract<7:0>(v4559)) & 0x3f))
   t66 = (v4575 ^ v4553)
   t67 = (v4582 * v4542)
   t68 = (v4589 ^ v4538)
   t69 = (v4600 ^ v4593)
   t70 = (v4611 ^ v4609)
   t71 = (v4613 * v4609)
   t72 = (v4624 >> 0x3c)
   t73 = (v4633 >> 0x20)
   t74 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
   t75 = (v4642 ^ v4620)
   t76 = (v4649 * v4609)
   t77 = (v4656 ^ v4538)
   t78 = (v4669 ^ v4667)
   t79 = (v4671 * v4667)
   t80 = (v4682 >> 0x3c)
   t81 = (v4691 >> 0x20)
   t82 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t83 = (v4707 ^ v4660)
   t84 = (v4709 | v4602)
   t85 = (v4700 ^ v4678)
   t86 = (v4723 * v4667)
   t87 = (v4730 ^ v4538)
   t88 = (v4741 ^ v4734)
   t89 = (v4743 | v4716)
   t90 = concat(0x0, ((v4779 == 1) ? 0x1 : 0x0))
   t91 = (v4226 ^ v4830)
   t92 = (v4832 * v4830)
   t93 = (v4843 >> 0x3c)
   t94 = (v4852 >> 0x20)
   t95 = (v4854 >> (zext<64>(extract<7:0>(v4845)) & 0x3f))
   t96 = (v4861 ^ v4839)
   t97 = (v4875 * v4830)
   t98 = (v4882 ^ v4538)
   t99 = (v4893 + v4886)
  t100 = (v4886 - v4441)
  t101 = (v4927 + v4919)
  t102 = (v4441 + v4937)
  t103 = (v4963 + v4955)
  t104 = -(v5003)
  t105 = (v5003 - v5038)
  t106 = (v5054 * v5038)
  t107 = (v5060 * v5038)
  t108 = (v5038 + v5050)
  t109 = (v5056 - v5050)
  t110 = (v5062 - v5050)
  t111 = (v5271 * v5251)
  t112 = (v5347 * v5349)
  t113 = -(v5472)
  t114 = (v5679 - v5689)
  t115 = (v5699 + v5691)
  t116 = (v5689 + v5711)
  t117 = (v5829 + v4988)
  t118 = extract<63:56>(v2048)
  t119 = extract<55:48>(v2048)
  t120 = extract<47:40>(v2048)
  t121 = extract<39:32>(v2048)
  t122 = extract<31:24>(v2048)
  t123 = extract<23:16>(v2048)
  t124 = extract<15:8>(v2048)
  t125 = extract<63:56>(v2050)
  t126 = extract<55:48>(v2050)
  t127 = extract<47:40>(v2050)
  t128 = extract<39:32>(v2050)
  t129 = extract<31:24>(v2050)
  t130 = extract<23:16>(v2050)
  t131 = extract<15:8>(v2050)
  t132 = extract<63:56>(v2054)
  t133 = extract<55:48>(v2054)
  t134 = extract<47:40>(v2054)
  t135 = extract<39:32>(v2054)
  t136 = extract<31:24>(v2054)
  t137 = extract<23:16>(v2054)
  t138 = extract<15:8>(v2054)
  t139 = extract<63:56>(v2058)
  t140 = extract<55:48>(v2058)
  t141 = extract<47:40>(v2058)
  t142 = extract<39:32>(v2058)
  t143 = extract<31:24>(v2058)
  t144 = extract<23:16>(v2058)
  t145 = extract<15:8>(v2058)
  t146 = extract<63:56>(v2056)
  t147 = extract<55:48>(v2056)
  t148 = extract<47:40>(v2056)
  t149 = extract<39:32>(v2056)
  t150 = extract<31:24>(v2056)
  t151 = extract<23:16>(v2056)
  t152 = extract<15:8>(v2056)
  t153 = extract<63:56>(v2051)
  t154 = extract<55:48>(v2051)
  t155 = extract<47:40>(v2051)
  t156 = extract<39:32>(v2051)
  t157 = extract<31:24>(v2051)
  t158 = extract<23:16>(v2051)
  t159 = extract<15:8>(v2051)
  t160 = extract<63:56>(v2053)
  t161 = extract<55:48>(v2053)
  t162 = extract<47:40>(v2053)
  t163 = extract<39:32>(v2053)
  t164 = extract<31:24>(v2053)
  t165 = extract<23:16>(v2053)
  t166 = extract<15:8>(v2053)
  t167 = extract<63:56>(v2055)
  t168 = extract<55:48>(v2055)
  t169 = extract<47:40>(v2055)
  t170 = extract<39:32>(v2055)
  t171 = extract<31:24>(v2055)
  t172 = extract<23:16>(v2055)
  t173 = extract<15:8>(v2055)
  t174 = extract<63:56>(v2057)
  t175 = extract<55:48>(v2057)
  t176 = extract<47:40>(v2057)
  t177 = extract<39:32>(v2057)
  t178 = extract<31:24>(v2057)
  t179 = extract<23:16>(v2057)
  t180 = extract<15:8>(v2057)
  t181 = extract<63:56>(v2403)
  t182 = extract<55:48>(v2403)
  t183 = extract<47:40>(v2403)
  t184 = extract<39:32>(v2403)
  t185 = extract<31:24>(v2403)
  t186 = extract<23:16>(v2403)
  t187 = extract<15:8>(v2403)
  t188 = extract<63:56>(v2059)
  t189 = extract<55:48>(v2059)
  t190 = extract<47:40>(v2059)
  t191 = extract<39:32>(v2059)
  t192 = extract<31:24>(v2059)
  t193 = extract<23:16>(v2059)
  t194 = extract<15:8>(v2059)
  t195 = extract<63:56>(v2049)
  t196 = extract<55:48>(v2049)
  t197 = extract<47:40>(v2049)
  t198 = extract<39:32>(v2049)
  t199 = extract<31:24>(v2049)
  t200 = extract<23:16>(v2049)
  t201 = extract<15:8>(v2049)
  t202 = extract<63:56>(v3368)
  t203 = extract<55:48>(v3368)
  t204 = extract<47:40>(v3368)
  t205 = extract<39:32>(v3368)
  t206 = extract<31:24>(v3368)
  t207 = extract<23:16>(v3368)
  t208 = extract<15:8>(v3368)
  t209 = (v3809 - v3816)
  t210 = (extract<31:0>(v3828) & extract<31:0>(v3756))
  t211 = extract<63:56>(v3842)
  t212 = extract<55:48>(v3842)
  t213 = extract<47:40>(v3842)
  t214 = extract<39:32>(v3842)
  t215 = extract<31:24>(v3842)
  t216 = extract<23:16>(v3842)
  t217 = extract<15:8>(v3842)
  t218 = extract<63:56>(v4200)
  t219 = extract<55:48>(v4200)
  t220 = extract<47:40>(v4200)
  t221 = extract<39:32>(v4200)
  t222 = extract<31:24>(v4200)
  t223 = extract<23:16>(v4200)
  t224 = extract<15:8>(v4200)
  t225 = extract<63:56>(v4213)
  t226 = extract<55:48>(v4213)
  t227 = extract<47:40>(v4213)
  t228 = extract<39:32>(v4213)
  t229 = extract<31:24>(v4213)
  t230 = extract<23:16>(v4213)
  t231 = extract<15:8>(v4213)
  t232 = extract<63:56>(v4241)
  t233 = extract<55:48>(v4241)
  t234 = extract<47:40>(v4241)
  t235 = extract<39:32>(v4241)
  t236 = extract<31:24>(v4241)
  t237 = extract<23:16>(v4241)
  t238 = extract<15:8>(v4241)
  t239 = extract<63:56>(v4267)
  t240 = extract<55:48>(v4267)
  t241 = extract<47:40>(v4267)
  t242 = extract<39:32>(v4267)
  t243 = extract<31:24>(v4267)
  t244 = extract<23:16>(v4267)
  t245 = extract<15:8>(v4267)
  t246 = extract<63:56>(v4280)
  t247 = extract<55:48>(v4280)
  t248 = extract<47:40>(v4280)
  t249 = extract<39:32>(v4280)
  t250 = extract<31:24>(v4280)
  t251 = extract<23:16>(v4280)
  t252 = extract<15:8>(v4280)
  t253 = extract<63:56>(v5019)
  t254 = extract<55:48>(v5019)
  t255 = extract<47:40>(v5019)
  t256 = extract<39:32>(v5019)
  t257 = extract<31:24>(v5019)
  t258 = extract<23:16>(v5019)
  t259 = extract<15:8>(v5019)
  t260 = extract<63:56>(v4988)
  t261 = extract<55:48>(v4988)
  t262 = extract<47:40>(v4988)
  t263 = extract<39:32>(v4988)
  t264 = extract<31:24>(v4988)
  t265 = extract<23:16>(v4988)
  t266 = extract<15:8>(v4988)
  t267 = extract<63:56>(v5114)
  t268 = extract<55:48>(v5114)
  t269 = extract<47:40>(v5114)
  t270 = extract<39:32>(v5114)
  t271 = extract<31:24>(v5114)
  t272 = extract<23:16>(v5114)
  t273 = extract<15:8>(v5114)
  t274 = extract<63:56>(v5295)
  t275 = extract<55:48>(v5295)
  t276 = extract<47:40>(v5295)
  t277 = extract<39:32>(v5295)
  t278 = extract<31:24>(v5295)
  t279 = extract<23:16>(v5295)
  t280 = extract<15:8>(v5295)
  t281 = extract<63:56>(v5359)
  t282 = extract<55:48>(v5359)
  t283 = extract<47:40>(v5359)
  t284 = extract<39:32>(v5359)
  t285 = extract<31:24>(v5359)
  t286 = extract<23:16>(v5359)
  t287 = extract<15:8>(v5359)
  t288 = extract<63:56>(v5488)
  t289 = extract<55:48>(v5488)
  t290 = extract<47:40>(v5488)
  t291 = extract<39:32>(v5488)
  t292 = extract<31:24>(v5488)
  t293 = extract<23:16>(v5488)
  t294 = extract<15:8>(v5488)
  t295 = extract<63:56>(v5507)
  t296 = extract<55:48>(v5507)
  t297 = extract<47:40>(v5507)
  t298 = extract<39:32>(v5507)
  t299 = extract<31:24>(v5507)
  t300 = extract<23:16>(v5507)
  t301 = extract<15:8>(v5507)
  t302 = extract<63:56>(v5574)
  t303 = extract<55:48>(v5574)
  t304 = extract<47:40>(v5574)
  t305 = extract<39:32>(v5574)
  t306 = extract<31:24>(v5574)
  t307 = extract<23:16>(v5574)
  t308 = extract<15:8>(v5574)
  t309 = extract<63:56>(v5731)
  t310 = extract<55:48>(v5731)
  t311 = extract<47:40>(v5731)
  t312 = extract<39:32>(v5731)
  t313 = extract<31:24>(v5731)
  t314 = extract<23:16>(v5731)
  t315 = extract<15:8>(v5731)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bc8568: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c80c8d: mov rbp, rsp
    rbp = v2770;

    // 0x140c80c97: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140c80c9f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140c80cd2: mov r8, rdx
    r8 = v2843;

    // 0x140c80cd9: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140c80cf9: mov rcx, rsi
    rcx = v2792;

    // 0x140c80d0f: imul rax, r8
    rax = v2902;

    // 0x140c80d13: mov rcx, rax
    rcx = v2910;

    // 0x140c80d63: mov r9, rcx
    r9 = v2989;

    // 0x140c80d6a: mov rcx, r11
    rcx = v2858;

    // 0x140c80d7b: mov rax, rcx
    rax = v3012;

    // 0x140c80d81: mov rsi, rax
    rsi = v3023;

    // 0x140c80dae: add rax, rsi
    rax = v3028;

    // 0x140c80dbd: lea rcx, [rax + r9]
    rcx = v3089;

    // 0x140c80dc4: add r9, r9
    r9 = v3093;

    // 0x140c80dc7: mov rsi, rcx
    rsi = v3091;

    // 0x140c80dca: sub rcx, r9
    rcx = v3091;

    // 0x140c80dcd: mov r9, rax
    r9 = v3073;

    // 0x140c80de4: mov r11, rax
    r11 = v3073;

    // 0x140c80e2c: mov r14, rdx
    r14 = v3243;

    // 0x140c80e95: mov r13, rax
    r13 = v3350;

    // 0x140c80e9b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140c80ead: mov r15, rax
    r15 = v3368;

    // 0x140c80eb0: xor r15, r9
    r15 = t1;

    // 0x140c80eb3: imul r15, r9
    r15 = t2;

    // 0x140c80eb7: mov rcx, r15
    rcx = v3381;

    // 0x140c80eba: shr rcx, 0x3c
    rcx = t3;

    // 0x140c80ebe: mov rsi, r15
    rsi = v3381;

    // 0x140c80ec1: shr rsi, 0x20
    rsi = t4;

    // 0x140c80ec5: shr rsi, cl
    rsi = t5;

    // 0x140c80ece: mov rdi, r13
    rdi = v3418;

    // 0x140c80ed1: xor rsi, r15
    rsi = t6;

    // 0x140c80ed4: imul rsi, r9
    rsi = t7;

    // 0x140c80ee2: mov r9, rax
    r9 = v3368;

    // 0x140c80ee5: xor r9, r8
    r9 = t8;

    // 0x140c80ee8: imul r9, r8
    r9 = t9;

    // 0x140c80eec: mov rcx, r9
    rcx = v3450;

    // 0x140c80eef: shr rcx, 0x3c
    rcx = t10;

    // 0x140c80ef3: mov r15, r9
    r15 = v3450;

    // 0x140c80ef6: shr r15, 0x20
    r15 = t11;

    // 0x140c80efa: shr r15, cl
    r15 = t12;

    // 0x140c80efd: xor r15, r9
    r15 = t13;

    // 0x140c80f00: imul r15, r8
    r15 = t14;

    // 0x140c80f04: xor r15, rsi
    r15 = t15;

    // 0x140c80f15: mov r13, rax
    r13 = v3368;

    // 0x140c80f18: xor r13, r12
    r13 = t16;

    // 0x140c80f1b: imul r13, r12
    r13 = t17;

    // 0x140c80f1f: mov rcx, r13
    rcx = v3519;

    // 0x140c80f22: shr rcx, 0x3c
    rcx = t18;

    // 0x140c80f26: mov r8, r13
    r8 = v3519;

    // 0x140c80f29: shr r8, 0x20
    r8 = t19;

    // 0x140c80f2d: shr r8, cl
    r8 = t20;

    // 0x140c80f3a: add r9, r15
    r9 = t21;

    // 0x140c80f3d: xor r8, r13
    r8 = t22;

    // 0x140c80f40: imul r8, r12
    r8 = t23;

    // 0x140c80f44: xor r8, rsi
    r8 = t24;

    // 0x140c80f51: mov r12, rax
    r12 = v3368;

    // 0x140c80f5b: xor r12, r15
    r12 = t25;

    // 0x140c80f5e: imul r12, r15
    r12 = t26;

    // 0x140c80f62: mov rcx, r12
    rcx = v3598;

    // 0x140c80f65: shr rcx, 0x3c
    rcx = t27;

    // 0x140c80f69: mov r13, r12
    r13 = v3598;

    // 0x140c80f6c: shr r13, 0x20
    r13 = t28;

    // 0x140c80f70: shr r13, cl
    r13 = t29;

    // 0x140c80f7d: xor rcx, r8
    rcx = t30;

    // 0x140c80f80: xor r13, r12
    r13 = t31;

    // 0x140c80f83: imul r13, r15
    r13 = t32;

    // 0x140c80f87: xor r13, rsi
    r13 = t33;

    // 0x140c80f94: xor r8, r13
    r8 = t34;

    // 0x140c80f9f: add rbx, r14
    rbx = v3267;

    // 0x140c80fc1: or r8, rcx
    r8 = t35;

    // 0x140c80fc4: sete r15b
    r15 = t36;

    // 0x140c80fd2: mov r12, rax
    r12 = v3368;

    // 0x140c80fd5: xor r12, r8
    r12 = t37;

    // 0x140c80fd8: imul r12, r8
    r12 = t38;

    // 0x140c80fdc: mov rcx, r12
    rcx = v3769;

    // 0x140c80fdf: shr rcx, 0x3c
    rcx = t39;

    // 0x140c80fe3: mov r13, r12
    r13 = v3769;

    // 0x140c80fe6: shr r13, 0x20
    r13 = t40;

    // 0x140c80fea: shr r13, cl
    r13 = t41;

    // 0x140c80fed: xor r13, r12
    r13 = t42;

    // 0x140c80ff0: imul r13, r8
    r13 = t43;

    // 0x140c80ff4: xor r13, rsi
    r13 = t44;

    // 0x140c81009: sete al
    rax = t45;

    // 0x140c8100c: and eax, r15d
    rax = t46;

    // 0x140c8100f: imul rax, r9
    rax = t47;

    // 0x140c81013: mov r14, rax
    r14 = v3838;

    // 0x140c81020: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2858;

    // 0x140c81024: mov r12, rbx
    r12 = v3846;

    // 0x140c81027: xor r12, r15
    r12 = v3844;

    // 0x140c8102e: mov rcx, r12
    rcx = v3857;

    // 0x140c81035: mov rsi, r12
    rsi = v3857;

    // 0x140c81049: mov r9, rbx
    r9 = v3846;

    // 0x140c8104c: xor r9, r13
    r9 = v3886;

    // 0x140c81053: mov rcx, r9
    rcx = v3897;

    // 0x140c8105a: mov rax, r9
    rax = v3897;

    // 0x140c81072: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x140c81076: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2843;

    // 0x140c8108a: sub r12, r14
    r12 = t48;

    // 0x140c8108d: mov r8, r14
    r8 = v3842;

    // 0x140c81097: add r12, 0xce5bb
    r12 = t49;

    // 0x140c8109e: imul r12, rcx
    r12 = v3993;

    // 0x140c810c8: mov r9, rbx
    r9 = v3846;

    // 0x140c810cb: xor r9, rsi
    r9 = v4041;

    // 0x140c810d2: mov rcx, r9
    rcx = v4052;

    // 0x140c810d9: mov r13, r9
    r13 = v4052;

    // 0x140c8110d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2910;

    // 0x140c81123: mov r13, rbx
    r13 = v3846;

    // 0x140c81126: mov r14, rbx
    r14 = v3846;

    // 0x140c81129: xor r14, r15
    r14 = v4143;

    // 0x140c81130: mov rcx, r14
    rcx = v4156;

    // 0x140c81137: mov rbx, r14
    rbx = v4156;

    // 0x140c81141: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x140c81145: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140c8114c: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x140c81154: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140c8115c: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x140c81163: mov r10, qword ptr [rcx + 0xc0]
    r10 = v2390;

    // 0x140c81171: mov r10, qword ptr [rcx + 0xe8]
    r10 = v2051;

    // 0x140c8118d: mov r10, qword ptr [rcx + 0x150]
    r10 = v2403;

    // 0x140c8119b: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x140c811a6: mov rcx, qword ptr [rbp - 8]
    rcx = v3042;

    // 0x140c811aa: mov r10, qword ptr [rbp - 0x58]
    r10 = v3678;

    // 0x140c811b9: mov r9, rdi
    r9 = v3950;

    // 0x140c811ed: mov rbx, r13
    rbx = v4145;

    // 0x140c811f0: xor rbx, r9
    rbx = v4376;

    // 0x140c811f7: mov rcx, rbx
    rcx = v4387;

    // 0x140c811fe: mov r10, rbx
    r10 = v4387;

    // 0x140c81214: add r12, r8
    r12 = t50;

    // 0x140c81217: mov rax, r10
    rax = v4434;

    // 0x140c8121a: sub rax, r12
    rax = t51;

    // 0x140c81227: mov r14, rdx
    r14 = v4226;

    // 0x140c8122a: xor r14, rbx
    r14 = t52;

    // 0x140c8122d: imul r14, rbx
    r14 = t53;

    // 0x140c81231: mov rcx, r14
    rcx = v4470;

    // 0x140c81234: shr rcx, 0x3c
    rcx = t54;

    // 0x140c81238: mov r9, r14
    r9 = v4470;

    // 0x140c8123b: shr r9, 0x20
    r9 = t55;

    // 0x140c8123f: shr r9, cl
    r9 = t56;

    // 0x140c8124c: add rdi, rax
    rdi = t57;

    // 0x140c8125d: sub r11, r12
    r11 = t58;

    // 0x140c81260: sub r11, rdi
    r11 = v4515;

    // 0x140c81263: xor r9, r14
    r9 = t59;

    // 0x140c81266: imul r9, rbx
    r9 = t60;

    // 0x140c81274: mov rbx, rdx
    rbx = v4226;

    // 0x140c81277: xor rbx, rax
    rbx = t61;

    // 0x140c8127a: imul rbx, rax
    rbx = t62;

    // 0x140c8127e: mov rcx, rbx
    rcx = v4553;

    // 0x140c81281: shr rcx, 0x3c
    rcx = t63;

    // 0x140c81285: mov r14, rbx
    r14 = v4553;

    // 0x140c81288: shr r14, 0x20
    r14 = t64;

    // 0x140c8128c: shr r14, cl
    r14 = t65;

    // 0x140c8128f: xor r14, rbx
    r14 = t66;

    // 0x140c81292: imul r14, rax
    r14 = t67;

    // 0x140c81296: xor r14, r9
    r14 = t68;

    // 0x140c812a3: xor rax, r14
    rax = t69;

    // 0x140c812b0: mov r14, rdx
    r14 = v4226;

    // 0x140c812b3: xor r14, rbx
    r14 = t70;

    // 0x140c812b6: imul r14, rbx
    r14 = t71;

    // 0x140c812ba: mov rcx, r14
    rcx = v4620;

    // 0x140c812bd: shr rcx, 0x3c
    rcx = t72;

    // 0x140c812c1: mov r15, r14
    r15 = v4620;

    // 0x140c812c4: shr r15, 0x20
    r15 = t73;

    // 0x140c812c8: shr r15, cl
    r15 = t74;

    // 0x140c812cb: xor r15, r14
    r15 = t75;

    // 0x140c812ce: imul r15, rbx
    r15 = t76;

    // 0x140c812d2: xor r15, r9
    r15 = t77;

    // 0x140c812df: mov r13, rdx
    r13 = v4226;

    // 0x140c812e2: xor r13, rbx
    r13 = t78;

    // 0x140c812e5: imul r13, rbx
    r13 = t79;

    // 0x140c812e9: mov rcx, r13
    rcx = v4678;

    // 0x140c812ec: shr rcx, 0x3c
    rcx = t80;

    // 0x140c812f0: mov r14, r13
    r14 = v4678;

    // 0x140c812f3: shr r14, 0x20
    r14 = t81;

    // 0x140c812f7: shr r14, cl
    r14 = t82;

    // 0x140c81304: xor rcx, r15
    rcx = t83;

    // 0x140c81307: or rcx, rax
    rcx = t84;

    // 0x140c8130a: xor r14, r13
    r14 = t85;

    // 0x140c8130d: imul r14, rbx
    r14 = t86;

    // 0x140c81311: xor r14, r9
    r14 = t87;

    // 0x140c8131e: xor rbx, r14
    rbx = t88;

    // 0x140c81321: mov r14, qword ptr [rbp - 0x60]
    r14 = v2944;

    // 0x140c81336: or rbx, rcx
    rbx = t89;

    // 0x140c8133d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3697;

    // 0x140c81349: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3712;

    // 0x140c81355: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3727;

    // 0x140c81361: sete r8b
    r8 = t90;

    // 0x140c8136f: xor rdx, rax
    rdx = t91;

    // 0x140c81372: imul rdx, rax
    rdx = t92;

    // 0x140c81376: mov rcx, rdx
    rcx = v4839;

    // 0x140c81379: shr rcx, 0x3c
    rcx = t93;

    // 0x140c8137d: mov r15, rdx
    r15 = v4839;

    // 0x140c81380: shr r15, 0x20
    r15 = t94;

    // 0x140c81384: shr r15, cl
    r15 = t95;

    // 0x140c8138a: xor r15, rdx
    r15 = t96;

    // 0x140c8138d: imul r15, rax
    r15 = t97;

    // 0x140c81391: xor r15, r9
    r15 = t98;

    // 0x140c8139e: add rbx, r15
    rbx = t99;

    // 0x140c813a1: sub r15, r12
    r15 = t100;

    // 0x140c813a4: sub r15, rdi
    r15 = v4903;

    // 0x140c813a7: sub r15, r11
    r15 = v4911;

    // 0x140c813b4: add rdx, r15
    rdx = t101;

    // 0x140c813b7: mov rax, qword ptr [rbp - 0x10]
    rax = v4187;

    // 0x140c813bb: add r12, rax
    r12 = t102;

    // 0x140c813be: add r12, rdi
    r12 = v4939;

    // 0x140c813c1: add r12, r11
    r12 = v4947;

    // 0x140c813ce: add rcx, r12
    rcx = t103;

    // 0x140c813d9: add rcx, rdx
    rcx = v4965;

    // 0x140c813dc: or r13, r8
    r13 = v4868;

    // 0x140c813df: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4280;

    // 0x140c813e3: mov rdi, qword ptr [rbp - 8]
    rdi = v4800;

    // 0x140c813e7: sub rdi, rdx
    rdi = t104;

    // 0x140c813ee: add rdi, rdx
    rdi = v5003;

    // 0x140c813f5: mov r14, qword ptr [rbp - 0x70]
    r14 = v4200;

    // 0x140c813f9: sub rdx, r14
    rdx = t105;

    // 0x140c813fc: mov r11, qword ptr [rbp - 0x80]
    r11 = v3952;

    // 0x140c81400: imul rdx, r11
    rdx = v5040;

    // 0x140c8140e: imul rdi, r14
    rdi = t106;

    // 0x140c8141c: imul r9, r14
    r9 = t107;

    // 0x140c81420: add r14, rdx
    r14 = t108;

    // 0x140c81423: sub rdi, rdx
    rdi = t109;

    // 0x140c81426: sub r9, rdx
    r9 = t110;

    // 0x140c8142d: add r14, rdi
    r14 = v5066;

    // 0x140c81430: sub r9, rdi
    r9 = v5082;

    // 0x140c81437: add r9, r14
    r9 = v5094;

    // 0x140c8143a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x140c81453: mov rdx, rax
    rdx = v4937;

    // 0x140c81469: mov r8, qword ptr [rbp - 0x40]
    r8 = v2858;

    // 0x140c8146d: mov rax, qword ptr [rbp - 0xc0]
    rax = v3243;

    // 0x140c81474: sub rax, r8
    rax = v5185;

    // 0x140c81477: mov rdx, r11
    rdx = v5048;

    // 0x140c8147a: imul rax, r11
    rax = v5187;

    // 0x140c81488: imul rdi, r11
    rdi = v5201;

    // 0x140c81496: imul rdx, r9
    rdx = v5207;

    // 0x140c814c0: mov r8, rdx
    r8 = v5209;

    // 0x140c814c7: mov r11, qword ptr [rbp - 0x78]
    r11 = v4213;

    // 0x140c814dd: add rdx, r11
    rdx = v5251;

    // 0x140c814ea: imul r14, r11
    r14 = t111;

    // 0x140c814fc: add r11, r14
    r11 = v5273;

    // 0x140c81503: add r11, rdx
    r11 = v5263;

    // 0x140c81506: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x140c8150e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x140c81527: add rsi, rdx
    rsi = v5316;

    // 0x140c8153b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4241;

    // 0x140c81542: imul rdx, rsi
    rdx = t112;

    // 0x140c8154a: add rdx, rsi
    rdx = v5349;

    // 0x140c8155e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2858;

    // 0x140c81566: add rsi, rax
    rsi = v5197;

    // 0x140c8156c: add rsi, r10
    rsi = v5386;

    // 0x140c8156f: sub rdx, r10
    rdx = v5394;

    // 0x140c81576: add rdx, rsi
    rdx = v5402;

    // 0x140c8158a: mov rax, qword ptr [rbp - 0x98]
    rax = v4254;

    // 0x140c81599: add rdx, rax
    rdx = v5443;

    // 0x140c815a3: mov rax, qword ptr [rbp - 0xa0]
    rax = v4267;

    // 0x140c815aa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4785;

    // 0x140c815ae: sub rdx, rax
    rdx = t113;

    // 0x140c815b5: add rdx, rax
    rdx = v5472;

    // 0x140c815bf: mov rax, qword ptr [rbp - 8]
    rax = v5019;

    // 0x140c815ca: mov r10, r14
    r10 = v5303;

    // 0x140c815cd: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4115;

    // 0x140c815d4: or rdx, qword ptr [rbp - 0xd8]
    rdx = v5522;

    // 0x140c815db: mov rax, qword ptr [rbp - 0xb8]
    rax = v4028;

    // 0x140c815e5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4359;

    // 0x140c815ec: or rdx, r13
    rdx = v5542;

    // 0x140c815ef: mov rax, rdx
    rax = v5549;

    // 0x140c815fc: imul rdx, rax
    rdx = v5558;

    // 0x140c8160d: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v3368;

    // 0x140c8161c: mov rax, qword ptr [rbp - 0x30]
    rax = v4815;

    // 0x140c81623: sub rax, r12
    rax = v5591;

    // 0x140c81633: add r12, r15
    r12 = v5148;

    // 0x140c81647: add rsi, rdx
    rsi = v5627;

    // 0x140c81651: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4228;

    // 0x140c81658: mov rax, qword ptr [rbp - 0x10]
    rax = v4187;

    // 0x140c81670: mov r14, rax
    r14 = v5662;

    // 0x140c81673: mov rax, qword ptr [rbp - 0x90]
    rax = v3842;

    // 0x140c8167a: sub rdx, rax
    rdx = t114;

    // 0x140c81687: add rsi, rdx
    rsi = t115;

    // 0x140c8169b: add rax, rdx
    rax = t116;

    // 0x140c8169e: add rax, rsi
    rax = v5723;

    // 0x140c816ad: add rdx, rbx
    rdx = v5711;

    // 0x140c816be: sub r8, r9
    r8 = v5245;

    // 0x140c816d5: add rdi, r9
    rdi = v5803;

    // 0x140c816d8: add rdi, rdx
    rdi = v5811;

    // 0x140c816e8: add rax, rcx
    rax = t117;

    // 0x140c816eb: mov r12, r10
    r12 = v5520;

    // 0x140c816f5: pop rbp
    rbp = v2057;

    // 0x14045bad8: mov rsp, r12
    rsp = v5845;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5114;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5295;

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
    r9 = v5359;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5422;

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
    r10 = v5453;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5488;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5507;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5574;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045bae8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t118;
    *(uint8_t*)0x7fff001fee4e = t119;
    *(uint8_t*)0x7fff001fee4d = t120;
    *(uint8_t*)0x7fff001fee4c = t121;
    *(uint8_t*)0x7fff001fee4b = t122;
    *(uint8_t*)0x7fff001fee4a = t123;
    *(uint8_t*)0x7fff001fee49 = t124;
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
    *(uint8_t*)0x7fff001fee77 = t125;
    *(uint8_t*)0x7fff001fee76 = t126;
    *(uint8_t*)0x7fff001fee75 = t127;
    *(uint8_t*)0x7fff001fee74 = t128;
    *(uint8_t*)0x7fff001fee73 = t129;
    *(uint8_t*)0x7fff001fee72 = t130;
    *(uint8_t*)0x7fff001fee71 = t131;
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
    *(uint8_t*)0x7fff001fee97 = t132;
    *(uint8_t*)0x7fff001fee96 = t133;
    *(uint8_t*)0x7fff001fee95 = t134;
    *(uint8_t*)0x7fff001fee94 = t135;
    *(uint8_t*)0x7fff001fee93 = t136;
    *(uint8_t*)0x7fff001fee92 = t137;
    *(uint8_t*)0x7fff001fee91 = t138;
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
    *(uint8_t*)0x7fff001feecf = t139;
    *(uint8_t*)0x7fff001feece = t140;
    *(uint8_t*)0x7fff001feecd = t141;
    *(uint8_t*)0x7fff001feecc = t142;
    *(uint8_t*)0x7fff001feecb = t143;
    *(uint8_t*)0x7fff001feeca = t144;
    *(uint8_t*)0x7fff001feec9 = t145;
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
    *(uint8_t*)0x7fff001fee27 = t146;
    *(uint8_t*)0x7fff001fee26 = t147;
    *(uint8_t*)0x7fff001fee25 = t148;
    *(uint8_t*)0x7fff001fee24 = t149;
    *(uint8_t*)0x7fff001fee23 = t150;
    *(uint8_t*)0x7fff001fee22 = t151;
    *(uint8_t*)0x7fff001fee21 = t152;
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
    *(uint8_t*)0x7fff001fef2f = t153;
    *(uint8_t*)0x7fff001fef2e = t154;
    *(uint8_t*)0x7fff001fef2d = t155;
    *(uint8_t*)0x7fff001fef2c = t156;
    *(uint8_t*)0x7fff001fef2b = t157;
    *(uint8_t*)0x7fff001fef2a = t158;
    *(uint8_t*)0x7fff001fef29 = t159;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t160;
    *(uint8_t*)0x7fff001fef3e = t161;
    *(uint8_t*)0x7fff001fef3d = t162;
    *(uint8_t*)0x7fff001fef3c = t163;
    *(uint8_t*)0x7fff001fef3b = t164;
    *(uint8_t*)0x7fff001fef3a = t165;
    *(uint8_t*)0x7fff001fef39 = t166;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t167;
    *(uint8_t*)0x7fff001fef46 = t168;
    *(uint8_t*)0x7fff001fef45 = t169;
    *(uint8_t*)0x7fff001fef44 = t170;
    *(uint8_t*)0x7fff001fef43 = t171;
    *(uint8_t*)0x7fff001fef42 = t172;
    *(uint8_t*)0x7fff001fef41 = t173;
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
    *(uint8_t*)0x7fff001fef67 = t174;
    *(uint8_t*)0x7fff001fef66 = t175;
    *(uint8_t*)0x7fff001fef65 = t176;
    *(uint8_t*)0x7fff001fef64 = t177;
    *(uint8_t*)0x7fff001fef63 = t178;
    *(uint8_t*)0x7fff001fef62 = t179;
    *(uint8_t*)0x7fff001fef61 = t180;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t181;
    *(uint8_t*)0x7fff001fef96 = t182;
    *(uint8_t*)0x7fff001fef95 = t183;
    *(uint8_t*)0x7fff001fef94 = t184;
    *(uint8_t*)0x7fff001fef93 = t185;
    *(uint8_t*)0x7fff001fef92 = t186;
    *(uint8_t*)0x7fff001fef91 = t187;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t188;
    *(uint8_t*)0x7fff001fef9e = t189;
    *(uint8_t*)0x7fff001fef9d = t190;
    *(uint8_t*)0x7fff001fef9c = t191;
    *(uint8_t*)0x7fff001fef9b = t192;
    *(uint8_t*)0x7fff001fef9a = t193;
    *(uint8_t*)0x7fff001fef99 = t194;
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
    *(uint8_t*)0x7fff001fefb7 = t195;
    *(uint8_t*)0x7fff001fefb6 = t196;
    *(uint8_t*)0x7fff001fefb5 = t197;
    *(uint8_t*)0x7fff001fefb4 = t198;
    *(uint8_t*)0x7fff001fefb3 = t199;
    *(uint8_t*)0x7fff001fefb2 = t200;
    *(uint8_t*)0x7fff001fefb1 = t201;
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

    // 0x1403fce22: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bc8579: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bc858a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c80c8c: push rbp
    *(uint8_t*)0x7fff001fee37 = t174;
    *(uint8_t*)0x7fff001fee36 = t175;
    *(uint8_t*)0x7fff001fee35 = t176;
    *(uint8_t*)0x7fff001fee34 = t177;
    *(uint8_t*)0x7fff001fee33 = t178;
    *(uint8_t*)0x7fff001fee32 = t179;
    *(uint8_t*)0x7fff001fee31 = t180;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c80cb3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7c09fafa9b40e97;

    // 0x140c80cb9: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2813;

    // 0x140c80ccc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7c09fafa9b40e98;

    // 0x140c80cd5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2843;

    // 0x140c80cf2: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x140c80d16: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x140c80d27: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfef4675bd3fadaba;

    // 0x140c80d66: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2858;

    // 0x140c80d90: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3042;

    // 0x140c80dfc: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c80e06: cmp rsi, r11
    *(bytes<0>*)<sym> = v3152;

    // 0x140c80e2f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x9b;
    *(uint8_t*)0x7fff001fed76 = 0x24;
    *(uint8_t*)0x7fff001fed75 = 0x35;
    *(uint8_t*)0x7fff001fed74 = 0x15;
    *(uint8_t*)0x7fff001fed73 = 0x4a;
    *(uint8_t*)0x7fff001fed72 = 0xc0;
    *(uint8_t*)0x7fff001fed71 = 0x59;
    *(uint64_t*)0x7fff001fed70 = v3243;

    // 0x140c80e6a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x83;
    *(uint8_t*)0x7fff001fee1e = 0x10;
    *(uint8_t*)0x7fff001fee1d = 0xef;
    *(uint8_t*)0x7fff001fee1c = 0x3d;
    *(uint8_t*)0x7fff001fee1b = 0x13;
    *(uint8_t*)0x7fff001fee1a = 0x9f;
    *(uint8_t*)0x7fff001fee19 = 0x25;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x140c80f07: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140c80f54: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t202;
    *(uint8_t*)0x7fff001fed6e = t203;
    *(uint8_t*)0x7fff001fed6d = t204;
    *(uint8_t*)0x7fff001fed6c = t205;
    *(uint8_t*)0x7fff001fed6b = t206;
    *(uint8_t*)0x7fff001fed6a = t207;
    *(uint8_t*)0x7fff001fed69 = t208;
    *(uint64_t*)0x7fff001fed68 = v3368;

    // 0x140c80f97: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2944;

    // 0x140c80fa2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x9b;
    *(uint8_t*)0x7fff001fedde = 0x24;
    *(uint8_t*)0x7fff001feddd = 0x35;
    *(uint8_t*)0x7fff001feddc = 0x15;
    *(uint8_t*)0x7fff001feddb = 0x4a;
    *(uint8_t*)0x7fff001fedda = 0xc0;
    *(uint8_t*)0x7fff001fedd9 = 0x59;
    *(uint64_t*)0x7fff001fedd8 = v3678;

    // 0x140c80faa: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3697;

    // 0x140c80fb2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3712;

    // 0x140c80fba: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3727;

    // 0x140c81001: cmp r13, rcx
    *(bytes<0>*)<sym> = t209;

    // 0x140c8100c: and eax, r15d
    *(bytes<0>*)<sym> = t210;

    // 0x140c8107c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3952;

    // 0x140c81090: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t211;
    *(uint8_t*)0x7fff001feda6 = t212;
    *(uint8_t*)0x7fff001feda5 = t213;
    *(uint8_t*)0x7fff001feda4 = t214;
    *(uint8_t*)0x7fff001feda3 = t215;
    *(uint8_t*)0x7fff001feda2 = t216;
    *(uint8_t*)0x7fff001feda1 = t217;
    *(uint64_t*)0x7fff001feda0 = v3842;

    // 0x140c810b7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4028;

    // 0x140c810ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4115;

    // 0x140c81148: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0xa;
    *(uint8_t*)0x7fff001fee26 = 0x71;
    *(uint8_t*)0x7fff001fee25 = 0x88;
    *(uint8_t*)0x7fff001fee24 = 0x51;
    *(uint8_t*)0x7fff001fee23 = 0xb0;
    *(uint8_t*)0x7fff001fee22 = 0xba;
    *(uint8_t*)0x7fff001fee21 = 0x20;
    *(uint64_t*)0x7fff001fee20 = v4187;

    // 0x140c81150: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t218;
    *(uint8_t*)0x7fff001fedc6 = t219;
    *(uint8_t*)0x7fff001fedc5 = t220;
    *(uint8_t*)0x7fff001fedc4 = t221;
    *(uint8_t*)0x7fff001fedc3 = t222;
    *(uint8_t*)0x7fff001fedc2 = t223;
    *(uint8_t*)0x7fff001fedc1 = t224;
    *(uint64_t*)0x7fff001fedc0 = v4200;

    // 0x140c81158: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t225;
    *(uint8_t*)0x7fff001fedbe = t226;
    *(uint8_t*)0x7fff001fedbd = t227;
    *(uint8_t*)0x7fff001fedbc = t228;
    *(uint8_t*)0x7fff001fedbb = t229;
    *(uint8_t*)0x7fff001fedba = t230;
    *(uint8_t*)0x7fff001fedb9 = t231;
    *(uint64_t*)0x7fff001fedb8 = v4213;

    // 0x140c8116a: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v4228;

    // 0x140c81178: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t232;
    *(uint8_t*)0x7fff001fedae = t233;
    *(uint8_t*)0x7fff001fedad = t234;
    *(uint8_t*)0x7fff001fedac = t235;
    *(uint8_t*)0x7fff001fedab = t236;
    *(uint8_t*)0x7fff001fedaa = t237;
    *(uint8_t*)0x7fff001feda9 = t238;
    *(uint64_t*)0x7fff001feda8 = v4241;

    // 0x140c81186: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4254;

    // 0x140c81194: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t239;
    *(uint8_t*)0x7fff001fed96 = t240;
    *(uint8_t*)0x7fff001fed95 = t241;
    *(uint8_t*)0x7fff001fed94 = t242;
    *(uint8_t*)0x7fff001fed93 = t243;
    *(uint8_t*)0x7fff001fed92 = t244;
    *(uint8_t*)0x7fff001fed91 = t245;
    *(uint64_t*)0x7fff001fed90 = v4267;

    // 0x140c811a2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t246;
    *(uint8_t*)0x7fff001fedce = t247;
    *(uint8_t*)0x7fff001fedcd = t248;
    *(uint8_t*)0x7fff001fedcc = t249;
    *(uint8_t*)0x7fff001fedcb = t250;
    *(uint8_t*)0x7fff001fedca = t251;
    *(uint8_t*)0x7fff001fedc9 = t252;
    *(uint64_t*)0x7fff001fedc8 = v4280;

    // 0x140c811ae: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0x9b;
    *(uint8_t*)0x7fff001ff00e = 0x24;
    *(uint8_t*)0x7fff001ff00d = 0x35;
    *(uint8_t*)0x7fff001ff00c = 0x15;
    *(uint8_t*)0x7fff001ff00b = 0x4a;
    *(uint8_t*)0x7fff001ff00a = 0xc0;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v4295;

    // 0x140c811d0: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7e8dd0b85f1acce4;

    // 0x140c811d7: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4359;

    // 0x140c81345: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4785;

    // 0x140c81351: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4800;

    // 0x140c8135d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4815;

    // 0x140c813d1: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4868;

    // 0x140c813f1: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t253;
    *(uint8_t*)0x7fff001fee2e = t254;
    *(uint8_t*)0x7fff001fee2d = t255;
    *(uint8_t*)0x7fff001fee2c = t256;
    *(uint8_t*)0x7fff001fee2b = t257;
    *(uint8_t*)0x7fff001fee2a = t258;
    *(uint8_t*)0x7fff001fee29 = t259;
    *(uint64_t*)0x7fff001fee28 = v5019;

    // 0x140c8143e: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t260;
    *(uint8_t*)0x7fff001fee46 = t261;
    *(uint8_t*)0x7fff001fee45 = t262;
    *(uint8_t*)0x7fff001fee44 = t263;
    *(uint8_t*)0x7fff001fee43 = t264;
    *(uint8_t*)0x7fff001fee42 = t265;
    *(uint8_t*)0x7fff001fee41 = t266;
    *(uint64_t*)0x7fff001fee40 = v4988;

    // 0x140c81441: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
    *(uint64_t*)0x7fff001fee48 = v5114;

    // 0x140c8150a: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
    *(uint64_t*)0x7fff001fee70 = v5295;

    // 0x140c8152a: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5328;

    // 0x140c8154d: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v5359;

    // 0x140c81579: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x9b;
    *(uint8_t*)0x7fff001fef36 = 0x24;
    *(uint8_t*)0x7fff001fef35 = 0x35;
    *(uint8_t*)0x7fff001fef34 = 0x15;
    *(uint8_t*)0x7fff001fef33 = 0x4a;
    *(uint8_t*)0x7fff001fef32 = 0xc0;
    *(uint8_t*)0x7fff001fef31 = 0x59;
    *(uint64_t*)0x7fff001fef30 = v5422;

    // 0x140c8159c: mov qword ptr [r14 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5453;

    // 0x140c815b8: mov qword ptr [r14 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v5488;

    // 0x140c815c3: mov qword ptr [r14 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
    *(uint64_t*)0x7fff001fef98 = v5507;

    // 0x140c81615: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
    *(uint64_t*)0x7fff001fefb0 = v5574;

    // 0x140c8164a: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x6c;
    *(uint8_t*)0x7fff001fefde = 0x65;
    *(uint8_t*)0x7fff001fefdd = 0x8;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x3c;
    *(uint8_t*)0x7fff001fefda = 0x7f;
    *(uint8_t*)0x7fff001fefd9 = 0xbe;
    *(uint64_t*)0x7fff001fefd8 = v5639;

    // 0x140c816a1: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t309;
    *(uint8_t*)0x7fff001fefe6 = t310;
    *(uint8_t*)0x7fff001fefe5 = t311;
    *(uint8_t*)0x7fff001fefe4 = t312;
    *(uint8_t*)0x7fff001fefe3 = t313;
    *(uint8_t*)0x7fff001fefe2 = t314;
    *(uint8_t*)0x7fff001fefe1 = t315;
    *(uint64_t*)0x7fff001fefe0 = v5731;

    // 0x140c816b7: mov qword ptr [r10 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x46;
    *(uint8_t*)0x7fff001fefe9 = 0xd2;
    *(uint64_t*)0x7fff001fefe8 = v5762;

    // 0x14045badb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xba;
    *(uint64_t*)0x7fff001fee38 = 0x14045bae0;

    // 0x14045bae8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xba;
    *(uint64_t*)0x7fff001feff8 = 0x14045baec;

    // 0x9b2435154ac07330: add byte ptr [rax], al
    *(uint8_t*)0x9b2435154ac05964 = 0x3c;
```
