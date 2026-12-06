# Devirtualized pseudocode — chain driver_1403d8d65

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d8d65` |
| seed | `0xbec9afd92b5c92f3` |
| insns_emulated | `4000` |
| expected_insns | `1560` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2585c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1491 |
| raw mem_writes | 6343 |
| stmts after lifting | 7834 |
| constant-only writes before fold | 6831 |
| constant-only writes after fold  | 6831 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 5966 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2585e
```

## CSE common sub-expressions

```
    t1 = (v3535 ^ v3533)
    t2 = (v3539 * v3533)
    t3 = (v3550 >> 0x3c)
    t4 = (v3578 >> 0x20)
    t5 = zext<?>(v3589)
    t6 = (v3582 >> (zext<64>(extract<7:0>(v3552)) & 0x3f))
    t7 = (v3609 ^ v3607)
    t8 = (v3611 * v3607)
    t9 = (v3622 >> 0x3c)
   t10 = (v3631 >> 0x20)
   t11 = zext<?>(v3642)
   t12 = (v3635 >> (zext<64>(extract<7:0>(v3624)) & 0x3f))
   t13 = (v3592 ^ v3546)
   t14 = (v3652 * v3533)
   t15 = (v3645 ^ v3618)
   t16 = (v3663 * v3607)
   t17 = (v3659 ^ v3670)
   t18 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t19 = (v3715 ^ v3702)
   t20 = (v3717 * v3702)
   t21 = (v3728 >> 0x3c)
   t22 = (v3737 >> 0x20)
   t23 = zext<?>(v3752)
   t24 = (v3745 >> (zext<64>(extract<7:0>(v3730)) & 0x3f))
   t25 = (v3755 ^ v3724)
   t26 = (v3762 * v3702)
   t27 = (v3769 ^ v3670)
   t28 = concat(0xb5b4c8cba9b993, ((v3799 == 1) ? 0x1 : 0x0))
   t29 = (v3805 ^ v3803)
   t30 = (v3807 * v3803)
   t31 = (v3818 >> 0x3c)
   t32 = (v3827 >> 0x20)
   t33 = zext<?>(v3838)
   t34 = (v3831 >> (zext<64>(extract<7:0>(v3820)) & 0x3f))
   t35 = (v3841 ^ v3814)
   t36 = (v3848 * v3803)
   t37 = zext<?>(v3859)
   t38 = concat(extract<63:8>(v3860), (((v3696 == 1) ? 0x1 : 0x0) & ((v3799 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v3860), 0x0)
   t40 = (v3855 ^ v3670)
   t41 = concat(0x0, ((v3898 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, (((v3898 == 1) ? 0x1 : 0x0) & ((v3799 == 1) ? 0x1 : 0x0)))
   t43 = (v7336 ^ v7334)
   t44 = (v7338 * v7334)
   t45 = (v7349 >> 0x3c)
   t46 = concat(extract<63:8>(v7345), 0xa0)
   t47 = (v7358 >> 0x20)
   t48 = zext<?>(v7371)
   t49 = (v7364 >> (zext<64>(extract<7:0>(v7351)) & 0x3f))
   t50 = (v7374 ^ v7360)
   t51 = (v7381 * v7334)
   t52 = (v7388 ^ v3670)
   t53 = (v7469 + v7461)
   t54 = (v7690 * v7629)
   t55 = (v7877 - v7879)
   t56 = -(v7879)
   t57 = (v8021 - v8025)
   t58 = (v8035 + v8027)
   t59 = (v8076 - v8068)
   t60 = (v8056 + v8078)
   t61 = (v8469 - v8068)
   t62 = (v10325 + v10317)
   t63 = (v10784 * v10782)
   t64 = (v10790 >> 0x20)
   t65 = (v10799 >> 0x3c)
   t66 = (v10792 >> (zext<64>(extract<7:0>(v10801)) & 0x3f))
   t67 = (v10808 ^ v10786)
   t68 = (v10817 * v10782)
   t69 = (v10824 ^ v10778)
   t70 = (v10849 * v10828)
   t71 = -(v10851)
   t72 = (v10867 * v10828)
   t73 = (v10873 ^ v10778)
   t74 = (v10875 ^ v10869)
   t75 = (v10889 * v10828)
   t76 = (v10895 - v10891)
   t77 = extract<63:56>(v2048)
   t78 = extract<55:48>(v2048)
   t79 = extract<47:40>(v2048)
   t80 = extract<39:32>(v2048)
   t81 = extract<31:24>(v2048)
   t82 = extract<23:16>(v2048)
   t83 = extract<15:8>(v2048)
   t84 = extract<63:56>(v2050)
   t85 = extract<55:48>(v2050)
   t86 = extract<47:40>(v2050)
   t87 = extract<39:32>(v2050)
   t88 = extract<31:24>(v2050)
   t89 = extract<23:16>(v2050)
   t90 = extract<15:8>(v2050)
   t91 = extract<63:56>(v2054)
   t92 = extract<55:48>(v2054)
   t93 = extract<47:40>(v2054)
   t94 = extract<39:32>(v2054)
   t95 = extract<31:24>(v2054)
   t96 = extract<23:16>(v2054)
   t97 = extract<15:8>(v2054)
   t98 = extract<63:56>(v2058)
   t99 = extract<55:48>(v2058)
  t100 = extract<47:40>(v2058)
  t101 = extract<39:32>(v2058)
  t102 = extract<31:24>(v2058)
  t103 = extract<23:16>(v2058)
  t104 = extract<15:8>(v2058)
  t105 = extract<63:56>(v2056)
  t106 = extract<55:48>(v2056)
  t107 = extract<47:40>(v2056)
  t108 = extract<39:32>(v2056)
  t109 = extract<31:24>(v2056)
  t110 = extract<23:16>(v2056)
  t111 = extract<15:8>(v2056)
  t112 = extract<63:56>(v2051)
  t113 = extract<55:48>(v2051)
  t114 = extract<47:40>(v2051)
  t115 = extract<39:32>(v2051)
  t116 = extract<31:24>(v2051)
  t117 = extract<23:16>(v2051)
  t118 = extract<15:8>(v2051)
  t119 = extract<63:56>(v2053)
  t120 = extract<55:48>(v2053)
  t121 = extract<47:40>(v2053)
  t122 = extract<39:32>(v2053)
  t123 = extract<31:24>(v2053)
  t124 = extract<23:16>(v2053)
  t125 = extract<15:8>(v2053)
  t126 = extract<63:56>(v2055)
  t127 = extract<55:48>(v2055)
  t128 = extract<47:40>(v2055)
  t129 = extract<39:32>(v2055)
  t130 = extract<31:24>(v2055)
  t131 = extract<23:16>(v2055)
  t132 = extract<15:8>(v2055)
  t133 = extract<63:56>(v2057)
  t134 = extract<55:48>(v2057)
  t135 = extract<47:40>(v2057)
  t136 = extract<39:32>(v2057)
  t137 = extract<31:24>(v2057)
  t138 = extract<23:16>(v2057)
  t139 = extract<15:8>(v2057)
  t140 = extract<63:56>(v2403)
  t141 = extract<55:48>(v2403)
  t142 = extract<47:40>(v2403)
  t143 = extract<39:32>(v2403)
  t144 = extract<31:24>(v2403)
  t145 = extract<23:16>(v2403)
  t146 = extract<15:8>(v2403)
  t147 = extract<63:56>(v2059)
  t148 = extract<55:48>(v2059)
  t149 = extract<47:40>(v2059)
  t150 = extract<39:32>(v2059)
  t151 = extract<31:24>(v2059)
  t152 = extract<23:16>(v2059)
  t153 = extract<15:8>(v2059)
  t154 = extract<63:56>(v2049)
  t155 = extract<55:48>(v2049)
  t156 = extract<47:40>(v2049)
  t157 = extract<39:32>(v2049)
  t158 = extract<31:24>(v2049)
  t159 = extract<23:16>(v2049)
  t160 = extract<15:8>(v2049)
  t161 = extract<31:0>(v3552)
  t162 = extract<31:0>(v3624)
  t163 = (v3674 - v3681)
  t164 = extract<63:56>(v3537)
  t165 = extract<55:48>(v3537)
  t166 = extract<47:40>(v3537)
  t167 = extract<39:32>(v3537)
  t168 = extract<31:24>(v3537)
  t169 = extract<23:16>(v3537)
  t170 = extract<15:8>(v3537)
  t171 = extract<31:0>(v3730)
  t172 = extract<63:56>(v3670)
  t173 = extract<55:48>(v3670)
  t174 = extract<47:40>(v3670)
  t175 = extract<39:32>(v3670)
  t176 = extract<31:24>(v3670)
  t177 = extract<23:16>(v3670)
  t178 = extract<15:8>(v3670)
  t179 = (v3773 - v3791)
  t180 = extract<31:0>(v3820)
  t181 = extract<31:0>(v3700)
  t182 = (v3876 - v3883)
  t183 = extract<63:56>(v4108)
  t184 = extract<55:48>(v4108)
  t185 = extract<47:40>(v4108)
  t186 = extract<39:32>(v4108)
  t187 = extract<31:24>(v4108)
  t188 = extract<23:16>(v4108)
  t189 = extract<15:8>(v4108)
  t190 = extract<63:56>(v4136)
  t191 = extract<55:48>(v4136)
  t192 = extract<47:40>(v4136)
  t193 = extract<39:32>(v4136)
  t194 = extract<31:24>(v4136)
  t195 = extract<23:16>(v4136)
  t196 = extract<15:8>(v4136)
  t197 = extract<63:56>(v4162)
  t198 = extract<55:48>(v4162)
  t199 = extract<47:40>(v4162)
  t200 = extract<39:32>(v4162)
  t201 = extract<31:24>(v4162)
  t202 = extract<23:16>(v4162)
  t203 = extract<15:8>(v4162)
  t204 = extract<63:56>(v4175)
  t205 = extract<55:48>(v4175)
  t206 = extract<47:40>(v4175)
  t207 = extract<39:32>(v4175)
  t208 = extract<31:24>(v4175)
  t209 = extract<23:16>(v4175)
  t210 = extract<15:8>(v4175)
  t211 = extract<63:56>(v4190)
  t212 = extract<55:48>(v4190)
  t213 = extract<47:40>(v4190)
  t214 = extract<39:32>(v4190)
  t215 = extract<31:24>(v4190)
  t216 = extract<23:16>(v4190)
  t217 = extract<15:8>(v4190)
  t218 = extract<63:56>(v4203)
  t219 = extract<55:48>(v4203)
  t220 = extract<47:40>(v4203)
  t221 = extract<39:32>(v4203)
  t222 = extract<31:24>(v4203)
  t223 = extract<23:16>(v4203)
  t224 = extract<15:8>(v4203)
  t225 = extract<63:56>(v4216)
  t226 = extract<55:48>(v4216)
  t227 = extract<47:40>(v4216)
  t228 = extract<39:32>(v4216)
  t229 = extract<31:24>(v4216)
  t230 = extract<23:16>(v4216)
  t231 = extract<15:8>(v4216)
  t232 = extract<63:56>(v4255)
  t233 = extract<55:48>(v4255)
  t234 = extract<47:40>(v4255)
  t235 = extract<39:32>(v4255)
  t236 = extract<31:24>(v4255)
  t237 = extract<23:16>(v4255)
  t238 = extract<15:8>(v4255)
  t239 = extract<31:0>(v7351)
  t240 = extract<63:56>(v7392)
  t241 = extract<55:48>(v7392)
  t242 = extract<47:40>(v7392)
  t243 = extract<39:32>(v7392)
  t244 = extract<31:24>(v7392)
  t245 = extract<23:16>(v7392)
  t246 = extract<15:8>(v7392)
  t247 = extract<63:56>(v7996)
  t248 = extract<55:48>(v7996)
  t249 = extract<47:40>(v7996)
  t250 = extract<39:32>(v7996)
  t251 = extract<31:24>(v7996)
  t252 = extract<23:16>(v7996)
  t253 = extract<15:8>(v7996)
  t254 = extract<63:56>(v8531)
  t255 = extract<55:48>(v8531)
  t256 = extract<47:40>(v8531)
  t257 = extract<39:32>(v8531)
  t258 = extract<31:24>(v8531)
  t259 = extract<23:16>(v8531)
  t260 = extract<15:8>(v8531)
  t261 = extract<63:56>(v9758)
  t262 = extract<55:48>(v9758)
  t263 = extract<47:40>(v9758)
  t264 = extract<39:32>(v9758)
  t265 = extract<31:24>(v9758)
  t266 = extract<23:16>(v9758)
  t267 = extract<15:8>(v9758)
  t268 = extract<63:56>(v9784)
  t269 = extract<55:48>(v9784)
  t270 = extract<47:40>(v9784)
  t271 = extract<39:32>(v9784)
  t272 = extract<31:24>(v9784)
  t273 = extract<23:16>(v9784)
  t274 = extract<15:8>(v9784)
  t275 = extract<63:56>(v9984)
  t276 = extract<55:48>(v9984)
  t277 = extract<47:40>(v9984)
  t278 = extract<39:32>(v9984)
  t279 = extract<31:24>(v9984)
  t280 = extract<23:16>(v9984)
  t281 = extract<15:8>(v9984)
  t282 = extract<63:56>(v10656)
  t283 = extract<55:48>(v10656)
  t284 = extract<47:40>(v10656)
  t285 = extract<39:32>(v10656)
  t286 = extract<31:24>(v10656)
  t287 = extract<23:16>(v10656)
  t288 = extract<15:8>(v10656)
  t289 = extract<63:56>(v10664)
  t290 = extract<55:48>(v10664)
  t291 = extract<47:40>(v10664)
  t292 = extract<39:32>(v10664)
  t293 = extract<31:24>(v10664)
  t294 = extract<23:16>(v10664)
  t295 = extract<15:8>(v10664)
  t296 = extract<63:56>(v10696)
  t297 = extract<55:48>(v10696)
  t298 = extract<47:40>(v10696)
  t299 = extract<39:32>(v10696)
  t300 = extract<31:24>(v10696)
  t301 = extract<23:16>(v10696)
  t302 = extract<15:8>(v10696)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b82e90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f0f2c4: mov rbp, rsp
    rbp = v2770;

    // 0x141f0f2ce: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141f0f2da: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141f0f2e9: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141f0f304: mov r11, rcx
    r11 = v2805;

    // 0x141f0f330: mov rdx, rcx
    rdx = v2875;

    // 0x141f0f37a: mov rax, rdx
    rax = v2895;

    // 0x141f0f39b: mov rbx, rdx
    rbx = v3008;

    // 0x141f0f39e: xor rbx, r11
    rbx = v3010;

    // 0x141f0f3a5: mov rax, rbx
    rax = v3021;

    // 0x141f0f3b7: mov r14, rbx
    r14 = v3021;

    // 0x141f0f3d2: mov r15, rdx
    r15 = v3008;

    // 0x141f0f3d5: xor r15, rdi
    r15 = v3078;

    // 0x141f0f3dc: mov rax, r15
    rax = v3089;

    // 0x141f0f3e3: mov rbx, r15
    rbx = v3089;

    // 0x141f0f3ff: mov rdi, r14
    rdi = v3122;

    // 0x141f0f40c: mov r14, rdx
    r14 = v3008;

    // 0x141f0f416: xor r14, r11
    r14 = v3146;

    // 0x141f0f41d: mov rax, r14
    rax = v3168;

    // 0x141f0f424: mov r15, r14
    r15 = v3168;

    // 0x141f0f479: xor rdx, r11
    rdx = v3277;

    // 0x141f0f480: mov rax, rdx
    rax = v3286;

    // 0x141f0f487: mov r14, rdx
    r14 = v3286;

    // 0x141f0f4b9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2822;

    // 0x141f0f4bd: mov r9, qword ptr [rbp - 0x48]
    r9 = v2908;

    // 0x141f0f4c1: add rdi, r9
    rdi = v3365;

    // 0x141f0f4e1: add rax, r12
    rax = v3387;

    // 0x141f0f513: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x141f0f521: sub r8, r9
    r8 = v3485;

    // 0x141f0f524: sub r8, rax
    r8 = v3493;

    // 0x141f0f52a: add rdi, rax
    rdi = v3509;

    // 0x141f0f531: mov rax, qword ptr [rbp - 0x110]
    rax = v2673;

    // 0x141f0f538: mov rax, qword ptr [rax + 0x50]
    rax = v2054;

    // 0x141f0f546: mov r11, rax
    r11 = v3531;

    // 0x141f0f549: mov rdx, rax
    rdx = v3531;

    // 0x141f0f54c: xor r11, r10
    r11 = t1;

    // 0x141f0f54f: imul r11, r10
    r11 = t2;

    // 0x141f0f553: mov rax, r11
    rax = v3546;

    // 0x141f0f556: shr rax, 0x3c
    rax = t3;

    // 0x141f0f55d: mov r12, r13
    r12 = v2818;

    // 0x141f0f568: mov r14, r11
    r14 = v3546;

    // 0x141f0f56e: shr r14, cl
    r14 = t4;

    // 0x141f0f571: mov ecx, eax
    rcx = t5;

    // 0x141f0f573: shr r14, cl
    r14 = t6;

    // 0x141f0f576: add rdi, r8
    rdi = v3517;

    // 0x141f0f583: mov r15, rdx
    r15 = v3537;

    // 0x141f0f586: xor r15, r8
    r15 = t7;

    // 0x141f0f589: imul r15, r8
    r15 = t8;

    // 0x141f0f58d: mov rax, r15
    rax = v3618;

    // 0x141f0f590: shr rax, 0x3c
    rax = t9;

    // 0x141f0f594: mov r13, r15
    r13 = v3618;

    // 0x141f0f59a: shr r13, cl
    r13 = t10;

    // 0x141f0f59d: mov ecx, eax
    rcx = t11;

    // 0x141f0f59f: shr r13, cl
    r13 = t12;

    // 0x141f0f5a2: xor r14, r11
    r14 = t13;

    // 0x141f0f5a5: imul r14, r10
    r14 = t14;

    // 0x141f0f5a9: xor r13, r15
    r13 = t15;

    // 0x141f0f5ac: imul r13, r8
    r13 = t16;

    // 0x141f0f5b0: xor r14, r13
    r14 = t17;

    // 0x141f0f5c2: sete cl
    rcx = t18;

    // 0x141f0f5c5: mov r15, rcx
    r15 = v3698;

    // 0x141f0f5d9: mov r10, rdx
    r10 = v3537;

    // 0x141f0f5dc: xor r10, r8
    r10 = t19;

    // 0x141f0f5df: imul r10, r8
    r10 = t20;

    // 0x141f0f5e3: mov rax, r10
    rax = v3724;

    // 0x141f0f5e6: shr rax, 0x3c
    rax = t21;

    // 0x141f0f5ea: mov r11, r10
    r11 = v3724;

    // 0x141f0f5f7: shr r11, cl
    r11 = t22;

    // 0x141f0f5fa: mov ecx, eax
    rcx = t23;

    // 0x141f0f5fc: shr r11, cl
    r11 = t24;

    // 0x141f0f5ff: xor r11, r10
    r11 = t25;

    // 0x141f0f602: imul r11, r8
    r11 = t26;

    // 0x141f0f606: xor r11, r13
    r11 = t27;

    // 0x141f0f61d: sete r8b
    r8 = t28;

    // 0x141f0f62b: mov r11, rdx
    r11 = v3537;

    // 0x141f0f62e: xor r11, r10
    r11 = t29;

    // 0x141f0f631: imul r11, r10
    r11 = t30;

    // 0x141f0f635: mov rax, r11
    rax = v3814;

    // 0x141f0f638: shr rax, 0x3c
    rax = t31;

    // 0x141f0f63c: mov r14, r11
    r14 = v3814;

    // 0x141f0f642: shr r14, cl
    r14 = t32;

    // 0x141f0f645: mov ecx, eax
    rcx = t33;

    // 0x141f0f647: shr r14, cl
    r14 = t34;

    // 0x141f0f64a: xor r14, r11
    r14 = t35;

    // 0x141f0f64d: imul r14, r10
    r14 = t36;

    // 0x141f0f651: mov eax, r15d
    rax = t37;

    // 0x141f0f654: and al, r8b
    rax = t38;

    // 0x141f0f657: and al, sil
    rax = t39;

    // 0x141f0f65a: xor r14, r13
    r14 = t40;

    // 0x141f0f66d: sete r10b
    r10 = t41;

    // 0x141f0f677: mov rdx, rax
    rdx = v3904;

    // 0x141f0f681: and r10b, r8b
    r10 = t42;

    // 0x141f0f687: mov r9, rsi
    r9 = v3460;

    // 0x141f0f6ab: mov rcx, rax
    rcx = v3982;

    // 0x141f0f6ae: or rcx, r15
    rcx = v3989;

    // 0x141f0f6bb: imul r8, rcx
    r8 = v3998;

    // 0x141f0f6c9: imul r10, rcx
    r10 = v4004;

    // 0x141f0f6f2: or rax, rdx
    rax = v3982;

    // 0x141f0f6ff: imul rcx, rax
    rcx = v4059;

    // 0x141f0f71a: imul rcx, rax
    rcx = v4075;

    // 0x141f0f72b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2673;

    // 0x141f0f73e: imul rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x141f0f74d: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x141f0f757: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x141f0f76d: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x141f0f778: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x141f0f786: mov r14, qword ptr [rcx + 0xc0]
    r14 = v2390;

    // 0x141f0f78d: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x141f0f79b: mov rax, qword ptr [rcx + 0x120]
    rax = v2057;

    // 0x141f0f7a9: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x141f0f7d3: mov rax, qword ptr [rcx + 0x170]
    rax = v2049;

    // 0x141f0f81e: mov r13, r12
    r13 = v3561;

    // 0x141f0f83b: mov r12, qword ptr [rbp - 0x38]
    r12 = v2792;

    // 0x141f0f845: mov rsi, rdx
    rsi = v4355;

    // 0x141f0f84f: mov r11, qword ptr [rbp - 0x18]
    r11 = v2875;

    // 0x141f0f857: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3397;

    // 0x141f0f86c: mov r15, qword ptr [rbp - 0x10]
    r15 = v3466;

    // 0x141f0f873: sub rcx, rdx
    rcx = v4408;

    // 0x141f0f879: imul rcx, rbx
    rcx = v4416;

    // 0x141f0f87d: add rdx, rsi
    rdx = v4363;

    // 0x141f0f8bb: mov r10, r11
    r10 = v4376;

    // 0x141f0f8be: mov rax, r11
    rax = v4376;

    // 0x141f0f8d6: mov rsi, r12
    rsi = v4345;

    // 0x141f0f8e6: sub r8, rcx
    r8 = v4549;

    // 0x141f0f8fa: mov rsi, rdi
    rsi = v4380;

    // 0x141f0f8fd: add r10, r11
    r10 = v4567;

    // 0x141f0f900: add rcx, rdx
    rcx = v4451;

    // 0x141f0f923: sub rdx, r10
    rdx = v4633;

    // 0x141f0f936: add rcx, r10
    rcx = v4659;

    // 0x141f0f93d: add rcx, r8
    rcx = v4667;

    // 0x141f0f97a: sub rdx, r8
    rdx = v4727;

    // 0x141f0f980: add rcx, r8
    rcx = v4743;

    // 0x141f0f983: imul rdx, rbx
    rdx = v4735;

    // 0x141f0f9bd: sub rdx, r8
    rdx = v4809;

    // 0x141f0f9c3: add rcx, r8
    rcx = v4825;

    // 0x141f0f9c6: imul rdx, rbx
    rdx = v4817;

    // 0x141f0fa01: sub rdx, r8
    rdx = v4882;

    // 0x141f0fa07: add rcx, r8
    rcx = v4898;

    // 0x141f0fa0a: imul rdx, rbx
    rdx = v4890;

    // 0x141f0fa2f: mov r9, rax
    r9 = v4496;

    // 0x141f0fa36: mov rax, rsi
    rax = v4579;

    // 0x141f0fa3c: sub r8, r10
    r8 = v4955;

    // 0x141f0fa42: add rdx, r10
    rdx = v4971;

    // 0x141f0fa45: imul r8, rbx
    r8 = v4963;

    // 0x141f0faa8: sub rdx, r10
    rdx = v5078;

    // 0x141f0faab: imul rdx, rbx
    rdx = v5086;

    // 0x141f0faaf: add r10, rdi
    r10 = v5053;

    // 0x141f0faeb: sub r8, r11
    r8 = v5171;

    // 0x141f0faee: imul r8, rbx
    r8 = v5179;

    // 0x141f0fb06: add r11, rax
    r11 = v5193;

    // 0x141f0fb1b: mov rdx, rax
    rdx = v5227;

    // 0x141f0fb1e: xor rdx, r11
    rdx = v5229;

    // 0x141f0fb25: mov r8, rdx
    r8 = v5240;

    // 0x141f0fb2c: mov r10, rdx
    r10 = v5240;

    // 0x141f0fb4b: mov r15, rax
    r15 = v5227;

    // 0x141f0fb4e: mov r12, rax
    r12 = v5227;

    // 0x141f0fb51: xor r15, r14
    r15 = v5282;

    // 0x141f0fb58: mov r8, r15
    r8 = v5295;

    // 0x141f0fb5f: mov rdx, r15
    rdx = v5295;

    // 0x141f0fb7a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4294;

    // 0x141f0fba4: mov rsi, rdx
    rsi = v5341;

    // 0x141f0fbd0: mov r15, r12
    r15 = v5286;

    // 0x141f0fbd3: mov rdx, r12
    rdx = v5286;

    // 0x141f0fbdd: xor r15, rdi
    r15 = v5430;

    // 0x141f0fbe4: mov r8, r15
    r8 = v5454;

    // 0x141f0fbeb: mov r12, r15
    r12 = v5454;

    // 0x141f0fc06: mov rax, rsi
    rax = v5388;

    // 0x141f0fc38: xor rdx, rdi
    rdx = v5554;

    // 0x141f0fc3f: mov r8, rdx
    r8 = v5563;

    // 0x141f0fc46: mov r12, rdx
    r12 = v5563;

    // 0x141f0fc52: shr r12, cl
    r12 = v5580;

    // 0x141f0fc84: or r8, rsi
    r8 = v5636;

    // 0x141f0fc87: mov rdx, r9
    rdx = v5417;

    // 0x141f0fc8a: or rdx, qword ptr [rbp - 0x20]
    rdx = v5656;

    // 0x141f0fc91: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2875;

    // 0x141f0fc99: imul r8, rdx
    r8 = v5674;

    // 0x141f0fca4: imul r14, rbx
    r14 = v5688;

    // 0x141f0fccc: mov r10, r13
    r10 = v4324;

    // 0x141f0fcec: mov r14, rcx
    r14 = v5672;

    // 0x141f0fd03: mov r13, qword ptr [rbp - 0x58]
    r13 = v2855;

    // 0x141f0fd0e: sub r8, r15
    r8 = v5805;

    // 0x141f0fd1e: imul r12, rdx
    r12 = v5783;

    // 0x141f0fd25: add r15, rax
    r15 = v5726;

    // 0x141f0fd28: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2966;

    // 0x141f0fd30: mov rax, qword ptr [rbp - 0xb8]
    rax = v4614;

    // 0x141f0fd3a: sub rax, rbx
    rax = v5859;

    // 0x141f0fd3d: mov rcx, rax
    rcx = v5867;

    // 0x141f0fd4d: mov r14, qword ptr [rbp - 0x130]
    r14 = v4188;

    // 0x141f0fd57: add r15, rbx
    r15 = v5889;

    // 0x141f0fd5a: mov r12, qword ptr [rbp - 0x40]
    r12 = v3938;

    // 0x141f0fd62: add r15, rax
    r15 = v5897;

    // 0x141f0fd8c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2875;

    // 0x141f0fda4: imul rbx, rdx
    rbx = v5961;

    // 0x141f0fdac: add r9, r8
    r9 = v5921;

    // 0x141f0fdc6: sub rax, r8
    rax = v6011;

    // 0x141f0fdcd: sub rax, rcx
    rax = v6019;

    // 0x141f0fdd4: add r9, rcx
    r9 = v6039;

    // 0x141f0fddb: add r9, rax
    r9 = v6047;

    // 0x141f0fe27: add rcx, rsi
    rcx = v6135;

    // 0x141f0fe3b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4309;

    // 0x141f0fe3f: mov rsi, rdx
    rsi = v6168;

    // 0x141f0fe42: xor rsi, rax
    rsi = v6166;

    // 0x141f0fe49: mov r9, rsi
    r9 = v6179;

    // 0x141f0fe5b: mov rdi, rsi
    rdi = v6179;

    // 0x141f0fe7b: mov rsi, rdx
    rsi = v6168;

    // 0x141f0fe7e: xor rsi, rax
    rsi = v6240;

    // 0x141f0fe85: mov r9, rsi
    r9 = v6251;

    // 0x141f0fe8c: mov rbx, rsi
    rbx = v6251;

    // 0x141f0feac: mov r10, r13
    r10 = v5799;

    // 0x141f0feaf: mov rsi, r13
    rsi = v5799;

    // 0x141f0fec3: add rax, rsi
    rax = v6312;

    // 0x141f0fed7: mov r14, rdx
    r14 = v6168;

    // 0x141f0feda: xor r14, rdi
    r14 = v6341;

    // 0x141f0fee1: mov r9, r14
    r9 = v6352;

    // 0x141f0fee8: mov r13, r14
    r13 = v6352;

    // 0x141f0ff18: mov r14, rdx
    r14 = v6168;

    // 0x141f0ff1b: xor r14, rdi
    r14 = v6412;

    // 0x141f0ff22: mov r9, r14
    r9 = v6423;

    // 0x141f0ff29: mov r13, r14
    r13 = v6423;

    // 0x141f0ff80: xor rdx, r12
    rdx = v6526;

    // 0x141f0ff87: mov rax, rdx
    rax = v6535;

    // 0x141f0ff8e: mov r13, rdx
    r13 = v6535;

    // 0x141f0ffa6: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5193;

    // 0x141f0ffda: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6322;

    // 0x141f0ffe6: mov r13, qword ptr [rbp - 0x28]
    r13 = v2966;

    // 0x141f0fff0: sub rsi, rcx
    rsi = v6301;

    // 0x141f0fffd: add r9, rsi
    r9 = v6669;

    // 0x141f1000b: mov rax, qword ptr [rbp - 0xa8]
    rax = v5616;

    // 0x141f10035: mov r14, qword ptr [rbp - 0x120]
    r14 = v5286;

    // 0x141f1003c: mov rax, r14
    rax = v6724;

    // 0x141f1003f: xor rax, r11
    rax = v6722;

    // 0x141f10046: mov r8, rax
    r8 = v6735;

    // 0x141f1004d: mov r10, rax
    r10 = v6735;

    // 0x141f1006d: mov r15, r14
    r15 = v6724;

    // 0x141f10070: mov rdx, r14
    rdx = v6724;

    // 0x141f10073: xor r15, rax
    r15 = v6777;

    // 0x141f1007a: mov r8, r15
    r8 = v6790;

    // 0x141f10081: mov r14, r15
    r14 = v6790;

    // 0x141f100a8: mov r15, rdx
    r15 = v6781;

    // 0x141f100ab: xor r15, rax
    r15 = v6845;

    // 0x141f100b2: mov r8, r15
    r8 = v6856;

    // 0x141f100b9: mov r11, r15
    r11 = v6856;

    // 0x141f100d5: mov rdi, rcx
    rdi = v6891;

    // 0x141f100f3: mov r14, rdx
    r14 = v6781;

    // 0x141f100f6: xor r14, rax
    r14 = v6929;

    // 0x141f100fd: mov r8, r14
    r8 = v6940;

    // 0x141f10104: mov r15, r14
    r15 = v6940;

    // 0x141f10145: mov r15, r13
    r15 = v6650;

    // 0x141f10153: mov rax, rcx
    rax = v6975;

    // 0x141f1016b: mov r10, rdx
    r10 = v6781;

    // 0x141f1016e: xor r10, rax
    r10 = v7076;

    // 0x141f10175: mov r8, r10
    r8 = v7087;

    // 0x141f1017c: mov r14, r10
    r14 = v7087;

    // 0x141f10191: mov rdi, rcx
    rdi = v7122;

    // 0x141f101a6: add r14, rsi
    r14 = v7153;

    // 0x141f101a9: sub r14, r9
    r14 = v7160;

    // 0x141f101c3: mov r10, qword ptr [rbp - 0x98]
    r10 = v3008;

    // 0x141f101ca: xor r10, rax
    r10 = v7186;

    // 0x141f101d1: mov r8, r10
    r8 = v7197;

    // 0x141f101d8: mov r11, r10
    r11 = v7197;

    // 0x141f101fd: lea rax, [rsi + r11]
    rax = v7241;

    // 0x141f10201: sub rax, r9
    rax = v7263;

    // 0x141f10204: sub rax, rdx
    rax = v7265;

    // 0x141f10214: mov r11, qword ptr [rbp - 0x20]
    r11 = v3397;

    // 0x141f10223: mov rax, rsi
    rax = v6661;

    // 0x141f10226: sub rax, rbx
    rax = v7306;

    // 0x141f10229: sub rax, r10
    rax = v7308;

    // 0x141f10236: add r14, rax
    r14 = v7324;

    // 0x141f10243: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3537;

    // 0x141f1024a: xor rcx, rdi
    rcx = t43;

    // 0x141f1024d: imul rcx, rdi
    rcx = t44;

    // 0x141f10251: mov r8, rcx
    r8 = v7345;

    // 0x141f10254: shr r8, 0x3c
    r8 = t45;

    // 0x141f10258: mov rax, rcx
    rax = v7345;

    // 0x141f1025b: mov r12, rcx
    r12 = v7345;

    // 0x141f1025e: mov cl, byte ptr [rbp - 0xc8]
    rcx = t46;

    // 0x141f10264: shr rax, cl
    rax = t47;

    // 0x141f10267: mov ecx, r8d
    rcx = t48;

    // 0x141f1026a: shr rax, cl
    rax = t49;

    // 0x141f1026d: xor rax, r12
    rax = t50;

    // 0x141f10270: imul rax, rdi
    rax = t51;

    // 0x141f10274: xor rax, qword ptr [rbp - 0x178]
    rax = t52;

    // 0x141f10282: add rsi, rax
    rsi = v7392;

    // 0x141f10285: sub rsi, r9
    rsi = v7410;

    // 0x141f10288: sub rsi, rdx
    rsi = v7418;

    // 0x141f1028b: mov rax, qword ptr [rbp - 0x40]
    rax = v3938;

    // 0x141f1028f: mov r13, qword ptr [rbp - 0x50]
    r13 = v5742;

    // 0x141f1029d: mov r12, rax
    r12 = v7445;

    // 0x141f102a0: sub rsi, r10
    rsi = v7426;

    // 0x141f102a3: sub rsi, r14
    rsi = v7453;

    // 0x141f102b0: add rdx, rsi
    rdx = t53;

    // 0x141f102b3: mov rax, qword ptr [rbp - 0x150]
    rax = v6495;

    // 0x141f102ba: add rax, qword ptr [rbp - 0x148]
    rax = v4123;

    // 0x141f102c1: add rax, qword ptr [rbp - 0x10]
    rax = v7481;

    // 0x141f102c5: add rax, rbx
    rax = v7489;

    // 0x141f102c8: add rax, r10
    rax = v7497;

    // 0x141f102cb: add rax, r14
    rax = v7505;

    // 0x141f102ce: mov rcx, rax
    rcx = v7513;

    // 0x141f102e7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4689;

    // 0x141f102f1: mov r9, qword ptr [rbp - 0x128]
    r9 = v3904;

    // 0x141f102fc: add rax, rdx
    rax = v7525;

    // 0x141f10303: mov rcx, rdi
    rcx = v7552;

    // 0x141f10327: add rax, rdi
    rax = v7552;

    // 0x141f1032a: sub rsi, rdi
    rsi = v7598;

    // 0x141f1032d: mov r10, qword ptr [rbp - 0x90]
    r10 = v6615;

    // 0x141f10334: mov r15, qword ptr [rbp - 0x68]
    r15 = v6679;

    // 0x141f10338: or r10, r15
    r10 = v7620;

    // 0x141f1033b: mov rbx, qword ptr [rbp - 0x170]
    rbx = v4136;

    // 0x141f10342: lea rcx, [rsi + rbx]
    rcx = v7629;

    // 0x141f10346: mov rdi, r10
    rdi = v7622;

    // 0x141f10351: mov r8, qword ptr [rbp - 0x100]
    r8 = v5053;

    // 0x141f10358: add r8, rsi
    r8 = v7650;

    // 0x141f1035b: sub r8, rdi
    r8 = v7652;

    // 0x141f1035e: mov r14, qword ptr [rbp - 0x18]
    r14 = v7122;

    // 0x141f10366: sub rcx, rdi
    rcx = v7631;

    // 0x141f10369: sub rcx, r8
    rcx = v7674;

    // 0x141f10376: imul rdx, rbx
    rdx = t54;

    // 0x141f1037a: add rdx, rsi
    rdx = v7692;

    // 0x141f1037d: add rax, rdi
    rax = v7646;

    // 0x141f10380: sub rdx, rdi
    rdx = v7696;

    // 0x141f10383: mov rsi, rcx
    rsi = v7682;

    // 0x141f1038a: sub rdx, rsi
    rdx = v7712;

    // 0x141f1038d: mov rbx, r8
    rbx = v7670;

    // 0x141f10390: sub rdx, r8
    rdx = v7726;

    // 0x141f10393: add rbx, rax
    rbx = v7704;

    // 0x141f10396: sub rcx, rsi
    rcx = v7682;

    // 0x141f10399: add rbx, rsi
    rbx = v7722;

    // 0x141f103a7: sub rcx, rdx
    rcx = v7752;

    // 0x141f103aa: add rbx, rdx
    rbx = v7779;

    // 0x141f103ad: mov rdi, r9
    rdi = v7559;

    // 0x141f103b4: add rbx, rcx
    rbx = v7801;

    // 0x141f103be: mov rax, qword ptr [rbp - 0x78]
    rax = v4012;

    // 0x141f103c2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4149;

    // 0x141f103d0: mov rax, qword ptr [rbp - 0xe0]
    rax = v4033;

    // 0x141f103db: add rdx, rax
    rdx = v7846;

    // 0x141f103de: add rdx, qword ptr [rbp - 0x30]
    rdx = v5347;

    // 0x141f103e9: mov r9, qword ptr [rbp - 0x108]
    r9 = v4162;

    // 0x141f103f0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4203;

    // 0x141f103f7: sub r9, rdx
    r9 = t55;

    // 0x141f103fe: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6707;

    // 0x141f10402: sub rcx, rdx
    rcx = t56;

    // 0x141f10405: lea rsi, [r10 + rdx]
    rsi = v7879;

    // 0x141f10409: sub rcx, r10
    rcx = v7895;

    // 0x141f1040c: sub r9, r10
    r9 = v7881;

    // 0x141f10413: add rsi, rcx
    rsi = v7903;

    // 0x141f10416: sub r9, rcx
    r9 = v7913;

    // 0x141f10419: or rdi, r12
    rdi = v7451;

    // 0x141f10423: mov rax, rdi
    rax = v7941;

    // 0x141f10426: or rax, r11
    rax = v7293;

    // 0x141f1042d: mov r8, r11
    r8 = v7293;

    // 0x141f10438: add r9, rsi
    r9 = v7925;

    // 0x141f1044c: mov r14, qword ptr [rbp - 0x38]
    r14 = v2792;

    // 0x141f10450: mov rax, r14
    rax = v8017;

    // 0x141f10457: mov r12, qword ptr [rbp - 0xe8]
    r12 = v4175;

    // 0x141f1045e: sub rax, r12
    rax = t57;

    // 0x141f1046b: add rsi, rax
    rsi = t58;

    // 0x141f1048c: add r12, rsi
    r12 = v8025;

    // 0x141f1048f: mov rax, r14
    rax = v8017;

    // 0x141f10492: sub rax, r12
    rax = t59;

    // 0x141f10495: add rdx, rax
    rdx = t60;

    // 0x141f104a2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3008;

    // 0x141f104a9: mov r10, rbx
    r10 = v8096;

    // 0x141f104ac: xor r10, r9
    r10 = v8094;

    // 0x141f104b3: mov rax, r10
    rax = v8107;

    // 0x141f104ba: mov rdi, r10
    rdi = v8107;

    // 0x141f104dd: mov rcx, rbx
    rcx = v8096;

    // 0x141f104e0: xor rcx, r9
    rcx = v8153;

    // 0x141f104e7: mov rax, rcx
    rax = v8164;

    // 0x141f104ee: mov r10, rcx
    r10 = v8164;

    // 0x141f104f1: mov rbx, rcx
    rbx = v8164;

    // 0x141f10533: mov r11, qword ptr [rbp - 0x18]
    r11 = v7122;

    // 0x141f10541: mov rax, r14
    rax = v8017;

    // 0x141f1054d: mov r10, rax
    r10 = v8260;

    // 0x141f10557: mov r15, r10
    r15 = v8280;

    // 0x141f10564: mov r10, rdi
    r10 = v8228;

    // 0x141f105d9: sub rcx, r12
    rcx = t61;

    // 0x141f105dc: lea rdi, [r12 + rdx]
    rdi = v8068;

    // 0x141f105e0: sub rcx, rdx
    rcx = v8473;

    // 0x141f105e3: add rdx, rsi
    rdx = v8064;

    // 0x141f105ea: add rdi, rcx
    rdi = v8481;

    // 0x141f105ed: add rdx, rcx
    rdx = v8499;

    // 0x141f105fb: add rdx, rdi
    rdx = v8503;

    // 0x141f10605: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4689;

    // 0x141f1060c: mov rdx, rcx
    rdx = v8550;

    // 0x141f10620: mov r10, rcx
    r10 = v8550;

    // 0x141f1062d: and r8, r9
    r8 = v8576;

    // 0x141f1063a: mov rdx, r10
    rdx = v8574;

    // 0x141f1064b: or rcx, rdx
    rcx = v8612;

    // 0x141f1064e: mov rsi, rcx
    rsi = v8650;

    // 0x141f10651: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2855;

    // 0x141f10675: add rdx, rcx
    rdx = v8650;

    // 0x141f10678: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4355;

    // 0x141f1067f: sub rsi, rcx
    rsi = v8685;

    // 0x141f10682: add rsi, r13
    rsi = v8687;

    // 0x141f10685: sub r13, rcx
    r13 = v8673;

    // 0x141f10688: add r13, qword ptr [rbp - 0x1a8]
    r13 = v4190;

    // 0x141f1068f: mov rcx, r13
    rcx = v8711;

    // 0x141f10692: mov r8, qword ptr [rbp - 0x60]
    r8 = v7622;

    // 0x141f1069a: add rdx, rcx
    rdx = v8723;

    // 0x141f1069d: sub rsi, rcx
    rsi = v8695;

    // 0x141f106a0: sub r13, rcx
    r13 = v8711;

    // 0x141f106a7: add rdx, rsi
    rdx = v8751;

    // 0x141f106aa: sub r13, rsi
    r13 = v8743;

    // 0x141f106ad: mov rax, qword ptr [rbp - 0x30]
    rax = v7961;

    // 0x141f106b5: add r13, rdx
    r13 = v8755;

    // 0x141f106c6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2805;

    // 0x141f106dd: mov rsi, r8
    rsi = v8721;

    // 0x141f106e0: or rsi, rdi
    rsi = v8659;

    // 0x141f106e3: mov rdi, rax
    rdi = v8771;

    // 0x141f106e6: or rdi, r11
    rdi = v8252;

    // 0x141f106e9: or rdi, rsi
    rdi = v8816;

    // 0x141f106ec: mov r9, rdi
    r9 = v8832;

    // 0x141f106f3: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5146;

    // 0x141f106fd: sub rdi, rsi
    rdi = v8847;

    // 0x141f10700: mov r8, rdi
    r8 = v8855;

    // 0x141f10710: sub rcx, rsi
    rcx = v8806;

    // 0x141f10713: add rsi, rdx
    rsi = v8787;

    // 0x141f1071a: sub rcx, rdi
    rcx = v8875;

    // 0x141f1071d: add rsi, rdi
    rsi = v8883;

    // 0x141f10731: add rdx, rcx
    rdx = v8913;

    // 0x141f1073b: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4216;

    // 0x141f10742: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4309;

    // 0x141f10746: sub rcx, rdx
    rcx = v8944;

    // 0x141f1074d: add r9, rdx
    r9 = v8946;

    // 0x141f1075e: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v4242;

    // 0x141f10765: mov rbx, r12
    rbx = v8983;

    // 0x141f10768: sub rbx, r15
    rbx = v8985;

    // 0x141f10770: mov r14, qword ptr [rbp - 0x138]
    r14 = v4229;

    // 0x141f10777: sbb r14, r9
    r14 = v8997;

    // 0x141f1079a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v5537;

    // 0x141f107a3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v5636;

    // 0x141f107b2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v7013;

    // 0x141f107d9: mov rsi, rax
    rsi = v9100;

    // 0x141f107e3: mov r10, rax
    r10 = v9124;

    // 0x141f107e6: mov rdi, rdx
    rdi = v9125;

    // 0x141f107e9: or rdi, rsi
    rdi = v9120;

    // 0x141f107ec: mov r11, rax
    r11 = v9124;

    // 0x141f107ef: add r11, r15
    r11 = v8981;

    // 0x141f107f2: mov rsi, rdi
    rsi = v9133;

    // 0x141f107f8: mov rax, qword ptr [rbp - 0x50]
    rax = v5742;

    // 0x141f1080d: mov rax, r12
    rax = v8983;

    // 0x141f10821: add rdx, rcx
    rdx = v9175;

    // 0x141f10824: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4229;

    // 0x141f1082f: add rcx, rdx
    rcx = v9186;

    // 0x141f10832: sub rax, r15
    rax = v9181;

    // 0x141f10835: sbb rcx, r9
    rcx = v9200;

    // 0x141f10838: sub rax, r10
    rax = v9208;

    // 0x141f1083b: sbb rcx, rdi
    rcx = v9216;

    // 0x141f1084a: add r11, rax
    r11 = v9255;

    // 0x141f10850: sub rbx, r10
    rbx = v8987;

    // 0x141f10853: sbb r14, rdi
    r14 = v8999;

    // 0x141f10856: sub rbx, rax
    rbx = v9275;

    // 0x141f10859: sbb r14, rcx
    r14 = v9283;

    // 0x141f1085c: mov rax, qword ptr [rbp - 0x140]
    rax = v3942;

    // 0x141f1086b: add rbx, r11
    rbx = v9259;

    // 0x141f10886: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6059;

    // 0x141f1088d: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6147;

    // 0x141f108a2: mov r8, qword ptr [rbp - 0x120]
    r8 = v5286;

    // 0x141f108a9: mov rdi, r8
    rdi = v9374;

    // 0x141f108ac: xor rdi, rsi
    rdi = v9372;

    // 0x141f108b3: mov rax, rdi
    rax = v9385;

    // 0x141f108ba: mov rdx, rdi
    rdx = v9385;

    // 0x141f108c7: shr rdx, cl
    rdx = v9404;

    // 0x141f108db: mov rcx, r8
    rcx = v9374;

    // 0x141f108de: xor rcx, rsi
    rcx = v9431;

    // 0x141f108e5: mov rax, rcx
    rax = v9442;

    // 0x141f108ec: mov rdi, rcx
    rdi = v9442;

    // 0x141f108ef: mov r8, rcx
    r8 = v9442;

    // 0x141f10920: mov rax, qword ptr [rbp - 0x50]
    rax = v5742;

    // 0x141f10928: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x141f1093b: mov r11, qword ptr [rbp - 0x48]
    r11 = v4255;

    // 0x141f1093f: mov r14, qword ptr [rbp - 0x80]
    r14 = v6707;

    // 0x141f10943: sub r11, r14
    r11 = v9559;

    // 0x141f10946: mov r15, qword ptr [rbp - 0x60]
    r15 = v7622;

    // 0x141f1094e: mov r9, r11
    r9 = v9563;

    // 0x141f10951: add r14, r15
    r14 = v9573;

    // 0x141f1095f: mov r8, rcx
    r8 = v9506;

    // 0x141f10978: mov r11, qword ptr [rbp - 0x98]
    r11 = v8280;

    // 0x141f1099c: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x141f109a3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7565;

    // 0x141f109ab: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7805;

    // 0x141f109b7: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7858;

    // 0x141f109c3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7828;

    // 0x141f109cc: mov rsi, qword ptr [rbp - 0x108]
    rsi = v7996;

    // 0x141f109d8: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4093;

    // 0x141f109e4: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v8531;

    // 0x141f109fb: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8925;

    // 0x141f10a0a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8960;

    // 0x141f10a3f: sub rax, r14
    rax = v9869;

    // 0x141f10a45: mov rcx, r9
    rcx = v9577;

    // 0x141f10a48: sub rcx, r15
    rcx = v9901;

    // 0x141f10a50: add r14, rax
    r14 = v9911;

    // 0x141f10a53: sub rcx, rax
    rcx = v9903;

    // 0x141f10a5b: add rcx, r14
    rcx = v9915;

    // 0x141f10a6c: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v4281;

    // 0x141f10a73: mov rsi, r13
    rsi = v9958;

    // 0x141f10a76: sub rsi, r11
    rsi = v9960;

    // 0x141f10a7e: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v4268;

    // 0x141f10a85: mov r8, r15
    r8 = v9972;

    // 0x141f10a88: sbb r8, rbx
    r8 = v9974;

    // 0x141f10a8b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4108;

    // 0x141f10a9a: mov rax, qword ptr [rbp - 0xf8]
    rax = v9100;

    // 0x141f10aa1: mov r9, rax
    r9 = v9997;

    // 0x141f10aab: mov rdi, rax
    rdi = v10005;

    // 0x141f10aae: mov rcx, rdx
    rcx = v10006;

    // 0x141f10ab1: or rcx, r9
    rcx = v10001;

    // 0x141f10ab4: mov r9, rax
    r9 = v10005;

    // 0x141f10ab7: add r9, r11
    r9 = v9956;

    // 0x141f10aba: mov r10, rcx
    r10 = v10014;

    // 0x141f10aca: mov rax, r13
    rax = v9958;

    // 0x141f10ade: add rdx, r14
    rdx = v10045;

    // 0x141f10ae5: add r15, rdx
    r15 = v10056;

    // 0x141f10ae8: sub rax, r11
    rax = v10051;

    // 0x141f10aeb: sbb r15, rbx
    r15 = v10068;

    // 0x141f10aee: sub rax, rdi
    rax = v10076;

    // 0x141f10af1: sbb r15, rcx
    r15 = v10084;

    // 0x141f10af4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9164;

    // 0x141f10b00: add r9, rax
    r9 = v10114;

    // 0x141f10b06: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9336;

    // 0x141f10b15: sub rsi, rdi
    rsi = v9962;

    // 0x141f10b18: sbb r8, rcx
    r8 = v9976;

    // 0x141f10b1b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9317;

    // 0x141f10b27: sub rsi, rax
    rsi = v10147;

    // 0x141f10b2a: sbb r8, r15
    r8 = v10155;

    // 0x141f10b2d: mov rax, qword ptr [rbp - 0x48]
    rax = v9935;

    // 0x141f10b39: mov rax, qword ptr [rbp - 0x140]
    rax = v3942;

    // 0x141f10b48: add rsi, r9
    rsi = v10118;

    // 0x141f10b68: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6679;

    // 0x141f10b7a: add rax, rcx
    rax = v10261;

    // 0x141f10b84: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7293;

    // 0x141f10b8c: sub rcx, rax
    rcx = v10257;

    // 0x141f10b99: add rdx, rcx
    rdx = v10293;

    // 0x141f10b9c: add rcx, qword ptr [rbp - 0xc8]
    rcx = v7392;

    // 0x141f10ba3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7451;

    // 0x141f10bae: sub rcx, rdx
    rcx = v10303;

    // 0x141f10bbb: add rsi, rcx
    rsi = t62;

    // 0x141f10bcc: add rcx, qword ptr [rbp - 0x148]
    rcx = v4123;

    // 0x141f10bd3: add rcx, rax
    rcx = v10341;

    // 0x141f10bd6: add rcx, rdx
    rcx = v10349;

    // 0x141f10be6: mov r11, qword ptr [rbp - 0x128]
    r11 = v3904;

    // 0x141f10bf1: add rax, rsi
    rax = v10367;

    // 0x141f10c0e: mov r8, qword ptr [rbp - 0x58]
    r8 = v2855;

    // 0x141f10c2e: add rax, r8
    rax = v10424;

    // 0x141f10c39: sub r8, rax
    r8 = v10420;

    // 0x141f10c46: lea rdx, [r8 + rcx]
    rdx = v10446;

    // 0x141f10c4e: sub r8, rdx
    r8 = v10438;

    // 0x141f10c5b: add rsi, r8
    rsi = v10462;

    // 0x141f10c63: sub r8, rsi
    r8 = v10454;

    // 0x141f10c66: add rcx, r8
    rcx = v10446;

    // 0x141f10c6d: sub r8, rcx
    r8 = v10476;

    // 0x141f10c7a: add rdi, r8
    rdi = v10504;

    // 0x141f10c81: sub r8, rdi
    r8 = v10496;

    // 0x141f10c84: mov r9, r8
    r9 = v10518;

    // 0x141f10c91: add r8, r9
    r8 = v10528;

    // 0x141f10c98: mov r9, r10
    r9 = v10414;

    // 0x141f10c9b: add r9, qword ptr [rbp - 0x130]
    r9 = v4188;

    // 0x141f10ca2: add r9, rax
    r9 = v10544;

    // 0x141f10ca5: add r9, rdx
    r9 = v10552;

    // 0x141f10ca8: add r9, rsi
    r9 = v10560;

    // 0x141f10cab: add r9, rcx
    r9 = v10568;

    // 0x141f10cae: add r9, rdi
    r9 = v10576;

    // 0x141f10cb1: add r9, r8
    r9 = v10584;

    // 0x141f10ccc: pop rbp
    rbp = v2057;

    // 0x1403b4d8e: mov rsp, r12
    rsp = v9704;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9719;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9758;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9771;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9784;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8777;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9808;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9821;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9984;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10650;

    // 0x14014ff7b: mov rax, rcx
    rax = v10644;

    // 0x14014ff88: mov r10, rsi
    r10 = v10778;

    // 0x14014ff8b: imul r10, r8
    r10 = t63;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10786;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t64;

    // 0x14014ff96: mov rcx, r10
    rcx = v10786;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t65;

    // 0x14014ff9d: shr rbx, cl
    rbx = t66;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10700;

    // 0x14014ffa3: xor rbx, r10
    rbx = t67;

    // 0x14014ffa6: imul rbx, r8
    rbx = t68;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t69;

    // 0x14014ffb1: or rax, r9
    rax = v10674;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t70;

    // 0x14014ffc9: neg rcx
    rcx = t71;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t72;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t73;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t74;

    // 0x14014fff8: imul rdx, rbx
    rdx = t75;

    // 0x140150003: sub r9, rdx
    r9 = t76;

    // 0x140150006: mov rdx, rax
    rdx = v10842;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t77;
    *(uint8_t*)0x7fff001fee4e = t78;
    *(uint8_t*)0x7fff001fee4d = t79;
    *(uint8_t*)0x7fff001fee4c = t80;
    *(uint8_t*)0x7fff001fee4b = t81;
    *(uint8_t*)0x7fff001fee4a = t82;
    *(uint8_t*)0x7fff001fee49 = t83;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t84;
    *(uint8_t*)0x7fff001fee76 = t85;
    *(uint8_t*)0x7fff001fee75 = t86;
    *(uint8_t*)0x7fff001fee74 = t87;
    *(uint8_t*)0x7fff001fee73 = t88;
    *(uint8_t*)0x7fff001fee72 = t89;
    *(uint8_t*)0x7fff001fee71 = t90;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t91;
    *(uint8_t*)0x7fff001fee96 = t92;
    *(uint8_t*)0x7fff001fee95 = t93;
    *(uint8_t*)0x7fff001fee94 = t94;
    *(uint8_t*)0x7fff001fee93 = t95;
    *(uint8_t*)0x7fff001fee92 = t96;
    *(uint8_t*)0x7fff001fee91 = t97;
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
    *(uint8_t*)0x7fff001feecf = t98;
    *(uint8_t*)0x7fff001feece = t99;
    *(uint8_t*)0x7fff001feecd = t100;
    *(uint8_t*)0x7fff001feecc = t101;
    *(uint8_t*)0x7fff001feecb = t102;
    *(uint8_t*)0x7fff001feeca = t103;
    *(uint8_t*)0x7fff001feec9 = t104;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t105;
    *(uint8_t*)0x7fff001fee26 = t106;
    *(uint8_t*)0x7fff001fee25 = t107;
    *(uint8_t*)0x7fff001fee24 = t108;
    *(uint8_t*)0x7fff001fee23 = t109;
    *(uint8_t*)0x7fff001fee22 = t110;
    *(uint8_t*)0x7fff001fee21 = t111;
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
    *(uint8_t*)0x7fff001fef2f = t112;
    *(uint8_t*)0x7fff001fef2e = t113;
    *(uint8_t*)0x7fff001fef2d = t114;
    *(uint8_t*)0x7fff001fef2c = t115;
    *(uint8_t*)0x7fff001fef2b = t116;
    *(uint8_t*)0x7fff001fef2a = t117;
    *(uint8_t*)0x7fff001fef29 = t118;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t119;
    *(uint8_t*)0x7fff001fef3e = t120;
    *(uint8_t*)0x7fff001fef3d = t121;
    *(uint8_t*)0x7fff001fef3c = t122;
    *(uint8_t*)0x7fff001fef3b = t123;
    *(uint8_t*)0x7fff001fef3a = t124;
    *(uint8_t*)0x7fff001fef39 = t125;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t126;
    *(uint8_t*)0x7fff001fef46 = t127;
    *(uint8_t*)0x7fff001fef45 = t128;
    *(uint8_t*)0x7fff001fef44 = t129;
    *(uint8_t*)0x7fff001fef43 = t130;
    *(uint8_t*)0x7fff001fef42 = t131;
    *(uint8_t*)0x7fff001fef41 = t132;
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
    *(uint8_t*)0x7fff001fef67 = t133;
    *(uint8_t*)0x7fff001fef66 = t134;
    *(uint8_t*)0x7fff001fef65 = t135;
    *(uint8_t*)0x7fff001fef64 = t136;
    *(uint8_t*)0x7fff001fef63 = t137;
    *(uint8_t*)0x7fff001fef62 = t138;
    *(uint8_t*)0x7fff001fef61 = t139;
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
    *(uint8_t*)0x7fff001fef97 = t140;
    *(uint8_t*)0x7fff001fef96 = t141;
    *(uint8_t*)0x7fff001fef95 = t142;
    *(uint8_t*)0x7fff001fef94 = t143;
    *(uint8_t*)0x7fff001fef93 = t144;
    *(uint8_t*)0x7fff001fef92 = t145;
    *(uint8_t*)0x7fff001fef91 = t146;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t147;
    *(uint8_t*)0x7fff001fef9e = t148;
    *(uint8_t*)0x7fff001fef9d = t149;
    *(uint8_t*)0x7fff001fef9c = t150;
    *(uint8_t*)0x7fff001fef9b = t151;
    *(uint8_t*)0x7fff001fef9a = t152;
    *(uint8_t*)0x7fff001fef99 = t153;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t154;
    *(uint8_t*)0x7fff001fefb6 = t155;
    *(uint8_t*)0x7fff001fefb5 = t156;
    *(uint8_t*)0x7fff001fefb4 = t157;
    *(uint8_t*)0x7fff001fefb3 = t158;
    *(uint8_t*)0x7fff001fefb2 = t159;
    *(uint8_t*)0x7fff001fefb1 = t160;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403d8d7c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b82ea1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b82eb2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f0f2c3: push rbp
    *(uint8_t*)0x7fff001fee37 = t133;
    *(uint8_t*)0x7fff001fee36 = t134;
    *(uint8_t*)0x7fff001fee35 = t135;
    *(uint8_t*)0x7fff001fee34 = t136;
    *(uint8_t*)0x7fff001fee33 = t137;
    *(uint8_t*)0x7fff001fee32 = t138;
    *(uint8_t*)0x7fff001fee31 = t139;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f0f2d6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141f0f2e2: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x141f0f2fe: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2822;

    // 0x141f0f307: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x141f0f311: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2855;

    // 0x141f0f333: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x141f0f33b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2908;

    // 0x141f0f34b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe46e2f532f27e6c3;

    // 0x141f0f351: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x141f0f363: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe46e2f532f27e6c4;

    // 0x141f0f369: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2966;

    // 0x141f0f40f: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3008;

    // 0x141f0f42a: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x9a;

    // 0x141f0f44d: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3144;

    // 0x141f0f469: mov dword ptr [rbp - 0x114], ebx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x141f0f4ab: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbeb2ef072531dea9;

    // 0x141f0f4b3: mov dword ptr [rbp - 0x118], ecx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x141f0f4d9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3397;

    // 0x141f0f4f3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb685f5c90c9fb49b;

    // 0x141f0f505: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb685f5c90c9fb49c;

    // 0x141f0f51a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3466;

    // 0x141f0f571: mov ecx, eax
    *(bytes<0>*)<sym> = t161;

    // 0x141f0f59d: mov ecx, eax
    *(bytes<0>*)<sym> = t162;

    // 0x141f0f5bf: cmp r14, rax
    *(bytes<0>*)<sym> = t163;

    // 0x141f0f5d2: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t164;
    *(uint8_t*)0x7fff001fed76 = t165;
    *(uint8_t*)0x7fff001fed75 = t166;
    *(uint8_t*)0x7fff001fed74 = t167;
    *(uint8_t*)0x7fff001fed73 = t168;
    *(uint8_t*)0x7fff001fed72 = t169;
    *(uint8_t*)0x7fff001fed71 = t170;
    *(uint64_t*)0x7fff001fed70 = v3537;

    // 0x141f0f5fa: mov ecx, eax
    *(bytes<0>*)<sym> = t171;

    // 0x141f0f609: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t172;
    *(uint8_t*)0x7fff001fecbe = t173;
    *(uint8_t*)0x7fff001fecbd = t174;
    *(uint8_t*)0x7fff001fecbc = t175;
    *(uint8_t*)0x7fff001fecbb = t176;
    *(uint8_t*)0x7fff001fecba = t177;
    *(uint8_t*)0x7fff001fecb9 = t178;
    *(uint64_t*)0x7fff001fecb8 = v3670;

    // 0x141f0f61a: cmp r11, rax
    *(bytes<0>*)<sym> = t179;

    // 0x141f0f645: mov ecx, eax
    *(bytes<0>*)<sym> = t180;

    // 0x141f0f651: mov eax, r15d
    *(bytes<0>*)<sym> = t181;

    // 0x141f0f66a: cmp r14, rcx
    *(bytes<0>*)<sym> = t182;

    // 0x141f0f67a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3904;

    // 0x141f0f691: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3942;

    // 0x141f0f6da: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4012;

    // 0x141f0f6eb: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4033;

    // 0x141f0f737: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v4093;

    // 0x141f0f746: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t183;
    *(uint8_t*)0x7fff001fec5e = t184;
    *(uint8_t*)0x7fff001fec5d = t185;
    *(uint8_t*)0x7fff001fec5c = t186;
    *(uint8_t*)0x7fff001fec5b = t187;
    *(uint8_t*)0x7fff001fec5a = t188;
    *(uint8_t*)0x7fff001fec59 = t189;
    *(uint64_t*)0x7fff001fec58 = v4108;

    // 0x141f0f750: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x88;
    *(uint8_t*)0x7fff001fecee = 0xc6;
    *(uint8_t*)0x7fff001feced = 0x43;
    *(uint8_t*)0x7fff001fecec = 0x24;
    *(uint8_t*)0x7fff001feceb = 0x4c;
    *(uint8_t*)0x7fff001fecea = 0xf1;
    *(uint8_t*)0x7fff001fece9 = 0x48;
    *(uint64_t*)0x7fff001fece8 = v4123;

    // 0x141f0f75b: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t190;
    *(uint8_t*)0x7fff001fecc6 = t191;
    *(uint8_t*)0x7fff001fecc5 = t192;
    *(uint8_t*)0x7fff001fecc4 = t193;
    *(uint8_t*)0x7fff001fecc3 = t194;
    *(uint8_t*)0x7fff001fecc2 = t195;
    *(uint8_t*)0x7fff001fecc1 = t196;
    *(uint64_t*)0x7fff001fecc0 = v4136;

    // 0x141f0f766: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4149;

    // 0x141f0f771: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t197;
    *(uint8_t*)0x7fff001fed2e = t198;
    *(uint8_t*)0x7fff001fed2d = t199;
    *(uint8_t*)0x7fff001fed2c = t200;
    *(uint8_t*)0x7fff001fed2b = t201;
    *(uint8_t*)0x7fff001fed2a = t202;
    *(uint8_t*)0x7fff001fed29 = t203;
    *(uint64_t*)0x7fff001fed28 = v4162;

    // 0x141f0f77f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t204;
    *(uint8_t*)0x7fff001fed4e = t205;
    *(uint8_t*)0x7fff001fed4d = t206;
    *(uint8_t*)0x7fff001fed4c = t207;
    *(uint8_t*)0x7fff001fed4b = t208;
    *(uint8_t*)0x7fff001fed4a = t209;
    *(uint8_t*)0x7fff001fed49 = t210;
    *(uint64_t*)0x7fff001fed48 = v4175;

    // 0x141f0f794: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t211;
    *(uint8_t*)0x7fff001fec8e = t212;
    *(uint8_t*)0x7fff001fec8d = t213;
    *(uint8_t*)0x7fff001fec8c = t214;
    *(uint8_t*)0x7fff001fec8b = t215;
    *(uint8_t*)0x7fff001fec8a = t216;
    *(uint8_t*)0x7fff001fec89 = t217;
    *(uint64_t*)0x7fff001fec88 = v4190;

    // 0x141f0f7a2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t218;
    *(uint8_t*)0x7fff001fed5e = t219;
    *(uint8_t*)0x7fff001fed5d = t220;
    *(uint8_t*)0x7fff001fed5c = t221;
    *(uint8_t*)0x7fff001fed5b = t222;
    *(uint8_t*)0x7fff001fed5a = t223;
    *(uint8_t*)0x7fff001fed59 = t224;
    *(uint64_t*)0x7fff001fed58 = v4203;

    // 0x141f0f7b0: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t225;
    *(uint8_t*)0x7fff001fec86 = t226;
    *(uint8_t*)0x7fff001fec85 = t227;
    *(uint8_t*)0x7fff001fec84 = t228;
    *(uint8_t*)0x7fff001fec83 = t229;
    *(uint8_t*)0x7fff001fec82 = t230;
    *(uint8_t*)0x7fff001fec81 = t231;
    *(uint64_t*)0x7fff001fec80 = v4216;

    // 0x141f0f7be: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4229;

    // 0x141f0f7cc: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4242;

    // 0x141f0f7da: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t232;
    *(uint8_t*)0x7fff001fedee = t233;
    *(uint8_t*)0x7fff001feded = t234;
    *(uint8_t*)0x7fff001fedec = t235;
    *(uint8_t*)0x7fff001fedeb = t236;
    *(uint8_t*)0x7fff001fedea = t237;
    *(uint8_t*)0x7fff001fede9 = t238;
    *(uint64_t*)0x7fff001fede8 = v4255;

    // 0x141f0f7e5: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4268;

    // 0x141f0f7f3: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4281;

    // 0x141f0f7fe: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4294;

    // 0x141f0f810: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4309;

    // 0x141f0f848: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xe1;
    *(uint8_t*)0x7fff001fec96 = 0x42;
    *(uint8_t*)0x7fff001fec95 = 0x4a;
    *(uint8_t*)0x7fff001fec94 = 0xf4;
    *(uint8_t*)0x7fff001fec93 = 0x82;
    *(uint8_t*)0x7fff001fec92 = 0x71;
    *(uint8_t*)0x7fff001fec91 = 0x64;
    *(uint64_t*)0x7fff001fec90 = v4355;

    // 0x141f0f865: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3938;

    // 0x141f0f880: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fec40 = v4309;

    // 0x141f0f8dc: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4522;

    // 0x141f0f908: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v4188;

    // 0x141f0f919: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4614;

    // 0x141f0f94e: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4689;

    // 0x141f0f994: mov qword ptr [rdx + rcx], r10
    *(uint64_t*)0x7fff001fec40 = v4689;

    // 0x141f0fa96: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v5053;

    // 0x141f0fab2: movdqu xmmword ptr [rdx + r10], xmm1
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x141f0fad9: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x98;
    *(uint8_t*)0x7fff001fec9e = 0x36;
    *(uint8_t*)0x7fff001fec9d = 0x59;
    *(uint8_t*)0x7fff001fec9c = 0xa5;
    *(uint8_t*)0x7fff001fec9b = 0x9a;
    *(uint8_t*)0x7fff001fec9a = 0x4b;
    *(uint8_t*)0x7fff001fec99 = 0x9;
    *(uint64_t*)0x7fff001fec98 = v5146;

    // 0x141f0faff: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5193;

    // 0x141f0fb09: mov dword ptr [r8 + r11], ecx
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x141f0fb83: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5347;

    // 0x141f0fbb7: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5399;

    // 0x141f0fbbf: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5417;

    // 0x141f0fbd6: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5286;

    // 0x141f0fc09: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5388;

    // 0x141f0fc1c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x548cd4f7dbbb3d07;

    // 0x141f0fc23: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5537;

    // 0x141f0fc2a: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141f0fc6c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v5616;

    // 0x141f0fc7d: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5636;

    // 0x141f0fdde: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x92;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xd5;
    *(uint8_t*)0x7fff001fed7b = 0x54;
    *(uint8_t*)0x7fff001fed7a = 0xd;
    *(uint8_t*)0x7fff001fed79 = 0xd5;
    *(uint64_t*)0x7fff001fed78 = v6059;

    // 0x141f0fdff: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x82;
    *(uint8_t*)0x7fff001fede6 = 0xc7;
    *(uint8_t*)0x7fff001fede5 = 0x9c;
    *(uint8_t*)0x7fff001fede4 = 0x16;
    *(uint8_t*)0x7fff001fede3 = 0x56;
    *(uint8_t*)0x7fff001fede2 = 0x39;
    *(uint8_t*)0x7fff001fede1 = 0x63;
    *(uint64_t*)0x7fff001fede0 = v5742;

    // 0x141f0fe2a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x14;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v6147;

    // 0x141f0fec9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6322;

    // 0x141f0ff65: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6495;

    // 0x141f0ffad: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fec47 = 0xde;
    *(uint8_t*)0x7fff001fec46 = 0x3b;
    *(uint8_t*)0x7fff001fec45 = 0x4a;
    *(uint8_t*)0x7fff001fec44 = 0xf8;
    *(uint8_t*)0x7fff001fec43 = 0x7c;
    *(uint8_t*)0x7fff001fec42 = 0xb0;
    *(uint8_t*)0x7fff001fec41 = 0x74;
    *(uint64_t*)0x7fff001fec40 = v6570;

    // 0x141f0ffc5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa128868b65ef57cb;

    // 0x141f0ffd3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6615;

    // 0x141f0ffe2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6635;

    // 0x141f10003: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6679;

    // 0x141f10024: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6707;

    // 0x141f100d8: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x9c;
    *(uint8_t*)0x7fff001fecd6 = 0x5d;
    *(uint8_t*)0x7fff001fecd5 = 0xd9;
    *(uint8_t*)0x7fff001fecd4 = 0x2e;
    *(uint8_t*)0x7fff001fecd3 = 0xe4;
    *(uint8_t*)0x7fff001fecd2 = 0x2f;
    *(uint8_t*)0x7fff001fecd1 = 0x6f;
    *(uint64_t*)0x7fff001fecd0 = v6891;

    // 0x141f10120: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x9d;
    *(uint8_t*)0x7fff001fed8e = 0x1b;
    *(uint8_t*)0x7fff001fed8d = 0xca;
    *(uint8_t*)0x7fff001fed8c = 0xa8;
    *(uint8_t*)0x7fff001fed8b = 0x4;
    *(uint8_t*)0x7fff001fed8a = 0x4c;
    *(uint8_t*)0x7fff001fed89 = 0xef;
    *(uint64_t*)0x7fff001fed88 = v6975;

    // 0x141f1013e: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0xd9;
    *(uint8_t*)0x7fff001fecde = 0x4b;
    *(uint8_t*)0x7fff001fecdd = 0xab;
    *(uint8_t*)0x7fff001fecdc = 0xd7;
    *(uint8_t*)0x7fff001fecdb = 0xa4;
    *(uint8_t*)0x7fff001fecda = 0xc1;
    *(uint8_t*)0x7fff001fecd9 = 0xb5;
    *(uint64_t*)0x7fff001fecd8 = v7013;

    // 0x141f10194: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7122;

    // 0x141f101f2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xc3;
    *(uint8_t*)0x7fff001fed86 = 0xf0;
    *(uint8_t*)0x7fff001fed85 = 0xb3;
    *(uint8_t*)0x7fff001fed84 = 0x8c;
    *(uint8_t*)0x7fff001fed83 = 0xcd;
    *(uint8_t*)0x7fff001fed82 = 0x3e;
    *(uint8_t*)0x7fff001fed81 = 0x2c;
    *(uint64_t*)0x7fff001fed80 = v7241;

    // 0x141f10267: mov ecx, r8d
    *(bytes<0>*)<sym> = t239;

    // 0x141f1027b: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t240;
    *(uint8_t*)0x7fff001fed6e = t241;
    *(uint8_t*)0x7fff001fed6d = t242;
    *(uint8_t*)0x7fff001fed6c = t243;
    *(uint8_t*)0x7fff001fed6b = t244;
    *(uint8_t*)0x7fff001fed6a = t245;
    *(uint8_t*)0x7fff001fed69 = t246;
    *(uint64_t*)0x7fff001fed68 = v7392;

    // 0x141f102ff: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0xe5;
    *(uint8_t*)0x7fff001fee26 = 0xc;
    *(uint8_t*)0x7fff001fee25 = 0x73;
    *(uint8_t*)0x7fff001fee24 = 0xf8;
    *(uint8_t*)0x7fff001fee23 = 0xac;
    *(uint8_t*)0x7fff001fee22 = 0x49;
    *(uint8_t*)0x7fff001fee21 = 0xa;
    *(uint64_t*)0x7fff001fee20 = v7565;

    // 0x141f10349: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7622;

    // 0x141f1039c: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7451;

    // 0x141f103b7: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7805;

    // 0x141f103cc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7828;

    // 0x141f103e2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7858;

    // 0x141f1041c: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7941;

    // 0x141f10429: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7961;

    // 0x141f10430: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7293;

    // 0x141f1043b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t247;
    *(uint8_t*)0x7fff001fed2e = t248;
    *(uint8_t*)0x7fff001fed2d = t249;
    *(uint8_t*)0x7fff001fed2c = t250;
    *(uint8_t*)0x7fff001fed2b = t251;
    *(uint8_t*)0x7fff001fed2a = t252;
    *(uint8_t*)0x7fff001fed29 = t253;
    *(uint64_t*)0x7fff001fed28 = v7996;

    // 0x141f1052d: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141f1055a: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x7;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v8280;

    // 0x141f1056d: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xf95e594d;

    // 0x141f1058b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8368;

    // 0x141f10599: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0xf8e3395d;

    // 0x141f105a0: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x71cc6a3;

    // 0x141f105fe: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t254;
    *(uint8_t*)0x7fff001fed4e = t255;
    *(uint8_t*)0x7fff001fed4d = t256;
    *(uint8_t*)0x7fff001fed4c = t257;
    *(uint8_t*)0x7fff001fed4b = t258;
    *(uint8_t*)0x7fff001fed4a = t259;
    *(uint8_t*)0x7fff001fed49 = t260;
    *(uint64_t*)0x7fff001fed48 = v8531;

    // 0x141f10632: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f10640: cmp r8, rdx
    *(bytes<0>*)<sym> = v8578;

    // 0x141f10734: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v8925;

    // 0x141f10750: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8960;

    // 0x141f107d2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9100;

    // 0x141f1083e: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9164;

    // 0x141f1086e: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9317;

    // 0x141f10875: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9336;

    // 0x141f10894: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9359;

    // 0x141f10973: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x141f10999: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xfff80010;

    // 0x141f109a7: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xe5;
    *(uint8_t*)0x7fff001fee46 = 0xc;
    *(uint8_t*)0x7fff001fee45 = 0x73;
    *(uint8_t*)0x7fff001fee44 = 0xf8;
    *(uint8_t*)0x7fff001fee43 = 0xac;
    *(uint8_t*)0x7fff001fee42 = 0x49;
    *(uint8_t*)0x7fff001fee41 = 0xa;
    *(uint64_t*)0x7fff001fee40 = v9706;

    // 0x141f109b2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9719;

    // 0x141f109be: mov qword ptr [r12 + 0x18], rsi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9732;

    // 0x141f109c7: mov qword ptr [r12 + 0x10], rsi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9745;

    // 0x141f109d3: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v9758;

    // 0x141f109df: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9771;

    // 0x141f109eb: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
    *(uint64_t*)0x7fff001feec8 = v9784;

    // 0x141f109f3: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8777;

    // 0x141f10a02: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v9808;

    // 0x141f10a0e: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9821;

    // 0x141f10a19: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x7fff0;

    // 0x141f10a5e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9935;

    // 0x141f10a92: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
    *(uint64_t*)0x7fff001fef98 = v9984;

    // 0x141f10b0d: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10134;

    // 0x141f10b1f: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10163;

    // 0x141f10b31: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10192;

    // 0x141f10b4e: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10223;

    // 0x141f10b56: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10215;

    // 0x141f10bf4: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10381;

    // 0x1403b4d91: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4d96;

    // 0x1403b4d9e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4da2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t282;
    *(uint8_t*)0x7fff001feff6 = t283;
    *(uint8_t*)0x7fff001feff5 = t284;
    *(uint8_t*)0x7fff001feff4 = t285;
    *(uint8_t*)0x7fff001feff3 = t286;
    *(uint8_t*)0x7fff001feff2 = t287;
    *(uint8_t*)0x7fff001feff1 = t288;
    *(uint64_t*)0x7fff001feff0 = v10656;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t289;
    *(uint8_t*)0x7fff001fefee = t290;
    *(uint8_t*)0x7fff001fefed = t291;
    *(uint8_t*)0x7fff001fefec = t292;
    *(uint8_t*)0x7fff001fefeb = t293;
    *(uint8_t*)0x7fff001fefea = t294;
    *(uint8_t*)0x7fff001fefe9 = t295;
    *(uint64_t*)0x7fff001fefe8 = v10664;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t296;
    *(uint8_t*)0x7fff001fefe6 = t297;
    *(uint8_t*)0x7fff001fefe5 = t298;
    *(uint8_t*)0x7fff001fefe4 = t299;
    *(uint8_t*)0x7fff001fefe3 = t300;
    *(uint8_t*)0x7fff001fefe2 = t301;
    *(uint8_t*)0x7fff001fefe1 = t302;
    *(uint64_t*)0x7fff001fefe0 = v10696;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10694;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd2585c: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
