# Devirtualized pseudocode — chain driver_140414f9d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140414f9d` |
| seed | `0x8f40b6678c55cd11` |
| insns_emulated | `3238` |
| expected_insns | `586` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd94a0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 570 |
| raw mem_writes | 6040 |
| stmts after lifting | 1514 |
| constant-only writes before fold | 875 |
| constant-only writes after fold  | 875 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 396 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd94a2
```

## CSE common sub-expressions

```
    t1 = (v3328 ^ v3326)
    t2 = (v3330 * v3326)
    t3 = (v3341 >> 0x3c)
    t4 = (v3350 >> 0x20)
    t5 = (v3352 >> (zext<64>(extract<7:0>(v3343)) & 0x3f))
    t6 = (v3359 ^ v3337)
    t7 = (v3384 * v3326)
    t8 = (v3397 ^ v3395)
    t9 = (v3399 * v3395)
   t10 = (v3410 >> 0x3c)
   t11 = (v3419 >> 0x20)
   t12 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t13 = (v3428 ^ v3406)
   t14 = (v3435 * v3395)
   t15 = (v3442 ^ v3391)
   t16 = (v3453 ^ v3446)
   t17 = (v3464 ^ v3462)
   t18 = (v3466 * v3462)
   t19 = (v3477 >> 0x3c)
   t20 = (v3486 >> 0x20)
   t21 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t22 = (v3495 ^ v3473)
   t23 = (v3502 * v3462)
   t24 = (v3509 ^ v3391)
   t25 = (v3520 ^ v3513)
   t26 = (v3522 | v3455)
   t27 = concat(0x0, ((v3541 == 1) ? 0x1 : 0x0))
   t28 = (v3547 ^ v3545)
   t29 = (v3549 * v3545)
   t30 = (v3560 >> 0x3c)
   t31 = (v3569 >> 0x20)
   t32 = (v3571 >> (zext<64>(extract<7:0>(v3562)) & 0x3f))
   t33 = (v3578 ^ v3556)
   t34 = (v3585 * v3545)
   t35 = (v3592 ^ v3391)
   t36 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3617)
   t38 = (v3697 * v3618)
   t39 = (v3699 + v2390)
   t40 = (v3301 ^ v3837)
   t41 = (v3839 * v3837)
   t42 = (v3850 >> 0x3c)
   t43 = (v3859 >> 0x20)
   t44 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t45 = (v3868 ^ v3846)
   t46 = (v3885 * v3837)
   t47 = (v3892 ^ v3391)
   t48 = (v4111 + v3903)
   t49 = (v4113 * v3703)
   t50 = (v4149 - v4121)
   t51 = (v4326 - v4333)
   t52 = (v4389 + v4341)
   t53 = (v4403 - v4333)
   t54 = (v4762 - v4333)
   t55 = (v4793 + v4785)
   t56 = (v4333 + v3735)
   t57 = (v4827 + v4819)
   t58 = (v4888 * v4896)
   t59 = (v4913 * v4896)
   t60 = (v4953 * v4946)
   t61 = (v5003 - v5001)
   t62 = (v5005 * v4946)
   t63 = (v5013 + v5001)
   t64 = (v5040 - v5001)
   t65 = (v5052 + v5044)
   t66 = (v5038 - v5001)
   t67 = (v5077 + v5064)
   t68 = (v5105 + v5097)
   t69 = (v4928 * v3678)
   t70 = (v5142 - v5138)
   t71 = (v5158 + v5150)
   t72 = (v5182 - v5138)
   t73 = (v5198 + v5190)
   t74 = (v5208 + v4915)
   t75 = (v5230 + v5222)
   t76 = (v5252 + v5244)
   t77 = (v5274 + v5266)
   t78 = (v5336 + v3366)
   t79 = (v5346 * v5001)
   t80 = (v5348 - v5338)
   t81 = (v5001 - v5338)
   t82 = -(v5338)
   t83 = (v5484 + v5486)
   t84 = (v5490 - v5488)
   t85 = (v5514 - v5512)
   t86 = (v5536 + v5528)
   t87 = (v5618 + v5610)
   t88 = (v5620 + v4854)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2403)
  t153 = extract<55:48>(v2403)
  t154 = extract<47:40>(v2403)
  t155 = extract<39:32>(v2403)
  t156 = extract<31:24>(v2403)
  t157 = extract<23:16>(v2403)
  t158 = extract<15:8>(v2403)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = (v3596 - v3603)
  t174 = (extract<31:0>(v3615) & extract<31:0>(v3543))
  t175 = extract<63:56>(v3659)
  t176 = extract<55:48>(v3659)
  t177 = extract<47:40>(v3659)
  t178 = extract<39:32>(v3659)
  t179 = extract<31:24>(v3659)
  t180 = extract<23:16>(v3659)
  t181 = extract<15:8>(v3659)
  t182 = extract<63:56>(v3678)
  t183 = extract<55:48>(v3678)
  t184 = extract<47:40>(v3678)
  t185 = extract<39:32>(v3678)
  t186 = extract<31:24>(v3678)
  t187 = extract<23:16>(v3678)
  t188 = extract<15:8>(v3678)
  t189 = extract<63:56>(v3618)
  t190 = extract<55:48>(v3618)
  t191 = extract<47:40>(v3618)
  t192 = extract<39:32>(v3618)
  t193 = extract<31:24>(v3617)
  t194 = extract<23:16>(v3617)
  t195 = extract<15:8>(v3617)
  t196 = extract<63:56>(v3716)
  t197 = extract<55:48>(v3716)
  t198 = extract<47:40>(v3716)
  t199 = extract<39:32>(v3716)
  t200 = extract<31:24>(v3716)
  t201 = extract<23:16>(v3716)
  t202 = extract<15:8>(v3716)
  t203 = extract<63:56>(v3748)
  t204 = extract<55:48>(v3748)
  t205 = extract<47:40>(v3748)
  t206 = extract<39:32>(v3748)
  t207 = extract<31:24>(v3748)
  t208 = extract<23:16>(v3748)
  t209 = extract<15:8>(v3748)
  t210 = extract<63:56>(v3761)
  t211 = extract<55:48>(v3761)
  t212 = extract<47:40>(v3761)
  t213 = extract<39:32>(v3761)
  t214 = extract<31:24>(v3761)
  t215 = extract<23:16>(v3761)
  t216 = extract<15:8>(v3761)
  t217 = extract<63:56>(v3896)
  t218 = extract<55:48>(v3896)
  t219 = extract<47:40>(v3896)
  t220 = extract<39:32>(v3896)
  t221 = extract<31:24>(v3896)
  t222 = extract<23:16>(v3896)
  t223 = extract<15:8>(v3896)
  t224 = extract<63:56>(v4854)
  t225 = extract<55:48>(v4854)
  t226 = extract<47:40>(v4854)
  t227 = extract<39:32>(v4854)
  t228 = extract<31:24>(v4854)
  t229 = extract<23:16>(v4854)
  t230 = extract<15:8>(v4854)
  t231 = extract<63:56>(v4898)
  t232 = extract<55:48>(v4898)
  t233 = extract<47:40>(v4898)
  t234 = extract<39:32>(v4898)
  t235 = extract<31:24>(v4898)
  t236 = extract<23:16>(v4898)
  t237 = extract<15:8>(v4898)
  t238 = extract<63:56>(v4982)
  t239 = extract<55:48>(v4982)
  t240 = extract<47:40>(v4982)
  t241 = extract<39:32>(v4982)
  t242 = extract<31:24>(v4982)
  t243 = extract<23:16>(v4982)
  t244 = extract<15:8>(v4982)
  t245 = extract<63:56>(v5017)
  t246 = extract<55:48>(v5017)
  t247 = extract<47:40>(v5017)
  t248 = extract<39:32>(v5017)
  t249 = extract<31:24>(v5017)
  t250 = extract<23:16>(v5017)
  t251 = extract<15:8>(v5017)
  t252 = extract<63:56>(v5315)
  t253 = extract<55:48>(v5315)
  t254 = extract<47:40>(v5315)
  t255 = extract<39:32>(v5315)
  t256 = extract<31:24>(v5315)
  t257 = extract<23:16>(v5315)
  t258 = extract<15:8>(v5315)
  t259 = extract<63:56>(v5430)
  t260 = extract<55:48>(v5430)
  t261 = extract<47:40>(v5430)
  t262 = extract<39:32>(v5430)
  t263 = extract<31:24>(v5430)
  t264 = extract<23:16>(v5430)
  t265 = extract<15:8>(v5430)
  t266 = extract<63:56>(v5465)
  t267 = extract<55:48>(v5465)
  t268 = extract<47:40>(v5465)
  t269 = extract<39:32>(v5465)
  t270 = extract<31:24>(v5465)
  t271 = extract<23:16>(v5465)
  t272 = extract<15:8>(v5465)
  t273 = extract<63:56>(v5546)
  t274 = extract<55:48>(v5546)
  t275 = extract<47:40>(v5546)
  t276 = extract<39:32>(v5546)
  t277 = extract<31:24>(v5546)
  t278 = extract<23:16>(v5546)
  t279 = extract<15:8>(v5546)
  t280 = extract<7:0>(v5694)
  t281 = (0x2 * extract<7:0>(v5694))
  t282 = (0x3 * extract<7:0>(v5694))
  t283 = (0x4 * extract<7:0>(v5694))
  t284 = (0x5 * extract<7:0>(v5694))
  t285 = (0x6 * extract<7:0>(v5694))
  t286 = (0x7 * extract<7:0>(v5694))
  t287 = (0x8 * extract<7:0>(v5694))
  t288 = (0x9 * extract<7:0>(v5694))
  t289 = (0xa * extract<7:0>(v5694))
  t290 = (0xb * extract<7:0>(v5694))
  t291 = (0xc * extract<7:0>(v5694))
  t292 = (0xd * extract<7:0>(v5694))
  t293 = (0xe * extract<7:0>(v5694))
  t294 = (0xf * extract<7:0>(v5694))
  t295 = (0x10 * extract<7:0>(v5694))
  t296 = (0x11 * extract<7:0>(v5694))
  t297 = (0x12 * extract<7:0>(v5694))
  t298 = (0x13 * extract<7:0>(v5694))
  t299 = (0x14 * extract<7:0>(v5694))
  t300 = (0x15 * extract<7:0>(v5694))
  t301 = (0x16 * extract<7:0>(v5694))
  t302 = (0x17 * extract<7:0>(v5694))
  t303 = (0x18 * extract<7:0>(v5694))
  t304 = (0x19 * extract<7:0>(v5694))
  t305 = (0x1a * extract<7:0>(v5694))
  t306 = (0x1b * extract<7:0>(v5694))
  t307 = (0x1c * extract<7:0>(v5694))
  t308 = (0x1d * extract<7:0>(v5694))
  t309 = (0x1e * extract<7:0>(v5694))
  t310 = (0x1f * extract<7:0>(v5694))
  t311 = (0x20 * extract<7:0>(v5694))
  t312 = (0x21 * extract<7:0>(v5694))
  t313 = (0x22 * extract<7:0>(v5694))
  t314 = (0x23 * extract<7:0>(v5694))
  t315 = (0x24 * extract<7:0>(v5694))
  t316 = (0x25 * extract<7:0>(v5694))
  t317 = (0x26 * extract<7:0>(v5694))
  t318 = (0x27 * extract<7:0>(v5694))
  t319 = (0x28 * extract<7:0>(v5694))
  t320 = (0x29 * extract<7:0>(v5694))
  t321 = (0x2a * extract<7:0>(v5694))
  t322 = (0x2b * extract<7:0>(v5694))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142513b59: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ffdd9a: mov rbp, rsp
    rbp = v2770;

    // 0x140ffdda4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140ffddb0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140ffdde0: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140ffde03: add rsi, rax
    rsi = v2859;

    // 0x140ffde0f: mov r8, rdx
    r8 = v2857;

    // 0x140ffde23: mov r9, rax
    r9 = v2925;

    // 0x140ffde2a: add r9, r10
    r9 = v2921;

    // 0x140ffde2d: mov rbx, rdx
    rbx = v2857;

    // 0x140ffde30: mov r13, rdx
    r13 = v2857;

    // 0x140ffde45: mov rdx, rdi
    rdx = v2975;

    // 0x140ffde4c: add rdx, r9
    rdx = v2938;

    // 0x140ffde69: mov r14, rdx
    r14 = v2988;

    // 0x140ffde6f: add rdx, r11
    rdx = v3012;

    // 0x140ffde72: add r14, r14
    r14 = v3016;

    // 0x140ffde79: mov r12, rdx
    r12 = v3023;

    // 0x140ffde7c: sub rdx, r14
    rdx = v3023;

    // 0x140ffde8f: mov r11, r12
    r11 = v3062;

    // 0x140ffdea0: mov rsi, rcx
    rsi = v3005;

    // 0x140ffdea7: mov r14, r13
    r14 = v2948;

    // 0x140ffdf1e: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x140ffdf22: mov rax, qword ptr [r10 + 0x158]
    rax = v2059;

    // 0x140ffdf3f: mov r8, rax
    r8 = v3301;

    // 0x140ffdf42: xor r8, rdi
    r8 = t1;

    // 0x140ffdf45: imul r8, rdi
    r8 = t2;

    // 0x140ffdf49: mov rcx, r8
    rcx = v3337;

    // 0x140ffdf4c: shr rcx, 0x3c
    rcx = t3;

    // 0x140ffdf50: mov rbx, r8
    rbx = v3337;

    // 0x140ffdf53: shr rbx, 0x20
    rbx = t4;

    // 0x140ffdf57: shr rbx, cl
    rbx = t5;

    // 0x140ffdf61: xor rbx, r8
    rbx = t6;

    // 0x140ffdf64: imul rbx, rdi
    rbx = t7;

    // 0x140ffdf72: mov rdi, rax
    rdi = v3301;

    // 0x140ffdf75: xor rdi, rdx
    rdi = t8;

    // 0x140ffdf78: imul rdi, rdx
    rdi = t9;

    // 0x140ffdf7c: mov rcx, rdi
    rcx = v3406;

    // 0x140ffdf7f: shr rcx, 0x3c
    rcx = t10;

    // 0x140ffdf83: mov r8, rdi
    r8 = v3406;

    // 0x140ffdf86: shr r8, 0x20
    r8 = t11;

    // 0x140ffdf8a: shr r8, cl
    r8 = t12;

    // 0x140ffdf8d: xor r8, rdi
    r8 = t13;

    // 0x140ffdf90: imul r8, rdx
    r8 = t14;

    // 0x140ffdf94: xor r8, rbx
    r8 = t15;

    // 0x140ffdfa1: xor rdi, r8
    rdi = t16;

    // 0x140ffdfae: mov r8, rax
    r8 = v3301;

    // 0x140ffdfb1: xor r8, rdx
    r8 = t17;

    // 0x140ffdfb4: imul r8, rdx
    r8 = t18;

    // 0x140ffdfb8: mov rcx, r8
    rcx = v3473;

    // 0x140ffdfbb: shr rcx, 0x3c
    rcx = t19;

    // 0x140ffdfbf: mov r9, r8
    r9 = v3473;

    // 0x140ffdfc2: shr r9, 0x20
    r9 = t20;

    // 0x140ffdfc6: shr r9, cl
    r9 = t21;

    // 0x140ffdfc9: xor r9, r8
    r9 = t22;

    // 0x140ffdfcc: imul r9, rdx
    r9 = t23;

    // 0x140ffdfd0: xor r9, rbx
    r9 = t24;

    // 0x140ffdfdd: xor rcx, r9
    rcx = t25;

    // 0x140ffdfe2: or rcx, rdi
    rcx = t26;

    // 0x140ffdfe5: sete dl
    rdx = t27;

    // 0x140ffdff2: mov r8, rax
    r8 = v3301;

    // 0x140ffdff5: xor r8, rdi
    r8 = t28;

    // 0x140ffdff8: imul r8, rdi
    r8 = t29;

    // 0x140ffdffc: mov rcx, r8
    rcx = v3556;

    // 0x140ffdfff: shr rcx, 0x3c
    rcx = t30;

    // 0x140ffe003: mov r9, r8
    r9 = v3556;

    // 0x140ffe006: shr r9, 0x20
    r9 = t31;

    // 0x140ffe00a: shr r9, cl
    r9 = t32;

    // 0x140ffe00d: xor r9, r8
    r9 = t33;

    // 0x140ffe010: imul r9, rdi
    r9 = t34;

    // 0x140ffe014: xor r9, rbx
    r9 = t35;

    // 0x140ffe02a: sete r12b
    r12 = t36;

    // 0x140ffe02e: and r12d, edx
    r12 = t37;

    // 0x140ffe03b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x140ffe056: mov r8, qword ptr [r10 + 8]
    r8 = v2048;

    // 0x140ffe05a: add r8, rdi
    r8 = v3657;

    // 0x140ffe061: add rdi, qword ptr [r10 + 0x170]
    rdi = v2049;

    // 0x140ffe079: imul rdi, r12
    rdi = t38;

    // 0x140ffe07d: mov r14, r12
    r14 = v3618;

    // 0x140ffe084: add rdi, qword ptr [r10 + 0xc0]
    rdi = t39;

    // 0x140ffe092: mov rdi, qword ptr [r10]
    rdi = v2710;

    // 0x140ffe099: mov rdi, qword ptr [r10 + 0x30]
    rdi = v2050;

    // 0x140ffe0a4: mov rdi, qword ptr [r10 + 0x50]
    rdi = v2054;

    // 0x140ffe0b9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2891;

    // 0x140ffe0e6: mov rdx, r15
    rdx = v3817;

    // 0x140ffe0fa: xor rax, rdi
    rax = t40;

    // 0x140ffe0fd: imul rax, rdi
    rax = t41;

    // 0x140ffe101: mov rcx, rax
    rcx = v3846;

    // 0x140ffe104: shr rcx, 0x3c
    rcx = t42;

    // 0x140ffe108: mov r8, rax
    r8 = v3846;

    // 0x140ffe10b: shr r8, 0x20
    r8 = t43;

    // 0x140ffe10f: shr r8, cl
    r8 = t44;

    // 0x140ffe11f: xor r8, rax
    r8 = t45;

    // 0x140ffe122: imul r8, rdi
    r8 = t46;

    // 0x140ffe126: xor r8, rbx
    r8 = t47;

    // 0x140ffe129: mov r10, r8
    r10 = v3896;

    // 0x140ffe13a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2857;

    // 0x140ffe13e: mov rdx, r9
    rdx = v3918;

    // 0x140ffe141: xor rdx, rax
    rdx = v3916;

    // 0x140ffe148: mov rcx, rdx
    rcx = v3929;

    // 0x140ffe14f: mov r13, rdx
    r13 = v3929;

    // 0x140ffe163: mov r8, r9
    r8 = v3918;

    // 0x140ffe166: mov rbx, r9
    rbx = v3918;

    // 0x140ffe169: xor r8, rdi
    r8 = v3958;

    // 0x140ffe170: mov rcx, r8
    rcx = v3971;

    // 0x140ffe177: mov r9, r8
    r9 = v3971;

    // 0x140ffe17e: shr r9, cl
    r9 = v3986;

    // 0x140ffe1a9: mov r9, rbx
    r9 = v3962;

    // 0x140ffe1ac: mov rdx, rbx
    rdx = v3962;

    // 0x140ffe1af: xor rdx, rax
    rdx = v4038;

    // 0x140ffe1b6: mov rcx, rdx
    rcx = v4051;

    // 0x140ffe1bd: mov r8, rdx
    r8 = v4051;

    // 0x140ffe1ec: add rax, r10
    rax = t48;

    // 0x140ffe1ef: imul rax, r14
    rax = t49;

    // 0x140ffe1f6: mov r14, r11
    r14 = v3627;

    // 0x140ffe1f9: mov r10, qword ptr [rbp - 8]
    r10 = v2844;

    // 0x140ffe20e: sub rdx, rax
    rdx = t50;

    // 0x140ffe225: mov r8, r9
    r8 = v4040;

    // 0x140ffe228: mov r11, r9
    r11 = v4040;

    // 0x140ffe22b: xor r8, rdi
    r8 = v4172;

    // 0x140ffe232: mov rcx, r8
    rcx = v4185;

    // 0x140ffe239: mov r9, r8
    r9 = v4185;

    // 0x140ffe24d: mov rbx, r10
    rbx = v4225;

    // 0x140ffe26e: mov r9, rdi
    r9 = v4262;

    // 0x140ffe27b: xor r11, rsi
    r11 = v4266;

    // 0x140ffe282: mov rcx, r11
    rcx = v4275;

    // 0x140ffe289: mov rdi, r11
    rdi = v4275;

    // 0x140ffe299: mov rbx, r9
    rbx = v4306;

    // 0x140ffe2a6: add rdx, rax
    rdx = v4121;

    // 0x140ffe2a9: sub rdi, rdx
    rdi = t51;

    // 0x140ffe2b6: mov r9, r10
    r9 = v4260;

    // 0x140ffe2b9: xor r9, r8
    r9 = v4349;

    // 0x140ffe2c0: mov rcx, r9
    rcx = v4360;

    // 0x140ffe2c7: mov rax, r9
    rax = v4360;

    // 0x140ffe2db: add rsi, rdi
    rsi = t52;

    // 0x140ffe2ec: sub rdi, rdx
    rdi = t53;

    // 0x140ffe2ef: sub rdi, rsi
    rdi = v4405;

    // 0x140ffe303: mov r9, r10
    r9 = v4260;

    // 0x140ffe306: mov r11, r10
    r11 = v4260;

    // 0x140ffe309: xor r9, r8
    r9 = v4432;

    // 0x140ffe310: mov rcx, r9
    rcx = v4445;

    // 0x140ffe317: mov r10, r9
    r10 = v4445;

    // 0x140ffe342: mov r10, r11
    r10 = v4436;

    // 0x140ffe345: mov r13, r11
    r13 = v4436;

    // 0x140ffe348: xor r10, r9
    r10 = v4501;

    // 0x140ffe34f: mov rcx, r10
    rcx = v4514;

    // 0x140ffe356: mov r11, r10
    r11 = v4514;

    // 0x140ffe39d: mov r10, r13
    r10 = v4505;

    // 0x140ffe3a4: xor r10, r9
    r10 = v4612;

    // 0x140ffe3ab: mov rcx, r10
    rcx = v4634;

    // 0x140ffe3b2: mov r11, r10
    r11 = v4634;

    // 0x140ffe3da: mov r14, r9
    r14 = v4698;

    // 0x140ffe3e7: mov r10, r13
    r10 = v4505;

    // 0x140ffe3ea: xor r10, r9
    r10 = v4702;

    // 0x140ffe3f1: mov rcx, r10
    rcx = v4713;

    // 0x140ffe3f8: mov r11, r10
    r11 = v4713;

    // 0x140ffe413: sub r11, rdx
    r11 = t54;

    // 0x140ffe416: sub r11, rsi
    r11 = v4769;

    // 0x140ffe419: sub r11, rdi
    r11 = v4777;

    // 0x140ffe426: add rax, r11
    rax = t55;

    // 0x140ffe429: add rdx, qword ptr [rbp - 0x40]
    rdx = t56;

    // 0x140ffe42d: add rdx, rsi
    rdx = v4803;

    // 0x140ffe430: add rdx, rdi
    rdx = v4811;

    // 0x140ffe43d: add rcx, rdx
    rcx = t57;

    // 0x140ffe444: mov rdx, r14
    rdx = v4744;

    // 0x140ffe44b: add rcx, rax
    rcx = v4829;

    // 0x140ffe452: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2673;

    // 0x140ffe459: mov rax, qword ptr [rbp - 0x10]
    rax = v2857;

    // 0x140ffe461: mov r10, qword ptr [rbp - 0x78]
    r10 = v3618;

    // 0x140ffe465: imul rax, r10
    rax = t58;

    // 0x140ffe477: imul rdi, r10
    rdi = t59;

    // 0x140ffe47b: mov r13, qword ptr [rbp - 0x80]
    r13 = v4131;

    // 0x140ffe47f: or r10, r13
    r10 = v4896;

    // 0x140ffe482: or r10, rbx
    r10 = v4921;

    // 0x140ffe485: mov rax, r10
    rax = v4928;

    // 0x140ffe488: mov r14, qword ptr [rbp - 8]
    r14 = v4579;

    // 0x140ffe48c: or rax, r14
    rax = v4935;

    // 0x140ffe48f: or rax, rdx
    rax = v4939;

    // 0x140ffe492: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3659;

    // 0x140ffe496: imul rdx, rax
    rdx = t60;

    // 0x140ffe4a4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3629;

    // 0x140ffe4b2: add rdx, r8
    rdx = v4955;

    // 0x140ffe4b9: mov r9, qword ptr [rbp - 0x88]
    r9 = v3761;

    // 0x140ffe4c0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3748;

    // 0x140ffe4c7: sub rdx, r9
    rdx = t61;

    // 0x140ffe4ca: imul rdx, rax
    rdx = t62;

    // 0x140ffe4ce: add rdx, r9
    rdx = t63;

    // 0x140ffe4df: mov r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x140ffe4e7: sub rax, r9
    rax = t64;

    // 0x140ffe4f4: add rdx, rax
    rdx = t65;

    // 0x140ffe513: sub r8, r9
    r8 = t66;

    // 0x140ffe516: add r8, rax
    r8 = t67;

    // 0x140ffe51d: sub r8, rdx
    r8 = v5085;

    // 0x140ffe52a: add rax, r8
    rax = t68;

    // 0x140ffe535: add rax, rdx
    rax = v5093;

    // 0x140ffe538: imul r10, qword ptr [rbp - 0xa0]
    r10 = t69;

    // 0x140ffe543: sub rsi, r10
    rsi = t70;

    // 0x140ffe550: add rdx, rsi
    rdx = t71;

    // 0x140ffe556: mov rcx, r14
    rcx = v4937;

    // 0x140ffe55d: sub r15, rdx
    r15 = v5168;

    // 0x140ffe560: sub r15, r10
    r15 = t72;

    // 0x140ffe56d: add r11, r15
    r11 = t73;

    // 0x140ffe57a: add rsi, rdi
    rsi = t74;

    // 0x140ffe581: sub rdi, rsi
    rdi = v4915;

    // 0x140ffe58e: add r15, rdi
    r15 = t75;

    // 0x140ffe595: sub rdi, r15
    rdi = v5222;

    // 0x140ffe5a2: add r8, rdi
    r8 = t76;

    // 0x140ffe5a9: sub rdi, r8
    rdi = v5244;

    // 0x140ffe5b6: add rbx, rdi
    rbx = t77;

    // 0x140ffe5b9: mov r14, qword ptr [rbp - 0x60]
    r14 = v4744;

    // 0x140ffe5c5: or r14, rcx
    r14 = v5176;

    // 0x140ffe5c8: lea rdi, [rax + r9]
    rdi = v5001;

    // 0x140ffe5d3: add rax, rdi
    rax = v5301;

    // 0x140ffe5d6: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x140ffe5df: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4898;

    // 0x140ffe5e3: add rdi, qword ptr [rbp - 0x38]
    rdi = t78;

    // 0x140ffe5f1: imul rcx, r9
    rcx = t79;

    // 0x140ffe5f5: sub rcx, rdi
    rcx = t80;

    // 0x140ffe5fc: sub r9, rdi
    r9 = t81;

    // 0x140ffe5ff: sub r9, rcx
    r9 = v5364;

    // 0x140ffe607: mov rax, qword ptr [rbp - 0x70]
    rax = v4505;

    // 0x140ffe60b: sub rax, rdi
    rax = t82;

    // 0x140ffe60e: add rdi, rcx
    rdi = v5338;

    // 0x140ffe611: sub rax, rcx
    rax = v5386;

    // 0x140ffe614: add rdi, r9
    rdi = v5394;

    // 0x140ffe617: sub rax, r9
    rax = v5402;

    // 0x140ffe61e: add rax, rdi
    rax = v5410;

    // 0x140ffe629: add r10, qword ptr [rbp - 0x20]
    r10 = v5138;

    // 0x140ffe62d: add r10, rdx
    r10 = v5449;

    // 0x140ffe630: add r10, r11
    r10 = v5457;

    // 0x140ffe63b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3735;

    // 0x140ffe63f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3896;

    // 0x140ffe643: lea rax, [rdi + rdx]
    rax = t83;

    // 0x140ffe651: sub rcx, rax
    rcx = t84;

    // 0x140ffe658: add rdx, rcx
    rdx = v5486;

    // 0x140ffe65b: mov r10, rdx
    r10 = v5504;

    // 0x140ffe668: sub rdx, r10
    rdx = t85;

    // 0x140ffe670: add rcx, rax
    rcx = v5488;

    // 0x140ffe67d: add rax, rcx
    rax = t86;

    // 0x140ffe680: add rax, rdx
    rax = v5538;

    // 0x140ffe6a0: add rsi, qword ptr [rbp - 0xa8]
    rsi = v3716;

    // 0x140ffe6a7: add rsi, r15
    rsi = v5586;

    // 0x140ffe6aa: add rsi, r8
    rsi = v5594;

    // 0x140ffe6ad: add rsi, rbx
    rsi = v5602;

    // 0x140ffe6ba: add rax, rsi
    rax = t87;

    // 0x140ffe6bd: add rax, qword ptr [rbp - 0x68]
    rax = t88;

    // 0x140ffe6c8: pop rbp
    rbp = v2057;

    // 0x1403d848a: mov rsp, r12
    rsp = v5323;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4982;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5017;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5315;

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
    rax = v5430;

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
    rdx = v5465;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d849a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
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
    *(uint8_t*)0x7fff001fee77 = t96;
    *(uint8_t*)0x7fff001fee76 = t97;
    *(uint8_t*)0x7fff001fee75 = t98;
    *(uint8_t*)0x7fff001fee74 = t99;
    *(uint8_t*)0x7fff001fee73 = t100;
    *(uint8_t*)0x7fff001fee72 = t101;
    *(uint8_t*)0x7fff001fee71 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feecf = t110;
    *(uint8_t*)0x7fff001feece = t111;
    *(uint8_t*)0x7fff001feecd = t112;
    *(uint8_t*)0x7fff001feecc = t113;
    *(uint8_t*)0x7fff001feecb = t114;
    *(uint8_t*)0x7fff001feeca = t115;
    *(uint8_t*)0x7fff001feec9 = t116;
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
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001fef2f = t124;
    *(uint8_t*)0x7fff001fef2e = t125;
    *(uint8_t*)0x7fff001fef2d = t126;
    *(uint8_t*)0x7fff001fef2c = t127;
    *(uint8_t*)0x7fff001fef2b = t128;
    *(uint8_t*)0x7fff001fef2a = t129;
    *(uint8_t*)0x7fff001fef29 = t130;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t131;
    *(uint8_t*)0x7fff001fef3e = t132;
    *(uint8_t*)0x7fff001fef3d = t133;
    *(uint8_t*)0x7fff001fef3c = t134;
    *(uint8_t*)0x7fff001fef3b = t135;
    *(uint8_t*)0x7fff001fef3a = t136;
    *(uint8_t*)0x7fff001fef39 = t137;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t138;
    *(uint8_t*)0x7fff001fef46 = t139;
    *(uint8_t*)0x7fff001fef45 = t140;
    *(uint8_t*)0x7fff001fef44 = t141;
    *(uint8_t*)0x7fff001fef43 = t142;
    *(uint8_t*)0x7fff001fef42 = t143;
    *(uint8_t*)0x7fff001fef41 = t144;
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
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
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
    *(uint8_t*)0x7fff001fef97 = t152;
    *(uint8_t*)0x7fff001fef96 = t153;
    *(uint8_t*)0x7fff001fef95 = t154;
    *(uint8_t*)0x7fff001fef94 = t155;
    *(uint8_t*)0x7fff001fef93 = t156;
    *(uint8_t*)0x7fff001fef92 = t157;
    *(uint8_t*)0x7fff001fef91 = t158;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t159;
    *(uint8_t*)0x7fff001fef9e = t160;
    *(uint8_t*)0x7fff001fef9d = t161;
    *(uint8_t*)0x7fff001fef9c = t162;
    *(uint8_t*)0x7fff001fef9b = t163;
    *(uint8_t*)0x7fff001fef9a = t164;
    *(uint8_t*)0x7fff001fef99 = t165;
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
    *(uint8_t*)0x7fff001fefb7 = t166;
    *(uint8_t*)0x7fff001fefb6 = t167;
    *(uint8_t*)0x7fff001fefb5 = t168;
    *(uint8_t*)0x7fff001fefb4 = t169;
    *(uint8_t*)0x7fff001fefb3 = t170;
    *(uint8_t*)0x7fff001fefb2 = t171;
    *(uint8_t*)0x7fff001fefb1 = t172;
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

    // 0x140414fb4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142513b6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142513b7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ffdd99: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ffddac: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140ffddb8: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x3d;
    *(uint8_t*)0x7fff001fee06 = 0x92;
    *(uint8_t*)0x7fff001fee05 = 0x76;
    *(uint8_t*)0x7fff001fee04 = 0xc6;
    *(uint8_t*)0x7fff001fee03 = 0x16;
    *(uint8_t*)0x7fff001fee02 = 0x8a;
    *(uint8_t*)0x7fff001fee01 = 0xd7;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140ffddd5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdb089e41d97b4c7a;

    // 0x140ffdddc: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x140ffde06: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x140ffde33: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x140ffde75: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x140ffde99: cmp rdx, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ffdece: cmp r10, r9
    *(bytes<0>*)<sym> = v2921;

    // 0x140ffdef5: cmp rcx, r9
    *(bytes<0>*)<sym> = v3005;

    // 0x140ffdf15: cmp r11, 0x49736019
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ffdf5d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x84;
    *(uint8_t*)0x7fff001fedfe = 0x3e;
    *(uint8_t*)0x7fff001fedfd = 0x5;
    *(uint8_t*)0x7fff001fedfc = 0x99;
    *(uint8_t*)0x7fff001fedfb = 0x25;
    *(uint8_t*)0x7fff001fedfa = 0xcd;
    *(uint8_t*)0x7fff001fedf9 = 0x80;
    *(uint64_t*)0x7fff001fedf8 = v3366;

    // 0x140ffe021: cmp r9, rcx
    *(bytes<0>*)<sym> = t173;

    // 0x140ffe02e: and r12d, edx
    *(bytes<0>*)<sym> = t174;

    // 0x140ffe042: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x7e;
    *(uint8_t*)0x7fff001fed9e = 0x40;
    *(uint8_t*)0x7fff001fed9d = 0xa8;
    *(uint8_t*)0x7fff001fed9c = 0x8b;
    *(uint8_t*)0x7fff001fed9b = 0x10;
    *(uint8_t*)0x7fff001fed9a = 0x44;
    *(uint8_t*)0x7fff001fed99 = 0x35;
    *(uint64_t*)0x7fff001fed98 = v3629;

    // 0x140ffe05d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t175;
    *(uint8_t*)0x7fff001fee16 = t176;
    *(uint8_t*)0x7fff001fee15 = t177;
    *(uint8_t*)0x7fff001fee14 = t178;
    *(uint8_t*)0x7fff001fee13 = t179;
    *(uint8_t*)0x7fff001fee12 = t180;
    *(uint8_t*)0x7fff001fee11 = t181;
    *(uint64_t*)0x7fff001fee10 = v3659;

    // 0x140ffe068: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t182;
    *(uint8_t*)0x7fff001fed96 = t183;
    *(uint8_t*)0x7fff001fed95 = t184;
    *(uint8_t*)0x7fff001fed94 = t185;
    *(uint8_t*)0x7fff001fed93 = t186;
    *(uint8_t*)0x7fff001fed92 = t187;
    *(uint8_t*)0x7fff001fed91 = t188;
    *(uint64_t*)0x7fff001fed90 = v3678;

    // 0x140ffe080: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t189;
    *(uint8_t*)0x7fff001fedbe = t190;
    *(uint8_t*)0x7fff001fedbd = t191;
    *(uint8_t*)0x7fff001fedbc = t192;
    *(uint8_t*)0x7fff001fedbb = t193;
    *(uint8_t*)0x7fff001fedba = t194;
    *(uint8_t*)0x7fff001fedb9 = t195;
    *(uint64_t*)0x7fff001fedb8 = v3618;

    // 0x140ffe08b: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t196;
    *(uint8_t*)0x7fff001fed8e = t197;
    *(uint8_t*)0x7fff001fed8d = t198;
    *(uint8_t*)0x7fff001fed8c = t199;
    *(uint8_t*)0x7fff001fed8b = t200;
    *(uint8_t*)0x7fff001fed8a = t201;
    *(uint8_t*)0x7fff001fed89 = t202;
    *(uint64_t*)0x7fff001fed88 = v3716;

    // 0x140ffe095: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xa3;
    *(uint8_t*)0x7fff001fedf6 = 0xd1;
    *(uint8_t*)0x7fff001fedf5 = 0x1e;
    *(uint8_t*)0x7fff001fedf4 = 0x9b;
    *(uint8_t*)0x7fff001fedf3 = 0x68;
    *(uint8_t*)0x7fff001fedf2 = 0xba;
    *(uint8_t*)0x7fff001fedf1 = 0x99;
    *(uint64_t*)0x7fff001fedf0 = v3735;

    // 0x140ffe09d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t203;
    *(uint8_t*)0x7fff001feda6 = t204;
    *(uint8_t*)0x7fff001feda5 = t205;
    *(uint8_t*)0x7fff001feda4 = t206;
    *(uint8_t*)0x7fff001feda3 = t207;
    *(uint8_t*)0x7fff001feda2 = t208;
    *(uint8_t*)0x7fff001feda1 = t209;
    *(uint64_t*)0x7fff001feda0 = v3748;

    // 0x140ffe0a8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t210;
    *(uint8_t*)0x7fff001fedae = t211;
    *(uint8_t*)0x7fff001fedad = t212;
    *(uint8_t*)0x7fff001fedac = t213;
    *(uint8_t*)0x7fff001fedab = t214;
    *(uint8_t*)0x7fff001fedaa = t215;
    *(uint8_t*)0x7fff001feda9 = t216;
    *(uint64_t*)0x7fff001feda8 = v3761;

    // 0x140ffe0bd: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v3366;

    // 0x140ffe0ce: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7c88d559f490ef4e;

    // 0x140ffe12c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t217;
    *(uint8_t*)0x7fff001fee1e = t218;
    *(uint8_t*)0x7fff001fee1d = t219;
    *(uint8_t*)0x7fff001fee1c = t220;
    *(uint8_t*)0x7fff001fee1b = t221;
    *(uint8_t*)0x7fff001fee1a = t222;
    *(uint8_t*)0x7fff001fee19 = t223;
    *(uint64_t*)0x7fff001fee18 = v3896;

    // 0x140ffe200: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4131;

    // 0x140ffe25f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9d64151ec3716162;

    // 0x140ffe381: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4579;

    // 0x140ffe3a0: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4505;

    // 0x140ffe3d3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c761706abc95e35;

    // 0x140ffe447: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4744;

    // 0x140ffe44e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t224;
    *(uint8_t*)0x7fff001fedce = t225;
    *(uint8_t*)0x7fff001fedcd = t226;
    *(uint8_t*)0x7fff001fedcc = t227;
    *(uint8_t*)0x7fff001fedcb = t228;
    *(uint8_t*)0x7fff001fedca = t229;
    *(uint8_t*)0x7fff001fedc9 = t230;
    *(uint64_t*)0x7fff001fedc8 = v4854;

    // 0x140ffe456: mov qword ptr [rsi], rcx
    *(uint8_t*)0x7fff001fee47 = t224;
    *(uint8_t*)0x7fff001fee46 = t225;
    *(uint8_t*)0x7fff001fee45 = t226;
    *(uint8_t*)0x7fff001fee44 = t227;
    *(uint8_t*)0x7fff001fee43 = t228;
    *(uint8_t*)0x7fff001fee42 = t229;
    *(uint8_t*)0x7fff001fee41 = t230;
    *(uint64_t*)0x7fff001fee40 = v4854;

    // 0x140ffe469: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
    *(uint64_t*)0x7fff001fee20 = v4898;

    // 0x140ffe4ae: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4963;

    // 0x140ffe4b5: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
    *(uint64_t*)0x7fff001fee48 = v4982;

    // 0x140ffe4d1: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
    *(uint64_t*)0x7fff001fee70 = v5017;

    // 0x140ffe531: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4313;

    // 0x140ffe5da: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
    *(uint64_t*)0x7fff001fee90 = v5315;

    // 0x140ffe621: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t259;
    *(uint8_t*)0x7fff001fef36 = t260;
    *(uint8_t*)0x7fff001fef35 = t261;
    *(uint8_t*)0x7fff001fef34 = t262;
    *(uint8_t*)0x7fff001fef33 = t263;
    *(uint8_t*)0x7fff001fef32 = t264;
    *(uint8_t*)0x7fff001fef31 = t265;
    *(uint64_t*)0x7fff001fef30 = v5430;

    // 0x140ffe633: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t266;
    *(uint8_t*)0x7fff001fefb6 = t267;
    *(uint8_t*)0x7fff001fefb5 = t268;
    *(uint8_t*)0x7fff001fefb4 = t269;
    *(uint8_t*)0x7fff001fefb3 = t270;
    *(uint8_t*)0x7fff001fefb2 = t271;
    *(uint8_t*)0x7fff001fefb1 = t272;
    *(uint64_t*)0x7fff001fefb0 = v5465;

    // 0x140ffe683: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t273;
    *(uint8_t*)0x7fff001fefde = t274;
    *(uint8_t*)0x7fff001fefdd = t275;
    *(uint8_t*)0x7fff001fefdc = t276;
    *(uint8_t*)0x7fff001fefdb = t277;
    *(uint8_t*)0x7fff001fefda = t278;
    *(uint8_t*)0x7fff001fefd9 = t279;
    *(uint64_t*)0x7fff001fefd8 = v5546;

    // 0x140ffe698: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x45;
    *(uint8_t*)0x7fff001fefe6 = 0xdf;
    *(uint8_t*)0x7fff001fefe5 = 0xf2;
    *(uint8_t*)0x7fff001fefe4 = 0x1f;
    *(uint8_t*)0x7fff001fefe3 = 0xbe;
    *(uint8_t*)0x7fff001fefe2 = 0xfe;
    *(uint8_t*)0x7fff001fefe1 = 0x1a;
    *(uint64_t*)0x7fff001fefe0 = v5567;

    // 0x1403d848d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x84;
    *(uint64_t*)0x7fff001fee38 = 0x1403d8492;

    // 0x1403d849a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x84;
    *(uint64_t*)0x7fff001feff8 = 0x1403d849e;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t280;
    *(uint8_t*)0x843e059925cd8064 = t280;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t281;
    *(uint8_t*)0x843e059925cd8064 = t281;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t282;
    *(uint8_t*)0x843e059925cd8064 = t282;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t283;
    *(uint8_t*)0x843e059925cd8064 = t283;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t284;
    *(uint8_t*)0x843e059925cd8064 = t284;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t285;
    *(uint8_t*)0x843e059925cd8064 = t285;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t286;
    *(uint8_t*)0x843e059925cd8064 = t286;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t287;
    *(uint8_t*)0x843e059925cd8064 = t287;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t288;
    *(uint8_t*)0x843e059925cd8064 = t288;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t289;
    *(uint8_t*)0x843e059925cd8064 = t289;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t290;
    *(uint8_t*)0x843e059925cd8064 = t290;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t291;
    *(uint8_t*)0x843e059925cd8064 = t291;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t292;
    *(uint8_t*)0x843e059925cd8064 = t292;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t293;
    *(uint8_t*)0x843e059925cd8064 = t293;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t294;
    *(uint8_t*)0x843e059925cd8064 = t294;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t295;
    *(uint8_t*)0x843e059925cd8064 = t295;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t296;
    *(uint8_t*)0x843e059925cd8064 = t296;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t297;
    *(uint8_t*)0x843e059925cd8064 = t297;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t298;
    *(uint8_t*)0x843e059925cd8064 = t298;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t299;
    *(uint8_t*)0x843e059925cd8064 = t299;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t300;
    *(uint8_t*)0x843e059925cd8064 = t300;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t301;
    *(uint8_t*)0x843e059925cd8064 = t301;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t302;
    *(uint8_t*)0x843e059925cd8064 = t302;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t303;
    *(uint8_t*)0x843e059925cd8064 = t303;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t304;
    *(uint8_t*)0x843e059925cd8064 = t304;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t305;
    *(uint8_t*)0x843e059925cd8064 = t305;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t306;
    *(uint8_t*)0x843e059925cd8064 = t306;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t307;
    *(uint8_t*)0x843e059925cd8064 = t307;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t308;
    *(uint8_t*)0x843e059925cd8064 = t308;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t309;
    *(uint8_t*)0x843e059925cd8064 = t309;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t310;
    *(uint8_t*)0x843e059925cd8064 = t310;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t311;
    *(uint8_t*)0x843e059925cd8064 = t311;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t312;
    *(uint8_t*)0x843e059925cd8064 = t312;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t313;
    *(uint8_t*)0x843e059925cd8064 = t313;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t314;
    *(uint8_t*)0x843e059925cd8064 = t314;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t315;
    *(uint8_t*)0x843e059925cd8064 = t315;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t316;
    *(uint8_t*)0x843e059925cd8064 = t316;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t317;
    *(uint8_t*)0x843e059925cd8064 = t317;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t318;
    *(uint8_t*)0x843e059925cd8064 = t318;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t319;
    *(uint8_t*)0x843e059925cd8064 = t319;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t320;
    *(uint8_t*)0x843e059925cd8064 = t320;

    // 0x843e059925cd80b6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t321;
    *(uint8_t*)0x843e059925cd8064 = t321;

    // 0x843e059925cd80b8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t322;
    *(uint8_t*)0x843e059925cd8064 = t322;
```
